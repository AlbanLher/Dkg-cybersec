#!/usr/bin/env python3
"""
render_graphs.py — Reconstruction PIL des graphes de superposition P8.
v4 : gap dynamique — 130 px de préférence, comprimé jusqu'à 40 px si la
chaîne est longue (plus aucun débordement hors cadre) ; étiquettes de
flèche en pastille si l'espace le permet, texte nu sinon ; police réduite
(28 -> 20) et boîtes larges (1100 px).

Source de vérité : les endpoints réels (JSON -> champ "mermaid"), parse
ligne à ligne (nœuds + edges + classDef), re-dessin PIL en chaîne verticale.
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
GAP_BEST = 130      # gap de préférence (flèche + pastille étiquette)
GAP_MIN = 40        # plancher : flèche seule, étiquette en texte nu
GAP_PASTILLE = 80   # en-dessous, étiquette sans pastille
FONT_MIN = 20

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
    """L'endpoint renvoie du JSON : {"mermaid": "flowchart TD..."}."""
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


def box_heights(dr, chain, nodes, fsize, pad=20):
    font = F(fsize)
    return [len(wrap(dr, nodes[nid]["label"], font, BOX_W - 2 * pad))
            * (fsize + 10) + 2 * pad for nid in chain]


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


def arrow(dr, x, y1, y2, label=None):
    space = y2 - y1
    if space < 30:
        return
    dr.line([(x, y1), (x, y2 - 12)], fill=MUTED, width=4)
    dr.polygon([(x - 10, y2 - 18), (x + 10, y2 - 18), (x, y2)], fill=MUTED)
    if not label:
        return
    font = F(24, "reg")
    cy = (y1 + y2) / 2
    bb = dr.textbbox((0, 0), label, font=font)
    tw = bb[2] - bb[0]
    if space >= GAP_PASTILLE:
        # pastille à droite de la flèche
        dr.rounded_rectangle([x + 14, cy - 21, x + tw + 44, cy + 21],
                             radius=8, fill=BG, outline=(71, 85, 105), width=2)
        dr.text((x + 28, cy - 13), label, font=font, fill=AMBER)
    elif space >= GAP_MIN + 20:
        # texte nu à droite de la flèche (pas la place pour la pastille)
        dr.text((x + 14, cy - 12), label, font=font, fill=AMBER)


def layout(dr, chain, nodes, avail):
    """Choisit police puis gap pour que TOUT tienne dans avail. Retour
    (fsize, heights, gap). Priorité : police max -> gap GAP_BEST -> puis
    on compresse le gap (jamais sous GAP_MIN) -> puis police min."""
    n = max(len(chain), 1)
    fsize = 28
    while fsize > FONT_MIN:
        heights = box_heights(dr, chain, nodes, fsize)
        if sum(heights) + GAP_BEST * max(n - 1, 0) <= avail:
            return fsize, heights, GAP_BEST
        fsize -= 2
    # même à police min ça ne tient pas avec GAP_BEST : comprimer le gap
    heights = box_heights(dr, chain, nodes, FONT_MIN)
    need = sum(heights) + GAP_MIN * max(n - 1, 0)
    if need <= avail:
        gap = GAP_BEST if sum(heights) + GAP_BEST * max(n - 1, 0) <= avail \
            else (avail - sum(heights)) / max(n - 1, 1)
        return FONT_MIN, heights, max(gap, GAP_MIN)
    # cas extrême : gap au plancher, on assume (chaîne immense)
    return FONT_MIN, heights, GAP_MIN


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
    bottom = H - 40          # v4 : marge basse réduite, tout doit tenir
    avail = bottom - top

    fsize, heights, gap = layout(dr, chain, nodes, avail)
    total = sum(heights) + gap * max(len(chain) - 1, 0)
    y = top + max(avail - total, 0) // 2

    centers = {}
    for nid, bh in zip(chain, heights):
        y0, y1 = draw_box(dr, W // 2, y, nodes[nid]["label"],
                          nodes[nid]["cls"], fsize)
        centers[nid] = (y0, y1)
        y = y1 + gap

    for s, lbl, d in edges:
        if s in centers and d in centers and centers[s][1] < centers[d][0]:
            arrow(dr, W // 2, centers[s][1] + 6, centers[d][0] - 6, lbl or None)

    img.save(OUT / name)
    fit = "OK" if total <= avail else "COMPRIMÉ"
    print(f"✅ assets/{name}  ({len(chain)} nœuds, {len(edges)} edges, "
          f"police {fsize}px, gap {gap:.0f}px, cadrage {fit})")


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
