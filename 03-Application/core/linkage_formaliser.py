# 03-Application/core/linkage_formaliser.py
"""
MOTEUR — formalisation des implicites, brique LKG_2 (chaîne P10) —
Recette : EXG-FWK-P10-LKG_2
Pour tout finding linkage=implicite_litteral (LKG_1), produire une
proposition de delta formalisant l'implicite — littéral source, record
EOL matché, TTL candidat, confiance — soumise au sas hitm_gateway :
JAMAIS d'écriture directe (l'écriture physique reste à approve_and_merge,
WORKING SET uniquement — EXG-MET-P8-RES_1). Homonymie (plusieurs composants
candidats sur l'actif) => contexte différenciateur embarqué, AUCUN TTL
unique (jamais de fusion aveugle). Le pass SPARQL formel prime après
approbation : raccord déjà présent => proposition vide (deja_formalise),
plus rien à écrire. Confiance par paliers (arbitrage 20/12) : 1.0 = égalité
stricte littéral/productName du record ; 0.5 = match par mot-clé ; aucune
proposition en dessous. Lecture pure : aucun seed modifié, aucun graphe
écrit (workset jetable au plus, via le sas).
"""
import re

from rdflib import Graph, URIRef

from core.audit_engine import LINKAGE_IMPLICITE_LITTERAL
from core.hitm_gateway import record_write

_DKG = "http://dkg.cybersec.org/tbox#"
_DKG_DATA = "http://dkg.cybersec.org/data#"
_DKG_EOL = "http://dkg.cybersec.org/eol#"

_Q_EXPOSES_LITTERAL = f"""
PREFIX dkg: <{_DKG}>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?asset ?alabel ?host ?lit WHERE {{
  ?asset dkg:exposesService ?lit .
  OPTIONAL {{ ?asset rdfs:label ?alabel }}
  OPTIONAL {{ ?asset dkg:hostname ?host }}
}}
"""

_Q_COMPS_ASSET = f"""
PREFIX dkg: <{_DKG}>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?comp ?clabel ?vers WHERE {{
  ?comp dkg:isComponentOf ?asset .
  OPTIONAL {{ ?comp rdfs:label ?clabel }}
  OPTIONAL {{ ?comp dkg:version ?vers }}
}}
"""

_Q_SERVICES = f"""
PREFIX dkg: <{_DKG}>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?svc ?slabel WHERE {{
  ?svc a dkg:Service .
  OPTIONAL {{ ?svc rdfs:label ?slabel }}
}}
"""

_Q_RACCORDS_FORMELS = f"""
PREFIX dkg: <{_DKG}>
SELECT ?asset ?svc ?comp WHERE {{
  ?asset dkg:exposes ?svc .
  ?svc dkg:providedBy ?comp .
}}
"""

_Q_RECORDS_EOL = f"""
PREFIX dkg: <{_DKG}>
PREFIX dkg-eol: <{_DKG_EOL}>
SELECT ?r ?pn WHERE {{ ?r a dkg-eol:EndOfLife ; dkg:productName ?pn . }}
"""


def _pref(uri: str) -> str:
    """URI complète -> nom préfixé lisible (dkg-data:/dkg-eol:/dkg:)."""
    for p, ns in (("dkg-data:", _DKG_DATA), ("dkg-eol:", _DKG_EOL),
                  ("dkg:", _DKG)):
        if uri.startswith(ns):
            return p + uri[len(ns):]
    return f"<{uri}>"


def _local(uri) -> str:
    return str(uri).split("#")[-1].split("/")[-1]


def _tokens(texte: str) -> set:
    """Tokens significatifs (minuscules, alphanumériques, >= 3 chars)."""
    return {t for t in re.split(r"[^a-z0-9]+", texte.lower()) if len(t) >= 3}


def _match_record(litteral: str, records) -> tuple:
    """Paliers (arbitrage 20/12) : 1.0 égalité stricte, 0.5 mot-clé, sinon rien."""
    for r_uri, pn in records:
        if litteral.strip() == str(pn).strip():
            return str(r_uri), 1.0
    toks_lit = _tokens(litteral)
    for r_uri, pn in records:
        toks_pn = _tokens(str(pn))
        if toks_pn and toks_pn <= toks_lit:
            return str(r_uri), 0.5
    return None, 0.0


def _port(litteral: str):
    m = re.search(r"port\s+(\d+)", litteral, flags=re.I)
    return int(m.group(1)) if m else None


def _ttl_service_complet(asset_uri, svc_uri, comp_uri, record_uri,
                         litteral, port) -> str:
    """TTL candidat complet : création du Service + raccord ABL_1/EOL_4."""
    nom = _local(record_uri).removeprefix("eol-")
    ttl = [
        "# Proposition LKG_2 (EXG-FWK-P10-LKG_2) — formalisation du littéral",
        f'# Littéral source : "{litteral}" — fusion WORKING SET uniquement,',
        "# après approbation HITL (approve_and_merge) — jamais d'écriture directe.",
        f"@prefix dkg: <{_DKG}> .",
        f"@prefix dkg-data: <{_DKG_DATA}> .",
        "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .",
        "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .",
        "",
        f"{_pref(svc_uri)} a dkg:Service ;",
        f'    rdfs:label "Service {nom} (formalisé LKG_2)"@fr ;',
    ]
    if port:
        ttl.append(f"    dkg:servicePort {port} ;")
    ttl.append(f"    dkg:providedBy {_pref(comp_uri)} .")
    ttl.append("")
    ttl.append(f"{_pref(asset_uri)} dkg:exposes {_pref(svc_uri)} .")
    return "\n".join(ttl) + "\n"


def _ttl_raccord_seul(asset_uri, svc_uri) -> str:
    """TTL candidat minimal : raccord de l'actif à un Service formel existant."""
    return "\n".join([
        "# Proposition LKG_2 (EXG-FWK-P10-LKG_2) — raccord de l'actif au",
        "# Service formel EXISTANT (créé précédemment, jamais encore exposé).",
        f"@prefix dkg: <{_DKG}> .",
        f"@prefix dkg-data: <{_DKG_DATA}> .",
        "",
        f"{_pref(asset_uri)} dkg:exposes {_pref(svc_uri)} .",
        "",
    ])


def _proposition(g: Graph, records, asset_uri: str, litteral: str,
                 alabel: str, host: str):
    """Une proposition, ou None (sous le plancher de confiance / de jointure)."""
    r_uri, confiance = _match_record(litteral, records)
    if r_uri is None:
        return None  # sous le plancher de confiance : aucune proposition
    comps = [(str(c.comp),
              str(c.clabel) if c.clabel else _local(c.comp),
              str(c.vers) if c.vers else "version inconnue")
             for c in g.query(_Q_COMPS_ASSET,
                              initBindings={"asset": URIRef(asset_uri)})]
    if not comps:
        return None  # plancher de jointure : rien à raccorder (témoin au bilan)
    contexte = {"actif": alabel or _local(asset_uri),
                "hostname": host or "inconnu",
                "composants_candidats": [f"{l} ({v})" for _u, l, v in comps]}
    base = {"exg": "EXG-FWK-P10-LKG_2",
            "litteral_source": litteral,
            "asset": _pref(asset_uri),
            "record_matche": _pref(r_uri),
            "confiance": confiance,
            "ambiguite": False,
            "deja_formalise": False,
            "contexte_differenciateur": contexte,
            "candidats_composants": contexte["composants_candidats"],
            "ttl_candidat": ""}
    if len(comps) > 1:
        # Homonymie : contexte différenciateur, JAMAIS de fusion aveugle (spec).
        base["ambiguite"] = True
        return base
    toks_rec = _tokens(_local(r_uri).removeprefix("eol-"))
    svc_uri = None
    for s, slabel in g.query(_Q_SERVICES):
        if toks_rec & _tokens(str(slabel) if slabel else _local(s)):
            svc_uri = str(s)
            break
    raccords = {(str(a), str(s2)) for a, s2, _c in g.query(_Q_RACCORDS_FORMELS)}
    if svc_uri is not None and (asset_uri, svc_uri) in raccords:
        # Le formel est déjà là : le pass SPARQL formel prime (spec LKG_2) —
        # proposition vide, plus rien à écrire.
        base["deja_formalise"] = True
        return base
    if svc_uri is None:
        svc_uri = _DKG_DATA + "SVC-PROP-" + _local(r_uri).removeprefix("eol-")
        base["ttl_candidat"] = _ttl_service_complet(
            asset_uri, svc_uri, comps[0][0], r_uri, litteral, _port(litteral))
    else:
        base["ttl_candidat"] = _ttl_raccord_seul(asset_uri, svc_uri)
    return base


def construire_propositions(bilan: list, terrain_ttl: str, eol_ttl: str) -> list:
    """EXG-FWK-P10-LKG_2 : propositions de formalisation des findings
    implicite_litteral. Lecture pure : bilan et graphes JAMAIS modifiés ;
    retourne la liste des propositions (possiblement vide)."""
    implicites = [f for f in bilan
                  if f.get("linkage") == LINKAGE_IMPLICITE_LITTERAL]
    if not implicites:
        return []
    g = Graph()
    g.parse(data=terrain_ttl, format="turtle")
    g_eol = Graph()
    g_eol.parse(data=eol_ttl, format="turtle")
    records = [(str(r), str(pn)) for r, pn in g_eol.query(_Q_RECORDS_EOL)]
    propositions = []
    for row in g.query(_Q_EXPOSES_LITTERAL):
        asset_uri, litteral = str(row.asset), str(row.lit)
        # finding correspondant : le finding littéral embarque le littéral
        # source en tête de son composant (branche SMBv1 de LKG_1).
        finding = next((f for f in implicites
                        if str(f.get("component", "")).startswith(litteral)),
                       None)
        if finding is None:
            continue
        alabel = str(row.alabel) if row.alabel else ""
        host = str(row.host) if row.host else ""
        prop = _proposition(g, records, asset_uri, litteral, alabel, host)
        if prop is not None:
            prop["finding"] = dict(finding)  # copie défensive, jamais muté
            propositions.append(prop)
    return propositions


def soumettre_au_sas(proposition: dict) -> dict:
    """EXG-FWK-P10-LKG_2 : journalise la proposition au sas (régime HITL).
    L'approbation et le rejet restent un geste humain : approve_and_merge /
    reject du hitm_gateway — ce module n'écrit JAMAIS dans le graphe."""
    record_write("HITL", "LKG2_PROPOSE",
                 detail=(f"{proposition['litteral_source']} -> "
                         f"{proposition['record_matche']} "
                         f"(confiance {proposition['confiance']})"),
                 target="PROPOSITION_LKG_2")
    return {"statut": "SOUMIS",
            "message": ("Proposition journalisée au sas — approbation/rejet "
                        "restent un geste humain (approve_and_merge / reject)."),
            "proposition": proposition}
