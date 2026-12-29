# conftest.py — fixtures TBox/SHACL & marquage automatique par domaine officiel.
# Couvre EXG-FWK-P1-GOU_5 (SSOT), EXG-FWK-P1-GOU_8 (domaines) et EXG-FWK-P11-REF_1 (D-6).
# Révision 2026-11-17 : ajout mapping test_phase8_demonstrator.py (MET, officialisé),
# avertissement explicite pour fichier non mappé (règle « aucune erreur silencieuse »).
# Révision 2026-11-24 : ajout mapping test_eol_engine.py (TEC — brique C2/P9,
# EXG-FWK-P9-EOL_1/2/3 + FRG_1 + GTW_2 : moteur core, domaine Core Framework).
import sys
from pathlib import Path

import pytest
from rdflib import Graph

# Geste 5S2 « ré-ancrage SSOT » (27/12/2026, implantation corrigée le 28/12/2026)
# Couvre EXG-FWK-P1-GOU_5 (SSOT) et EXG-FWK-P11-REF_1 (D-6).
# Amorçage UNIQUE de sys.path vers 03-Application/. Le présent conftest reste à
# la racine de 03-Application/ (invariant préservé par la ventilation des tests) :
# la racine applicative est donc son propre dossier, indépendamment de la profondeur
# des fichiers de tests. Ces derniers résolvent leurs chemins par core.config.DIR_APP.
_APP_DIR = Path(__file__).resolve().parent
if not (_APP_DIR / "core" / "config.py").is_file():
    raise RuntimeError(f"conftest.py mal placé : core/config.py introuvable depuis {_APP_DIR}")
if str(_APP_DIR) not in sys.path:
    sys.path.insert(0, str(_APP_DIR))

from core.config import DIR_COFFRE_TBOX_AMBER, TBOX_REF_SOCLE_PATH, SHACL_REF_SOCLE_PATH

@pytest.fixture(scope="session")
def master_dir():
    return DIR_COFFRE_TBOX_AMBER

@pytest.fixture(scope="session")
def tbox_graph():
    g = Graph()
    assert TBOX_REF_SOCLE_PATH.exists(), f"Fichier TBox introuvable : {TBOX_REF_SOCLE_PATH}"
    g.parse(str(TBOX_REF_SOCLE_PATH), format="ttl")
    return g

@pytest.fixture(scope="session")
def shacl_graph():
    g = Graph()
    assert SHACL_REF_SOCLE_PATH.exists(), f"Fichier SHACL introuvable : {SHACL_REF_SOCLE_PATH}"
    g.parse(str(SHACL_REF_SOCLE_PATH), format="ttl")
    return g


# --- Extension : Ségrégation automatique par Domaine (Cycle en V / Spec-Driven) ---

FILE_DOMAIN_MAPPING = {
    "test_dette_gouvernance.py": "QU",          # Dette & gouvernance — arbitrage à confirmer
    "test_phase1_quality.py": "QU",             # Qualité & Conformité
    "test_phase2_abox.py": "SH",                # SHACL Shapes
    "test_phase3_cti_validation.py": "CT",      # Cyber Threat Intelligence
    "test_phase3_shacl_conformance.py": "SH",   # SHACL (ex test_shacl_conformance.py)
    "test_phase4_ner_validation.py": "TEC",     # Technique & Core Framework
    "test_phase5_inference.py": "IN",           # Inférence & Graph Analytics
    "test_phase5_mitm.py": "SE",                # Sécurité & Isolation
    "test_phase6_gateway.py": "TEC",            # Technique & Core Framework
    "test_phase7_residential.py": "HW",         # Hardware & Infrastructures
    "test_phase8_demonstrateur.py": "MET",      # Démonstrateur P8 (EXG-MET-P8-DEM_*) — domaine officialisé
    "test_phase8_confrontation.py": "MET",      # pipeline confrontation (DEM_2, RES_1)
    "test_phase8_local_volumes.py": "TEC",      # SSOT volumes (ex test_local_volumes.py)
    "test_architecture_separation.py": "AR",    # Loi de séparation brique/app (inc_1)
    "test_agent_local_host_abox.py": "HW",      # ABox scan réel (ABO_1/ABO_3/mi_1)
    "test_routes_phase8.py": "SE",              # Routes démonstrateur P8 (cio DEM_1-7)
    "test_dkg_pipeline.py": "TEC",              # Technique & Core Framework
    "test_mcp_server.py": "TEC",                # Technique & Core Framework
    "test_phase9_hitm_gateway.py": "SE",        # Passerelle HITL (ex test_hitm_gateway.py)
    "test_phase9_llm_bridge.py": "TEC",         # LLM bridge (ex test_llm_bridge.py)
    "test_phase9_eol_engine.py": "TEC",         # Moteur EOL (ex test_eol_engine.py)
    "test_phase10_reachability.py": "TEC",      # Moteur atteignabilité P10 (REQ_1, BQ6)    
    "test_phase10_exposition.py": "SH",         # TBox exposition P10 (TBX_1/2) — recettes SHACL + SPARQL
    "test_phase10_exploitability.py": "TEC",    # Moteur exploitabilité P10 (MET_1, BQ5)
    "test_phase10_linkage.py": "QU",            # Chaîne formalisation P10 (LKG_1) — Qualité & Explicabilité
    "test_phase10_formalisation.py": "QU",      # Formalisation des implicites P10 (LKG_2) — Qualité & Explicabilité
    "test_phase10_moulage.py": "TEC",            # Moulage du propositionneur P10 (LLM_1M) — Sobriété & Local-First
}

def pytest_collection_modifyitems(config, items):
    """Associe dynamiquement chaque test à son domaine officiel en fonction de son fichier source.
    Un fichier de test non répertorié déclenche un avertissement visible (jamais de domaine
    par défaut silencieux — règle « aucune erreur silencieuse » du protocole de recette)."""
    mapped_files = set()
    for item in items:
        filename = item.fspath.basename
        domain = FILE_DOMAIN_MAPPING.get(filename)
        if domain is None:
            print(f"\n⚠️  conftest: fichier de test non mappé dans FILE_DOMAIN_MAPPING : {filename} "
                  f"— marqué TEC par défaut, à corriger.")
            domain = "TEC"
        else:
            mapped_files.add(filename)
        item.add_marker(pytest.mark.domain(domain))
