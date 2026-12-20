"""
MOTEUR — propositionneur moulé lecture seule (brique BQ3, socle P9, arbitrage OPT-2 du 16/12) — recettes/EXG tracées :
  EXG-FWK-P9-LLM_1 (propositionneur moulé : le moulage des candidats TTL/SPARQL pré-contraints
    est renvoyé au cadrage P10 avec sa TBox exposition — recette `prevue`, spec rév. 5),
  EXG-FWK-P9-LLM_2 (autodétection runtime local, air-gapped strict : boucle locale uniquement,
    bascule silencieuse en mode dégradé sans runtime),
  EXG-FWK-P9-LLM_3 (mode dégradé templates figés : recommandations déterministes,
    reproductibles bit-à-bit, zéro coût d'inférence).
  EXG-FWK-P10-LLM_1M (moulage « (b) bornée » sur la TBox exposition : candidat
    TTL pré-contraint au vocabulaire déclaré uniquement, évolution proposée sur
    preuve via le sas, dégradé maintenu, RAM au branchement à l'abaque couche 3).
Positionnement : V4-P9-BQ3 (fenêtre étape 5, 2026-12-17).
Loi de séparation : aucun import applicatif (api/, phases/) ; LECTURE SEULE —
ce module n'écrit JAMAIS le graphe : toute proposition transite par
hitm_gateway et son régime (EXG-FWK-P9-GTW_2).
Frugalité (Green-First) : zéro token en régime de croisière ; l'empreinte RAM du runtime
local sera mesurée et inscrite à l'abaque couche 3 AVANT tout branchement (arbitrage OPT-2).
"""
import socket
from typing import Optional

from rdflib import Graph

from core.hitm_gateway import record_write

# --- EXG-FWK-P9-LLM_2 : autodétection runtime local (boucle locale uniquement) ---
# Candidats probed en boucle locale, jamais d'appel externe (air-gapped strict).
# Absent => bascule silencieuse en mode dégradé (jamais d'exception).
CANDIDATS_RUNTIME = (
    {"backend": "ollama", "host": "127.0.0.1", "port": 11434,
     "base_url": "http://127.0.0.1:11434"},
    {"backend": "llama.cpp", "host": "127.0.0.1", "port": 8080,
     "base_url": "http://127.0.0.1:8080"},
)


def detect_local_runtime(timeout: float = 0.3) -> Optional[dict]:
    """EXG-FWK-P9-LLM_2 : sonde les runtimes LLM locaux (ollama / llama.cpp)
    sur la boucle locale. Retourne le descriptif du premier runtime joignable,
    sinon None (=> mode dégradé silencieux). Jamais d'exception, jamais de
    réseau externe, jamais d'appel API facturé."""
    for cand in CANDIDATS_RUNTIME:
        try:
            with socket.create_connection((cand["host"], cand["port"]),
                                          timeout=timeout):
                return dict(cand)
        except OSError:
            continue
    return None


# --- EXG-FWK-P9-LLM_3 : mode dégradé templates figés (déterministes) ---
# Contenu FIGÉ : toute évolution passe par la spec (jamais d'édition à chaud).
# Déterminisme : aucune horloge, aucun aléatoire, aucun compteur d'état.
TEMPLATES_FIGES = {
    "tpl_durcissement": {
        "action": "Durcir le composant",
        "detail": ("Le composant est en fin de vie (EOL) : migrer vers la version "
                   "supportée indiquée par le fonds, ou à défaut appliquer la "
                   "posture de durcissement recommandée (services inutiles "
                   "désactivés, correctifs de sécurité appliqués)."),
    },
    "tpl_filtrage": {
        "action": "Resserrer la règle de filtrage",
        "detail": ("Le service exposé n'a pas vocation à être joignable large : "
                   "resserrer la règle de filtrage (zone/source/direction), "
                   "puis re-auditer en what-if avant application."),
    },
}


def _select_template(finding: dict) -> str:
    """Choix déterministe du template figé selon le contenu du finding.
    Règle simple et stable : exposé/filtrage => tpl_filtrage, sinon
    durcissement. Rejouable bit-à-bit (EXG-FWK-P9-LLM_3)."""
    text = " ".join(str(v) for v in finding.values()).lower()
    if ("port" in text or "service" in text or "filtr" in text
            or "expose" in text):
        return "tpl_filtrage"
    return "tpl_durcissement"


def recommend(finding: dict, runtime: Optional[dict] = None) -> dict:
    """Produit une PROPOSITION de recommandation pour un finding — lecture
    seule, jamais d'écriture du graphe (EXG-FWK-P9-LLM_1 : propose-only ;
    la proposition transite par hitm_gateway et son régime, GTW_2).

    Socle P9 (OPT-2) : même si un runtime local est détecté, le moulage
    LLM_1 (candidats TTL/SPARQL pré-contraints sur la TBox exposition) est
    renvoyé au cadrage P10 — le régime de croisière documenté est le mode
    dégradé templates figés. `run` reste donc None jusqu'au branchement
    P10 (empreinte RAM mesurée et inscrite à l'abaque couche 3 avant)."""
    tpl_id = _select_template(finding)
    tpl = TEMPLATES_FIGES[tpl_id]
    return {
        "mode": "degrade",
        "template": tpl_id,
        "run": None,
        "proposition": {
            "finding": finding.get("component", "") or finding.get("id", ""),
            "action": tpl["action"],
            "detail": tpl["detail"],
            "regime": "HITL",
        },
    }

# ==============================================================================
# GREFFON P10 (EXG-FWK-P10-LLM_1M) : moulage « (b) bornée » sur la TBox
# exposition — exécution de l'amendement P9 rév. 5 (cadrage 18/12).
# Le candidat TTL pré-contraint (chaîne de formalisation LKG, passé en
# paramètre — modules non fusionnés) est moulé sur le vocabulaire DÉCLARÉ
# de la TBox uniquement ; tout terme dkg: hors TBox => verdict NON conforme
# SONORE + proposition d'évolution de vocabulaire sur preuve du graphe,
# journalisée au sas — jamais d'écriture directe, l'humain garant de la
# TBox (AA1). Lecture seule : ce greffon n'écrit JAMAIS le graphe.
# ==============================================================================

_DKG_NS = "http://dkg.cybersec.org/tbox#"
_RDF_TYPE = "http://www.w3.org/1999/02/22-rdf-syntax-ns#type"


def _local(uri) -> str:
    return str(uri).split("#")[-1].split("/")[-1]


def _vocabulaire_declare(tbox_ttl: str) -> tuple:
    """Classes et propriétés DÉCLARÉES dans la TBox (SPARQL, jamais regex)."""
    g = Graph()
    g.parse(data=tbox_ttl, format="turtle")
    classes = {_local(row.c) for row in g.query(
        "PREFIX owl: <http://www.w3.org/2002/07/owl#> "
        "SELECT ?c WHERE { ?c a owl:Class }")}
    props = {_local(row.p) for row in g.query(
        "PREFIX owl: <http://www.w3.org/2002/07/owl#> "
        "SELECT ?p WHERE { { ?p a owl:ObjectProperty } "
        "UNION { ?p a owl:DatatypeProperty } }")}
    return classes, props


def mouler_candidat_ttl(ttl_candidat: str, tbox_ttl: str,
                        preuve_graphe: str = "") -> dict:
    """EXG-FWK-P10-LLM_1M : moule un candidat TTL pré-contraint sur le
    vocabulaire DÉCLARÉ de la TBox exposition. Tout terme dkg: non déclaré
    => NON conforme SONORE + proposition d'évolution sur preuve, via le
    sas (« (b) bornée »). Lecture seule : aucun graphe écrit."""
    classes, props = _vocabulaire_declare(tbox_ttl)
    try:
        g = Graph()
        g.parse(data=ttl_candidat, format="turtle")
    except Exception as err:
        return {"exg": "EXG-FWK-P10-LLM_1M", "conforme": False,
                "mode": "non_conforme",
                "cause": f"candidat non parsable : {str(err)[:120]}",
                "termes_hors_vocabulaire": [], "triplets": 0,
                "proposition_evolution": None}
    hors = []
    for _s, p, o in g:
        if str(p).startswith(_DKG_NS) and _local(p) not in props:
            hors.append(f"dkg:{_local(p)}")
        if str(p) == _RDF_TYPE and str(o).startswith(_DKG_NS):
            if _local(o) not in classes:
                hors.append(f"dkg:{_local(o)}")
    hors = sorted(set(hors))
    verdict = {"exg": "EXG-FWK-P10-LLM_1M",
               "conforme": not hors,
               "mode": "moule" if not hors else "non_conforme",
               "termes_hors_vocabulaire": hors,
               "triplets": len(g),
               "proposition_evolution": None}
    if hors:
        # « (b) bornée » : évolution de vocabulaire PROPOSÉE sur preuve du
        # graphe, jamais écrite — l'humain garant de la TBox (AA1).
        verdict["proposition_evolution"] = {
            "termes": hors,
            "preuve_graphe": preuve_graphe or "preuve non fournie (à joindre)",
            "voie": "sas hitm_gateway (approve_and_merge) — jamais directe",
            "portee": "chaîne de formalisation (LKG) uniquement"}
        record_write("HITL", "LLM1M_EVOCAB_PROPOSE",
                     detail=f"termes={hors} preuve={preuve_graphe[:80]}",
                     target="TBOX_EVOCAB")
    return verdict


def recommend_moule(finding: dict, ttl_candidat: str, tbox_ttl: str,
                    runtime: Optional[dict] = None,
                    preuve_graphe: str = "") -> dict:
    """EXG-FWK-P10-LLM_1M : recommend moulé — le service (dégradé par
    défaut, 0 token) est MAINTENU, la recommandation est complétée du
    verdict de moulage du candidat TTL pré-contraint de la chaîne LKG."""
    base = recommend(finding, runtime)
    base["moulage"] = mouler_candidat_ttl(ttl_candidat, tbox_ttl,
                                           preuve_graphe)
    return base


def empreinte_ram_branchement(runtime: Optional[dict] = None) -> dict:
    """EXG-FWK-P10-LLM_1M : harnais de mesure RAM au branchement runtime.
    Runtime absent (régime de recette) => mesure NON fabriquée : rapport
    structuré, cause tracée, report à l'abaque couche 3 au branchement
    réel. Jamais de valeur inventée."""
    if runtime is None:
        return {"branche": False, "backend": None, "ram_kb": None,
                "abaque": "couche 3",
                "cause": ("runtime local absent — mesure reportée à l'abaque "
                          "couche 3 au branchement réel (jamais inventée)")}
    try:
        import resource
        ram_kb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    except Exception:
        ram_kb = None
    return {"branche": True, "backend": runtime.get("backend"),
            "ram_kb": ram_kb, "abaque": "couche 3", "cause": ""}
