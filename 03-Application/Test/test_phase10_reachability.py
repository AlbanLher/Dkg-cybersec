"""
3-TEST — pass d atteignabilité BQ6 — recette/EXG :
  EXG-FWK-P10-REQ_1 (booléen déterministe, chemin 2 lectures, composite
  contextuel, what-if en mémoire, lecture pure).
Terrain : seed P9 (so2_terrain_v0, INTACT) + seed P10 (TBox/SHACL exposition,
so2_exposition_v1 avec R1-SMBv1-WAN-so2). SPARQL, jamais regex sur .ttl ; échec
sonore.
"""
import pytest
from rdflib import Graph, Literal, URIRef

from core.config import (
    DKG_DATA,
    DKG_TBOX,
    ABOX_INT_FONC_03_PATH,
    TBOX_REF_DEMO_PATH,
    TBOX_REF_EXPOSITION_PATH,
    ABOX_INT_FONC_03_EXPOSITION_PATH,
)
from core.reachability import (
    atteignable,
    chemin_bloque,
    chemin_ouvert,
    exploitabilite_contextuelle,
)

SVC_SMBV1 = DKG_DATA["SVC-SMBv1-so2"]
COMP_WIN7 = DKG_DATA["Comp-Win7-so2"]
CVE_2017 = DKG_DATA["Local-CVE-2017-0144"]


def _graphe() -> Graph:
    """Terrain complet en mémoire : TBox P8+P10, ABox so2 P9+P10 (lecture pure)."""
    g = Graph()
    for p in (
        TBOX_REF_DEMO_PATH,
        TBOX_REF_EXPOSITION_PATH,
        ABOX_INT_FONC_03_PATH,
        ABOX_INT_FONC_03_EXPOSITION_PATH,
    ):
        g.parse(p, format="turtle")
    return g


def test_exg_req1_booleen_deterministe():
    """Recette : EXG-FWK-P10-REQ_1
    D1 : R1-SMBv1-WAN-so2 bloque la voie WAN/entrant ; LAN/entrant est ouverte
    (aucune règle, matière what-if) ; un service inconnu n est jamais ouvert."""
    g = _graphe()
    assert atteignable(g, SVC_SMBV1, "WAN", "entrant") is False
    assert atteignable(g, SVC_SMBV1, "LAN", "entrant") is True
    assert atteignable(g, DKG_DATA["SVC-Fictif-Inconnu-so2"], "WAN", "entrant") is False


def test_exg_req1_chemin_deux_lectures():
    """Recette : EXG-FWK-P10-REQ_1
    D2 : le chemin zone x règle x service x composant x vulnérabilité est
    lisible en SPARQL pur dans les deux lectures (bloquées / ouvertes)."""
    g = _graphe()
    # Lecture 1 (bloquées) : 1 chaîne WAN — R1 -> SVC -> Comp-Win7 -> CVE.
    bloquees = chemin_bloque(g, "WAN", "entrant")
    assert len(bloquees) == 1
    regle, actif, svc, comp, vuln = bloquees[0]
    assert "R1-SMBv1-WAN-so2" in str(regle)
    assert "Asset-PC-Individuel-so2" in str(actif)
    assert svc == SVC_SMBV1 and comp == COMP_WIN7 and vuln == CVE_2017
    # Symétrique LAN : aucune voie bloquée.
    assert chemin_bloque(g, "LAN", "entrant") == []
    # Lecture 2 (ouvertes) : WAN -> 0 ligne (tout est filtré) ; LAN -> la chaîne complète.
    assert chemin_ouvert(g, "WAN", "entrant") == []
    ouvertes = chemin_ouvert(g, "LAN", "entrant")
    assert len(ouvertes) == 1
    assert ouvertes[0][2] == COMP_WIN7  # (actif, svc, comp, vuln) : index 2 = composant


def test_exg_req1_composite_contextuel():
    """Recette : EXG-FWK-P10-REQ_1
    D3 : composite canonique — 0.0 sur voie bloquée (WAN), 0.81 sur voie
    ouverte (LAN, métrique BQ5 sur facteur 1.0)."""
    g = _graphe()
    assert exploitabilite_contextuelle(g, SVC_SMBV1, "WAN", "entrant") == 0.0
    assert exploitabilite_contextuelle(g, SVC_SMBV1, "LAN", "entrant") == pytest.approx(0.81)


def test_exg_req1_whatif_et_lecture_pure():
    """Recette : EXG-FWK-P10-REQ_1
    D4 : what-if en mémoire — pose de R2-SMBv1-LAN ferme la voie LAN, le
    composite passe à 0.0 ; lecture pure vérifiée (graphe de base intact)."""
    g_wi = _graphe()
    r2 = DKG_DATA["R2-SMBv1-LAN"]
    g_wi.add((r2, DKG_TBOX.filters, SVC_SMBV1))
    g_wi.add((r2, DKG_TBOX.inZone, Literal("LAN")))
    g_wi.add((r2, DKG_TBOX.direction, Literal("entrant")))
    assert atteignable(g_wi, SVC_SMBV1, "LAN", "entrant") is False
    assert len(chemin_ouvert(g_wi, "LAN", "entrant")) == 0
    assert exploitabilite_contextuelle(g_wi, SVC_SMBV1, "LAN", "entrant") == 0.0

    # Le graphe de base n a pas bougé (lecture pure : ce qui est posé en
    # mémoire ne fuit jamais vers les autres instances).
    assert atteignable(_graphe(), SVC_SMBV1, "LAN", "entrant") is True

    # Budget frugalité : coûts mesurés, jamais subis.
    g_tbox = Graph(); g_tbox.parse(TBOX_REF_EXPOSITION_PATH, format="turtle")
    g_p10 = Graph(); g_p10.parse(ABOX_INT_FONC_03_EXPOSITION_PATH, format="turtle")
    print(f"\n[RATIO-P10-BQ6] exposition P10={len(g_p10)} | TBox exposition={len(g_tbox)} triplets | what-if=3 triplets en mémoire")

