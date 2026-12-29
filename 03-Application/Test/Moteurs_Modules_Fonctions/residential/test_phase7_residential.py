# Exécute EXG-MET-P7-01, EXG-MET-P7-02, EXG-MET-P7-03, EXG-TEC-P07-MI_2
"""
03-Application/Test/Moteurs_Modules_Fonctions/residential/test_phase7_residential.py
Preuves hors ligne de l'environnement résidentiel et de ses micro-agents.
"""

import json

import pytest
from pydantic import ValidationError
from rdflib import Graph, Literal, RDF, URIRef

from core.config import DKG_DATA, INPUT_RESIDENTIAL_JSON_PATH
import phases.Phase7.external_cti_agent as external_cti_agent
import phases.Phase7.residential_agent as residential_agent
from phases.Phase7.correlation_agent import CorrelationAgent
from phases.Phase7.external_cti_agent import CTIEntry, ExternalCTIAgent
from phases.Phase7.home_soc_orchestrator import AdvisorAgent
from phases.Phase7.residential_models import ResidentialFamilyEnvironment


EXPECTED_ASSET_IDS = {
    "asset_win10_01",
    "asset_fedora_01",
    "asset_cam_01",
    "asset_tablet_01",
    "asset_thermostat_01",
}


def _load_raw_inventory() -> dict:
    return json.loads(INPUT_RESIDENTIAL_JSON_PATH.read_text(encoding="utf-8"))


def _load_environment() -> ResidentialFamilyEnvironment:
    return ResidentialFamilyEnvironment(**_load_raw_inventory())


def _plex_cti(cve_id: str = "CVE-2024-0001") -> CTIEntry:
    return CTIEntry(
        cve_id=cve_id,
        severity="CRITICAL",
        cvss_score=9.8,
        affected_product="Plex Media Server",
        description="Vulnérabilité CISA KEV de recette hors ligne.",
        is_cisa_kev=True,
        source_type="Structured-Live",
        target_tlp="TLP:CLEAR",
    )


@pytest.mark.non_regression
def test_local_inventory_loading():
    """
    Exigence: EXG-MET-P7-01
    Vérifie l'ingestion et la validation Pydantic V2 des cinq actifs du foyer.
    """
    env = _load_environment()

    assert len(env.assets) == 5
    assert {asset.host_id for asset in env.assets} == EXPECTED_ASSET_IDS
    assert all(asset.os and asset.ip_address for asset in env.assets)
    assert env.network_environment.gateway_name == "Box_FAI_Livebox"

    with pytest.raises(ValidationError):
        env.assets[0].host_id = "modification_interdite"

    invalid = _load_raw_inventory()
    del invalid["household_assets"][0]["asset_id"]
    with pytest.raises(ValidationError):
        ResidentialFamilyEnvironment(**invalid)


@pytest.mark.non_regression
def test_family_inventory_loading(tmp_path, monkeypatch):
    """
    Exigence: EXG-MET-P7-02
    Vérifie par SPARQL les services exposés couplés aux flux TLP:CLEAR.
    """
    cti = _plex_cti()
    red_path = tmp_path / "red" / "residential.ttl"
    md_path = tmp_path / "red" / "residential.md"
    monkeypatch.setattr(
        residential_agent.ExternalCTIAgent,
        "fetch_all_cti",
        lambda self: [cti],
    )
    monkeypatch.setattr(residential_agent, "ABOX_INT_FONC_01_PATH", red_path)
    monkeypatch.setattr(residential_agent, "ABOX_INT_FONC_01_MD_PATH", md_path)

    output_path = residential_agent.run_residential_pipeline()
    assert output_path == red_path
    assert md_path.exists()

    cve_ref = URIRef(DKG_DATA[cti.cve_id])
    clear_marking = URIRef(DKG_DATA["TLP-CLEAR"])
    clear_graph = Graph()
    clear_graph.add((cve_ref, RDF.type, URIRef(DKG_DATA.Vulnerability)))
    clear_graph.add(
        (cve_ref, URIRef(DKG_DATA.affectedProduct), Literal(cti.affected_product))
    )
    clear_graph.add((cve_ref, URIRef(DKG_DATA.hasTLPMarking), clear_marking))
    clear_graph.add((clear_marking, RDF.type, URIRef(DKG_DATA.TLPMarking)))
    clear_path = tmp_path / "clear" / "cti.ttl"
    clear_path.parent.mkdir(parents=True, exist_ok=True)
    clear_graph.serialize(destination=str(clear_path), format="turtle")

    red_graph = Graph().parse(str(red_path), format="turtle")
    assert (cve_ref, URIRef(DKG_DATA.hasTLPMarking), clear_marking) not in red_graph

    combined = Graph()
    combined.parse(str(red_path), format="turtle")
    combined.parse(str(clear_path), format="turtle")
    rows = list(
        combined.query(
            f"""
            PREFIX dkg: <{DKG_DATA}>
            SELECT ?asset ?serviceName ?cve WHERE {{
              ?snapshot dkg:hasTLP "TLP:RED" ;
                        dkg:hasSecurityRisk ?risk .
              ?risk dkg:riskAsset ?asset ;
                    dkg:riskService ?riskServiceName ;
                    dkg:hasVulnerability ?cve ;
                    dkg:sourceTLP "TLP:CLEAR" .
              ?asset dkg:runsService ?service ;
                     dkg:hasTLPMarking dkg:TLP-RED .
              ?service dkg:serviceName ?serviceName .
              ?cve dkg:hasTLPMarking dkg:TLP-CLEAR .
              FILTER(STR(?riskServiceName) = STR(?serviceName))
              FILTER(LCASE(STR(?serviceName)) = "plex media server")
            }}
            """
        )
    )

    assert len(rows) == 1
    assert str(rows[0][0]).endswith("asset_fedora_01")
    assert str(rows[0][1]) == "Plex Media Server"
    assert str(rows[0][2]) == str(cve_ref)


@pytest.mark.non_regression
def test_external_cti_feed(tmp_path, monkeypatch):
    """
    Exigence: EXG-TEC-P07-MI_2
    Vérifie l'isolation TLP:CLEAR et la relecture dynamique des sources JSON.
    """
    clear_dir = tmp_path / "clear"
    clear_dir.mkdir()
    config_path = clear_dir / "external_sources_config.json"
    catalog_path = clear_dir / "external_sources_catalog.json"
    red_dir = tmp_path / "red"
    red_dir.mkdir()
    red_secret = red_dir / "input_residential_family_env.json"
    red_secret.write_text('{"secret": "ne-doit-pas-etre-lu"}', encoding="utf-8")

    def write_config(endpoint: str, target_tlp: str = "TLP:CLEAR") -> None:
        config_path.write_text(
            json.dumps(
                {
                    "sources": [
                        {
                            "source_id": "cisa_kev",
                            "name": "CISA KEV de recette",
                            "type": "Structured",
                            "endpoint_url": endpoint,
                            "timeout_seconds": 3,
                            "enabled": True,
                            "target_tlp": target_tlp,
                        }
                    ]
                }
            ),
            encoding="utf-8",
        )

    catalog_data = {
        "sources": [
            {
                "source_id": "src_nvd_vulnerabilities",
                "name": "Catalogue initial",
                "type": "structured",
                "target_tlp": "TLP:CLEAR",
            }
        ]
    }
    catalog_path.write_text(json.dumps(catalog_data), encoding="utf-8")
    write_config("https://clear.example/one.json")

    calls = []

    class FakeResponse:
        status_code = 200

        def __init__(self, cve_id):
            self.cve_id = cve_id

        def json(self):
            return {
                "vulnerabilities": [
                    {
                        "cveID": self.cve_id,
                        "product": "Plex Media Server",
                        "shortDescription": "Flux simulé hors ligne",
                    }
                ]
            }

    def fake_get(url, timeout):
        calls.append((url, timeout))
        cve_id = "CVE-2024-0001" if url.endswith("one.json") else "CVE-2024-0002"
        return FakeResponse(cve_id)

    monkeypatch.setattr(external_cti_agent.requests, "get", fake_get)
    agent = ExternalCTIAgent(config_path=config_path, catalog_path=catalog_path)

    first_entries = agent.fetch_all_cti()
    assert [entry.cve_id for entry in first_entries] == ["CVE-2024-0001"]
    assert calls[-1] == ("https://clear.example/one.json", 3)

    write_config("https://clear.example/two.json")
    second_entries = agent.fetch_all_cti()
    assert [entry.cve_id for entry in second_entries] == ["CVE-2024-0002"]
    assert calls[-1] == ("https://clear.example/two.json", 3)

    catalog_data["sources"][0]["name"] = "Catalogue relu dynamiquement"
    catalog_path.write_text(json.dumps(catalog_data), encoding="utf-8")
    assert agent.load_catalog_sources()[0]["name"] == "Catalogue relu dynamiquement"

    write_config("https://clear.example/two.json", target_tlp="TLP:RED")
    with pytest.raises(ValueError, match="TLP:CLEAR"):
        agent.fetch_all_cti()
    assert len(calls) == 2

    write_config("https://clear.example/two.json")
    catalog_data["sources"][0]["target_tlp"] = "TLP:RED"
    catalog_path.write_text(json.dumps(catalog_data), encoding="utf-8")
    with pytest.raises(ValueError, match="TLP:CLEAR"):
        agent.fetch_all_cti()
    assert len(calls) == 2

    assert red_secret.read_text(encoding="utf-8") == '{"secret": "ne-doit-pas-etre-lu"}'
    assert list(red_dir.iterdir()) == [red_secret]


@pytest.mark.non_regression
def test_advisor_agent_risk_evaluation(tmp_path):
    """
    Exigence: EXG-MET-P7-03
    Vérifie le rapport Markdown et l'API Python d'arbitrage pré-installation.
    """
    env = _load_environment()
    asset = next(item for item in env.assets if item.host_id == "asset_fedora_01")
    cti = _plex_cti()
    advisor = AdvisorAgent(env.assets, [cti])

    reports = advisor.evaluate_risks()
    fedora_report = next(report for report in reports if report["asset_name"] == asset.name)
    assert fedora_report["risk_level"] == "CRITIQUE (BLOQUÉ)"
    assert fedora_report["matched_threats"][0]["cve"] == cti.cve_id

    trusted_repository = "https://packages.example/plex"
    blocked = advisor.evaluate_preinstallation(
        asset=asset,
        software="Plex Media Server",
        repository_url=trusted_repository,
        patch_level="current",
        trusted_repositories={trusted_repository},
        safer_alternative="Jellyfin",
    )
    assert blocked["verdict"] == "BLOQUER"
    assert blocked["cve_ids"] == [cti.cve_id]
    assert blocked["safer_alternative"] == "Jellyfin"

    allowed = advisor.evaluate_preinstallation(
        asset=asset,
        software="Jellyfin",
        repository_url=trusted_repository,
        patch_level="current",
        trusted_repositories={trusted_repository},
    )
    assert allowed["verdict"] == "AUTORISER"

    suggested = advisor.evaluate_preinstallation(
        asset=asset,
        software="Jellyfin",
        repository_url=trusted_repository,
        patch_level="current",
        trusted_repositories={trusted_repository},
        safer_alternative="Jellyfin sur un actif durci",
    )
    assert suggested["verdict"] == "SUGGÉRER"

    unknown_patch = advisor.evaluate_preinstallation(
        asset=asset,
        software="Jellyfin",
        repository_url=trusted_repository,
        patch_level="non renseigné",
        trusted_repositories={trusted_repository},
    )
    assert unknown_patch["verdict"] == "BLOQUER"

    untrusted_repository = advisor.evaluate_preinstallation(
        asset=asset,
        software="Jellyfin",
        repository_url="https://invalid.example/package",
        patch_level="current",
        trusted_repositories={trusted_repository},
    )
    assert untrusted_repository["verdict"] == "BLOQUER"

    risks = CorrelationAgent().analyze_risks(env, [cti])
    md_path = tmp_path / "rapport_residentiel.md"
    residential_agent.generate_markdown_report(
        env,
        risks,
        md_path,
        preinstallation=blocked,
    )
    report = md_path.read_text(encoding="utf-8")

    assert "Inventaire des Actifs Foyer (5 équipements)" in report
    assert cti.cve_id in report
    assert "- **Verdict :** `BLOQUER`" in report
    assert "Jellyfin" in report
    assert "## 5. Topologie & Vecteurs de Risque" in report
    assert "```mermaid" in report
