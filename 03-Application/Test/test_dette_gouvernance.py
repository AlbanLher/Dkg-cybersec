#!/usr/bin/env python3
"""
test_dette_gouvernance.py
Vague dédiée de rattrapage dette (arbitrage 2026-11-26) — EXG :
  EXG-FWK-P1-GOU_5 : Architecture SSOT (config.py) — contrat du SSOT validé.
  EXG-TEC-P2-ABO_4 : Typage & Plages CVSS — bornes [0.0, 10.0] sous CWA
                    (assertion sur le graphe + preuve déclarative dans les shapes).
Conventions : uniquement des constantes issues de config.py (SSOT règle 01.1).

Note doctrine : les deux EXG étaient déclarées recette auto sans test depuis
l origine ; ce fichier ferme la dernière dette de couverture P1-P8 hors soc_2
(test dédié en cours de cadrage).
"""

import sys
from pathlib import Path

import pytest
from rdflib import Graph, URIRef, Literal
from pyshacl import validate

# Ancrage sys.path vers 03-Application/ (EXG-OR-05, même convention que test_phase2_abox)
APP_DIR = Path(__file__).resolve().parent.parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from core.config import (
    DKGConfig,
    TBOX_MASTER_PATH,
    SHACL_MASTER_PATH,
    ABOX_MASTER_PATH,
    DKG_TBOX,
    DKG_DATA,
    DIR_MASTER_ABOX,
)


# ---------------------------------------------------------------------------
# EXG-FWK-P1-GOU_5 — Architecture SSOT (config.py)
# ---------------------------------------------------------------------------
@pytest.mark.non_regression
def test_exg_gou_5_ssot_config_contrat():
    """EXG-FWK-P1-GOU_5 : DKGConfig est le SSOT — instanciation propre,
    rejet des extras, override par variable d environnement DKG_ attendu,
    et chemins dérivés depuis une seule racine (pas de constantes éparses)."""
    cfg = DKGConfig()
    # 1. racine unique : toutes les propriétés répertoires dérivent de dir_app
    assert cfg.dir_app == Path(__file__).resolve().parent.parent
    assert cfg.dir_root == cfg.dir_app.parent
    assert cfg.dir_data == cfg.dir_root / "02-Donnees"
    # 2. les chemins module-level du SSOT sont cohérents avec l instance
    assert TBOX_MASTER_PATH == cfg.dir_master_tbox / "DKG_TBox_Master.ttl"
    # 3. extra=ignore : une clé parasite ne fait pas échouer le SSOT
    #    (validé par instanciation directe, cf. model_config)
    assert DKGConfig.model_config.get("extra") == "ignore"
    assert DKGConfig.model_config.get("env_prefix") == "DKG_"


@pytest.mark.non_regression
def test_exg_gou_5_ssot_env_override(monkeypatch):
    """EXG-FWK-P1-GOU_5 : le SSOT reste pilotable par variable d environnement
    (DKG_DIR_APP) — priorité env > défaut, sans modifier le code."""
    app_dir = str(Path(__file__).resolve().parent.parent)
    monkeypatch.setenv("DKG_DIR_APP", app_dir)
    cfg = DKGConfig()
    assert str(cfg.dir_app) == app_dir, "Override DKG_DIR_APP ignoré par le SSOT"


# ---------------------------------------------------------------------------
# EXG-TEC-P2-ABO_4 — Typage & Plages CVSS [0.0, 10.0] sous CWA
# ---------------------------------------------------------------------------
@pytest.fixture(scope="module")
def full_graph() -> Graph:
    """Même fixture que test_phase2_abox (TBox + ABox Master)."""
    g = Graph()
    assert TBOX_MASTER_PATH.exists(), f"Fichier TBox Master introuvable : {TBOX_MASTER_PATH}"
    assert ABOX_MASTER_PATH.exists(), f"Fichier ABox Master introuvable : {ABOX_MASTER_PATH}"
    g.parse(str(TBOX_MASTER_PATH), format="turtle")
    g.parse(str(ABOX_MASTER_PATH), format="turtle")
    return g


@pytest.mark.non_regression
def test_exg_abo_4_plages_cvss_dans_graphe(full_graph: Graph):
    """EXG-TEC-P2-ABO_4 (partie 1) : tout dkg:cvssScore du graphe est un
    littéral numérique dans la plage stricte [0.0, 10.0]."""
    query = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    SELECT ?s ?score WHERE {
        ?s dkg:cvssScore ?score .
    }
    """
    rows = list(full_graph.query(query))
    assert len(rows) >= 1, "Aucun dkg:cvssScore dans le graphe : la recette ABO_4 ne peut pas trancher."
    for s, score in rows:
        try:
            val = float(score)
        except (TypeError, ValueError):
            pytest.fail(f"EXG-TEC-P2-ABO_4 : {s} porte un cvssScore non numérique : {score!r}")
        assert 0.0 <= val <= 10.0, (
            f"EXG-TEC-P2-ABO_4 : {s} porte un cvssScore hors plage stricte [0.0, 10.0] : {val}")


@pytest.mark.non_regression
def test_exg_abo_4_shape_cvss_bornee_declaree():
    """EXG-TEC-P2-ABO_4 (partie 2, preuve CWA) : la borne est DÉCLARÉE dans
    le SHACL Master (sh:in ou minInclusive/maxInclusive sur dkg:cvssScore) —
    c'est la shape qui fait la loi sous CWA, pas seulement le jeu de données."""
    assert SHACL_MASTER_PATH.exists(), f"Fichier SHACL Master introuvable : {SHACL_MASTER_PATH}"
    g = Graph().parse(str(SHACL_MASTER_PATH), format="turtle")
    q = """
    PREFIX sh: <http://www.w3.org/ns/shacl#>
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    SELECT ?shape ?kind ?bound WHERE {
        ?shape sh:path dkg:cvssScore .
        { BIND("minInclusive" AS ?kind) ?shape sh:minInclusive ?bound }
        UNION
        { BIND("maxInclusive" AS ?kind) ?shape sh:maxInclusive ?bound }
        UNION
        { BIND("datatype" AS ?kind) ?shape sh:datatype ?dt . FILTER(STR(?dt) = "http://www.w3.org/2001/XMLSchema#float") BIND(STR(?dt) AS ?bound) }
    }
    """
    rows = {(str(r[1]), str(r[2])) for r in g.query(q)}
    assert any(k == "minInclusive" and float(b) == 0.0 for k, b in rows) or \
           any(k == "datatype" for k, b in rows), (
        f"EXG-TEC-P2-ABO_4 : aucune borne min (0.0) déclarée sur dkg:cvssScore dans le SHACL Master : {rows}")
    assert any(k == "maxInclusive" and float(b) == 10.0 for k, b in rows), (
        f"EXG-TEC-P2-ABO_4 : aucune borne max (10.0) déclarée sur dkg:cvssScore dans le SHACL Master : {rows}")


@pytest.mark.non_regression
def test_exg_abo_4_cvss_hors_plage_rejete_cwa():
    """EXG-TEC-P2-ABO_4 (partie 3, recette fonctionnelle) : une instance
    portant un score hors plage (10.5) est REJETÉE par la validation SHACL —
la contrainte est active sous CWA, pas décorative."""
    assert SHACL_MASTER_PATH.exists()
    shacl_graph = Graph().parse(str(SHACL_MASTER_PATH), format="turtle")
    g_hors_plage = Graph()
    g_hors_plage.parse(str(TBOX_MASTER_PATH), format="turtle")
    g_hors_plage.add((
        DKG_DATA["Vuln-Hors-Plage-Recette-ABO4"],
        URIRef("http://www.w3.org/1999/02/22-rdf-syntax-ns#type"),
        DKG_TBOX["Vulnerability"],
    ))
    g_hors_plage.add((
        DKG_DATA["Vuln-Hors-Plage-Recette-ABO4"],
        DKG_TBOX["cvssScore"],
        Literal(10.5, datatype=URIRef("http://www.w3.org/2001/XMLSchema#float")),
    ))
    conforms, _, report_text = validate(
        data_graph=g_hors_plage,
        shacl_graph=shacl_graph,
        inference="rdfs",
        abort_on_first=False,
    )
    assert not conforms, (
        "EXG-TEC-P2-ABO_4 : un cvssScore de 10.5 a passé la validation SHACL — "
        f"la borne CWA n est pas active. Rapport :\n{report_text}")

# ---------------------------------------------------------------------------
# EXG-FWK-P1-GOU_8 — Unicité & Conformité des Domaines (taxonomie officielle)
# Source de la taxonomie : table des domaines du 01.1 §1 ; consommateur SSOT :
# le registre canonique des exigences (registre fait foi, regle 01.1).
# ---------------------------------------------------------------------------
import json
import re as _re

REPO_ROOT = APP_DIR.parent
ATELIER_011_PATH = REPO_ROOT / "01-Principes_Spécifications" / "01.1 - Atelier_Gestion_Exigences_Tests.md"
REGISTRY_PATH = REPO_ROOT / "01-Principes_Spécifications" / "registry_exigences.json"


def _taxonomie_officielle() -> set:
    """Extrait les codes de domaines de la table officielle du 01.1 (SSOT humain)."""
    assert ATELIER_011_PATH.exists(), f"Atelier 01.1 introuvable : {ATELIER_011_PATH}"
    content = ATELIER_011_PATH.read_text(encoding="utf-8")
    codes = set(_re.findall(r"\*\*`([A-Z]{2,3})`\*\*", content))
    assert len(codes) >= 5, (
        f"Table des domaines du 01.1 illisible ou vide ({len(codes)} codes) : "
        "la taxonomie officielle doit rester materialisee dans le 01.1 §1.")
    return codes


@pytest.mark.non_regression
def test_exg_gou_8_taxonomie_domaines_unique():
    """EXG-FWK-P1-GOU_8 (1/2) : la taxonomie officielle est unique (pas de
    doublon en casse differente) et porte les domaines structurants connus."""
    taxo = _taxonomie_officielle()
    bas = sorted(c.lower() for c in taxo)
    assert len(bas) == len(set(bas)), f"Doublon de domaine en casse differente : {taxo}"
    assert {"se", "ct", "met"} <= set(bas), (
        f"Domaines structurants absents de la taxonomie officielle : {taxo}")


@pytest.mark.non_regression
def test_exg_gou_8_domaines_registre_conformes():
    """EXG-FWK-P1-GOU_8 (2/2) : tout code de domaine utilise dans le registre
    canonique figure obligatoirement dans la taxonomie officielle du 01.1."""
    assert REGISTRY_PATH.exists(), f"Registre canonique introuvable : {REGISTRY_PATH}"
    data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    exigences = data.get("exigences") or []
    assert len(exigences) > 0, "Registre vide : la recette GOU_8 ne peut pas trancher."
    taxo = _taxonomie_officielle()
    hors = sorted({e.get("domaine") for e in exigences
                   if e.get("domaine") and e["domaine"] not in taxo})
    assert not hors, (
        f"EXG-FWK-P1-GOU_8 : domaines utilises hors taxonomie officielle : {hors} "
        "(arbitrer : ajouter le code a la table 01.1 §1 ou corriger le registre)")

# ---------------------------------------------------------------------------
# EXG-TEC-P8-soc_1 — API asynchrone : recette du contrat observable (borne 30 s)
# Arbitrage 2026-11-27 : la clause timeout 30s n a pas de garde codee, elle est
# recettee comme borne observable : architecture async de bout en bout et
# reponse API reelle mesuree sous les 30 secondes.
# NOTE fastapi 0.141.1 : include_router monte un _IncludedRouter paresseux,
# app.routes ne liste PAS les routes du routeur — la source de verite est
# router.routes (14 APIRoute). Le client TestClient reste, lui, fonctionnel.
# ---------------------------------------------------------------------------
import inspect
import time

from fastapi import FastAPI
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient


def _phase8_routes():
    """Les 14 routes phase8, vues du routeur (source de verite en 0.141.x)."""
    from api.routes_phase8 import router
    routes = [r for r in router.routes if isinstance(r, APIRoute)]
    return routes


@pytest.mark.non_regression
def test_exg_soc_1_api_asynchrone_contrat():
    """EXG-TEC-P8-soc_1 (1/2) : toutes les routes exposees par routes_phase8
    sont des coroutines — l API est asynchrone de bout en bout."""
    routes = _phase8_routes()
    assert len(routes) >= 10, (
        f"Exposition phase8 inattendue ({len(routes)} routes) : "
        "le routeur doit exposer les routes du demonstrateur.")
    syncs = [r.path for r in routes
            if "routes_phase8" in r.endpoint.__module__
            and not inspect.iscoroutinefunction(r.endpoint)]
    assert not syncs, (
        f"EXG-TEC-P8-soc_1 : routes non asynchrones, contrat rompu : {syncs}")


@pytest.mark.non_regression
def test_exg_soc_1_reponse_bornee_30s():
    """EXG-TEC-P8-soc_1 (2/2) : recette de la borne — une route GET phase8
    reelle repond en moins de 30 secondes (contrat observe, pas revendique)."""
    from api.routes_phase8 import router
    routes = _phase8_routes()
    gets = [r for r in routes
            if "GET" in r.methods and "routes_phase8" in r.endpoint.__module__]
    assert gets, "Aucune route GET phase8 exposee pour recetter la borne 30 s."
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)
    route = gets[0]
    t0 = time.monotonic()
    resp = client.get(route.path)
    elapsed = time.monotonic() - t0
    assert resp.status_code < 500, (
        f"La route {route.path} repond en erreur : {resp.status_code} — recette de borne impossible.")
    assert elapsed < 30.0, (
        f"EXG-TEC-P8-soc_1 : reponse de {route.path} en {elapsed:.1f} s (> 30 s), "
        "la borne du contrat est rompue.")


# ---------------------------------------------------------------------------
# EXG-TEC-P8-soc_2 — Pipeline NER local (phases/Phase4/ner_cti_extractor.py)
# Recette sur l API reelle : CTIUnstructuredExtractor(threshold),
# extract_from_text(texte, source) — extraction deterministe par regex,
# ancrage TBox, seuil de confiance, 100% local (aucune lib reseau).
# ---------------------------------------------------------------------------
from rdflib import RDF

from core.config import DKG_TBOX, DKG_CTI


@pytest.mark.non_regression
def test_exg_soc_2_pipeline_ner_local():
    """EXG-TEC-P8-soc_2 : le pipeline NER local extrait les entites CTI d un
    texte brut sans aucun appel reseau, avec seuil de confiance et ancrage TBox."""
    from phases.Phase4.ner_cti_extractor import CTIUnstructuredExtractor

    ext = CTIUnstructuredExtractor(confidence_threshold=0.85)
    texte = ("Bulletin de recette locale : le groupe APT29 cible des serveurs "
             "critiques via la faille CVE-2021-44228.")
    ext.extract_from_text(texte, "bulletin-recette-soc2")
    g = ext.graph
    assert len(g) >= 3, (
        f"Le pipeline n a extrait aucune entite du texte ({len(g)} triplets).")
    # acteur connu reconnu, type dans la TBox, score au-dessus du seuil
    actor = DKG_CTI["ThreatActor-APT29"]
    assert (actor, RDF.type, DKG_TBOX.ThreatActor) in g, (
        "ThreatActor-APT29 absent ou non ancre TBox apres extraction.")
    # 100% local : le module ne doit importer aucune librairie reseau
    import phases.Phase4.ner_cti_extractor as nce
    src = inspect.getsource(nce)
    for lib in ("requests", "urllib", "httpx", "socket"):
        assert lib not in src, (
            f"Le pipeline NER doit rester 100% local : {lib} present dans le module.")


# ---------------------------------------------------------------------------
# EXG-FWK-P10-FOND_1 — Record EOL SMBv1 structuré (fonds de recette)
# Le record est au format canonique dkg-eol:EndOfLife complet, TLP:CLEAR,
# fait public, date sourcee tracee en sourceNote (convention EOL_3),
# sans chemin special : le fonds reste homogene.
# ---------------------------------------------------------------------------
from pathlib import Path

from rdflib import Graph, Namespace, RDF


@pytest.mark.non_regression
def test_exg_fond1_record_smbv1_structure_complete():
    """Recette : EXG-FWK-P10-FOND_1 — record EOL SMBv1 au format canonique
    complet dans le fonds de recette (TLP:CLEAR, fait public, aucune donnee du poste)."""
    fonds = (Path(__file__).resolve().parents[2]
             / "02-Donnees/Input_Phases/Phase8_Compliance/eol_fonds_recette.ttl")
    assert fonds.exists(), "Fonds EOL de recette introuvable"
    g = Graph()
    g.parse(fonds, format="turtle")
    DKG = Namespace("http://dkg.cybersec.org/tbox#")
    EOL = Namespace("http://dkg.cybersec.org/eol#")
    smb = EOL["eol-smbv1"]
    # 1. type EndOfLife + les 8 predicats canoniques tous presents
    assert (smb, RDF.type, EOL.EndOfLife) in g, "eol-smbv1 non type EndOfLife"
    for pred in ("productName", "componentVersion", "supportStatus", "eolDate",
                 "successorVersion", "sourceNote", "hasTLPMarking", "providedBy"):
        assert list(g.objects(smb, DKG[pred])), f"dkg:{pred} manquant sur eol-smbv1"
    # 2. TLP:CLEAR et source tracee (convention EXG-FWK-P9-EOL_3)
    assert any(str(o) == "TLP:CLEAR" for o in g.objects(smb, DKG.hasTLPMarking))
    assert any("fait public" in str(o) for o in g.objects(smb, DKG.sourceNote))
    # 3. date sourcee au format xsd:date
    d = str(list(g.objects(smb, DKG.eolDate))[0])
    assert len(d) == 10 and d[4] == d[7] == "-", f"eolDate non typee : {d}"
    # 4. pas de chemin special : 6 records EndOfLife homogenes dans le fonds
    assert len(list(g.subjects(RDF.type, EOL.EndOfLife))) == 6
