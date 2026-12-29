# Exécute EXG-TEC-P07-MI_2
"""Collecte CTI externe limitée aux sources explicitement marquées TLP:CLEAR.

Les configurations live et le catalogue sont relus à chaque appel. Aucun
appel réseau n'est effectué avant la validation TLP des deux fichiers.
"""

import json
import logging
import sys
from pathlib import Path

import requests

APP_DIR = Path(__file__).resolve().parent.parent.parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from core.config import EXTERNAL_SOURCES_CONFIG_PATH, EXTERNAL_SOURCES_CATALOG_PATH

logger = logging.getLogger("ExternalCTIAgent")


class CTIEntry:
    def __init__(
        self,
        cve_id,
        severity,
        cvss_score,
        affected_product,
        description,
        is_cisa_kev,
        source_type,
        target_tlp="TLP:CLEAR",
    ):
        self.cve_id = cve_id
        self.severity = severity
        self.cvss_score = cvss_score
        self.affected_product = affected_product
        self.description = description
        self.is_cisa_kev = is_cisa_kev
        self.source_type = source_type
        self.target_tlp = target_tlp


class ExternalCTIAgent:
    def __init__(self, config_path: Path | None = None, catalog_path: Path | None = None):
        self.config_path = config_path or EXTERNAL_SOURCES_CONFIG_PATH
        self.catalog_path = catalog_path or EXTERNAL_SOURCES_CATALOG_PATH

    def _safe_get(self, dictionary: dict, key: str, default=None):
        """Parser défensif pour éviter les plantages sur propriétés manquantes."""
        val = dictionary.get(key, default)
        return val if val is not None else default

    def _require_clear_sources(self, sources: list, label: str) -> None:
        """Refuse toute source sans marquage explicite TLP:CLEAR."""
        invalid = []
        for source in sources:
            if not isinstance(source, dict) or self._safe_get(source, "target_tlp") != "TLP:CLEAR":
                source_id = (
                    self._safe_get(source, "source_id", "source_sans_id")
                    if isinstance(source, dict)
                    else "source_non_objet"
                )
                invalid.append(str(source_id))
        if invalid:
            raise ValueError(
                f"Isolation TLP:CLEAR refusée pour {label} : "
                + ", ".join(invalid)
                + ". Chaque source doit déclarer target_tlp=TLP:CLEAR."
            )

    def _load_sources(self, path: Path, label: str) -> list:
        if not path.exists():
            logger.warning("Config %s introuvable : %s", label, path)
            return []
        try:
            with path.open("r", encoding="utf-8") as stream:
                data = json.load(stream)
        except Exception as exc:
            logger.error("Erreur de lecture de %s (%s) : %s", path, label, exc)
            return []

        if not isinstance(data, dict):
            logger.error("Racine JSON invalide pour %s : %s", label, path)
            return []
        sources = self._safe_get(data, "sources", [])
        if not isinstance(sources, list):
            logger.error("Propriété sources invalide pour %s : %s", label, path)
            return []

        self._require_clear_sources(sources, label)
        return sources

    def load_live_sources_config(self) -> list:
        """Recharge et valide le fichier de configuration des flux live."""
        return self._load_sources(self.config_path, "live")

    def load_catalog_sources(self) -> list:
        """Recharge et valide le catalogue des sources externes."""
        return self._load_sources(self.catalog_path, "catalogue")

    def fetch_all_cti(self) -> list:
        """Collecte les sources live activées après validation des deux JSON."""
        # Les deux validations précèdent tout appel réseau.
        live_sources = self.load_live_sources_config()
        catalog_sources = self.load_catalog_sources()
        all_entries = []

        for source in live_sources:
            if not self._safe_get(source, "enabled", False):
                logger.info(
                    "Source live désactivée : %s",
                    self._safe_get(source, "name", "sans_nom"),
                )
                continue

            url = self._safe_get(source, "endpoint_url")
            timeout = self._safe_get(source, "timeout_seconds", 10)
            source_id = self._safe_get(source, "source_id", "source_sans_id")
            if not url:
                raise ValueError(f"URL absente pour la source live activée {source_id}.")

            logger.info("Connexion live vers [%s] : %s", source_id, url)
            try:
                response = requests.get(url, timeout=timeout)
                if response.status_code != 200:
                    logger.warning("Erreur HTTP %s sur %s", response.status_code, source_id)
                    continue

                data = response.json()
                if source_id == "cisa_kev":
                    for vuln in self._safe_get(data, "vulnerabilities", []):
                        all_entries.append(
                            CTIEntry(
                                cve_id=self._safe_get(vuln, "cveID", "UNKNOWN"),
                                severity="CRITICAL",
                                cvss_score=9.8,
                                affected_product=self._safe_get(vuln, "product", "Unknown"),
                                description=self._safe_get(vuln, "shortDescription", ""),
                                is_cisa_kev=True,
                                source_type="Structured-Live",
                                target_tlp=self._safe_get(source, "target_tlp"),
                            )
                        )
                logger.info("[SUCCESS] Données live récupérées pour %s", source_id)
            except Exception as exc:
                logger.error("Erreur réseau ou parsing sur %s : %s", source_id, exc)

        for catalog_entry in catalog_sources:
            logger.info(
                "Catalogue répertorié : %s (%s)",
                self._safe_get(catalog_entry, "name", "sans_nom"),
                self._safe_get(catalog_entry, "type", "type_inconnu"),
            )

        logger.info("Total des entrées CTI chargées : %d", len(all_entries))
        return all_entries


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    agent = ExternalCTIAgent()
    entries = agent.fetch_all_cti()
    print(f"Nombre total d'entrées CTI récupérées : {len(entries)}")
    for entry in entries[:3]:
        print(
            f" - [{entry.source_type}] CVE: {entry.cve_id} | "
            f"Produit: {entry.affected_product} | Score: {entry.cvss_score}"
        )
