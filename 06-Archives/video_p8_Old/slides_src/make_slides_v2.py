#!/usr/bin/env python3
"""
make_slides.py — Slides texte de la vidéo tuto Phase 8 (v2).
1 slide = 1 idée. Palette TLP du style.css v3, fond #0f172a, Liberation Sans.
v2 : ajout des slides « messages clés » (vision, escalier de charge,
lots SOC agiles, connaissances communes/privées, LLM+graphe=explicabilité,
généralisation entreprise, standards=intégrabilité par principe).
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
BG = (15, 23, 42)
FG = (226, 232, 240)
MUTED = (148, 163, 184)
AMBER = (234, 179, 8)
RED = (244, 63, 94)
CLEAR = (74, 222, 128)

FONT_PATH = "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Regular.ttf"
OUT = Path(__file__).resolve().parent.parent / "assets"

SLIDES = {
    # --- Acte 0 : ouverture + vision ---
    "p00_intro": [
        ("DKG-CyberSec", 96, AMBER),
        ("Phase 8", 72, FG),
        ("Un SOC sobre, souverain, Air-Gapped", 48, MUTED),
    ],
    "p00_vision": [
        ("La puissance des standards", 68, AMBER),
        ("au service de la confidentialité", 56, FG),
        ("et du green development", 56, FG),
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
    # --- Acte 1 : données ---
    "p01_principle": [
        ("3 âges de la donnée", 84, FG),
        ("seed (origine)", 56, AMBER),
        ("workset (atelier)", 56, RED),
        ("buffer (rampe frugale)", 56, CLEAR),
    ],
    # --- Acte 2 : dashboard ---
    "p02_principle": [
        ("Local-First", 84, FG),
        ("tout calculé par SPARQL sur le graphe local", 48, AMBER),
        ("zéro regex sur les .ttl", 48, MUTED),
    ],
    # --- Acte 4 : superposition ---
    "p04_principle": [
        ("Superposition des graphes", 84, FG),
        ("interne (rouge)", 56, RED),
        ("+ CTI (vert)", 56, CLEAR),
        ("= la découverte de risque", 56, FG),
    ],
    "p04_knowledge": [
        ("Ne pas réinventer les connaissances", 60, FG),
        ("communes : les concilier", 52, AMBER),
        ("aux connaissances privées", 52, AMBER),
        ("— alignment SKOS, smart", 44, MUTED),
    ],
    # --- Acte 5 : HITL ---
    "p05_principle": [
        ("Le Gardien propose", 56, AMBER),
        ("l'humain décide via la passerelle unique", 56, FG),
        ("le DKG raisonne", 56, CLEAR),
        ("(DEM_6)", 40, MUTED),
    ],
    "p05_llm": [
        ("LLM · NER statistiques ≈ approximatifs", 56, RED),
        ("+ graphe exact = traçabilité", 56, CLEAR),
        ("l'explicabilité qui manque aux LLM", 56, AMBER),
    ],
    # --- Acte 6 : frugalité + escalier de charge ---
    "p06_layers": [
        ("4 couches mesurées", 84, FG),
        ("distant → fichiers → RAM → distribution", 52, AMBER),
        ("chaque couche est mesurée (AGE_2)", 44, MUTED),
    ],
    "p06_scaling": [
        ("Repousser les limites…", 64, FG),
        ("fichiers .ttl", 56, CLEAR),
        ("→ base graphe 100 % SPARQL", 52, AMBER),
        ("→ type Neo4j — en dernier recours,", 44, RED),
        ("en comprenant les conséquences", 44, RED),
    ],
    "p06_benchmark": [
        ("P9 — horizon", 84, FG),
        ("benchmark rdflib vs Oxigraph vs Neo4j", 52, AMBER),
        ("NON implémenté", 56, RED),
    ],
    # --- Acte 7 : lotissement, généralisation, intégrabilité ---
    "p07_soc1": [
        ("SOC découpé en lots — développement agile", 56, FG),
        ("SOC-1 : ce premier lot", 64, AMBER),
        ("les suivants : à compléter, même logique", 44, MUTED),
    ],
    "p07_reset": [
        ("Le reset", 84, FG),
        ("le workset revient aux seeds", 56, AMBER),
        ("le seed est inaltérable (RES_1)", 48, MUTED),
    ],
    "p07_generic": [
        ("Le cas d'usage SOC", 64, FG),
        ("illustre des principes applicables", 52, AMBER),
        ("à de nombreux sujets d'entreprise", 52, AMBER),
    ],
    "p07_standards": [
        ("L'adhérence aux standards", 68, AMBER),
        ("rend les projets intégrables par principe", 52, FG),
        ("plusieurs use cases · une même architecture", 44, MUTED),
        ("l'humain reste au centre", 56, CLEAR),
    ],
    "p07_final": [
        ("Phase 8 recettée", 84, FG),
        ("61/61 tests NonReg ✅", 64, CLEAR),
        ("version 3 · Spec-Driven · W3C · sobre", 44, MUTED),
    ],
}


def render(slide_id, lines):
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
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
    img.save(OUT / f"{slide_id}.png")
    print(f"✅ {slide_id}.png")


def main():
    for sid, lines in SLIDES.items():
        render(sid, lines)
    print(f"{len(SLIDES)} slides générés dans {OUT}")


if __name__ == "__main__":
    main()
