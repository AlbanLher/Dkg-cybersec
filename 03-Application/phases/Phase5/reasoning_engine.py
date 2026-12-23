#!/usr/bin/env python3
"""
03-Application/phases/Phase5/reasoning_engine.py

Moteur de Raisonnement Sémantique (Reasoning Engine) - Phase 5
Conforme aux règles SSOT, Replay, Auto-Documentation et En-têtes Turtle.
Script de référence P5 (SPC-TEC-P5-DATA_01 §5, SPC-FWK-P5-RULES_01 §5) :
R-01 (CISA KEV) + R-02 (Silent Cascade), déductions déterministes.

Rév. 2026-11-25  — A-1 (D-6) : inférences non persistées —
le delta déduit vit en mémoire (self.graph_infered),
consommé par le pipeline à la requête ;
TLP_RED_READ_GRAPH n'empile plus l'inféré (doctrine v2). Règles
R-01/R-02 inchangées. La fusion historique (generate_phase5_inference.py)
reste ABROGÉE (06-Archives).
"""

import logging
import sys
import time
from pathlib import Path
from rdflib import Graph, RDF, RDFS, OWL, SKOS

# Ancrage dynamique du dossier 03-Application dans le PYTHONPATH
APP_DIR = Path(__file__).resolve().parent.parent.parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from core.config import (
    ABOX_INT_FONC_02_PATH,
    ABOX_EXT_CTI_PATH,
    DKG_TBOX,
    DKG_CTI,
    DKG_DATA,
    SH,
    XSD
)

TB = "`" * 3  # Évite toute rupture de bloc Markdown

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger("ReasoningEngine")


class ReasoningEngine:
    def __init__(self):
        self.graph_input = Graph()
        self.graph_infered = Graph()
        self._bind_namespaces(self.graph_input)
        self._bind_namespaces(self.graph_infered)

    def _bind_namespaces(self, graph: Graph):
        """Injecte l'intégralité des préfixes obligatoires."""
        graph.bind("dkg", DKG_TBOX)
        graph.bind("dkg-data", DKG_DATA)
        graph.bind("dkg-cti", DKG_CTI)
        graph.bind("sh", SH)
        graph.bind("xsd", XSD)
        graph.bind("rdfs", RDFS)
        graph.bind("skos", SKOS)
        graph.bind("rdf", RDF)
        graph.bind("owl", OWL)

    def load_graphs(self) -> None:
        """Charge la ABox Interne (TLP:RED) et la ABox CTI (TLP:CLEAR)."""
        logger.info("Chargement des graphes sources pour le raisonnement...")

        if Path(ABOX_INT_FONC_02_PATH).exists():
            self.graph_input.parse(str(ABOX_INT_FONC_02_PATH), format="turtle")
            logger.info(f"ABox Interne chargée depuis {ABOX_INT_FONC_02_PATH}")
        else:
            logger.warning(f"Fichier ABox RED introuvable: {ABOX_INT_FONC_02_PATH}")

        if Path(ABOX_EXT_CTI_PATH).exists():
            self.graph_input.parse(str(ABOX_EXT_CTI_PATH), format="turtle")
            logger.info(f"ABox CTI chargée depuis {ABOX_EXT_CTI_PATH}")
        else:
            logger.warning(f"Fichier ABox CTI introuvable: {ABOX_EXT_CTI_PATH}")

        logger.info(f"Total de triplets en entrée : {len(self.graph_input)}")

    def apply_rule_r01_cisa_kev(self) -> int:
        """Règle R-01 : Qualification d'un Actif à Haut Risque (CISA KEV)."""
        query = f"""
        PREFIX dkg: <{DKG_TBOX}>
        PREFIX dkg-cti: <{DKG_CTI}>

        CONSTRUCT {{
            ?asset a dkg:HighRiskAsset ;
                   dkg:hasRiskReason "Exposed vulnerability listed in CISA KEV" .
        }}
        WHERE {{
            ?asset dkg:hasVulnerability ?cve .
            ?cve dkg:isCisaKev true .
        }}
        """
        results = self.graph_input.query(query)
        initial_count = len(self.graph_infered)
        for triple in results:
            self.graph_infered.add(triple)
            self.graph_input.add(triple)

        added = len(self.graph_infered) - initial_count
        logger.info(f"Règle R-01 (CISA KEV) appliquée : {added} faits déduits.")
        return added

    def apply_rule_r02_silent_cascade(self) -> int:
        """Règle R-02 : Inférence du Chemin Cascade (Silent Cascade)."""
        query = f"""
        PREFIX dkg: <{DKG_TBOX}>

        CONSTRUCT {{
            ?pivot dkg:exposesToCascade ?target .
        }}
        WHERE {{
            ?pivot a dkg:HighRiskAsset ;
                   dkg:connectsTo+ ?target .
            ?target dkg:criticalityLevel "CRITICAL" .
        }}
        """
        results = self.graph_input.query(query)
        initial_count = len(self.graph_infered)
        for triple in results:
            self.graph_infered.add(triple)

        added = len(self.graph_infered) - initial_count
        logger.info(f"Règle R-02 (Silent Cascade) appliquée : {added} faits déduits.")
        return added

    def run_inference(self) -> float:
        """Exécute le pipeline de raisonnement."""
        start_time = time.time()
        logger.info("=== Démarrage du Moteur d'Inférence DKG (Phase 5) ===")

        self.load_graphs()
        self.apply_rule_r01_cisa_kev()
        self.apply_rule_r02_silent_cascade()

        execution_time = time.time() - start_time
        logger.info(f"Inférence terminée avec succès en {execution_time:.3f} secondes.")
        logger.info("Inférences non persistées (doctrine v2, A-1) — delta en mémoire uniquement.") 

        return execution_time



def main():
    engine = ReasoningEngine()
    engine.run_inference()


if __name__ == "__main__":
    main()
