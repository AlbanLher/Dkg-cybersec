#!/usr/bin/env bash
# build_video.sh — assemble la vidéo tuto P8 depuis les assets statiques.
# v2 : encodeur auto-détecté (Fedora sans libx264 -> libopenh264/mpeg4),
#      police Liberation par défaut, manifest plans.tsv v2 (35 plans).
# Prérequis : ffmpeg ≥ 5, assets 1920×1080 dans assets/, police TTF locale.
# Usage : bash build_video.sh [musique.wav]
#   - sans argument : vidéo muette (les overlays portent seuls le propos)
#   - avec un fichier audio : musique libre en fond (mixée, fondu de sortie)
# Manifest : plans.tsv (id <TAB> durée_s <TAB> overlay). Pour changer l'ordre
# ou les durées, on n'édite QUE ce fichier — jamais le script.
set -euo pipefail
cd "$(dirname "$0")"

W=1920; H=1080; FPS=30
FONT="${FONT:-/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf}"
MUSIC="${1:-}"

# --- Encodeur : x264 si dispo (qualité/poids), sinon openh264, sinon mpeg4 ---
ENCODER="$(ffmpeg -hide_banner -encoders 2>/dev/null | grep -oE 'libx264|libopenh264' | head -1 || true)"
if [[ "$ENCODER" == "libx264" ]]; then
  VARGS=(-c:v libx264 -crf 20 -pix_fmt yuv420p)
elif [[ "$ENCODER" == "libopenh264" ]]; then
  VARGS=(-c:v libopenh264 -b:v 6M -pix_fmt yuv420p)
else
  ENCODER="mpeg4"
  VARGS=(-c:v mpeg4 -qscale:v 4)
fi
echo "Encodeur : $ENCODER"

if [[ ! -f "$FONT" ]]; then
  echo "❌ Police introuvable : $FONT — installer liberation-sans-fonts ou exporter FONT=/chemin/ttf"
  exit 1
fi

# --- plan -> asset (zooms retirés : le zoompan fait le travail de caméra) ---
declare -A ASSET_FOR=(
  [p00_intro]=p00_intro.png           [p00_vision]=p00_vision.png
  [p00_archi]=p00_archi.png           [p00_constraints]=p00_constraints.png
  [p01_tree]=p01_tree.png            [p01_principle]=p01_principle.png
  [p02_dashboard]=p02_dashboard.png  [p02_airgap]=p02_airgap.png
  [p02_cti_before]=p02_cti_before.png [p02_cti_after]=p02_cti_after.png
  [p02_principle]=p02_principle.png
  [p03_bilan]=p03_bilan.png          [p03_log4j]=p03_log4j.png
  [p03_didactic]=p03_didactic.png    [p03_bulletin]=p03_bulletin.png
  [p04_superpo_hote]=p04_superpo_hote.png
  [p04_exactmatch]=p04_exactmatch.png
  [p04_principle]=p04_principle.png [p04_knowledge]=p04_knowledge.png
  [p04_superpo_foyer]=p04_superpo_foyer.png
  [p05_hitl_card]=p05_hitl_card.png [p05_buttons]=p05_buttons.png
  [p05_tbox_after]=p05_tbox_after.png [p05_audit_log]=p05_audit_log.png
  [p05_llm]=p05_llm.png             [p05_principle]=p05_principle.png
  [p06_frugality]=p06_frugality.png [p06_layers]=p06_layers.png
  [p06_scaling]=p06_scaling.png     [p06_benchmark]=p06_benchmark.png
  [p07_soc1]=p07_soc1.png           [p07_reset]=p07_reset.png
  [p07_generic]=p07_generic.png     [p07_standards]=p07_standards.png
  [p07_final]=p07_final.png
)

mkdir -p clips out
rm -f clips/*.mp4 out/tuto_p8.mp4

# Texte incrusté : échapper '\' "'" ':' ',' ';' pour drawtext/filterchain
# esc() { printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e "s/'/\\\\'/g" \
#        -e 's/:/\\\\:/g' -e 's/,/\\\\,/g' -e 's/;/\\\\;/g'; }
# esc() { printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e "s/'/\\\\'/g" -e 's/:/\\\\:/g'; }

# --- 1. Un clip par plan : zoompan lent + overlay texte -----------------------
n=0
while IFS=$'\t' read -r plan_id dur overlay; do
  [[ -z "$plan_id" || "$plan_id" == \#* ]] && continue
  asset="assets/${ASSET_FOR[$plan_id]:-}"
  if [[ -z "$asset" || ! -f "$asset" ]]; then
    echo "❌ asset manquant pour $plan_id : $asset"
    echo "   (voir capture_assets.sh / render_screens.py / make_slides.py)"
    exit 1
  fi
  n=$((n+1))
  zoom="zoompan=z='min(1.0+0.15*on/(($dur-1)*$FPS)+1.0,1.15)':d=$((dur*FPS)):s=${W}x${H}:fps=$FPS"
  clip=$(printf 'clips/%03d.mp4' "$n")
  if [[ -n "$overlay" ]]; then
    printf '%s' "$overlay" > /tmp/overlay_p8.txt
    ffmpeg -y -nostdin -loglevel error -loop 1 -i "$asset" -t "$dur" \
      -vf "$zoom,drawtext=fontfile='$FONT':textfile=/tmp/overlay_p8.txt:fontcolor=white:fontsize=44:box=1:boxcolor=0x0f172aE6:boxborderw=18:x=(w-text_w)/2:y=h-140" \
      "${VARGS[@]}" -r $FPS "$clip"
  else
    ffmpeg -y -nostdin -loglevel error -loop 1 -i "$asset" -t "$dur" \
      -vf "$zoom" "${VARGS[@]}" -r $FPS "$clip"
  fi
  echo "🎬 $plan_id ($dur s) -> $clip"
done < plans.tsv

# --- 2. Concaténation avec fondus croisés (xfade 0.5 s) ------------------------
inputs=(); filter=""; delay=0; i=0
for f in clips/*.mp4; do
  inputs+=(-i "$f")
  i=$((i+1))
done

prev="[0:v]"
for k in $(seq 1 $((i-1))); do
  dur=$(awk -F'\t' -v n="$k" 'NF>=2 && $1!~/^#/ {c++; if (c==n) print $2}' plans.tsv)
  delay=$(awk -v d="$delay" -v x="$dur" 'BEGIN{printf "%.2f", d + x - 0.5}')
  filter+="${prev}[${k}:v]xfade=transition=fade:duration=0.5:offset=${delay}[v${k}];"
  prev="[v${k}]"
done
filter+="${prev}format=yuv420p[vout]"

# durée totale = somme des durées - fondus cumulés
total=$(awk -F'\t' 'NF>=2 && $1!~/^#/ {s+=$2} END{printf "%.2f", s}' plans.tsv)
nplans=$(awk -F'\t' 'NF>=2 && $1!~/^#/ {c++} END{print c}' plans.tsv)
total=$(awk -v t="$total" -v n="$nplans" 'BEGIN{printf "%.2f", t - (n-1)*0.5}')

if [[ -n "$MUSIC" && -f "$MUSIC" ]]; then
  fade_st=$(awk -v t="$total" 'BEGIN{printf "%.2f", t-2}')
  ffmpeg -y -nostdin -loglevel error "${inputs[@]}" -i "$MUSIC" \
    -filter_complex "$filter" -map "[vout]" -map "$i:a" \
    -af "volume=-18dB,afade=t=out:st=${fade_st}:d=2" -t "$total" \
    "${VARGS[@]}" -c:a aac -shortest out/tuto_p8.mp4
else
  ffmpeg -y -nostdin -loglevel error "${inputs[@]}" \
    -filter_complex "$filter" -map "[vout]" \
    "${VARGS[@]}" -t "$total" out/tuto_p8.mp4
fi

echo "✅ Rendu final : out/tuto_p8.mp4 ($n plans, ${total}s, encodeur $ENCODER)"
