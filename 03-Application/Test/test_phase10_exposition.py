"""
3-TEST — exposition P10 (TBox filtrage + postures, OPT-1) —
recette/EXG :
  EXG-FWK-P10-TBX_1 (regles de filtrage modélisees ABox Interne, saisie M1
  validee SHACL ; plancher de jointure garanti avec temoin observable),
  EXG-FWK-P10-TBX_2 (posture par actif modélisee, granularité frugale des
  contrôles benchmark — sous-ensemble arbitré 18/12),
  EXG-FWK-P1-GOU_11 (marquage TLP porte par toute instance du parc).
Terrain : seed P9 (so2_terrain_v0, INTACT) + seed P10 (so2_exposition_v1).
Lecture pure : aucun fichier modifie ; analyses par SPARQL, jamais regex sur .ttl.
"""
from rdflib import Graph

from core.config import (  # SSOT — constantes de module (get_config() n'existe pas dans ce projet)
    ABOX_INT_FONC_01_PATH,
    ABOX_INT_FONC_03_PATH,
    SHACL_REF_DEMO_PATH,
    SHACL_REF_EXPOSITION_PATH,
    ABOX_INT_FONC_03_EXPOSITION_PATH,
    TBOX_REF_DEMO_PATH,
    TBOX_REF_EXPOSITION_PATH,
)


def _graphe_exposition() -> Graph:
    """Terrain so2 complet : P9 (v0) + P10 (exposition v1), lecture pure."""
    g = Graph()
    g.parse(ABOX_INT_FONC_03_PATH, format="turtle")
    g.parse(ABOX_INT_FONC_03_EXPOSITION_PATH, format="turtle")
    return g

def _graphe_tbox_shacl() -> Graph:
    """TBox vocabulaire : DemoRef P8 + exposition P10 ; shapes : exposition P10
    SEULEMENT (les shapes DemoRef P8 sont calibrees pour le parc DemoRef, pas
    pour le terrain so2 P9, dont le supportStatus 'unknown' y est legal)."""
    g = Graph()
    g.parse(TBOX_REF_DEMO_PATH, format="turtle")
    g.parse(TBOX_REF_EXPOSITION_PATH, format="turtle")
    g.parse(SHACL_REF_EXPOSITION_PATH, format="turtle")
    return g

def test_exg_tbx1_regles_filtrage_shacl_et_sparql():
    """Recette : EXG-FWK-P10-TBX_1
    D1 : la regle R1 (SMBv1 isole du WAN) est une donnee du parc, SHACL-validee,
    lisible en SPARQL (zone, direction, service cible, port)."""
    from pyshacl import validate

    data = _graphe_exposition() + _graphe_tbox_shacl()
    conforme, _, texte = validate(data_graph=data, inference="none")
    assert conforme, f"SHACL ROUGE — le graphe exposition viole les shapes :\n{texte}"

    q = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    SELECT ?regle ?zone ?direction ?port WHERE {
        ?regle a dkg:FilteringRule ;
               dkg:filters ?svc ;
               dkg:inZone ?zone ;
               dkg:direction ?direction .
        ?svc dkg:servicePort ?port .
    }"""
    rows = list(_graphe_exposition().query(q))
    assert len(rows) == 1, "la regle R1 doit etre unique et lisible en SPARQL"
    regle, zone, direction, port = rows[0]
    assert str(zone) == "WAN" and str(direction) == "entrant" and int(port) == 445
    assert "R1-SMBv1-WAN" in str(regle)


def test_exg_tbx1_raccord_formel_et_plancher():
    """Recette : EXG-FWK-P10-TBX_1
    D2 : le raccord formel Asset->Service->SoftwareComponent existe (OPT-1) ;
    temoin plancher de jointure : sur un parc SANS service/exposes, le chemin
    renvoie ZERO jointure, jamais un resultat silencieux."""
    q_chemin = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    SELECT ?asset ?svc ?comp WHERE {
        ?asset dkg:exposes ?svc .
        ?svc dkg:providedBy ?comp .
        ?comp dkg:hasVulnerability ?vuln .
    }"""
    g = _graphe_exposition()
    rows = list(g.query(q_chemin))
    assert len(rows) == 1, "un seul chemin formel attendu sur so2 (PC->SMBv1->Win7->CVE)"
    asset, svc, comp = rows[0]
    assert "Asset-PC-Individuel" in str(asset)
    assert "SVC-SMBv1" in str(svc)
    assert "Comp-Win7" in str(comp)

    # Témoin plancher : ABox vide d'exposition -> zero jointure, temoin observable.
    g_plancher = Graph()
    g_plancher.parse(ABOX_INT_FONC_01_PATH, format="turtle")
    n = len(list(g_plancher.query(q_chemin)))
    assert n == 0, f"plancher viole : {n} jointures sur un parc sans exposition"


def test_exg_tbx2_posture_durcissement():
    """Recette : EXG-FWK-P10-TBX_2
    D3 : la posture Windows 7 est une donnee du parc (profil frugal, controles
    du sous-ensemble arbitre), au plus une posture par actif, lisible en SPARQL ;
    le vecteur SMBv1 n'est ferme par AUCUN controle actif (matiere what-if B2)."""
    q_posture = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    SELECT ?posture ?profil (COUNT(DISTINCT ?c) AS ?controles) WHERE {
        ?asset dkg:hasHardeningPosture ?posture .
        ?posture dkg:postureProfile ?profil .
        OPTIONAL { ?posture dkg:control ?c }
    } GROUP BY ?posture ?profil"""
    rows = list(_graphe_exposition().query(q_posture))
    assert len(rows) == 1, "au plus une posture par actif (shape TBX_2)"
    posture, profil, controles = rows[0]
    assert str(profil) == "foyer-frugal"
    assert int(controles) >= 1, "au moins un controle actif du sous-ensemble frugal"

    q_smb_ferme = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    SELECT (COUNT(DISTINCT ?c) AS ?n) WHERE {
        ?p dkg:control ?c .
        FILTER(?c IN ("desactivation-smbv1", "filtrage-port-445"))
    }"""
    n_ferme = int(list(_graphe_exposition().query(q_smb_ferme))[0][0])
    assert n_ferme == 0, (
        f"le vecteur SMBv1 doit rester OUVERT au cadrage (matiere what-if B2) — {n_ferme} controle(s) fermant(s)"
    )


def test_exg_tbx1_budget_frugalite():
    """Recette : EXG-FWK-P10-TBX_1 (§4.bis du Phase_Content : budget par brique)
    D4 : le cout d'exposition est borne et MESURE : triplets du seed P10 et
    du terrain P9, rapportes a la recette (jamais subis)."""
    g_p9 = Graph(); g_p9.parse(ABOX_INT_FONC_03_PATH, format="turtle")
    g_p10 = Graph(); g_p10.parse(ABOX_INT_FONC_03_EXPOSITION_PATH, format="turtle")
    cout = len(g_p10)
    assert cout <= 25, f"exposition au-dela du budget OPT-1 annonce (~15-25 triplets) : {cout}"
    # Temoins pour le rapport de recette (§4.bis) :
    assert len(g_p9) > 0
    print(f"\n[RATIO-P10-B1] terrain P9={len(g_p9)} triplets | exposition P10={cout} triplets")
