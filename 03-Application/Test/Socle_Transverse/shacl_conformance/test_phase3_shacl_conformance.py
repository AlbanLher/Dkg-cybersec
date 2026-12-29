#!/usr/bin/env python3
# Couvre EXG-FWK-P2-ABO_2 (SHACL) et EXG-FWK-P1-GOU_5 (SSOT).
"""
test_phase3_shacl_conformance.py
Validation SHACL automatisée de l'ABox Master Consolidée (Phase 3).
Utilise exclusivement les constantes SSOT fournies par config.py.
"""

import pytest
from pyshacl import validate
from rdflib import Graph

from core.config import (
    TBOX_REF_SOCLE_PATH,
    SHACL_REF_SOCLE_PATH,
    ABOX_INT_FONC_02_PATH,
    ABOX_EXT_CTI_PATH
)


def test_artifacts_existence():
    """Recette : EXG-FWK-P2-ABO_2
    Prérequis SSOT du contrôle zéro-violation : les artefacts (TBox, shapes SHACL,
    ABox RED/CTI) existent aux chemins canoniques de config.py."""
    assert TBOX_REF_SOCLE_PATH.exists(), f"Fichier TBox introuvable : {TBOX_REF_SOCLE_PATH}"
    assert SHACL_REF_SOCLE_PATH.exists(), f"Fichier SHACL introuvable : {SHACL_REF_SOCLE_PATH}"
    assert ABOX_INT_FONC_02_PATH.exists(), f"Fichier ABox RED introuvable : {ABOX_INT_FONC_02_PATH}"
    assert ABOX_EXT_CTI_PATH.exists(), f"Fichier ABox CTI introuvable : {ABOX_EXT_CTI_PATH}"


def test_abox_shacl_conformance():
    """Recette : EXG-FWK-P2-ABO_2
    Sanity check : 0 violation sh:Violation sur l'ABox Master Consolidée (pyshacl)."""
    test_artifacts_existence()

    # Chargement du graphe de données consolidé
    data_graph = Graph()
    data_graph.parse(str(TBOX_REF_SOCLE_PATH), format="turtle")
    data_graph.parse(str(ABOX_INT_FONC_02_PATH), format="turtle")
    data_graph.parse(str(ABOX_EXT_CTI_PATH), format="turtle")

    # Chargement des contraintes SHACL
    shacl_graph = Graph().parse(str(SHACL_REF_SOCLE_PATH), format="turtle")

    conforms, results_graph, results_text = validate(
        data_graph=data_graph,
        shacl_graph=shacl_graph,
        inference="rdfs",
        serialize_report_graph=False
    )

    assert conforms, f"❌ Violations SHACL détectées dans le graphe consolidé :\n{results_text}"


if __name__ == "__main__":
    pytest.main(["-v", __file__])
