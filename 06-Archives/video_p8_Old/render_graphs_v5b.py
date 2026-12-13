#!/usr/bin/env python3
"""
render_graphs.py — Reconstruction PIL des graphes de superposition P8.
v5b : gap FIXE compact par intervalle (la flèche seule a besoin de hauteur ;
les étiquettes sont dessinées À CÔTÉ de la flèche, en horizontal — la v5
les comptait dans le gap vertical, gonflant la chaîne hors cadre).
Correctif tuple draw_box intégré (y0, y1 = draw_box(...)).

Bugs source notés (endpoint, à corriger rang 1 — assumés dans la vidéo) :
  - "Serveur Authentication" (sans f) dans le label du graphe
  - version collée en double ("v2.14.1 2.14.1")

Sortie : assets/p04_superpo_hote.png, p04_superpo_foyer.png,
         p04_red_chain.png, p04_exactmatch.png.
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

BOX_W = 1100
GAP = 70          # hauteur d'un intervalle : flèche + marges, fixe
FONT_MIN = 18

CLS = {
    "intern":   ((69, 10, 10),  (244, 63, 94),   (255, 228, 230)),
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
    url = f"{BASE}?mode={mode}&equipment={urllib.parse.quote_plus(equipment)}"
    with urllib.request.urlopen(url, timeout=30) as r:
        data = json.loads(r.read().decode())
    return data["mermaid"]


def strip_html(label):
    label = re.sub(r"<br\s*/?>", " ", label)
    label = re.sub(r"<[^>]+>", "", label)
    return label.strip()


NODE_RE = re.compile(
    r'^\s*([A-Za-z]\w*)\["([^"]*)"\](?:\s*:::\s*([A-Za-z_]\w*))?\s*$')
EDGE_RE = re.compile(
    r'^\s*([A-Za-z]\w*)\s*(?:-\.?->|-->)\s*(?:\|([^|]*)\|)?\s*([A-Za-z]\w*)\s*$')


def parse(mermaid):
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


def text_w(dr, text, font):
    return dr.textbbox((0, 0), text, font=font)[2]


def draw_box(dr, cx, y_top, text, cls, fsize, pad=20):
    fill, outline, tcol = CLS.get(cls, DEFAULT_CLS)
    font = F(fsize)
    lines = wrap(dr, text, font, BOX_W - 2 * pad)
    lh = fsize + 10
    bh = len(lines) * lh + 2 * pad
    x0 = cx - BOX_W // 2
    dr.rounded_rectangle([x0, y_top, x0 + BOX_W, y_top + bh], radius=14,
                         fill=fill, outline=outline, width=4)
    ty = y_top + pad
    for ln in lines:
        bb = dr.textbbox((0, 0), ln, font=font)
        dr.text((cx - (bb[2] - bb[0]) / 2, ty), ln, font=font, fill=tcol)
        ty += lh
    return y_top, y_top + bh


def box_heights(dr, chain, nodes, fsize, pad=20):
    font = F(fsize)
    return [len(wrap(dr, nodes[nid]["label"], font, BOX_W - 2 * pad))
            * (fsize + 10) + 2 * pad for nid in chain]


def render_chain(nodes, edges, name, focus=None, title=None):
    chain = list(nodes.keys())
    if focus == "exactmatch":
        keep = set()
        for s, lbl, d in edges:
            if "exactmatch" in lbl.lower():
                keep |= {s, d}
        chain = [n for n in chain if n in keep]
    elif focus == "red":
        chain = [n for n in chain
                 if nodes[n]["cls"] in ("intern", "red", "implicit", "neutral")]

    img = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(img)
    dr.rectangle([0, 0, W, 12], fill=AMBER)
    if title:
        dr.text((60, 36), title, font=F(42), fill=FG)
        dr.text((60, 92), "DKG-CyberSec · Phase 8 · reconstruction du flux réel",
                font=F(22, "reg"), fill=MUTED)

    top = 150 if title else 90
    bottom = H - 40
    avail = bottom - top
    n = len(chain)

    # --- police : la plus grande telle que boîtes + GAP*n-1 tiennent ------
    fsize = 28
    while fsize > FONT_MIN:
        heights = box_heights(dr, chain, nodes, fsize)
        if sum(heights) + GAP * max(n - 1, 0) <= avail:
            break
        fsize -= 2
    else:
        fsize = FONT_MIN
    heights = box_heights(dr, chain, nodes, fsize)

    # --- gap réel : GAP + répartition de l'excédent ---------------------
    used = sum(heights) + GAP * max(n - 1, 0)
    slack = max(avail - used, 0)
    extra = slack // max(n, 1)
    gap = GAP + extra

    total = sum(heights) + gap * max(n - 1, 0)
    y = top + max(avail - total, 0) // 2

    centers = {}
    for nid, bh in zip(chain, heights):
        y0, y1 = draw_box(dr, W // 2, y, nodes[nid]["label"],
                          nodes[nid]["cls"], fsize)
        centers[nid] = (y0, y1)
        y = y1 + gap

    # --- flèches : axe décalé à gauche, étiquette à droite de l'axe ------
    lbl_font = F(24, "reg")
    for s, lbl, d in edges:
        if s not in centers or d not in centers:
            continue
        ys, ye = centers[s][1], centers[d][0]
        if ye <= ys:
            continue
        ax = W // 2 - 60
        dr.line([(ax, ys + 6), (ax, ye - 12)], fill=MUTED, width=4)
        dr.polygon([(ax - 10, ye - 18), (ax + 10, ye - 18), (ax, ye)], fill=MUTED)
        if lbl:
            cy = (ys + ye) / 2
            x = ax + 16
            dr.rounded_rectangle([x - 10, cy - 20, x + text_w(dr, lbl, lbl_font) + 10, cy + 20],
                                 radius=8, fill=BG, outline=(71, 85, 105), width=2)
            dr.text((x, cy - 12), lbl, font=lbl_font, fill=AMBER)

    img.save(OUT / name)
    print(f"✅ assets/{name}  ({n} nœuds, {len(edges)} edges, "
          f"police {fsize}px, gap {gap}px, "
          f"cadrage {'OK' if total <= avail else 'COMPRIMÉ'})")


def main():
    mm = fetch_mermaid("hote", "Serveur Authentification Central")
    nodes, edges = parse(mm)
    if not nodes:
        raise SystemExit("❌ Parser : 0 nœud détecté — mermaid inattendu :\n" + mm[:500])
    render_chain(nodes, edges, "p04_superpo_hote.png",
                 title="Superposition — Serveur Authentification Central (mode hôte)")
    render_chain(nodes, edges, "p04_red_chain.png", focus="red",
                 title="La chaîne rouge — de l'actif à la vulnérabilité")
    render_chain(nodes, edges, "p04_exactmatch.png", focus="exactmatch",
                 title="Le maillon skos:exactMatch — standard SKOS (W3C)")

    mm = fetch_mermaid("foyer", "PC Windows 10 Bureau")
    nodes, edges = parse(mm)
    render_chain(nodes, edges, "p04_superpo_foyer.png",
                 title="Superposition — PC Windows 10 Bureau (mode foyer)")

    print("✅ 4 graphes reconstruits en PIL.")


if __name__ == "__main__":
    main()
