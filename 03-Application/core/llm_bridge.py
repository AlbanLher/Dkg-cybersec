"""
MOTEUR — propositionneur moulé lecture seule (brique BQ3, socle P9, arbitrage OPT-2 du 16/12) — recettes/EXG tracées :
  EXG-FWK-P9-LLM_1 (propositionneur moulé : le moulage des candidats TTL/SPARQL pré-contraints
    est renvoyé au cadrage P10 avec sa TBox exposition — recette `prevue`, spec rév. 5),
  EXG-FWK-P9-LLM_2 (autodétection runtime local, air-gapped strict : boucle locale uniquement,
    bascule silencieuse en mode dégradé sans runtime),
  EXG-FWK-P9-LLM_3 (mode dégradé templates figés : recommandations déterministes,
    reproductibles bit-à-bit, zéro coût d'inférence).
Positionnement : V4-P9-BQ3 (fenêtre étape 5, 2026-12-17).
Loi de séparation : aucun import applicatif (api/, phases/) ; LECTURE SEULE —
ce module n'écrit JAMAIS le graphe : toute proposition transite par
hitm_gateway et son régime (EXG-FWK-P9-GTW_2).
Frugalité (Green-First) : zéro token en régime de croisière ; l'empreinte RAM du runtime
local sera mesurée et inscrite à l'abaque couche 3 AVANT tout branchement (arbitrage OPT-2).
"""
import socket
from typing import Optional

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
