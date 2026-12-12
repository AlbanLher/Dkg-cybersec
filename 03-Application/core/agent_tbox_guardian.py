"""
AGENT — orchestration du flux d'enrichissement TBox : filtrage frugal du catalogue externe (frugal_engine), delta buffer soumis à la validation HitM (hitm_gateway) qui seule applique ou rejette la fusion — recette/EXG tracées :
  EXG-TEC-P8-SOC_3 (outillage MCP-ready du pipeline Gardien),
  EXG-FWK-P8-AGE_1 (filtrage frugal des référentiels externes)
L'analyse fine (GOU_22/GOU_18) vit dans audit_engine.py pour la route API /audit.
"""
import logging
from typing import Dict, Any

from core import config
from core.frugal_engine import run_frugal_filtering
from core.hitm_gateway import request_human_validation

logger = logging.getLogger("TBoxGuardian")


class TBoxGuardianAgent:
    """Agent inspecteur garantissant l'intégrité de la TBox Master sous contrôle HitM."""

    def inspect_and_propose_enrichment(self) -> Dict[str, Any]:
        print("[TBoxGuardian] Analyse du catalogue externe de référence...")

        delta_path = config.DELTA_BUFFER_PATH
        if not delta_path.exists() or delta_path.stat().st_size <= 1:
            run_frugal_filtering()

        print("[TBoxGuardian] Proposition d'enrichissement de la TBox générée.")

        # Contrôle humain HitM
        approved = request_human_validation(delta_path)

        if approved:
            print("[TBoxGuardian] Validation acceptée. La fusion sera appliquée par la passerelle HitM....")
            return {"status": "success", "message": "Enrichissement TBox validé et appliqué."}
        else:
            print("[TBoxGuardian] Validation refusée par l'opérateur.")
            return {"status": "rejected", "message": "Enrichissement annulé."}
