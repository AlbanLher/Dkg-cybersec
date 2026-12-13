#!/usr/bin/env python3
"""
make_slides.py — Générateur des slides texte de la vidéo tuto Phase 8.
Storyboard §43 (canvas) — plan 6.4 retenu (§44). 1 slide = 1 idée.

Usage : python make_slides.py
Prérequis : Pillow (pip install pillow), police TTF locale (FONT ci-dessous).
Sortie : ../assets/<id>.png en 1920×1080, fond sombre #0f172a,
palette TLP : AMBER doré, RED rose, CLEAR vert (style.css v3).
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
BG = (15, 23, 42)          # #0f172a fond sombre
FG = (226, 232, 240)        # texte principal
MUTED = (148, 163, 184)     # texte secondaire
AMBER = (234, 179, 8)       # TLP:AMBER doré
RED = (244, 114, 182)       # TLP:RED rose
CLEAR = (74, 222, 128)      # TLP:CLEAR vert


import subprocess

def find_font() -> str:
    """Détecte une police TTF locale (DejaVu > Liberation > Noto) —
    fallback fc-match en dernier recours."""
    candidates = [
        "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/dejavu-sans/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/liberation-sans/LiberationSans-Bold.ttf",
        "/usr/share/fonts/google-noto-sans-vf/NotoSans-Bold.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return path
    try:  # dernier recours : la préférée du système
        out = subprocess.run(
            ["fc-match", "sans-serif:bold", "--format", "%{file}"],
            capture_output=True, text=True, timeout=5)
        if out.returncode == 0 and Path(out.stdout.strip()).exists():
            return out.stdout.strip()
    except Exception:
        pass
    raise SystemExit(
        "❌ Aucune police TTF trouvée. Installer : "
        "sudo dnf install dejavu-sans-fonts liberation-sans-fonts"
    )


FONT_PATH = "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf"
# FONT_PATH = find_font()
FONT_REG = FONT_PATH.replace("-Bold", "")  # variante régulière si présente

# Adapter : police locale Air-Gapped (DejaVu, Liberation, Noto...)
# FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
# FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

OUT = Path(__file__).resolve().parent.parent / "assets"

# id du slide -> (lignes, couleur accent)
# lignes : liste de tuples (texte, taille, couleur) ; (None) = saut de ligne
SLIDES = {
    "p00_intro": [
        ("DKG-CyberSec", 96, AMBER),
        ("Phase 8", 72, FG),
        ("Un SOC sobre, souverain, Air-Gapped", 48, MUTED),
    ],
    "p00_archi": [
        ("Standards W3C purs", 84, FG),
        (".ttl + rdflib / SPARQL", 56, AMBER),
        ("Pas de base propriétaire", 48, MUTED),
    ],
    "p00_constraints": [
        ("16 Go RAM", 72, FG),
        ("sans GPU", 72, FG),
        ("zéro Internet", 72, RED),
    ],
    "p01_principle": [
        ("3 âges de la donnée", 84, FG),
        ("seed (origine)", 56, AMBER),
        ("workset (atelier)", 56, RED),
        ("buffer (rampe frugale)", 56, CLEAR),
    ],
    "p02_principle": [
        ("Local-First", 84, FG),
        ("tout calculé par SPARQL sur le graphe local", 48, AMBER),
        ("zéro regex sur les .ttl", 48, MUTED),
    ],
    "p04_principle": [
        ("Superposition des graphes", 84, FG),
        ("interne (rouge)", 56, RED),
        ("+ CTI (vert)", 56, CLEAR),
        ("= la découverte de risque", 56, FG),
    ],
    "p05_principle": [
        ("Le Gardien propose", 56, AMBER),
        ("l'humain décide via la passerelle unique", 56, FG),
        ("le DKG raisonne", 56, CLEAR),
        ("(DEM_6)", 40, MUTED),
    ],
    "p06_layers": [
        ("4 couches mesurées", 84, FG),
        ("distant → fichiers → RAM → distribution", 52, AMBER),
        ("chaque couche est mesurée (AGE_2)", 44, MUTED),
    ],
    "p06_benchmark": [
        ("P9 — horizon", 84, FG),
        ("benchmark rdflib vs Oxigraph vs Neo4j", 52, AMBER),
        ("NON implémenté", 56, RED),
    ],
    "p07_horizon1": [
        ("Horizon acté", 84, FG),
        ("Gardien ABox hybride", 56, AMBER),
        ("mot-clé → modèle local — le formel prime", 44, MUTED),
    ],
    "p07_horizon2": [
        ("Le DKG devient", 72, FG),
        ("un système qui APPREND", 72, AMBER),
        ("sous gouvernance humaine", 56, FG),
    ],
    "p07_final": [
        ("Phase 8 recettée", 84, FG),
        ("61/61 tests NonReg ✅", 64, CLEAR),
        ("version 3 · Spec-Driven · W3C · sobre", 44, MUTED),
    ],
}


def render(slide_id: str, lines) -> None:
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    # accent : fine barre TLP:AMBER en haut
    draw.rectangle([0, 0, W, 12], fill=AMBER)

    fonts = {}
    for _, size, _ in lines:
        if size not in fonts:
            fonts[size] = ImageFont.truetype(FONT_PATH, size)

    line_h = [size * 1.45 for _, size, _ in lines]
    total = sum(line_h)
    y = (H - total) / 2 + 24

    for (text, size, color), lh in zip(lines, line_h):
        font = fonts[size]
        bbox = draw.textbbox((0, 0), text, font=font)
        x = (W - (bbox[2] - bbox[0])) / 2
        draw.text((x, y), text, font=font, fill=color)
        y += lh

    OUT.mkdir(parents=True, exist_ok=True)
    dest = OUT / f"{slide_id}.png"
    img.save(dest)
    print(f"✅ {dest.name}")


def main() -> None:
    for slide_id, lines in SLIDES.items():
        render(slide_id, lines)
    print(f"{len(SLIDES)} slides générés dans {OUT}")


if __name__ == "__main__":
    main()
