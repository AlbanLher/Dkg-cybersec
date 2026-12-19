"""
MOTEUR — pass d atteignabilité lecture seule (brique BQ6, OPT-1) —
recette/EXG tracés : EXG-FWK-P10-REQ_1 (atteignable(service, zone, direction)
booléen déterministe : une FilteringRule existante filtrant le service depuis
inZone dans direction bloque la voie ; chemin zone × règle × service ×
composant × vulnérabilité lisible en SPARQL pur, deux lectures — voies
bloquées, voies ouvertes ; composite contextuel = formule canonique
atteignable ? × (sévérité × facteurs de contrôle), 0.0 sur voie bloquée).
Aucune écriture graphe ; what-if par recompute en mémoire (arbitrage A3).
"""
from rdflib import Graph, URIRef, Literal

from core.config import DKG_TBOX  # SSOT — namespace centralisé
from core.exploitability import exploitabilite  # pont core → core (BQ5)

# [EXG-FWK-P10-REQ_1] Une règle existante filtrant le service depuis la zone
# dans la direction bloque la voie — ASK déterministe, close-world.
_Q_BLOQUEE = f"""
PREFIX dkg: <{DKG_TBOX}>
SELECT ?r WHERE {{
    ?r dkg:filters ?svc ;
       dkg:inZone ?zone ;
       dkg:direction ?direction .
}}
"""

# [EXG-FWK-P10-REQ_1] Lecture 1 — voies BLOQUÉES : règle jointe, chaîne complète.
_Q_CHEMIN_BLOQUE = f"""
PREFIX dkg: <{DKG_TBOX}>
SELECT ?regle ?actif ?svc ?comp ?vuln WHERE {{
    ?regle dkg:filters ?svc ;
           dkg:inZone ?zone ;
           dkg:direction ?direction .
    ?actif dkg:exposes ?svc .
    ?svc dkg:providedBy ?comp .
    ?comp dkg:hasVulnerability ?vuln .
}}
"""

# [EXG-FWK-P10-REQ_1] Lecture 2 — voies OUVERTES : aucune règle sur la voie.
_Q_CHEMIN_OUVERT = f"""
PREFIX dkg: <{DKG_TBOX}>
SELECT ?actif ?svc ?comp ?vuln WHERE {{
    ?actif dkg:exposes ?svc .
    ?svc dkg:providedBy ?comp .
    ?comp dkg:hasVulnerability ?vuln .
    FILTER NOT EXISTS {{
        ?r dkg:filters ?svc ;
           dkg:inZone ?zone ;
           dkg:direction ?direction .
    }}
}}
"""

def atteignable(g: Graph, svc: URIRef, zone: str, direction: str) -> bool:
    """# [EXG-FWK-P10-REQ_1] Booléen déterministe ; service inconnu -> False observable."""
    if (svc, None, None) not in g:
        return False  # jamais de silence : l inconnu n est pas ouvert
    bloqueurs = list(
        g.query(
            _Q_BLOQUEE,
            initBindings={"svc": svc, "zone": Literal(zone), "direction": Literal(direction)},
        )
    )
    return not bloqueurs

def chemin_bloque(g: Graph, zone: str, direction: str) -> list:
    """# [EXG-FWK-P10-REQ_1] Lecture 1 : chaînes complètes des voies fermées."""
    return list(
        g.query(
            _Q_CHEMIN_BLOQUE,
            initBindings={"zone": Literal(zone), "direction": Literal(direction)},
        )
    )


def chemin_ouvert(g: Graph, zone: str, direction: str) -> list:
    """# [EXG-FWK-P10-REQ_1] Lecture 2 : chaînes complètes des voies exposées."""
    return list(
        g.query(
            _Q_CHEMIN_OUVERT,
            initBindings={"zone": Literal(zone), "direction": Literal(direction)},
        )
    )


def exploitabilite_contextuelle(g: Graph, svc: URIRef, zone: str, direction: str) -> float:
    """# [EXG-FWK-P10-REQ_1] Composite canonique : atteignable ? x (sévérité x facteurs)."""
    if not atteignable(g, svc, zone, direction):
        return 0.0
    return exploitabilite(g, svc).score
