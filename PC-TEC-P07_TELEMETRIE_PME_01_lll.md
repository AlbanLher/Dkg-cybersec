---
type: spec
reference: "SPC-TEC-P07_TELEMETRIE_PME_01"
revision: 1
titre: "Spécification Technique des Micro-Agents de Télémétrie PME et Ingestion RDF"
titre_court: telemetrie_pme
description: "Collecte, validation Pydantic V2 et conversion sécurisée des flux de télémétrie des micro-agents PME en graphes RDF locaux."
phase_code: P7
phase_nom: "Orchestration Globale & Déploiement CI/CD"
statut: "🟢 ACTIVE"
portee: USECASE_TECHNIQUE
public_vise:
  - "Architectes Ontologues"
  - "Développeurs DevSecOps"
exigences:
  - id: EXG-OR-05
    domaine: OR
    titre: "Architecture SSOT (config.py)"
    description: "Centralisation stricte des répertoires et URIs dans config.py."
    test: "Test Python / AST"
  - id: EXG-TE-01
    domaine: TE
    titre: "Immutabilité Payloads"
    description: "Modification interdite sur l'objet instancié via Pydantic V2 (frozen=True)."
    test: "PyTest (test_pydantic_immutability)"
  - id: EXG-TE-02
    domaine: TE
    titre: "Standard Horodatage UTC"
    description: "Utilisation obligatoire de timezone.utc compatible Python 3.14+."
    test: "PyTest / Audit Log"
  ---