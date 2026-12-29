#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
test_phase3_cti_validation.py
Tests automatisés Pytest pour la Phase 3 (CTI Externe & Ingestion Cross-TLP).
Vérifie la cohérence RDF, les connexions RBox et la conformité SHACL sur l'assemblage TBox + ABox RED + ABox CTI.
"""

import sys
from pathlib import Path
import pytest
from pyshacl import validate
from rdflib import Graph, RDF, XSD

# Ré-ancrage SSOT 5S2 (27/12/2026) : l'amorçage de sys.path vers 03-Application/
# est porté par le conftest racine ; ce module ne calcule plus de chemin par
# __file__. Couvre EXG-FWK-P1-GOU_5 (SSOT) et EXG-FWK-P11-REF_1 (D-6).

from core.config import (
    TBOX_REF_SOCLE_PATH,
    SHACL_REF_SOCLE_PATH,
    ABOX_P2_CYBERCHAIN_PATH,
    ABOX_EXT_CTI_PATH,
    DKG_TBOX,
    DKG_DATA,
    DKG_CTI
)


@pytest.fixture(scope="module")
def combined_graph():
    """
    Fixture Pytest qui rassemble l'ensemble des graphes du projet :
    - TBox Master (TLP:AMBER)
    - ABox Interne (TLP:RED)
    - ABox CTI Externe (TLP:CLEAR)
    """
    g = Graph()
    
    # 1. Chargement TBox
    assert TBOX_REF_SOCLE_PATH.exists(), f"Fichier TBox introuvable : {TBOX_REF_SOCLE_PATH}"
    g.parse(str(TBOX_REF_SOCLE_PATH), format="turtle")
    
    # 2. Chargement ABox RED (Cartographie interne)
    assert ABOX_P2_CYBERCHAIN_PATH.exists(), f"Fichier ABox RED introuvable : {ABOX_P2_CYBERCHAIN_PATH}"
    g.parse(str(ABOX_P2_CYBERCHAIN_PATH), format="turtle")
    
    # 3. Chargement ABox CLEAR (CTI Externe)
    assert ABOX_EXT_CTI_PATH.exists(), f"Fichier ABox CTI introuvable : {ABOX_EXT_CTI_PATH}"
    g.parse(str(ABOX_EXT_CTI_PATH), format="turtle")
    
    return g


@pytest.mark.non_regression
def test_cti_entities_exist(combined_graph):
    """
    Exigence: EXG-FWK-P3-CTI_1
    Vérifie la présence et le typage des entités CTI de référence dans le graphe combiné.
    """
    # Test dynamique sur les vulnérabilités CTI injectées
    vulnerabilities = list(combined_graph.subjects(RDF.type, DKG_TBOX.Vulnerability))
    weaknesses = list(combined_graph.subjects(RDF.type, DKG_TBOX.Weakness))
    threat_patterns = list(combined_graph.subjects(RDF.type, DKG_TBOX.ThreatPattern))

    assert len(vulnerabilities) > 0, "Aucune instance de dkg:Vulnerability trouvée dans l'ABox CTI."
    assert len(weaknesses) > 0, "Aucune instance de dkg:Weakness trouvée dans l'ABox CTI."
    assert len(threat_patterns) > 0, "Aucune instance de dkg:ThreatPattern trouvée dans l'ABox CTI."


@pytest.mark.non_regression
def test_cti_multi_hop_chain(combined_graph):
    """
    Exigence: EXG-MET-P5-CTI_1
    Vérifie la validité de la chaîne RBox CTI :
    dkg:Vulnerability -> dkg:exploitsWeakness -> dkg:Weakness -> dkg:hasThreatPattern -> dkg:ThreatPattern
    """
    query = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    
    SELECT ?cve ?cwe ?capec WHERE {
        ?cve a dkg:Vulnerability ;
             dkg:hasWeakness ?cwe .
        ?cwe a dkg:Weakness ;
             dkg:hasThreatPattern ?capec .
        ?capec a dkg:ThreatPattern .
    }
    """
    results = list(combined_graph.query(query))
    assert len(results) > 0, "La chaîne RBox CTI (CVE -> dkg:exploitsWeakness -> CWE -> CAPEC) est absente ou mal formée."


@pytest.mark.non_regression
def test_cross_tlp_chain_link(combined_graph):
    """
    Exigence: EXG-FWK-P3-CTI_3
    Vérifie le raccordement fonctionnel Cross-TLP (ABox RED -> ABox CLEAR) :
    dkg:SoftwareComponent (TLP:RED) -> dkg:hasVulnerability -> dkg:Vulnerability (TLP:CLEAR)
    """
    query = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    
    SELECT ?comp ?cve ?score WHERE {
        ?comp a dkg:SoftwareComponent ;
              dkg:hasVulnerability ?cve .
        ?cve a dkg:Vulnerability .
        OPTIONAL { ?cve dkg:cvssScore ?score . }
    }
    """
    results = list(combined_graph.query(query))
    assert len(results) > 0, "Aucun composant de l'ABox RED n'est raccordé à une vulnérabilité CTI CLEAR."


@pytest.mark.non_regression
def test_shacl_conformance_phase3(combined_graph):
    """
    Exigence: EXG-FWK-P3-CTI_1
    Vérifie la conformité SHACL intégrale du graphe d'union vis-à-vis des contraintes SHACL Master.
    """
    assert SHACL_REF_SOCLE_PATH.exists(), f"Fichier SHACL introuvable : {SHACL_REF_SOCLE_PATH}"
    shacl_graph = Graph().parse(str(SHACL_REF_SOCLE_PATH), format="turtle")

    conforms, results_graph, results_text = validate(
        data_graph=combined_graph,
        shacl_graph=shacl_graph,
        inference="rdfs",
        serialize_report_graph=False
    )

    assert conforms, f"❌ Violations SHACL détectées lors du test de recette Phase 3 :\n{results_text}"


if __name__ == "__main__":
    pytest.main(["-v", __file__])
