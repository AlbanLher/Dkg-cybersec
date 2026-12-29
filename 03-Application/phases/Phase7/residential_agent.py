# Exécute EXG-MET-P7-01, EXG-MET-P7-02, EXG-MET-P7-03
"""
03-Application/phases/Phase7/residential_agent.py

Pipeline résidentiel : validation Pydantic V2, corrélation CTI TLP:CLEAR,
génération de l'ABox résidentielle TLP:RED et du rapport Markdown.

Rév. 2026-12-28, correctif borné 5S2 :
- utilisation de la constante SSOT existante ABOX_INT_FONC_01_MD_PATH ;
- conservation des risques locaux hors ligne et ajout des liens CTI explicites ;
- marquage TLP:RED des services et traçabilité de la source TLP:CLEAR des risques ;
- ajout optionnel de l'arbitrage de pré-installation au rapport Markdown.

Historique conservé : les imports phases.Phase7.* et l'écriture directe dans
les chemins du SSOT remplacent les anciens ancrages et promotions par copie.
Aucun déplacement ou fusion de module n'est effectué par ce correctif.
"""

import json
import sys
from pathlib import Path

from rdflib import BNode, Graph, Literal, RDF, URIRef

APP_DIR = Path(__file__).resolve().parent.parent.parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from core.config import (
    INPUT_RESIDENTIAL_JSON_PATH,
    ABOX_INT_FONC_01_PATH,
    ABOX_INT_FONC_01_MD_PATH,
    DKG_DATA,
)
from phases.Phase7.residential_models import ResidentialFamilyEnvironment
from phases.Phase7.external_cti_agent import ExternalCTIAgent
from phases.Phase7.correlation_agent import CorrelationAgent, RiskPath


def _append_preinstallation_markdown(md_content: str, preinstallation: dict) -> str:
    cve_ids = ", ".join(preinstallation.get("cve_ids", [])) or "Aucune"
    alternative = preinstallation.get("safer_alternative") or "Aucune"
    return md_content + f"""
## 4. Arbitrage de pré-installation
- **Logiciel :** `{preinstallation.get('software', 'Non renseigné')}`
- **Actif :** `{preinstallation.get('asset_id', 'Non renseigné')}`
- **Niveau de patch :** `{preinstallation.get('patch_level', 'Non renseigné')}`
- **Dépôt :** `{preinstallation.get('repository_url', 'Non renseigné')}`
- **Dépôt de confiance :** `{preinstallation.get('repository_trusted', False)}`
- **Verdict :** `{preinstallation.get('verdict', 'NON RENSEIGNÉ')}`
- **CVE associées :** {cve_ids}
- **Alternative proposée :** {alternative}
- **Recommandation :** {preinstallation.get('recommendation', 'Non renseignée')}

## 5. Topologie & Vecteurs de Risque (Diagramme Mermaid)
```mermaid
graph TD
    subgraph Box_FAI ["Passerelle Domestique"]
        WAN[Exposition WAN: Plex]
        LAN[Réseau Local LAN]
    end
"""


def generate_markdown_report(
    env_data: ResidentialFamilyEnvironment,
    risks: list[RiskPath],
    md_output_path: Path,
    preinstallation: dict | None = None,
) -> None:
    """Génère le rapport humain Markdown, les risques et l'arbitrage éventuel."""
    md_content = f"""# 📄 Rapport d'Audit & SOC Résidentiel (`TLP:RED`)

## 1. Vue d'ensemble de la Passerelle
- **Box FAI :** `{env_data.network_environment.gateway_name}`
- **Risque d'Exposition WAN :** `{env_data.network_environment.wan_exposure_risk}`
- **Service Exposé :** `{env_data.network_environment.exposed_service}`
- **Accès Wi-Fi Partagé/Invité :** `{env_data.network_environment.wifi_shared_access}`

## 2. Inventaire des Actifs Foyer ({len(env_data.assets)} équipements)
"""
    for asset in env_data.assets:
        md_content += f"""### - `{asset.host_id}` ({asset.name or 'Équipement'})
- **OS / Firmware :** `{asset.os}`
- **Adresse IP :** `{asset.ip_address}`
- **Services Locaux :**\n"""
        for service in asset.local_services:
            md_content += (
                f"  - `{service.name}` (Port: `{service.port}`, "
                f"Statut: `{service.status}`, CVE: `{service.associated_cve}`)\n"
            )

    md_content += f"""
## 3. Analyse des Risques & Chemins de Compromission ({len(risks)} alertes détectées)
| Niveau | Actif | Description du Risque | Action Recommandée |
| :--- | :--- | :--- | :--- |
"""
    for risk in risks:
        md_content += (
            f"| **{risk.risk_level}** | `{risk.asset_id}` | {risk.description} "
            f"| {risk.recommended_action} |\n"
        )

    if preinstallation is not None:
        md_content = _append_preinstallation_markdown(md_content, preinstallation)
    else:
        md_content += """
## 4. Topologie & Vecteurs de Risque (Diagramme Mermaid)
```mermaid
graph TD
    subgraph Box_FAI ["Passerelle Domestique"]
        WAN[Exposition WAN: Plex]
        LAN[Réseau Local LAN]
    end
"""

    for asset in env_data.assets:
        clean_id = asset.host_id.replace("-", "_")
        md_content += f"    LAN --- {clean_id}\n"

    for risk in risks:
        if risk.risk_level == "CRITICAL":
            clean_id = risk.asset_id.replace("-", "_")
            md_content += (
                f"    style {clean_id} "
                "fill:#ff9999,stroke:#ff0000,stroke-width:2px;\n"
            )

    md_content += "```\n"
    md_output_path.parent.mkdir(parents=True, exist_ok=True)
    md_output_path.write_text(md_content, encoding="utf-8")


def run_residential_pipeline() -> Path:
    """Exécute le pipeline et retourne le chemin de l'ABox TLP:RED produite."""
    input_path = INPUT_RESIDENTIAL_JSON_PATH
    output_turtle = ABOX_INT_FONC_01_PATH
    output_md = ABOX_INT_FONC_01_MD_PATH

    if not input_path.exists():
        raise FileNotFoundError(f"Fichier d'entrée introuvable : {input_path}")

    with input_path.open("r", encoding="utf-8") as stream:
        raw_data = json.load(stream)

    env_data = ResidentialFamilyEnvironment(**raw_data)
    cti_entries = ExternalCTIAgent().fetch_all_cti()
    risks = CorrelationAgent().analyze_risks(env_data, cti_entries)

    graph = Graph()
    graph.bind("dkg-data", DKG_DATA)

    snapshot_ref = URIRef(DKG_DATA.ResidentialSnapshot)
    graph.add((snapshot_ref, RDF.type, URIRef(DKG_DATA.SecuritySnapshot)))
    graph.add((snapshot_ref, URIRef(DKG_DATA.hasTLP), Literal("TLP:RED")))

    tlp_red_ref = URIRef(DKG_DATA["TLP-RED"])
    graph.add((tlp_red_ref, RDF.type, URIRef(DKG_DATA.TLPMarking)))

    gateway_ref = URIRef(DKG_DATA[env_data.network_environment.gateway_name])
    graph.add((gateway_ref, RDF.type, URIRef(DKG_DATA.Gateway)))
    graph.add((gateway_ref, RDF.type, URIRef(DKG_DATA.Asset)))
    graph.add((gateway_ref, URIRef(DKG_DATA.hasTLPMarking), tlp_red_ref))
    graph.add(
        (
            gateway_ref,
            URIRef(DKG_DATA.wanExposureRisk),
            Literal(env_data.network_environment.wan_exposure_risk),
        )
    )

    for asset in env_data.assets:
        asset_ref = URIRef(DKG_DATA[asset.host_id])
        graph.add((asset_ref, RDF.type, URIRef(DKG_DATA.Asset)))
        graph.add((asset_ref, RDF.type, URIRef(DKG_DATA.HostAsset)))
        graph.add((asset_ref, URIRef(DKG_DATA.hasTLPMarking), tlp_red_ref))
        graph.add((asset_ref, URIRef(DKG_DATA.operatingSystem), Literal(asset.os)))
        graph.add((asset_ref, URIRef(DKG_DATA.ipAddress), Literal(asset.ip_address)))
        graph.add((asset_ref, URIRef(DKG_DATA.connectedToGateway), gateway_ref))

        for service in asset.local_services:
            service_node = BNode()
            graph.add((asset_ref, URIRef(DKG_DATA.runsService), service_node))
            graph.add((service_node, RDF.type, URIRef(DKG_DATA.SoftwareComponent)))
            graph.add((service_node, URIRef(DKG_DATA.hasTLPMarking), tlp_red_ref))
            graph.add((service_node, URIRef(DKG_DATA.serviceName), Literal(service.name)))
            graph.add((service_node, URIRef(DKG_DATA.servicePort), Literal(service.port)))
            graph.add((service_node, URIRef(DKG_DATA.serviceStatus), Literal(service.status)))

            if service.associated_cve:
                cve_node = URIRef(DKG_DATA[service.associated_cve])
                graph.add((service_node, URIRef(DKG_DATA.hasVulnerability), cve_node))
                graph.add((cve_node, RDF.type, URIRef(DKG_DATA.Vulnerability)))

    for risk in risks:
        risk_node = BNode()
        graph.add((snapshot_ref, URIRef(DKG_DATA.hasSecurityRisk), risk_node))
        graph.add((risk_node, RDF.type, URIRef(DKG_DATA.SecurityRisk)))
        graph.add((risk_node, URIRef(DKG_DATA.riskLevel), Literal(risk.risk_level)))
        graph.add((risk_node, URIRef(DKG_DATA.riskDescription), Literal(risk.description)))
        graph.add(
            (
                risk_node,
                URIRef(DKG_DATA.recommendedAction),
                Literal(risk.recommended_action),
            )
        )
        graph.add((risk_node, URIRef(DKG_DATA.riskAsset), URIRef(DKG_DATA[risk.asset_id])))

        if risk.service_name:
            graph.add(
                (risk_node, URIRef(DKG_DATA.riskService), Literal(risk.service_name))
            )
        if risk.cve_id:
            # Référence seule : le nœud CTI et son marquage vivent dans le graphe CLEAR.
            graph.add(
                (
                    risk_node,
                    URIRef(DKG_DATA.hasVulnerability),
                    URIRef(DKG_DATA[risk.cve_id]),
                )
            )
        if risk.source_tlp:
            graph.add(
                (risk_node, URIRef(DKG_DATA.sourceTLP), Literal(risk.source_tlp))
            )

    output_turtle.parent.mkdir(parents=True, exist_ok=True)
    graph.serialize(destination=str(output_turtle), format="turtle")
    generate_markdown_report(env_data, risks, output_md)
    return output_turtle


if __name__ == "__main__":
    output = run_residential_pipeline()
    print("[SUCCESS] Pipeline complet exécuté !")
    print(f" -> ABox Résidentielle Master (TLP:RED) : {output}")
