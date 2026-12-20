# 03-Application/core/local_volumes.py
"""
SSOT — accès unique en lecture aux volumes locaux : ABox par terrain (foyer/hote simulés, so2 recette BQ2, scan réel .private/), buffer CTI actif, résolution catalogue — recette/EXG tracées :
  EXG-FWK-P1-GOU_5 (chemins centralisés config.py),
  EXG-FWK-P8-AGE_1, EXG-MET-P8-RES_1
Extrait de api/routes_phase8.py lors du découpage v2 (logique inchangée).
Greffon EOL V4-P9-BQ2-Seq6 (RECETTE_BACKEND, étape 4 du V) : terrain `so2`
(SEED_ABOX_SO2_PATH, doctrine TO_seeds 02-Donnees/Input_Phases/Phase9_Briques_Coeur/seed/)
— EXG-FWK-P9-EOL_3 (richesse EOL du finding via greffon câblé Seq7) ;
traitement CTI identique aux terrains simulés (EXG-MET-P8-CON_1).
"""
import json
import re
from typing import List, Optional

import core.config as settings
from core import confrontation

def _read(path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else f"# File not found: {path}"

def _local_cti_active() -> Optional[str]:
    """FRUGALITÉ : volume CTI local chargé (buffer workset cumulatif).
    Retourne le texte du buffer s'il contient des données réellement
    chargées ; le placeholder '# CTI buffer vide' (état initial/reset)
    ne compte PAS comme volume actif -> None."""
    buf = settings.WORKSET_CTI_BUFFER_PATH
    if not buf.exists():
        return None
    text = _read(buf)
    if not text.strip() or "CTI buffer vide" in text:
        return None
    return text

def _load_abox_by_mode(mode: str) -> str:
    """EXG-MET-P8-RES_1 : ABox = SEED (foyer/hote/so2 simulés) ou SCAN RÉEL.
    mode='scan' (v-real) : ABox du poste réel (TLP:RED, .private/ — produite
    par POST /scan sur clic HITL). Jamais purgée par le reset : fait
    d'observation durable. Absente => marqueur visible (démo continue sur
    le message, le bilan signalera l'ABox non chargée).
    mode='so2' : terrain de recette V4-P9-BQ2-Seq6 — seed dédié (TLP:RED,
    PC individuel + SoftwareComponent Windows 7 + Vuln CVE-2017-0144), 
    même traitement que les terrains simulés ci-dessous.
    LKG_1 (chaîne P10) : so2 = UNION en mémoire terrain P9 v0 + exposition P10.
    EXG-MET-P8-CON_1 + FRUGALITÉ : si le volume CTI LOCAL contient des données
    chargées, CONFRONTATION_1 s'exécute sur le graphe EN MÉMOIRE contre ce
    buffer (seeds intacts, jamais le réseau) : les findings naissent du
    raisonnement sur le capital local accumulé, reliés par skos:exactMatch.
    Volume vide (initial/reset) : inventaire pur sérialisé tel quel."""
    if mode == "scan":
        path = settings.SECURE_ABOX_HOST_SCAN_PATH
        ttl = _read(path)
        if ttl.startswith("# File not found"):
            return ("# ⚠️ Aucun scan du poste enregistré — cliquez "
                    "« Scanner mon poste » (consentement HITL, TLP:RED).\n")
        return ttl
    if mode == "so2":
        # Seq6 : terrain de recette EOL — seed SSOT (EXG-FWK-P1-GOU_5)
        path = settings.SEED_ABOX_SO2_PATH
    elif mode == "foyer":
        path = settings.SEED_ABOX_FOYER_PATH
    else:
        path = settings.SEED_ABOX_HOTE_PATH
    abox_ttl = _read(path)
    # LKG_1 (chaîne P10) : le mode so2 charge l'UNION en mémoire du terrain
    # P9 v0 (INTACT sur disque) et du seed exposition P10 (OPT-1) — le chemin
    # formel exposes/providedBy existe alors pour la sortie audit. Les autres
    # terrains (foyer/hote/scan) ne changent pas (aucune régression possible).
    exposition_ttl = ""
    if mode == "so2":
        exposition = _read(settings.SEED_SO2_EXPOSITION_PATH)
        if not exposition.startswith("# File not found"):
            exposition_ttl = exposition
    cti = _local_cti_active()
    if cti is None and not exposition_ttl:
        return abox_ttl
    from rdflib import Graph
    try:
        g = Graph()
        g.parse(data=abox_ttl, format="turtle")
        if exposition_ttl:
            g.parse(data=exposition_ttl, format="turtle")   # LKG_1 : union so2 P9+P10
        # règle RBox contre le VOLUME LOCAL (buffer cumulatif) — jamais
        # d'écriture des seeds ; décocher une source ne purge rien (R3 :
        # seul /reset vide le buffer).
        confrontation.run_confrontation(
            g, funds_path=settings.WORKSET_CTI_BUFFER_PATH)
        return g.serialize(format="turtle")
    except FileNotFoundError:
        # Fonds CTI non posé : on rend l'inventaire pur + un marqueur visible
        return (abox_ttl + "\n# ⚠️ EXG-MET-P8-CON_1 : fonds CTI (TLP:CLEAR) introuvable — "
                "confrontation impossible, inventaire pur restitué.\n")
    except Exception:
        # ABox non parsable : contenu brut restitué (le bilan signalera l'erreur)
        return abox_ttl

def _resolve_source_keywords(source_ids: List[str]) -> tuple:
    """17.7 : ids + acronymes + labels du catalogue SSOT + bulletins bruts."""
    keywords = set(source_ids)
    bulletins = []
    try:
        with open(settings.EXTERNAL_SOURCES_COMPLIANCE_REGISTRY_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        for s in (data.get("cti_sources", data.get("sources", [])) or []):
            sid = s.get("id", "")
            keywords.update({sid, s.get("acronym", ""), s.get("label", ""), s.get("name", "")} - {""})
            if sid in source_ids and s.get("content"):
                bulletins.append(f"# --- {sid} ({s.get('acronym','')}) ---\n# {s.get('label','')}\n"
                                 f"# {s['content']}")
    except Exception:
        pass
    return sorted(k for k in keywords if k), bulletins

def _select_cti_subset(keywords: List[str]) -> str:
    """Sous-graphe CTI CLEAR local filtré par mots-clés (id/acronyme/label)."""
    cti_dir = settings.DIR_ABOX_EXTERNE
    kws = [k.lower() for k in keywords if k]
    parts = [f"# Sous-graphe CTI sélectionné : {keywords or '(aucun)'}"]
    matched_any = False
    if cti_dir.exists():
        for ttl_file in sorted(cti_dir.glob("*.ttl")):
            content = ttl_file.read_text(encoding="utf-8")
            if (not kws) or any(k in content.lower() for k in kws):
                matched_any = True
                parts.append(f"# --- {ttl_file.name} ---\n{content}")
    if not matched_any and cti_dir.exists():
        # Repli transparent (EXG-FWK-P8-AGE_1) : fonds local complet chargé.
        parts.append("# ⚠️ Aucun mot-clé de source trouvé dans les fichiers CTI "
                     "locaux — chargement du fonds complet (frugalité réduite).")
        for ttl_file in sorted(cti_dir.glob("*.ttl")):
            parts.append(f"# --- {ttl_file.name} (repli fonds complet) ---\n"
                         + ttl_file.read_text(encoding="utf-8"))
    return "\n\n".join(parts) if len(parts) > 1 else parts[0]
