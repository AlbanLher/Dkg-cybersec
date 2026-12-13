#!/usr/bin/env bash
# capture_assets.sh — produit les assets non-navigateur (curl + mmdc + terminal).
# Usage : bash capture_assets.sh   (démonstrateur démarré : python main.py)
# Prérequis : jq, mmdc (mermaid-cli), serveur sur http://127.0.0.1:8000
# v2 : largeur mmdc 2400 (anti-troncature), recadrages resize 1920×1080,
#      frugality en rendu PIL, doublon p06_top supprimé.
set -euo pipefail
cd "$(dirname "$0")"
BASE="http://127.0.0.1:8000/api/phase8"
mkdir -p assets

echo "== Assets endpoint (Mermaid -> mmdc -> PNG) =="
mmdc_png () {  # $1=endpoint $2=nom_png
  curl -s "$1" | jq -r .mermaid > /tmp/m.mmd
  mmdc -i /tmp/m.mmd -o "assets/$2" -w 2400 -b '#0f172a'
  echo "✅ assets/$2"
}
mmdc_png "$BASE/superposition/graph?mode=hote&equipment=Serveur+Authentification+Central" p04_superpo_hote.png
mmdc_png "$BASE/superposition/graph?mode=foyer&equipment=PC+Windows+10+Bureau" p04_superpo_foyer.png
echo "== Frugality : rendu PIL du JSON =="
curl -s "$BASE/frugality?mode=foyer" > /tmp/frugality.json
python3 - <<'EOF'
import json
from PIL import Image, ImageDraw, ImageFont

d = json.load(open("/tmp/frugality.json"))
FONT = "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf"
REG  = "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Regular.ttf"
AMBER, FG, CLEAR, MUTED = (234, 179, 8), (226, 232, 240), (74, 222, 128), (148, 163, 184)

img = Image.new("RGB", (1920, 1080), (15, 23, 42))
dr = ImageDraw.Draw(img)
dr.rectangle([0, 0, 1920, 12], fill=AMBER)

title = ImageFont.truetype(FONT, 60)
big   = ImageFont.truetype(FONT, 96)
label = ImageFont.truetype(REG, 42)
row   = ImageFont.truetype(REG, 44)

dr.text((80, 70), "Abaque frugalité — mode foyer (AGE_2)", font=title, fill=AMBER)

# Ratio central
dr.text((80, 220), f"{d['loaded_vs_available_pct']:.1f} %", font=big, fill=CLEAR)
dr.text((430, 265), f"du magasin chargé ({d['loaded_total_bytes']:,} / {d['available_total_bytes']:,} octets)"
         .replace(",", " "), font=label, fill=MUTED)

# Détail chargé par flux
dr.text((80, 420), "Chargé :", font=label, fill=FG)
y = 480
for name, val in d["loaded"].items():
    dr.text((110, y), f"{name:<24} {val:>8,} o".replace(",", " "), font=row, fill=FG)
    y += 60

# TOP entités
dr.text((1050, 420), "TOP entités :", font=label, fill=FG)
y = 480
for e in d["top_entities"]:
    dr.text((1080, y), f"{e['entity']:<26} {e['triplets']:>3} triplets", font=row, fill=CLEAR)
    y += 60

img.save("assets/p06_frugality.png")
print("✅ assets/p06_frugality.png")

# Zoom dérivé (plan 6.2) : ratio + TOP
img.crop((0, 180, 1920, 900)).resize((1920, 1080)).save("assets/p06_top.png")
print("✅ assets/p06_top.png")
EOF

echo "== Recadrages PIL (zooms dérivés des assets parents, rendus 2400 px) =="
python3 - <<'EOF'
from PIL import Image

def crop(src, dest, box):
    """box : coordonnées ABSOLUES (x1,y1,x2,y2) dans le rendu source 2400 px.
    La région est redimensionnée en 1920×1080. Réajuster les boxes après
    chaque relance (ouvrir le PNG parent et repérer les pixels cibles)."""
    img = Image.open(f"assets/{src}")
    w, h = img.size
    region = img.crop(box).resize((1920, 1080))
    region.save(f"assets/{dest}")
    print(f"✅ assets/{dest} (source {w}x{h}, box {box})")

# ⚠️ Coordonnées INDICATIVES à réajuster sur le nouveau rendu 2400 px :
#   red_chain  : la colonne Asset→Composant→CVE (rouge), tiers central
#   exactmatch : le lien pointillé skos:exactMatch vers le nœud vert CVE, bas
# crop("p04_superpo_hote.png", "p04_red_chain.png",  (300, 300, 2100, 1200))
# crop("p04_superpo_hote.png", "p04_exactmatch.png", (300, 600, 2100, 1400))
crop("p04_superpo_hote.png", "p04_red_chain.png",  (400, 0, 2000, 727))   # colonne centrale complète
crop("p04_superpo_hote.png", "p04_exactmatch.png", (900, 0, 2400, 727))   # moitié droite (lien vert)
EOF

echo "== Terminal : arborescence seed/workset (plan 1.1) =="
# À exécuter depuis la racine du workspace, capturer le terminal (ou :
# générer l'image directement — version reproductible CI) :
echo "   tree 02-Donnees/Input_Phases/Phase8_Compliance/seed Snapshots_Phases/Phase8_Compliance/workset -L 3"
echo "   -> copier la sortie dans assets/p01_tree.png (capture terminal, 1920×1080)"

echo "== Terminal : audit trail HITL (plan 5.4) =="
echo "   tail -n 15 Snapshots_Phases/Phase8_Compliance/workset/hitl_validation_audit.log"
echo "   -> copier la sortie dans assets/p05_audit_log.png"

echo "Restent les captures NAVIGATEUR (dashboard, CTI, Bilan, Gardien, reset) : voir README."
