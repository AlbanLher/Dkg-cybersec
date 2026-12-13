#!/usr/bin/env python3
"""
render_graphs.py — Reconstruction PIL des graphes de superposition P8.
v2 : correctif regex des nœuds — la classe :::était ignorée (comptage de
points erroné), produisant des écrans vides. Le parser matche désormais
N["label"]:::classe ET N["label"].

Remplace le rendu mmdc (étiquettes tronquées, graphe étalé) par un dessin
propre et didactique, depuis les données RÉELLES des endpoints :

  GET /superposition/graph?mode=hote&equipment=Serveur+Authentification+Central
  GET /superposition/graph?mode=foyer&equipment=PC+Windows+10+Bureau

Le script interroge l'endpoint (JSON -> champ "mermaid"), parse le mermaid
source (nœuds + edges + classDef) et le re-dessine en PIL : chaîne verticale
pour l'hôte, cartes nettes, labels jamais tronqués.
Sortie : assets/p04_superpo_hote.png, p04_superpo_foyer.png,
         p04_red_chain.png (zoom natif chaîne rouge),
         p04_exactmatch.png (zoom natif maillon skos:exactMatch).

Usage : python3 render_graphs.py   (démonstrateur démarré)
"""

import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = "http://127.0.0.1:8000/api/phase8/superposition/graph"
OUT = Path(__file__).resolve().parent / "assets"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 1920, 1080
BG = (15, 23, 42)
FG = (226, 232, 240)
MUTED = (148, 163, 184)
AMBER = (234, 179, 8)

# Palette des classDef du mermaid source (endpoints P8)
CLS = {
    "intern":   ((69, 10, 10),  (244, 63, 94),   (255, 228, 230)),  # fond, bord, texte
    "red":      ((69, 10, 10),  (244, 63, 94),   (255, 228, 230)),
    "extern":   ((5, 46, 22),   (16, 185, 129),  (209, 250, 229)),
    "formal":   ((5, 46, 22),   (52, 211, 153),  (209, 250, 229)),
    "implicit": ((69, 10, 10),  (251, 113, 133), (255, 228, 230)),
    "neutral":  ((30, 41, 59),  (100, 116, 139), FG),
}
DEFAULT_CLS = ((30, 41, 59), (100, 116, 139), FG)

FONT_BOLD = "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Regular.ttf"
_f = {}


def F(size, kind="bold"):
    key = (size, kind)
    if key not in _f:
        path = FONT_BOLD if kind == "bold" else FONT_REG
        _f[key] = ImageFont.truetype(path, size)
    return _f[key]


def fetch_mermaid(mode, equipment):
    """L'endpoint renvoie du JSON : {"mermaid": "flowchart TD..."}."""
    url = f"{BASE}?mode={mode}&equipment={urllib.parse.quote_plus(equipment)}"
    with urllib.request.urlopen(url, timeout=30) as r:
        data = json.loads(r.read().decode())
    return data["mermaid"]


def strip_html(label):
    label = re.sub(r"<br\s*/?>", " ", label)
    label = re.sub(r"<[^>]+>", "", label)
    return label.strip()


# Regex des nœuds — v2 : la classe est TROIS points suivi d'un mot :
#   L0["bandeau"]:::implicit   comme   L0["bandeau"]
# (v1 écrivait (?:::...) : deux points seulement -> aucun nœud classé
#  ne matchait -> écrans vides. Vérifié au bac à sable avant publication.)
NODE_RE = re.compile(
    r'^\s*([A-Za-z]\w*)\["([^"]*)"\](?:\s*:::\s*([A-Za-z_]\w*))?\s*$')
# Regex des edges : flèches pleines ou pointillées, label optionnel.
EDGE_RE = re.compile(
    r'^\s*([A-Za-z]\w*)\s*(?:-\.?->|-->)\s*(?:\|([^|]*)\|)?\s*([A-Za-z]\w*)\s*$')


def parse(mermaid):
    """Extrait nœuds (id, label, classe) et edges (src, label, dst)."""
    nodes, edges = {}, []
    for line in mermaid.splitlines():
        line = line.strip()
        if not line or line.startswith(("flowchart", "classDef", "#", "@")):
            continue
        m = NODE_RE.match(line)
        if m:
            nid, label, cls = m.group(1), strip_html(m.group(2)), m.group(3)
            nodes[nid] = {"label": label, "cls": cls or "neutral"}
            continue
        m = EDGE_RE.match(line)
        if m:
            s, lbl, d = m.group(1), (m.group(2) or "").strip(), m.group(3)
            if s in nodes or d in nodes:
                edges.append((s, lbl, d))
    return nodes, edges


def wrap(dr, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if dr.textbbox((0, 0), t, font=font)[2] <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_box(dr, cx, cy, text, cls, w=760, pad=26, title_size=34, kind="bold"):
    fill, outline, tcol = CLS.get(cls, DEFAULT_CLS)
    font = F(title_size, kind)
    lines = wrap(dr, text, font, w - 2 * pad)
    lh = title_size + 12
    bh = len(lines) * lh + 2 * pad
    x0, y0 = cx - w // 2, cy - bh // 2
    dr.rounded_rectangle([x0, y0, x0 + w, y0 + bh], radius=16,
                         fill=fill, outline=outline, width=4)
    ty = y0 + pad
    for ln in lines:
        bb = dr.textbbox((0, 0), ln, font=font)
        dr.text((cx - (bb[2] - bb[0]) / 2, ty), ln, font=font, fill=tcol)
        ty += lh
    return y0, y0 + bh


def arrow(dr, x, y1, y2, label=None):
    dr.line([(x, y1), (x, y2 - 14)], fill=MUTED, width=4)
    dr.polygon([(x - 10, y2 - 18), (x + 10, y2 - 18), (x, y2)], fill=MUTED)
    if label:
        font = F(28, "reg")
        bb = dr.textbbox((0, 0), label, font=font)
        tw = bb[2] - bb[0]
        dr.rounded_rectangle([x - tw / 2 - 14, (y1 + y2) / 2 - 24,
                              x + tw / 2 + 14, (y1 + y2) / 2 + 24],
                             radius=8, fill=BG, outline=(71, 85, 105), width=2)
        dr.text((x - tw / 2, (y1 + y2) / 2 - 16), label, font=font, fill=AMBER)


def render_chain(nodes, edges, name, focus=None, title=None):
    """Chaîne verticale : ordre de déclaration du mermaid, nœuds centrés.
    focus='red' : chaîne interne seule ; focus='exactmatch' : le maillon SKOS."""
    chain = list(nodes.keys())
    if focus == "exactmatch":
        keep = set()
        for s, lbl, d in edges:
            if "exactMatch" in lbl or "exactmatch" in lbl.lower():
                keep |= {s, d}
        chain = [n for n in chain if n in keep]
    elif focus == "red":
        chain = [n for n in chain
                 if nodes[n]["cls"] in ("intern", "red", "implicit", "neutral")]

    img = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(img)
    dr.rectangle([0, 0, W, 12], fill=AMBER)
    if title:
        dr.text((60, 40), title, font=F(48), fill=FG)
        dr.text((60, 102), "DKG-CyberSec · Phase 8 · reconstruction du flux réel",
                font=F(24, "reg"), fill=MUTED)

    n = len(chain)
    top = 190 if title else 120
    bottom = H - 90
    gap = (bottom - top) / max(n, 1)
    cy = top + gap / 2
    centers = {}
    for nid in chain:
        nd = nodes[nid]
        y0, y1 = draw_box(dr, W // 2, cy, nd["label"], nd["cls"])
        centers[nid] = (y0, y1)
        cy += gap

    for s, lbl, d in edges:
        if s in centers and d in centers:
            # le nœud source doit être AU-DESSUS de la cible pour flèche verticale
            if centers[s][1] < centers[d][0]:
                arrow(dr, W // 2, centers[s][1] + 6, centers[d][0] - 6, lbl or None)

    img.save(OUT / name)
    print(f"✅ assets/{name}  ({len(chain)} nœuds, {len(edges)} edges)")


def main():
    # --- Hôte : chaîne verticale complète ---
    mm = fetch_mermaid("hote", "Serveur Authentification Central")
    nodes, edges = parse(mm)
    if not nodes:
        raise SystemExit("❌ Parser : 0 nœud détecté — vérifier le mermaid ci-dessous :\n" + mm[:500])
    render_chain(nodes, edges, "p04_superpo_hote.png",
                 title="Superposition — Serveur Authentification Central (mode hôte)")
    render_chain(nodes, edges, "p04_red_chain.png", focus="red",
                 title="La chaîne rouge — de l'actif à la vulnérabilité")
    render_chain(nodes, edges, "p04_exactmatch.png", focus="exactmatch",
                 title="Le maillon skos:exactMatch — standard SKOS (W3C)")

    # --- Foyer : bandeau implicite + chaîne courte ---
    mm = fetch_mermaid("foyer", "PC Windows 10 Bureau")
    nodes, edges = parse(mm)
    render_chain(nodes, edges, "p04_superpo_foyer.png",
                 title="Superposition — PC Windows 10 Bureau (mode foyer)")

    print("✅ 4 graphes reconstruits en PIL.")


if __name__ == "__main__":
    main()
