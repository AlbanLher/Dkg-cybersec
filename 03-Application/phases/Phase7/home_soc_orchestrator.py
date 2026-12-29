# Exécute EXG-MET-P7-03
"""Orchestration du SOC résidentiel et API Python d'arbitrage pré-installation."""

import logging
import sys
from pathlib import Path
from typing import Collection

APP_DIR = Path(__file__).resolve().parent.parent.parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from core.config import (
    ABOX_INT_FONC_01_PATH,
    INPUT_RESIDENTIAL_JSON_PATH,
    SECURE_ABOX_INT_FONC_01_PATH,
    SECURE_INPUT_RESIDENTIAL_PATH,
)
from phases.Phase7.local_inventory_agent import LocalInventoryAgent
from phases.Phase7.external_cti_agent import ExternalCTIAgent

logger = logging.getLogger("HomeSOCOrchestrator")


def _asset_id(asset) -> str:
    return str(getattr(asset, "host_id", None) or getattr(asset, "asset_id", "unknown"))


def _asset_name(asset) -> str:
    return str(getattr(asset, "name", None) or _asset_id(asset))


def _service_names(asset) -> list[str]:
    """Adapte les deux modèles P7 sans fusionner leurs modules."""
    exposed = getattr(asset, "exposed_services", None)
    if exposed is not None:
        return list(exposed)
    return [service.name for service in getattr(asset, "local_services", [])]


def _matching_threats(service_names: Collection[str], cti_entries: Collection):
    matches = []
    for service in service_names:
        service_normalized = (service or "").casefold().strip()
        for cti in cti_entries:
            product = (cti.affected_product or "").casefold().strip()
            if not service_normalized or not product:
                continue
            if service_normalized in product or product in service_normalized:
                matches.append((service, cti))
    return matches


class AdvisorAgent:
    """Agent Conseil : analyse les risques et arbitre les installations."""

    def __init__(self, assets, cti_entries):
        self.assets = assets
        self.cti_entries = cti_entries

    def evaluate_risks(self) -> list:
        reports = []
        logger.info("Analyse croisée (Actifs Foyer vs CTI Externe) en cours...")

        for asset in self.assets:
            risk_level = "FAIBLE"
            recommendations = []
            matched_threats = []

            for service, cti in _matching_threats(_service_names(asset), self.cti_entries):
                risk_level = "CRITIQUE (BLOQUÉ)"
                matched_threats.append(
                    {
                        "cve": cti.cve_id,
                        "component": cti.affected_product,
                        "service_matched": service,
                    }
                )
                recommendations.append(
                    f"Mettre à jour d'urgence ou fermer le service {service} "
                    f"(Menace CISA KEV : {cti.cve_id})"
                )

            zone = str(getattr(asset, "zone", "LAN") or "LAN")
            if not matched_threats and zone.casefold().startswith("wan"):
                risk_level = "MOYEN"
                recommendations.append("Surveiller l'exposition WAN de cet actif.")

            unique_threats = {threat["cve"]: threat for threat in matched_threats}.values()
            reports.append(
                {
                    "asset_name": _asset_name(asset),
                    "ip": getattr(asset, "ip_address", ""),
                    "zone": zone,
                    "risk_level": risk_level,
                    "matched_threats": list(unique_threats),
                    "recommendations": recommendations
                    if recommendations
                    else ["Aucune vulnérabilité active détectée."],
                }
            )

        return reports

    def evaluate_preinstallation(
        self,
        asset,
        software: str,
        repository_url: str,
        patch_level: str,
        trusted_repositories: Collection[str] = (),
        safer_alternative: str | None = None,
    ) -> dict:
        """Retourne un verdict fail-closed pour une installation proposée.

        Le niveau de patch est une preuve fournie par l'appelant, car les modèles
        P7 actuels ne portent pas ce champ. Un niveau inconnu ou obsolète bloque.
        """
        matches = _matching_threats([software], self.cti_entries)
        cve_ids = sorted({cti.cve_id for _, cti in matches})
        trusted = repository_url in set(trusted_repositories or ())
        patch_normalized = (patch_level or "").casefold().strip()
        patch_blocked = patch_normalized in {
            "",
            "unknown",
            "non renseigné",
            "non rensegne",
            "obsolete",
            "obsolète",
        }

        reasons = []
        if cve_ids:
            reasons.append("Menace CTI associée : " + ", ".join(cve_ids))
        if patch_blocked:
            reasons.append("Niveau de patch inconnu ou obsolète")
        if not trusted:
            reasons.append("Dépôt absent de la liste de confiance")

        if reasons:
            verdict = "BLOQUER"
        elif safer_alternative:
            verdict = "SUGGÉRER"
            reasons.append("Risque maîtrisé, une alternative plus sûre est disponible")
        else:
            verdict = "AUTORISER"
            reasons.append("Aucun croisement CTI, patch renseigné et dépôt de confiance")
        if safer_alternative:
            reasons.append(f"Alternative plus sûre proposée : {safer_alternative}")

        return {
            "verdict": verdict,
            "asset_id": _asset_id(asset),
            "asset_name": _asset_name(asset),
            "zone": str(getattr(asset, "zone", "LAN") or "LAN"),
            "os": str(getattr(asset, "os", "Non renseigné")),
            "patch_level": patch_level,
            "software": software,
            "repository_url": repository_url,
            "repository_trusted": trusted,
            "cve_ids": cve_ids,
            "matched_threats": [
                {
                    "cve": cti.cve_id,
                    "component": cti.affected_product,
                    "service_matched": service,
                }
                for service, cti in matches
            ],
            "safer_alternative": safer_alternative,
            "recommendation": " ; ".join(reasons),
        }


class HomeSOCOrchestrator:
    def __init__(self):
        self.inventory_agent = LocalInventoryAgent()
        self.cti_agent = ExternalCTIAgent()

    def run_full_audit(self, source: str = "local"):
        logger.info("=== Lancement de l'Orchestration SOC Résidentiel (Source: %s) ===", source)

        if source == "family":
            self.inventory_agent.input_path = INPUT_RESIDENTIAL_JSON_PATH
            self.inventory_agent.output_turtle_path = ABOX_INT_FONC_01_PATH
        else:
            self.inventory_agent.input_path = SECURE_INPUT_RESIDENTIAL_PATH
            self.inventory_agent.output_turtle_path = SECURE_ABOX_INT_FONC_01_PATH

        env = self.inventory_agent.load_and_validate_inventory()
        if not env:
            logger.error("Échec critique : impossible de charger l'inventaire (%s).", source)
            return []

        self.inventory_agent.export_to_abox_turtle(env)
        cti_entries = self.cti_agent.fetch_all_cti()
        advisor = AdvisorAgent(env.household_assets, cti_entries)
        diagnostic_reports = advisor.evaluate_risks()
        logger.info("=== Audit SOC du Foyer terminé avec succès ===")
        return diagnostic_reports


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    HomeSOCOrchestrator().run_full_audit()
