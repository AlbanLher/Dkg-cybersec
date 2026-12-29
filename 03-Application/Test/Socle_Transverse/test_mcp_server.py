"""
03-Application/Test/Socle_Transverse/test_mcp_server.py
Tests unitaires pour le serveur MCP (Model Context Protocol) central.
Valide l'enregistrement des ressources et l'exécution standardisée des outils (Tools).
"""

import sys
import pytest

# Ré-ancrage SSOT 5S2 (27/12/2026) : racine résolue par le SSOT, plus par
# __file__. Couvre EXG-FWK-P1-GOU_5 (SSOT) et EXG-FWK-P11-REF_1 (D-6).
# Amorçage sys.path porté par le conftest racine.
from core.config import DIR_APP

sys.path.append(str(DIR_APP / "core"))
from mcp_server import DKGMCPRegistry


@pytest.mark.non_regression
def test_mcp_resources_listing():
    """
    Exigence: EXG-TEC-P8-SOC_3
    Vérifie que le registre expose bien les ressources de données (TLP:RED et CLEAR).
    """
    resources = DKGMCPRegistry.list_resources()
    assert isinstance(resources, list), "Les ressources doivent être retournées sous forme de liste."
    assert len(resources) >= 2, "Le serveur doit exposer au moins les ressources internes et externes."
    
    uris = [r["uri"] for r in resources]
    assert "dkg://assets/internal-tlp-red" in uris, "La ressource interne TLP:RED est manquante."
    assert "dkg://cti/incoming-tlp-clear" in uris, "La ressource externe TLP:CLEAR est manquante."


@pytest.mark.non_regression
def test_mcp_tools_listing():
    """
    Exigence: EXG-TEC-P8-SOC_3
    Vérifie que les outils indispensables de la Phase 8 et du simulateur sont enregistrés.
    """
    tools = DKGMCPRegistry.list_tools()
    assert isinstance(tools, list), "Les outils doivent être retournés sous forme de liste."
    
    tool_names = [t["name"] for t in tools]
    assert "run_simulation_benchmark" in tool_names, "L'outil simulateur doit être exposé."
    assert "run_frugal_filtering" in tool_names, "L'outil de filtrage frugal doit être exposé."
    assert "run_mitm_reconciliation" in tool_names, "L'outil Agent MITM doit être exposé."
    assert "run_soc_audit_pipeline" in tool_names, "L'outil d'orchestration SOC doit être exposé."


@pytest.mark.non_regression
def test_mcp_call_simulation_tool():
    """
    Exigence: EXG-TEC-P8-SOC_3
    Teste l'appel direct de l'outil de simulation via le registre MCP avec un faible volume.
    """
    arguments = {"scale_factor": 100}
    result = DKGMCPRegistry.call_tool("run_simulation_benchmark", arguments)
    
    assert isinstance(result, dict), "Le résultat de l'outil MCP doit être un dictionnaire de métadonnées."
    assert result.get("status") == "SUCCESS", "L'exécution du banc d'essai via MCP doit réussir."
    assert result.get("triple_count") > 0, "Le nombre de triplets générés doit être supérieur à 0."


@pytest.mark.non_regression
def test_mcp_unknown_tool_raises_error():
    """
    Exigence: EXG-TEC-P8-SOC_3
    Vérifie qu'un appel à un outil non enregistré lève bien une exception explicite.
    """
    with pytest.raises(ValueError, match="Outil MCP non reconnu"):
        DKGMCPRegistry.call_tool("outil_inexistant", {})
