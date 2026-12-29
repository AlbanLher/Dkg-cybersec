#!/usr/bin/env python3
"""
test_phase2_abox.py
Suite de tests d'intégration, d'intégrité référentielle et de recette SHACL (Phase 2).
Aligné sur les spécifications SPEC-SOCLE, SPEC-TECH et SPEC-METIER.
Respect strict de la règle SSOT : uniquement des constantes issues de config.py.
"""

import sys
from pathlib import Path
import pytest
from rdflib import Graph
from pyshacl import validate

# Ré-ancrage SSOT 5S2 (27/12/2026) : l'amorçage de sys.path vers 03-Application/
# est porté par le conftest racine ; ce module ne calcule plus de chemin par
# __file__. Couvre EXG-FWK-P1-GOU_5 (SSOT) et EXG-FWK-P11-REF_1 (D-6).

# Import exclusif des constantes déclarées dans config.py
from core.config import (
    TBOX_REF_SOCLE_PATH,
    SHACL_REF_SOCLE_PATH,
    ABOX_P2_CYBERCHAIN_PATH,
    DKG_TBOX,
    DKG_DATA,
    DIR_COFFRE_ABOX_INT,
)


@pytest.fixture(scope="module")
def full_graph() -> Graph:
    """Charge l'ensemble TBox + ABox dans un graphe RDF global pour les tests d'intégration."""
    g = Graph()
    assert TBOX_REF_SOCLE_PATH.exists(), f"Fichier TBox Master introuvable : {TBOX_REF_SOCLE_PATH}"
    assert ABOX_P2_CYBERCHAIN_PATH.exists(), f"Fichier ABox Master introuvable : {ABOX_P2_CYBERCHAIN_PATH}"
    
    g.parse(str(TBOX_REF_SOCLE_PATH), format="turtle")
    g.parse(str(ABOX_P2_CYBERCHAIN_PATH), format="turtle")
    return g


@pytest.mark.non_regression
def test_exg_uc_abox_tlp_marking(full_graph: Graph):
    """EXG-MET-P2-CAR_1 :   Vérifie l'application et la présence explicite du marquage TLP:RED sur les actifs (SPEC-METIER)."""
    query = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    PREFIX data: <http://dkg.cybersec.org/data#>

    SELECT ?tlp WHERE {
        ?asset a dkg:Asset ;
               dkg:hasTLPMarking ?tlp .
        ?tlp a dkg:TLPMarking .
    }
    """
    res = [str(row[0]) for row in full_graph.query(query)]
    expected_tlp_red = str(DKG_DATA["TLP-RED"])
    assert expected_tlp_red in res, f"Marquage TLP:RED introuvable sur les actifs. Trouvé: {res}"


@pytest.mark.non_regression
def test_exg_uc_abox_01_namespace_integrity(full_graph: Graph):
    """
    Exigence: EXG-TEC-P2-ABO_1 - Vérifie l'intégrité de l'espace de noms des instances ABox.
    """
    query = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    SELECT ?s WHERE {
        ?s a ?type .
        FILTER(STRSTARTS(STR(?type), "http://dkg.cybersec.org/tbox#"))
        FILTER(!STRSTARTS(STR(?s), "http://dkg.cybersec.org/data#"))
    }
    """
    res = list(full_graph.query(query))
    assert len(res) == 0, f"Instances hors namespace dkg-data détectées : {[row[0] for row in res]}"


@pytest.mark.non_regression
def test_exg_uc_abox_03_cyber_chain_completeness(full_graph):
    """EXG-TEC-P2-ABO_3 : la chaîne cyber Asset → SoftwareComponent
    → Vulnerability (CVE) → Weakness (CWE) → ThreatPattern (CAPEC)
    est complète et traversables en SPARQL.

    Le maillon CVE→CWE utilise le prédicat normé dkg:hasWeakness
    (TBox de référence §25). Les CVE RED et les CVE CTI étant des IRI
    distinctes non fusionnées, la traversée s'appuie sur trois ponts :
    direct, skos:exactMatch, ou rapprochement par littéral cveId.
    """
    query = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    PREFIX dkg-data: <http://dkg.cybersec.org/data#>
    PREFIX dkg-cti: <http://dkg.cybersec.org/cti#>
    PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

    SELECT ?asset ?comp ?cve ?cwe ?capec WHERE {
        ?asset a dkg:Asset ; dkg:hasInstalledComponent ?comp .
        ?comp a dkg:SoftwareComponent ; dkg:hasVulnerability ?cve .
        ?cve a dkg:Vulnerability .
        { ?cve dkg:hasWeakness ?cwe }
        UNION
        { ?cve skos:exactMatch ?cve_cti . ?cve_cti dkg:hasWeakness ?cwe }
        UNION
        { ?cve dkg:cveId ?id . ?cve_cti dkg:cveId ?id . ?cve_cti dkg:hasWeakness ?cwe }
        ?cwe a dkg:Weakness ; dkg:hasThreatPattern ?capec .
        ?capec a dkg:ThreatPattern .
    }
    """
    rows = list(full_graph.query(query))
    assert len(rows) >= 1, (
        "Aucune chaîne cyber complète Asset→Comp→CVE→CWE→CAPEC trouvée. "
        "Vérifier les maillons avec diag_chain.py (§49.10) : le premier "
        "compteur à 0 localise la rupture."
    )

@pytest.mark.non_regression
def test_exg_fwk_02_01_referential_integrity(full_graph: Graph):
    """EXG-FWK-02-01  /  EXG-FWK-P2-ABO_1   : Intégrité référentielle globale (0 instance ou ressource orpheline non typée)."""
    query = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    SELECT ?s ?p ?o WHERE {
        ?s ?p ?o .
        FILTER(isURI(?o))
        FILTER(STRSTARTS(STR(?o), "http://dkg.cybersec.org/data#"))
        FILTER NOT EXISTS { ?o a ?type }
    }
    """
    res = list(full_graph.query(query))
    assert len(res) == 0, f"URIs d'instances orphelines non déclarées dans dkg-data : {res}"


@pytest.mark.non_regression
def test_exg_qual_02_03_shacl_validation(full_graph: Graph):
    """EXG-QUAL-02 / EXG-QUAL-03  /   EXG-FWK-P2-ABO_2 / EXG-FWK-P1-T-R_7    : Validation SHACL sous CWA (0 violation tolérée)."""
    assert SHACL_REF_SOCLE_PATH.exists(), f"Fichier SHACL Master introuvable : {SHACL_REF_SOCLE_PATH}"
    shacl_graph = Graph().parse(str(SHACL_REF_SOCLE_PATH), format="turtle")
    
    conforms, report_graph, report_text = validate(
        data_graph=full_graph,
        shacl_graph=shacl_graph,
        inference="rdfs",
        abort_on_first=False,
        meta_shacl=False,
    )
    
    assert conforms, f"Violations SHACL détectées lors de la recette ABox Phase 2 :\n{report_text}"


def test_exg_org_02_phase2_figeage_par_tag_master_vivant():
    """EXG-FWK-P2-ABO_1 (doctrine P9, registre v2.3) : le figeage des
    livrables P2 est porté par le TAG git phase2-v1 — l historique EST le
    snapshot, le rejeu se fait par checkout du tag. L ancien test de parité
    binaire snapshot/master (doctrine v2.2 abrogée) est remplacé : le Master
    ABox est la référence vivante, générée en direct par le générateur
    réconcilié (commit 8f53c75), et doit rester complet et parsable."""
    import subprocess
    assert DIR_COFFRE_ABOX_INT.exists(), f"Répertoire Master ABox introuvable : {DIR_COFFRE_ABOX_INT}"
    # 1. figeage : le tag existe (git résout le repo depuis tout chemin intérieur)
    tags = subprocess.run(["git", "tag", "-l", "phase2-v1"],
                          capture_output=True, text=True,
                          cwd=str(DIR_COFFRE_ABOX_INT)).stdout.strip()
    assert tags == "phase2-v1", (f"Tag de figeage phase2-v1 absent (doctrine "
                                 f"GOU_2 v2.3) — sortie git : {tags!r}")
    # 2. Master complet et parsable : référence vivante du terrain ABox.
    assert ABOX_P2_CYBERCHAIN_PATH.exists(), f"ABox Master introuvable : {ABOX_P2_CYBERCHAIN_PATH}"
    Graph().parse(str(ABOX_P2_CYBERCHAIN_PATH), format="turtle")   # parse autonome
    md_path = ABOX_P2_CYBERCHAIN_PATH.with_suffix(".md")
    if md_path.exists():
        content = md_path.read_text(encoding="utf-8")
        assert "DKG CyberSec" in content, "Documentation MD de l ABox Master incohérente."
