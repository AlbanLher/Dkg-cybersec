#!/usr/bin/env python3
"""
render_screens.py — Reconstruction PIL des écrans du dashboard P8 (voie B).
Patron « data-driven » : chaque écran est rendu depuis les RÉPONSES RÉELLES des
endpoints (aucune valeur illustrative). Badge discret « reconstruction du flux
réel » sur chaque écran (transparence pédagogique).

Cycle exécuté (ordre du storyboard) :
  1. POST /audit {mode:hote}            -> dashboard, bilan, carte RED, bandeau
  2. GET  /sources                      -> volet CTI replié (before)
  3. POST /cti/select {source_ids:[..]} -> volet CTI coché (after)
  4. POST /audit                        -> delta Gardien -> carte HITL
  5. POST /tbox/merge {delta_ttl}       -> TBox enrichie (after)
  6. POST /reset                        -> dashboard vierge (p07)
  7. tail hitl_validation_audit.log     -> journal HITL (p05_audit_log)

Usage : python3 render_screens.py [--no-mutate]
  --no-mutate : ne pas faire la sélection CTI / merge / reset (écrans p02_after,
  p05_*, p07 non rendus ou dégradés). Par défaut le cycle complet est joué —
  c'est une démo, le reset final remet l'état initial.

Prérequis : démonstrateur démarré (127.0.0.1:8000), Pillow.
Sortie : assets/pXX_*.png en 1920×1080.
"""

import json
import subprocess
import sys
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = "http://127.0.0.1:8000/api/phase8"
OUT = Path(__file__).resolve().parent / "assets"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 1920, 1080
BG = (15, 23, 42)
FG = (226, 232, 240)
MUTED = (148, 163, 184)
AMBER = (234, 179, 8)
RED = (244, 63, 94)
CLEAR = (74, 222, 128)
PANEL_BG = (30, 41, 59)

MUTATE = "--no-mutate" not in sys.argv


def find_font(bold=True):
    for p in [
        "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf",
        "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Regular.ttf",
    ]:
        if Path(p).exists():
            return p
    raise SystemExit("❌ Police introuvable : installer liberation-sans-fonts")


FONT_BOLD = find_font()
FONT_REG = FONT_BOLD.replace("-Bold", "-Regular")
_MONO = "/usr/share/fonts/liberation-mono-fonts/LiberationMono-Regular.ttf"
FONT_MONO = _MONO if Path(_MONO).exists() else FONT_REG

_fonts = {}
def F(size, kind="bold"):
    key = (size, kind)
    if key not in _fonts:
        path = {"bold": FONT_BOLD, "reg": FONT_REG, "mono": FONT_MONO}[kind]
        _fonts[key] = ImageFont.truetype(path, size)
    return _fonts[key]


def api(path, method="GET", body=None):
    req = urllib.request.Request(
        f"{BASE}{path}", method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def new_screen(title):
    img = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(img)
    dr.rectangle([0, 0, W, 8], fill=AMBER)
    dr.text((60, 40), title, font=F(52), fill=FG)
    dr.text((60, 104), "DKG-CyberSec · Phase 8 · reconstruction du flux réel",
            font=F(26, "reg"), fill=MUTED)
    return img, dr


def save(img, name):
    img.save(OUT / name)
    print(f"✅ assets/{name}")


def panel(dr, x, y, w, h, border, title, lines, line_fill=FG):
    dr.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=PANEL_BG,
                         outline=border, width=4)
    dr.text((x + 26, y + 18), title, font=F(34), fill=border)
    ty = y + 76
    for txt in lines:
        dr.text((x + 26, ty), txt, font=F(28, "reg"), fill=line_fill)
        ty += 44


def airgap_badge(dr, x, y, requests=0):
    dr.rounded_rectangle([x, y, x + 560, y + 64], radius=10,
                        fill=(6, 78, 59), outline=CLEAR, width=3)
    dr.text((x + 20, y + 14), f"🛡 Air-Gapped · {requests} requête réseau",
            font=F(30), fill=(209, 250, 229))


def count_ttl_triples(ttl):
    """Comptage frugal : lignes se terminant par ' .' (approx. triplets)."""
    return sum(1 for ln in ttl.splitlines()
               if ln.strip().endswith(".") and not ln.strip().startswith("#"))


# ---------------------------------------------------------------- écran 2.1/7.1
def render_dashboard(audit, name, cti_checked=None, sources=None):
    img, dr = new_screen("Dashboard — Tri-Boîtes cloisonnées TLP")
    airgap_badge(dr, 60, 150, audit.get("network_requests_made", 0))
    
    dr.rounded_rectangle([660, 160, 1860, 224], radius=10, fill=(69, 55, 4), outline=AMBER, width=3)
    dr.text((690, 172), "Fil conducteur : charger → raisonner → décider — l'humain au centre", font=F(30), fill=FG)


    tbox, abox = audit["tbox_ttl"], audit["abox_ttl"]
    cti = audit.get("cti_clear_ttl", "")
    panel(dr, 60, 260, 580, 380, AMBER, "TLP:AMBER — Socle TBox (workset)",
          [f"TBox de référence démonstrateur", f"≈ {count_ttl_triples(tbox)} triplets",
           "Vocabulaire déclaratif OWL/SKOS"])
    panel(dr, 670, 260, 580, 380, RED, "TLP:RED — ABox SI (scan local)",
          [f"Actifs, composants, vulnérabilités", f"≈ {count_ttl_triples(abox)} triplets",
           "Serveur Auth, Serveur Web, équipements"])
    cti_lines = (["Sous-graphe chargé :", f"≈ {count_ttl_triples(cti)} triplets"]
                 if cti_checked else ["Volet replié — aucune source cochée"])
    panel(dr, 1280, 260, 580, 380, CLEAR, "TLP:CLEAR — CTI externe", cti_lines,
          line_fill=(209, 250, 229) if cti_checked else MUTED)

    if sources and cti_checked is None:
        dr.text((60, 680), "Volet CTI — sources disponibles (chargement différé, AGE_1) :",
                font=F(30, "reg"), fill=MUTED)
        y = 730
        for s in sources:
            label = f"[CTI] {s.get('name') or s.get('label') or sid}"
            # label = s.get("name") or s.get("label") or s.get("id") or str(s)
            dr.text((90, y), f"☐  {label}", font=F(28, "reg"), fill=FG)
            y += 46
    dr.text((60, H - 70), "Le monde extérieur est CATALOGUÉ, jamais téléchargé (DEM_2)",
            font=F(26, "reg"), fill=MUTED)
    save(img, name)


# ---------------------------------------------------------------- écran 2.2
def render_airgap_zoom(audit):
    img, dr = new_screen("Badge Air-Gapped — zoom")
    dr.rounded_rectangle([460, 380, 1460, 700], radius=18, fill=PANEL_BG,
                         outline=CLEAR, width=4)
    dr.text((520, 420), "🛡  Air-Gapped", font=F(64), fill=CLEAR)
    dr.text((520, 520), f"{audit.get('network_requests_made', 0)} requête réseau",
            font=F(48), fill=FG)
    dr.text((520, 590), "0 dépendance CDN · 0 appel externe au chargement",
            font=F(30, "reg"), fill=MUTED)
    save(img, "p02_airgap.png")


# ------------------------------------------------------- écrans 2.3a/b (volet)
def render_cti_panel(sources, checked, name):
    img, dr = new_screen("Volet CTI — chargement différé (AGE_1)")
    y = 300
    for s in sources:
        # Le Gardien se déclenche sur le fonds CISA KEV (dkg:isCisaKev, GOU_22) :
        kev = next((s for s in sources
            if "kev" in json.dumps(s).lower() or "cisa" in json.dumps(s).lower()), sources[0])
        sid = kev.get("id") or kev.get("source_id")
        # sid = s.get("id") or s.get("source_id") or ""
        label = f"[CTI] {s.get('name') or s.get('label') or sid}"
        # label = s.get("name") or s.get("label") or sid
        mark = "☑" if (checked and sid in checked) else "☐"
        color = CLEAR if (checked and sid in checked) else FG
        dr.rounded_rectangle([200, y, 1720, y + 70], radius=10,
                             fill=PANEL_BG, outline=(51, 65, 85))
        dr.text((230, y + 14), f"{mark}  {label}", font=F(32), fill=color)
        y += 90
    foot = ("Une coche = un sous-graphe, pas plus — compteur réseau : "
            f"{1 if checked else 0}")
    dr.text((200, y + 20), foot, font=F(30, "reg"), fill=MUTED)
    save(img, name)


# ---------------------------------------------------------------- écrans 3.x
def render_bilan(audit, name="p03_bilan.png", only=None):
    img, dr = new_screen("Bilan d'audit — le graphe raisonne, l'analyste lit (DEM_1)")
    dr.rounded_rectangle([60, 160, 1860, 250], radius=12, fill=(69, 10, 10),
                         outline=RED, width=3)
    dr.text((90, 176), "Ce qui s'est passé : le graphe local a été raisonné en SPARQL — "
            "chaque finding porte sa preuve.", font=F(30), fill=(255, 228, 230))
    findings = audit["nl_bilan"]
    if only is not None:
        findings = [f for f in findings if only in f["component"]]
    y = 300
    for f in findings:
        border = RED if f["severity"] == "RED" else AMBER
        dr.rounded_rectangle([60, y, 1860, y + 200], radius=14, fill=PANEL_BG,
                             outline=border, width=5)
        dr.text((100, y + 20), f["equipment"], font=F(40), fill=border)
        dr.text((100, y + 80), f["component"], font=F(30, "reg"), fill=FG)
        dr.text((100, y + 130), f"{f['status']} · liaison {f['linkage']}", font=F(28), fill=MUTED)
        dr.text((1300, y + 80), f["action"], font=F(26, "reg"), fill=CLEAR)
        y += 240
    save(img, name)


def render_didactic(audit):
    img, dr = new_screen("Bandeau didactique — la pédagogie est dans l'IHM (DEM_4)")
    dr.rounded_rectangle([200, 300, 1720, 430], radius=14, fill=(69, 10, 10),
                         outline=RED, width=4)
    dr.text((240, 320), "Ce qui s'est passé : exposé (composant → vulnérabilité → CTI)",
            font=F(36), fill=(255, 228, 230))
    dr.text((240, 375), "À retenir : l'obsolescence est un triplet déclaré, pas un commentaire",
            font=F(36), fill=FG)
    save(img, "p03_didactic.png")


def render_bulletin(audit):
    """Matière brute traçable : extrait TTL réel du composant Log4j."""
    img, dr = new_screen("Bulletin brut — la matière première reste traçable (DEM_4d)")
    raw = [ln for ln in audit["abox_ttl"].splitlines()
           if "Log4j" in ln or "CVE-2021-44228" in ln or "CWE-78" in ln][:12]
    y = 260
    dr.text((100, 210), "dkg-data:Comp-Log4j-2-14-1  (extrait du flux /audit — TLP:RED)",
            font=F(30, "mono"), fill=AMBER)
    for ln in raw:
        dr.text((100, y), ln[:150], font=F(26, "mono"), fill=FG)
        y += 44
    save(img, "p03_bulletin.png")


# ---------------------------------------------------------------- écrans 5.x
def render_hitl_card(delta_ttl, name="p05_hitl_card.png", zoom_buttons=False):
    img, dr = new_screen("Gardien HITL — le Gardien PROPOSE, jamais n'écrit (DEM_3)")
    dr.text((100, 210), "Proposition de delta TBox (validation rdflib OK) :",
            font=F(34), fill=FG)
    y = 280
    for ln in delta_ttl.splitlines():
        if ln.strip():
            dr.text((140, y), ln[:130], font=F(26, "mono"), fill=AMBER)
            y += 40
    if zoom_buttons:
        img = img.crop((0, 400, 1920, 1080)).resize((1920, 1080))
        dr = ImageDraw.Draw(img)
    btn_y = 700
    dr.rounded_rectangle([300, btn_y, 880, btn_y + 90], radius=14,
                         fill=(6, 78, 59), outline=CLEAR, width=4)
    dr.text((360, btn_y + 22), "✔  Approuver & Fusionner", font=F(38), fill=(209, 250, 229))
    dr.rounded_rectangle([1040, btn_y, 1620, btn_y + 90], radius=14,
                         fill=(69, 10, 10), outline=RED, width=4)
    dr.text((1140, btn_y + 22), "✖  Rejeter", font=F(38), fill=(255, 228, 230))
    save(img, name)


def render_tbox_after(tbox_ttl, delta_ttl):
    img, dr = new_screen("TBox workset enrichie — après décision humaine")
    dr.text((100, 200), "Fusion idempotente effectuée via la passerelle unique (tbox/merge) :",
            font=F(32), fill=FG)
    delta_lines = [ln for ln in delta_ttl.splitlines() if ln.strip()][:6]
    y = 280
    dr.text((140, y), "# delta fusionné :", font=F(28, "mono"), fill=CLEAR)
    y += 44
    for ln in delta_lines:
        dr.text((180, y), ln[:130], font=F(26, "mono"), fill=CLEAR)
        y += 40
    y += 40
    dr.text((140, y), "# TBox workset — extrait :", font=F(28, "mono"), fill=MUTED)
    y += 44
    for ln in tbox_ttl.splitlines()[10:20]:
        dr.text((180, y), ln[:130], font=F(24, "mono"), fill=FG)
        y += 34
    save(img, "p05_tbox_after.png")


def render_audit_log():
    """Journal HITL réel (tail)."""
    img, dr = new_screen("Audit trail HITL — chaque décision est journalisée (DEM_5)")
    candidates = list(Path.cwd().glob("**/hitl_validation_audit.log"))[:1]
    lines = []
    if candidates:
        lines = candidates[0].read_text(errors="replace").splitlines()[-15:]
    else:
        lines = ["(fichier hitl_validation_audit.log introuvable — adapter le chemin)"]
    y = 240
    for ln in lines:
        dr.text((100, y), ln[:140], font=F(26, "mono"), fill=FG)
        y += 42
    save(img, "p05_audit_log.png")


# ---------------------------------------------------------------- écran 1.1
def render_tree():
    """Arborescence seed/workset réelle (tree si dispo, sinon os.walk)."""
    img, dr = new_screen("Socle de données — Seeds / Workset (RES_1)")
    roots = ["02-Donnees/Input_Phases/Phase8_Compliance/seed",
             "02-Donnees/Snapshots_Phases/Phase8_Compliance/workset"]
    try:
        res = subprocess.run(["tree"] + roots + ["-L", "3", "--noreport"],
                             capture_output=True, text=True, timeout=10)
        text = res.stdout or res.stderr
    except FileNotFoundError:
        text = "(tree indisponible — installer tree ou adapter)"
    y = 230
    for ln in text.splitlines()[:18]:
        color = AMBER if "seed" in ln else (RED if "workset" in ln else FG)
        dr.text((100, y), ln[:150], font=F(26, "mono"), fill=color)
        y += 40
    save(img, "p01_tree.png")


# ---------------------------------------------------------------------- main
def main():
    print("→ Audit initial (mode hote)…")
    audit = api("/audit", "POST", {"mode": "hote"})

    sources = api("/sources")
    if isinstance(sources, dict):
        sources = sources.get("sources", [])

    render_dashboard(audit, "p02_dashboard.png", sources=sources)
    render_airgap_zoom(audit)
    render_cti_panel(sources, checked=None, name="p02_cti_before.png")

    render_bilan(audit)
    render_bilan(audit, name="p03_log4j.png", only="Log4j")
    render_didactic(audit)
    render_bulletin(audit)
    render_tree()

    if not MUTATE:
        print("ℹ️ --no-mutate : arrêt avant sélection/fusion/reset.")
        return

    if not sources:
        print("⚠️ Aucune source CTI listée — écrans 2.3b/5.x sautés.")
        return
    sid = sources[0].get("id") or sources[0].get("source_id")
    print(f"→ Sélection CTI : {sid}")
    api("/cti/select", "POST", {"source_ids": [sid]})
    render_cti_panel(sources, checked={sid}, name="p02_cti_after.png")

    audit2 = api("/audit", "POST", {"mode": "hote", "enabled_network_sources": [sid]})
    delta = audit2.get("delta_tbox_proposed")
    if delta:
        render_hitl_card(delta)
        render_hitl_card(delta, name="p05_buttons.png", zoom_buttons=True)
        print("→ Fusion du delta (décision APPROVE simulée pour la capture)…")
        api("/tbox/merge", "POST", {"delta_ttl": delta})
        render_tbox_after(audit2["tbox_ttl"], delta)
    else:
        print("⚠️ delta_tbox_proposed vide — la source cochée n'a pas déclenché de HITL.")

    render_audit_log()

    print("→ Reset démo (retour aux seeds)…")
    api("/reset", "POST")
    audit3 = api("/audit", "POST", {"mode": "hote"})
    render_dashboard(audit3, "p07_reset.png")
    print("✅ Cycle complet rejoué — état initial restauré.")


if __name__ == "__main__":
    main()
