# Exécute EXG-MET-P7-02
"""Corrélation entre les services résidentiels et les entrées CTI TLP:CLEAR."""

import sys
from pathlib import Path
from typing import List, Optional

from pydantic import BaseModel, ConfigDict

APP_DIR = Path(__file__).resolve().parent.parent.parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from phases.Phase7.residential_models import ResidentialFamilyEnvironment
from phases.Phase7.external_cti_agent import CTIEntry


class RiskPath(BaseModel):
    model_config = ConfigDict(frozen=True)

    asset_id: str
    risk_level: str
    description: str
    recommended_action: str
    cve_id: Optional[str] = None
    source_tlp: Optional[str] = None
    service_name: Optional[str] = None


class CorrelationAgent:
    """Croise les actifs du foyer et la CTI sans supprimer le risque local hors ligne."""

    @staticmethod
    def _matches(service_name: str, cti: CTIEntry) -> bool:
        service = (service_name or "").casefold().strip()
        product = (cti.affected_product or "").casefold().strip()
        return bool(service and product and (service in product or product in service))

    def analyze_risks(
        self,
        env: ResidentialFamilyEnvironment,
        cti_entries: List[CTIEntry],
    ) -> List[RiskPath]:
        risks: List[RiskPath] = []

        # L'exposition locale reste visible même si aucune source CTI n'est disponible.
        if env.network_environment.wan_exposure_risk:
            risks.append(
                RiskPath(
                    asset_id="asset_fedora_01",
                    risk_level="CRITICAL",
                    description="Le serveur Plex est directement exposé sur le WAN via la Box FAI.",
                    recommended_action=(
                        "Désactiver l'UPnP et fermer la redirection de port WAN pour Plex."
                    ),
                    source_tlp="TLP:RED",
                    service_name=env.network_environment.exposed_service,
                )
            )

        for asset in env.assets:
            for service in asset.local_services:
                service_label = f"{service.name} {service.status}".casefold()
                if (
                    service.name in {"Telnet", "SMBv1"}
                    or "unauthenticated" in service_label
                ):
                    risks.append(
                        RiskPath(
                            asset_id=asset.host_id,
                            risk_level="HIGH",
                            description=(
                                f"Service à haut risque détecté ({service.name}) "
                                f"sur l'actif {asset.name or asset.host_id}."
                            ),
                            recommended_action=(
                                f"Isoler l'équipement {asset.host_id} ou désactiver "
                                "le service non sécurisé."
                            ),
                            source_tlp="TLP:RED",
                            service_name=service.name,
                        )
                    )

                for cti in cti_entries:
                    if not self._matches(service.name, cti):
                        continue
                    source_tlp = getattr(cti, "target_tlp", "TLP:CLEAR")
                    if source_tlp != "TLP:CLEAR":
                        raise ValueError(
                            f"Entrée CTI {cti.cve_id} hors isolation TLP:CLEAR : {source_tlp}"
                        )
                    risk_level = (
                        "CRITICAL"
                        if cti.is_cisa_kev
                        else (cti.severity or "HIGH").upper()
                    )
                    risks.append(
                        RiskPath(
                            asset_id=asset.host_id,
                            risk_level=risk_level,
                            description=(
                                f"{cti.cve_id} affecte {cti.affected_product} et recoupe "
                                f"le service {service.name} de {asset.host_id} "
                                "via une source TLP:CLEAR."
                            ),
                            recommended_action=(
                                f"BLOQUER l'installation ou l'exposition de {service.name} "
                                f"tant que {cti.cve_id} n'est pas traitée."
                            ),
                            cve_id=cti.cve_id,
                            source_tlp=source_tlp,
                            service_name=service.name,
                        )
                    )

        return risks
