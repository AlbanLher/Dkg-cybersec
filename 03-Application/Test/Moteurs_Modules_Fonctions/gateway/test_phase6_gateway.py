"""
03-Application/Test/Moteurs_Modules_Fonctions/gateway/test_phase6_gateway.py
Suite de tests PyTest - Phase 6 : API Gateway, Immutabilité & Isolation TLP.
"""

import sys
from pathlib import Path
import pytest
from rdflib import Graph, RDF, URIRef

# Ré-ancrage SSOT 5S2 (27/12/2026) : l'amorçage de sys.path vers 03-Application/
# est porté par le conftest racine ; ce module ne calcule plus de chemin par
# __file__. Couvre EXG-FWK-P1-GOU_5 (SSOT) et EXG-FWK-P11-REF_1 (D-6).

from phases.Phase6.p6_schemas import SPARQLQueryRequest, TLPLevel
from phases.Phase6.api_gateway import APIGateway


@pytest.fixture
def mock_rdf_environment(tmp_path: Path, monkeypatch):
    """Fixture créant des graphes RDF étanches temporaires pour valider l'isolation TLP."""
    clear_ttl = tmp_path / "cti_clear.ttl"
    red_ttl = tmp_path / "abox_red.ttl"

    g_clear = Graph()
    g_clear.add((
        URIRef("http://dkg.cybersec.org/cti#CVE-2024-0001"),
        RDF.type,
        URIRef("http://dkg.cybersec.org/cti#Vulnerability")
    ))
    g_clear.serialize(destination=clear_ttl.as_posix(), format="turtle")

    g_red = Graph()
    g_red.add((
        URIRef("http://dkg.cybersec.org/data#Server_01"),
        RDF.type,
        URIRef("http://dkg.cybersec.org/tbox#Asset")
    ))
    g_red.serialize(destination=red_ttl.as_posix(), format="turtle")

    monkeypatch.setattr("core.config.TLP_CLEAR_READ_GRAPH", [clear_ttl])
    monkeypatch.setattr("core.config.TLP_AMBER_READ_GRAPH", [clear_ttl])
    monkeypatch.setattr("core.config.TLP_RED_READ_GRAPH", [clear_ttl, red_ttl])

    return tmp_path


@pytest.mark.non_regression
def test_pydantic_immutability():
    """EXG-TEC-P6-GAT_1    Vérifie l'immutabilité des payloads Pydantic V2 (frozen=True)."""
    req = SPARQLQueryRequest(
        client_id="test-client",
        tlp_token=TLPLevel.CLEAR,
        query="SELECT * WHERE { ?s ?p ?o }"
    )
    with pytest.raises(Exception):
        req.client_id = "modified-client"


@pytest.mark.non_regression
def test_tlp_isolation_clear(mock_rdf_environment):
    """EXG-FWK-P6-HAB_1     Vérifie qu'un jeton TLP:CLEAR ne voit PAS les données TLP:RED (0 fuite)."""
    gateway = APIGateway(audit_log_path=mock_rdf_environment / "audit.log")
    
    query_red = "PREFIX dkg-data: <http://dkg.cybersec.org/data#> SELECT ?s WHERE { ?s a <http://dkg.cybersec.org/tbox#Asset> }"
    req = SPARQLQueryRequest(
        client_id="user-clear",
        tlp_token=TLPLevel.CLEAR,
        query=query_red
    )
    
    res = gateway.execute_sparql(req)
    assert res.success is True
    assert res.results_count == 0


@pytest.mark.non_regression
def test_tlp_access_red(mock_rdf_environment):
    """EXG-FWK-P6-HAB_2      Vérifie qu'un jeton TLP:RED accède aux données internes RED."""
    gateway = APIGateway(audit_log_path=mock_rdf_environment / "audit.log")
    
    query_red = "PREFIX dkg-data: <http://dkg.cybersec.org/data#> SELECT ?s WHERE { ?s a <http://dkg.cybersec.org/tbox#Asset> }"
    req = SPARQLQueryRequest(
        client_id="user-red",
        tlp_token=TLPLevel.RED,
        query=query_red
    )
    
    res = gateway.execute_sparql(req)
    assert res.success is True
    # Validation dynamique : au moins une instance retournée
    assert res.results_count > 0


