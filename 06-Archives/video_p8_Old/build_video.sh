#!/usr/bin/env bash
# build_video.sh — assemble la vidéo tuto P8 depuis les assets statiques.
# Prérequis : ffmpeg ≥ 5, font TTF locale, assets 1920×1080 dans assets/.
# Usage : bash build_video.sh [musique.wav]
#   - sans argument : vidéo muette (overlays portent seuls le propos)
#   - avec un fichier audio : musique libre en fond (mixée à -18 dB)
# Manifest : plans.tsv (id <TAB> durée_s <TAB> overlay). Éditer CE fichier
# pour changer l'ordre ou les durées — jamais le script.
W=1920; H=1080; FPS=30
FONT="${FONT:-/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf}"

# Encodeur : x264 si dispo (qualité/poids), sinon openh264, sinon mpeg4
ENCODER="$(ffmpeg -hide_banner -encoders 2>/dev/null | grep -oE 'libx264|libopenh264' | head -1)"
if [[ "$ENCODER" == "libx264" ]]; then
  VARGS=(-c:v libx264 -crf 20 -pix_fmt yuv420p)
elif [[ "$ENCODER" == "libopenh264" ]]; then
  VARGS=(-c:v libopenh264 -b:v 6M -pix_fmt yuv420p)
else
  ENCODER="mpeg4"
  VARGS=(-c:v mpeg4 -qscale:v 4)
fi
echo "Encodeur : $ENCODER"

set -euo pipefail
cd "$(dirname "$0")"

W=1920; H=1080; FPS=30
FONT="${FONT:-/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf}"
# FONT="${FONT:-$(fc-match sans-serif:bold --format %{file} 2>/dev/null || echo /usr/share/fonts/dejavu/DejaVuSans-Bold.ttf)}"
# if [[ ! -f "$FONT" ]]; then
#   echo "❌ Police introuvable : $FONT — installer dejavu-sans-fonts ou exporter FONT=/chemin/ttf"; exit 1
#
# FONT="${FONT:-$HOME/.fonts/DejaVuSans-Bold.ttf}"   # adapter : police locale Air-Gapped
MUSIC="${1:-}"

# --- plan -> asset (zooms/slides dérivés réutilisent l'asset parent recadré) ---
declare -A ASSET_FOR=(
  [p00_intro]=p00_intro.png         [p00_archi]=p00_archi.png
  [p00_constraints]=p00_constraints.png
  [p01_tree]=p01_tree.png           [p01_seed_zoom]=p01_tree_z1.png
  [p01_workset_zoom]=p01_tree_z2.png [p01_principle]=p01_principle.png
  [p02_dashboard]=p02_dashboard.png [p02_airgap]=p02_airgap.png
  [p02_cti_before]=p02_cti_before.png [p02_cti_after]=p02_cti_after.png
  [p02_principle]=p02_principle.png
  [p03_bilan]=p03_bilan.png         [p03_log4j]=p03_log4j.png
  [p03_didactic]=p03_didactic.png   [p03_bulletin]=p03_bulletin.png
  [p04_superpo_hote]=p04_superpo_hote.png [p04_red_chain]=p04_red_chain.png
  [p04_exactmatch]=p04_exactmatch.png     [p04_principle]=p04_principle.png
  [p04_superpo_foyer]=p04_superpo_foyer.png
  [p05_hitl_card]=p05_hitl_card.png [p05_buttons]=p05_buttons.png
  [p05_tbox_after]=p05_tbox_after.png [p05_audit_log]=p05_audit_log.png
  [p05_principle]=p05_principle.png
  [p06_frugality]=p06_frugality.png [p06_top]=p06_top.png
  [p06_layers]=p06_layers.png      [p06_benchmark]=p06_benchmark.png
  [p07_reset]=p07_reset.png        [p07_horizon1]=p07_horizon1.png
  [p07_horizon2]=p07_horizon2.png   [p07_final]=p07_final.png
)

mkdir -p clips out
rm -f clips/*.mp4 out/tuto_p8.mp4

# Texte incrusté : échapper ':' et "'" pour drawtext
esc() { printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e "s/'/\\\\'/g" -e 's/:/\\\\:/g'; }

# --- 1. Un clip par plan : zoompan lent + overlay texte ---
n=0
while IFS=$'\t' read -r plan_id dur overlay; do
  [[ -z "$plan_id" || "$plan_id" == \#* ]] && continue
  asset="assets/${ASSET_FOR[$plan_id]:-}"
  if [[ -z "$asset" || ! -f "$asset" ]]; then
    echo "❌ asset manquant pour $plan_id : $asset (voir capture_assets.sh / make_slides.py)"
    exit 1
  fi
  n=$((n+1))
  zoom="zoompan=z='min(1.0+0.15*on/(($dur-1)*$FPS)+1.0,1.15)':d=$((dur*FPS)):s=${W}x${H}:fps=$FPS"
  clip=$(printf 'clips/%03d.mp4' "$n")
  if [[ -n "$overlay" ]]; then
    ffmpeg -y -nostdin -loglevel error -loop 1 -i "$asset" -t "$dur" \
      -vf "$zoom,drawtext=fontfile='$FONT':text='$(esc "$overlay")':fontcolor=white:fontsize=44:box=1:boxcolor=0x0f172aE6:boxborderw=18:x=(w-text_w)/2:y=h-140" \
      -c:v libx264 -pix_fmt yuv420p -r $FPS "$clip"
  else
    ffmpeg -y -nostdin -loglevel error -loop 1 -i "$asset" -t "$dur" \
      -vf "$zoom" -c:v libx264 -pix_fmt yuv420p -r $FPS "$clip"
  fi
  echo "🎬 $plan_id ($dur s) -> $clip"
done < plans.tsv

# --- 2. Concaténation avec fondus croisés (xfade 0.5 s) ---
inputs=(); filter=""; delay=0; total=0
i=0
for f in clips/*.mp4; do
  inputs+=(-i "$f")
  i=$((i+1))
done

# chaîne xfade : chaque plan est renuméroté [v0], [v1]...
prev="[0:v]"
for k in $(seq 1 $((i-1))); do
  # durée cumulée du plan k-1 (pour l'offset du fondu) : lu depuis plans.tsv
  dur=$(awk -F'\t' -v n="$k" 'NF>=2 && $1!~/^#/ {c++; if (c==n) print $2}' plans.tsv)
  delay=$(awk -v d="$delay" -v x="$dur" -v f=0.5 'BEGIN{printf "%.2f", d + x - f}')
  filter+="${prev}[${k}:v]xfade=transition=fade:duration=0.5:offset=${delay}[v${k}];"
  prev="[v${k}]"
done
filter+="${prev}format=yuv420p[vout]"

if [[ -n "$MUSIC" && -f "$MUSIC" ]]; then
  # durée totale = somme des durées - fondsus cumulés
  total=$(awk -F'\t' 'NF>=2 && $1!~/^#/ {s+=$2} END{printf "%.2f", s}' plans.tsv)
  fades=$(awk -F'\t' 'NF>=2 && $1!~/^#/ {print NR}' plans.tsv | wc -l)
  total=$(awk -v t="$total" -v n="$fades" 'BEGIN{printf "%.2f", t - (n-1)*0.5}')
  ffmpeg -y -nostdin -loglevel error "${inputs[@]}" -i "$MUSIC" \
    -filter_complex "$filter" -map "[vout]" -map "$i:a" \
    -af "volume=-18dB,afade=t=out:st=$(awk -v t="$total" 'BEGIN{printf "%.2f", t-2}'):d=2" -t "$total" \
    -c:v libx264 -crf 20 -c:a aac -shortest out/tuto_p8.mp4
else
  ffmpeg -y -nostdin -loglevel error "${inputs[@]}" \
    -filter_complex "$filter" -map "[vout]" \
    -c:v libx264 -crf 20 out/tuto_p8.mp4
fi

echo "✅ Rendu final : out/tuto_p8.mp4 ($n plans)"
