# 03-Application/core/local_volumes.py
"""
SSOT — accès unique en lecture aux volumes locaux : ABox par terrain (foyer/hote simulés, so2 recette BQ2, scan réel .private/), buffer CTI actif, résolution catalogue — recette/EXG tracées :
  EXG-FWK-P1-GOU_5 (chemins centralisés config.py),
  EXG-FWK-P8-AGE_1, EXG-MET-P8-RES_1
Extrait de api/routes_phase8.py lors du découpage v2 (logique inchangée).
Greffon EOL V4-P9-BQ2-Seq6 (RECETTE_BACKEND) : terrain `so2` = fonc_03,
épinglé au Coffre (manifeste Configuration_init_terrains)
— EXG-FWK-P9-EOL_3 (richesse EOL du finding via greffon câblé Seq7) ;
traitement CTI identique aux terrains simulés (EXG-MET-P8-CON_1).
"""
import json
import re
from typing import List, Optional
from pathlib import Path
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
    """EXG-MET-P8-RES_1 : ABox = terrain épinglé Coffre (foyer/hote/so2) ou SCAN RÉEL.
    mode='scan' (v-real) : ABox du poste réel (TLP:RED, .private/ — produite
    par POST /scan sur clic HITL). Jamais purgée par le reset : fait
    d'observation durable. Absente => marqueur visible (démo continue sur
    le message, le bilan signalera l'ABox non chargée).
    mode='so2' : terrain de recette V4-P9-BQ2-Seq6 —  terrain épinglé fonc_03 
    (TLP:RED, PC individuel + SoftwareComponent Windows 7 + Vuln CVE-2017-0144), 
    même traitement que les terrains simulés ci-dessous.
    LKG_1 (chaîne P10) : so2 = UNION en mémoire terrain P9 v0 + exposition P10.
    EXG-MET-P8-CON_1 + FRUGALITÉ : si le volume CTI LOCAL contient des données
    chargées, CONFRONTATION_1 s'exécute sur le graphe EN MÉMOIRE contre ce
    buffer (Coffre intacts, jamais le réseau) : les findings naissent du
    raisonnement sur le capital local accumulé, reliés par skos:exactMatch.
    Volume vide (initial/reset) : inventaire pur sérialisé tel quel."""
    if mode == "scan":
        path = settings.SECURE_ABOX_HOST_SCAN_PATH
        ttl = _read(path)
        if ttl.startswith("# File not found"):
            return ("# ⚠️ Aucun scan du poste enregistré — cliquez "
                    "« Scanner mon poste » (consentement HITL, TLP:RED).\n")
        return ttl

    # Terrains simulés : pinning manifeste (A-5) — un terrain = données, pas code
    sel = settings.charger_terrain(settings.MODE_TERRAINS[mode])
    # Terrains simulés : pinning manifeste (A-5) — un terrain = données, pas code
    sel = settings.charger_terrain(settings.MODE_TERRAINS[mode])
    fichiers = [e["fichier"] for e in sel.abox]

    def _resolve(fichier: str, idx: int):
        # 1) correspondance par nom épinglé (cas nominal)
        # 2) repli par terrain + position (fixtures de test qui renomment
        #    leurs mocks : les constantes SSOT restent la référence)
        tag = settings.MODE_TERRAINS[mode].upper()      # FONC_01, ...
        candidats = [(n, getattr(settings, n)) for n in dir(settings)
                     if n.startswith("ABOX_INT") and n.endswith("_PATH")
                     and "_MD_" not in n and tag in n]
        for n, p in candidats:
            if getattr(p, "name", None) == fichier:
                return p
        candidats.sort(key=lambda kp: (len(kp[0]), kp[0]))
        if idx < len(candidats):
            return candidats[idx][1]
        return settings.DIR_COFFRE_ABOX_INT / fichier

    paths = [_resolve(f, i) for i, f in enumerate(fichiers)]
    ttl_parts = [t for t in (_read(p) for p in paths)
                 if not t.startswith("# File not found")]
    if not ttl_parts:
        return (f"# ⚠️ ABox du terrain '{mode}' introuvable au Coffre "
                f"(manifeste épinglé incomplet) — voir Configuration_init_terrains.\n")
    abox_ttl = ttl_parts[0]
    extra_parts = ttl_parts[1:]     # fonc_03 : v0 + exposition (LKG_1, union en mémoire)
    cti = _local_cti_active()
    if cti is None and not extra_parts:
        return abox_ttl
    from rdflib import Graph
    g = Graph()
    try:
        g.parse(data=abox_ttl, format="turtle")
        for t in extra_parts:
            g.parse(data=t, format="turtle")   # union LKG_1, ordre manifeste préservé
    except Exception:
        # ABox non parsable : contenu brut restitué (le bilan signalera l'erreur)
        return abox_ttl

    # CONFRONTATION_1 contre le VOLUME LOCAL — jamais le réseau, jamais
    # d'écriture du Coffre. Un fonds absent ne doit JAMAIS faire perdre
    # l'union : offline-first, on restitue l'union sans confrontation.
    try:
        confrontation.run_confrontation(
            g, funds_path=settings.WORKSET_CTI_BUFFER_PATH)
    except FileNotFoundError:
        return (g.serialize(format="turtle")
                + "\n# ⚠️ EXG-MET-P8-CON_1 : fonds CTI (TLP:CLEAR) introuvable — "
                  "confrontation impossible, union restituée sans enrichissement.\n")
    except Exception:
        pass   # confrontation en erreur : union restituée, le bilan signalera
    return g.serialize(format="turtle")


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
    cti_dir = settings.DIR_COFFRE_ABOX_EXT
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
