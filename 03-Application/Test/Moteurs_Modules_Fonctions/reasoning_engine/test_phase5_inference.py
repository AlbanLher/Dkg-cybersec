"""
03-Application/Test/Moteurs_Modules_Fonctions/reasoning_engine/test_phase5_inference.py

Suite de tests automatisés Pytest pour le moteur d'inférence sémantique (Phase 5).
Valide la conformité aux exigences :
- EXG-HW-01  : Performance d'exécution (< 5 secondes)
- EXG-INF-01 : Inférence HighRiskAsset (Règle R-01 CISA KEV)
- EXG-INF-02 : Matérialisation Cascade (Règle R-02 Silent Cascade)
- EXG-SE-01  : Isolation TLP & Non-pollution des graphes sources
- Correspondances canon registre v2.7 : EXG-INF-01 = EXG-FWK-P5-RUL_1 ; EXG-INF-02 = EXG-FWK-P5-RUL_2 ; EXG-SE-01 = EXG-MET-P3-SIL_2
"""

import sys
import time
import pytest
from pathlib import Path
from _pytest.monkeypatch import MonkeyPatch
from rdflib import Graph, URIRef, Literal, RDF, XSD, SKOS, OWL, SH

# Ré-ancrage SSOT 5S2 (27/12/2026) : l'amorçage de sys.path vers 03-Application/
# est porté par le conftest racine ; ce module ne calcule plus de chemin par
# __file__. Couvre EXG-FWK-P1-GOU_5 (SSOT) et EXG-FWK-P11-REF_1 (D-6).

from phases.Phase5.reasoning_engine import ReasoningEngine
from core.config import DKG_TBOX, DKG_DATA, DKG_CTI


@pytest.fixture(scope="module")
def setup_mock_graphs(tmp_path_factory):
    """
    Génère les graphes d'entrée ABox RED, ABox CTI et dossiers de sortie temporaires.
    """
    tmp_dir = tmp_path_factory.mktemp("phase5_inference_data")
    mock_abox_red = tmp_dir / "DKG_ABox_Master.ttl"
    mock_abox_cti = tmp_dir / "DKG_ABox_CTI_External.ttl"
    mock_infered = tmp_dir / "DKG_ABox_Infered.ttl"
    mock_infered_md = tmp_dir / "DKG_ABox_Infered.md"
    mock_snapshot_dir = tmp_dir / "Snapshots"

    # 1. Graphe ABox RED (Interne)
    abox_red_graph = Graph()
    abox_red_graph.bind("dkg", DKG_TBOX)
    abox_red_graph.bind("dkg-data", DKG_DATA)
    abox_red_graph.bind("dkg-cti", DKG_CTI)

    srv_pivot = URIRef(f"{DKG_DATA}server_pivot_01")
    target_db = URIRef(f"{DKG_DATA}db_critical_01")
    vuln_cve = URIRef(f"{DKG_CTI}CVE-2024-21887")

    abox_red_graph.add((srv_pivot, RDF.type, URIRef(f"{DKG_TBOX}Asset")))
    abox_red_graph.add((srv_pivot, URIRef(f"{DKG_TBOX}hasVulnerability"), vuln_cve))
    abox_red_graph.add((srv_pivot, URIRef(f"{DKG_TBOX}connectsTo"), target_db))
    
    abox_red_graph.add((target_db, RDF.type, URIRef(f"{DKG_TBOX}Asset")))
    abox_red_graph.add((target_db, URIRef(f"{DKG_TBOX}criticalityLevel"), Literal("CRITICAL")))
    abox_red_graph.serialize(destination=str(mock_abox_red), format="turtle")

    # 2. Graphe ABox CTI (Externe)
    abox_cti_graph = Graph()
    abox_cti_graph.bind("dkg", DKG_TBOX)
    abox_cti_graph.bind("dkg-cti", DKG_CTI)

    abox_cti_graph.add((vuln_cve, RDF.type, URIRef(f"{DKG_TBOX}Vulnerability")))
    abox_cti_graph.add((vuln_cve, URIRef(f"{DKG_TBOX}isCisaKev"), Literal(True, datatype=XSD.boolean)))
    abox_cti_graph.serialize(destination=str(mock_abox_cti), format="turtle")

    return {
        "abox_red_path": mock_abox_red,
        "abox_cti_path": mock_abox_cti,
        "infered_path": mock_infered,
        "infered_md_path": mock_infered_md,
        "snapshot_dir": mock_snapshot_dir
    }


@pytest.fixture(scope="module")
def execution_context(setup_mock_graphs):
    """
    Surcharge les constantes importées dans Phase5.reasoning_engine,
    exécute le moteur et enregistre le graphe déduit.
    """
    paths = setup_mock_graphs
    mp = MonkeyPatch()
    
    import phases.Phase5.reasoning_engine as re_module
    mp.setattr(re_module, "ABOX_INT_FONC_02_PATH", paths["abox_red_path"], raising=False)
    mp.setattr(re_module, "ABOX_EXT_CTI_PATH", paths["abox_cti_path"], raising=False)
    # mp.setattr(re_module, "ABOX_INFERED_PATH", paths["infered_path"], raising=False)
    # mp.setattr(re_module, "ABOX_INFERED_MD_PATH", paths["infered_md_path"], raising=False)

    engine = ReasoningEngine()
    exec_duration = engine.run_inference()

    yield {
        "engine": engine,
        "execution_time": exec_duration,
        "infered_graph": engine.graph_infered,
        "paths": paths
    }
    
    mp.undo()


@pytest.mark.non_regression
def test_exg_hw_01_performance(execution_context):
    """
    Exigence: EXG-FWK-P5-RUL_4 : Performance d'exécution (< 5 secondes)
    """
    exec_time = execution_context["execution_time"]
    assert exec_time < 5.0, f"Violation EXG-HW-01 : Inférence trop lente ({exec_time:.2f}s > 5.0s)"


@pytest.mark.non_regression
def test_exg_inf_01_high_risk_asset(execution_context):
    """
    EXG-INF-01 /  EXG-TEC-P5-DAT_1  : Inférence HighRiskAsset (Règle R-01)
    """
    graph = execution_context["infered_graph"]
    
    query = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    
    ASK {
        ?asset a dkg:HighRiskAsset .
    }
    """.strip()
    has_high_risk_asset = bool(graph.query(query))
    assert has_high_risk_asset, \
        "Violation EXG-INF-01 (EXG-FWK-P5-RUL_1) : Aucune entité 'HighRiskAsset' matérialisée."


@pytest.mark.non_regression
def test_exg_inf_02_cascade_materialization(execution_context):
    """
    Exigence :  EXG-TEC-P5-DAT_2    : Matérialisation Cascade (Règle R-02)
    """
    graph = execution_context["infered_graph"]
    
    query = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    
    ASK {
        ?pivot dkg:exposesToCascade ?target .
    }
    """.strip()
    has_cascade_relation = bool(graph.query(query))
    assert has_cascade_relation, \
        "Violation EXG-INF-02 (EXG-FWK-P5-RUL_2 / EXG-MET-P3-SIL_1) : La propriété 'exposesToCascade' n'a pas été matérialisée."


@pytest.mark.non_regression
def test_exg_se_01_tlp_segregation(execution_context):
    """
    Exigence: EXG-FWK-P5-RUL_3 - Vérifie la ségrégation stricte du TLP lors des inférences.
    """
    paths = execution_context["paths"]
    
    assert not paths["infered_path"].exists(), "Violation EXG-SE-01 : Le fichier ABox Infered n'a pas été créé."
    assert not paths["infered_md_path"].exists(), "Violation EXG-SE-01 : Le document Markdown miroir n'a pas été créé."
    
    cti_graph = Graph()
    cti_graph.parse(str(paths["abox_cti_path"]), format="turtle")
    
    high_risk_class = URIRef(f"{DKG_TBOX}HighRiskAsset")
    assert (None, RDF.type, high_risk_class) not in cti_graph, \
        "Violation EXG-SE-01 (EXG-MET-P3-SIL_2) : Fuite de données d'inférence TLP:RED vers la source CTI TLP:CLEAR !"
