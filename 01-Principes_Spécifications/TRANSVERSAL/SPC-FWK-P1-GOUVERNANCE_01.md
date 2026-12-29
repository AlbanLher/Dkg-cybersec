---
type: spec
reference: SPC-FWK-P1-GOUV_01
revision: 5
titre: SPC-FWK-P1-GOUVERNANCE 01
titre_court: GOUV
phase_code: P1
phase_nom: Socle TBox & SHACL CWA
statut: 🟢 PASSED
portee: TRANSVERSAL
public_vise:
  - Architectes Ontologues
description: La présente spécification établit le cadre de gouvernance documentaire, organisationnel et technique pour le Dynamic Knowledge Graph (DKG) CyberSec. Elle définit le cycle de vie des exigences (`EXG-`), le découpage tripartite des spécifications, fixe la taxonomie officielle des domaines et établit les contraintes de sobriété hardware, d'isolation TLP et de qualité sémantique automatisée.
exigences:
  - id: EXG-FWK-P1-GOU_1
    domaine: OR
    core: true
    titre: Spec-Driven Development
    critere: Mise à jour SPEC obligatoire avant toute modification de code.
    test: Revue Git / Audit
    recette: inspection
  - id: EXG-FWK-P1-GOU_2
    domaine: OR
    core: false
    titre: Parité Master / Snapshot
    critere: Empreinte binaire identique entre Master et Snapshot.
    test: Control Hash / CI
    recette: auto
  - id: EXG-FWK-P1-GOU_3
    domaine: OR
    core: true
    titre: Standard Traçabilité Phase
    critere: Découpage strict des livrables selon les 4 briques projet.
    test: Inspection Dossiers
    recette: inspection
  - id: EXG-FWK-P1-GOU_4
    domaine: OR
    core: true
    titre: Gatekeeper Inter-Phase
    critere: Validation préalable du formulaire de cadrage inter-phase.
    test: Validation Cadrage
    recette: inspection
  - id: EXG-FWK-P1-GOU_5
    domaine: OR
    core: true
    titre: Architecture SSOT (config.py)
    critere: Centralisation stricte des répertoires et URIs dans config.py.
    test: Test Python / AST
    recette: auto
  - id: EXG-FWK-P1-GOU_6
    domaine: OR
    core: true
    titre: Double Export Anti-Collision
    critere: Synchronisation Snapshot -> Master sans erreur SameFileError.
    test: Execution Script
    recette: auto
  - id: EXG-FWK-P1-GOU_7
    domaine: OR
    core: true
    titre: Validation aux Frontières (Pydantic)
    critere: Validation stricte des données entrantes/configs via Pydantic V2 avant conversion RDF.
    test: Pytest / Pydantic ValidationError
    recette: auto
  - id: EXG-FWK-P1-GOU_8
    domaine: OR
    core: true
    titre: Unicité et Conformité des Domaines
    critere: Tout code de domaine utilisé doit obligatoirement figurer dans la taxonomie officielle.
    test: Pytest / Pydantic Enum Check / Linter Spec
    recette: auto
  - id: EXG-FWK-P1-GOU_9
    domaine: OR
    core: true
    titre: Formatage des IDs
    critere: "Format strict ^EXG-(FWK|MET|TEC)-P[0-9]+-[A-Z0-9]+(?:[-_][A-Z0-9]+)*$ rattaché à un domaine officiel, unique dans le registre."
    test: Linter Regex / CI AST Check
    recette: auto
  - id: EXG-FWK-P1-GOU_11
    domaine: SE
    core: true
    titre: Marquage TLP Obligatoire
    critere: Tag TLP présent sur tout document ou graphe Turtle.
    test: Linter / Pytest
    recette: auto
  - id: EXG-FWK-P1-GOU_12
    domaine: SE
    core: true
    titre: Isolation des Snapshots
    critere: Immuabilité des snapshots de jalons validés.
    test: Droits Fichiers
    recette: inspection
  - id: EXG-FWK-P1-GOU_13
    domaine: SE
    core: true
    titre: Air-Gapped & Modèles Locaux
    critere: Exécution MLOps/NLP 100% locale sans accès Internet runtime.
    test: Check Réseau / Cache
    recette: inspection
  - id: EXG-FWK-P1-GOU_18
    domaine: TB
    core: true
    titre: Couche Lexicale SKOS
    critere: Labels multilingues (FR/EN) et définitions SKOS.
    test: Validation SKOS
    recette: auto
  - id: EXG-FWK-P1-GOU_20
    domaine: QU
    core: true
    titre: Contrôle Conformité Données
    critere: Datatypes, plages et formats validés sous CWA.
    test: pySHACL CWA
    recette: auto
  - id: EXG-FWK-P1-GOU_22
    domaine: QU
    core: true
    titre: Vocabulaire TBox First
    critere: "0 prédicat hors-TBox Master utilisé dans le projet.[cite: 1]"
    test: "Pytest (test_00)[cite: 1]"
    recette: auto
  - id: EXG-FWK-P1-GOU_23
    domaine: OR
    core: true
    titre: Domicile unique des informations
    critere: "Toute information de référence vit dans exactement un fichier (sa Référence) ; toute autre occurrence est une vue ou un renvoi. On ne recopie jamais une information de référence."
    test: Revue documentaire / 5S
    recette: inspection
  - id: EXG-FWK-P1-GOU_24
    domaine: OR
    core: true
    titre: Une vue ne recopie jamais
    critere: "Un document de type vue ne recopie jamais le contenu de ses Références : il les projette sous une perspective déclarée en tête (Source, Angle, Zoom) ; un contenu manquant enrichit d'abord la Référence."
    test: Revue documentaire
    recette: inspection
  - id: EXG-FWK-P1-GOU_25
    domaine: OR
    core: true
    titre: Zéro donnée d'état recopiée
    critere: "Aucune version, compteur ou statut n'est recopié dans un document de présentation : tout état renvoie à sa source (registres, Atelier)."
    test: Revue documentaire
    recette: inspection
  - id: EXG-FWK-P1-GOU_26
    domaine: OR
    core: true
    titre: Un README par répertoire
    critere: "Chaque répertoire du coffre porte sa carte locale (rôle, inventaire, renvois) ; le local renvoie au global, jamais l'inverse."
    test: Revue arborescence
    recette: inspection
  - id: EXG-FWK-P1-GOU_27
    domaine: OR
    core: true
    titre: Capitalisation FWK / TEC
    critere: "FWK ne capitalise que des principes et contrats ; TEC instancie. Une promotion TEC vers FWK passe par arbitrage explicite (critère de réutilisabilité), jamais par déplacement silencieux."
    test: arbitrages.json (contrôle des promotions)
    recette: auto
  - id: EXG-FWK-P1-GOU_28
    domaine: OR
    core: true
    titre: Niveaux de test déclarés
    critere: "Toute EXG peut porter test_niveau (unit|integration|nonreg) ; le registre des tests vérifie la cohérence marqueur/déclaration avant commit."
    test: 04-Scripts/build_tests_registry.py
    recette: auto
  - id: EXG-FWK-P1-GOU_29
    domaine: OR
    core: true
    titre: Noms de documents sans numéros
    critere: "Les documents de pilotage portent des noms parlants en MAJUSCULES (casse signal), sans préfixe numérique ; l'ordre de lecture est porté par la CARTE, pas par les noms."
    test: Revue arborescence
    recette: inspection
  - id: EXG-FWK-P1-GOU_30
    domaine: OR
    core: true
    titre: La saga précède, les specs font foi
    critere: "Le scénario est l'amont narratif de la Roadmap et ne déclare aucune exigence ; toute exigence vit dans les specs et le registre."
    test: 04-Scripts/build_registry.py (aucune EXG hors specs)
    recette: auto
  - id: EXG-FWK-P1-GOU_31
    domaine: OR
    core: true
    titre: Centralisation des arbitrages
    critere: "Les décisions d'arbitrage vivent uniquement dans arbitrages.json ; les specs les matérialisent par ligne datée, UID barré et renvoi, sans dupliquer le motif."
    test: 04-Scripts/build_registry.py (application des arbitrages)
    recette: auto
  - id: EXG-FWK-P1-GOU_32
    domaine: OR
    core: true
    titre: Builder fail-fast
    critere: "Frontmatter YAML invalide ou spec collectée avec zéro exigence interrompt le build ; aucune perte silencieuse n'est tolérée."
    test: 04-Scripts/build_registry.py (code d'erreur)
    recette: auto
  - id: EXG-FWK-P1-GOU_33
    domaine: OR
    core: true
    titre: Localisabilité et stabilité des fichiers de test
    critere: "Tout fichier test_*.py possède un basename unique dans 03-Application/Test/ et est rangé dans la famille qui porte sa recette : assistance fonctionnelle, moteur/module/fonction, interface d’intégration ou socle transverse. La phase et les EXG recettées sont déclarées dans les docstrings et les registres, jamais déduites du nom du fichier. Tout déplacement suit un mapping arbitré et préserve les ancres."
    test: "04-Scripts/build_tests_registry.py ; contrôles positif et négatifs dans 03-Application/Test/Socle_Transverse/test_dette_gouvernance.py"
    recette: auto
  - id: EXG-FWK-P1-GOU_34
    domaine: OR
    core: true
    titre: La preuve rejoint la déclaration
    critere: "Un test qui recette un comportement déclaré nulle part n'est pas rattachable par complaisance : le comportement est d'abord déclaré dans la spec compétente, puis le test l'ancre."
    test: 04-Scripts/build_vue_ancrages.py (ancres fantômes à zéro)
    recette: auto
  - id: EXG-FWK-P1-GOU_35
    domaine: OR
    core: true
    titre: Giron unique des tests
    critere: "Tout fichier test_*.py vit dans 03-Application/Test/ ; le registre scanne tout 03-Application et signale tout test hors giron."
    test: 04-Scripts/build_tests_registry.py (violations giron)
    recette: auto
  - id: EXG-FWK-P1-GOU_36
    domaine: OR
    core: true
    titre: Frontmatter = Référence unique
    critere: "La déclaration d'une exigence vit une seule fois, dans le frontmatter de sa spec ; la table §4 est une vue générée (marqueurs GENERATED) jamais éditée ; même loi pour toute future représentation."
    test: 04-Scripts/build_tables_specs.py (marqueurs GENERATED)
    recette: auto
mise_a_niveau:
  - "2026-11-23 — S2 : GOU_14-17 et GOU_23 deviennent des renvois vers T-R_1-4 / T-R_7 (déclarations canoniques T-RBOX)"
  - "2026-11-23 — S5 (cadrage P9) : GOU_10/GOU_19/GOU_21 deviennent des renvois vers RUL_4 / T-R_6 / ABO_2 (déclarations canoniques dans leurs specs les plus spécifiques)"
renvois:  # exigences déclarées canoniquement ailleurs — non dupliquées ici
  - EXG-FWK-P1-GOU_14
  - EXG-FWK-P1-GOU_15
  - EXG-FWK-P1-GOU_16
  - EXG-FWK-P1-GOU_17
  - EXG-FWK-P1-GOU_23
  - EXG-FWK-P5-RUL_4
  - EXG-FWK-P1-T-R_6
  - EXG-FWK-P2-ABO_2


---


## 📖 1. Résumé Exécutif & Glossaire

### 1.1 Objectif

La présente spécification établit le cadre de gouvernance documentaire, organisationnel et technique pour le Dynamic Knowledge Graph (DKG) CyberSec. Elle définit le cycle de vie des exigences (`EXG-`), le découpage tripartite des spécifications, fixe la taxonomie officielle des domaines et établit les contraintes de sobriété hardware, d'isolation TLP et de qualité sémantique automatisée.

### 1.2 Glossaire Métier & Technique

| **Acronyme / Terme** | **Définition Complète**     | **Contextualisation DKG**                                                                                            |
| -------------------- | --------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| **DKG**              | Dynamic Knowledge Graph     | Graphe de connaissances dynamique unifiant cartographie SI et CTI.                                                   |
| **SSOT**             | Single Source of Truth      | Centralisation des configurations, URIs et taxonomies dans un référentiel unique.                                   |
| **Air-Gapped**       | Environnement Isolé         | Exécution 100 % hors-ligne, sans aucun accès au réseau externe.                                                      |
| **CWA**              | Closed World Assumption     | Hypothèse du monde clos utilisée pour la validation SHACL stricte.                                                   |
| **TBox / ABox**      | Terminology / Assertion Box | Schéma ontologique master (`dkg:`) vs Graphe d'instances réelles.                                                    |
| **TLP**              | Traffic Light Protocol      | Protocole de partage et de restriction de l'information (CLEAR/AMBER/RED).                                           |
| **Pydantic V2**      | Boundary Validation         | Couche de typage et de validation au runtime garantissant le principe _Fail-Fast_ à la frontière des modules Python. |

## 🎯 2. Périmètre & Principes Directeurs

Cette spécification s'applique de manière **transversale à toutes les phases du projet**. Aucun code Python, graphe Turtle ou pipeline CI/CD ne peut déroger aux principes ci-dessous.

### 2.1 Principes Fondamentaux

1. **Spec-Driven First** : La spécification précède systématiquement le code et l'ontologie (`EXG-FWK-P1-GOU_1`).
    
2. **Accessibilité & Alignement Métier** : Le découpage documentaire permet au SOC de valider les règles métier (`SPEC-METIER`) sans barrière technique OWL/RDF (`SPEC-TECH`).
    
3. **Souveraineté & Sobriété Hardware** : Exécution locale sur machine standard (16 Go RAM) en mode strictement hermétique (`EXG-FWK-P5-RUL_4`).
    

## 📐 3. Architecture Documentaire Tripartite

Pour garantir la lisibilité par toutes les parties prenantes, la documentation est structurée selon trois niveaux d'abstraction stricts :

```text
docs/specs/
├── 01_TRANSVERSAL/
│   ├── SPEC-FWK-P1_Gouvernance_01.md
│   ├── SPEC-FWK-P1_T-RBox_SHACL_01.md
│   └── SPEC-FWK-P2_ABox_01.md
│   └── .....
├── 02_USECASE_METIER/
│   ├ SPEC-MET-P2_CARTO_01_Cartographie_Infractructure.md
│   └── .....
└── 03_USECASE_TECHNIQUE/
    ├── SPEC-TEC-P2_ABOX_01_Instanciation_ABox_Cyber.md
    └── ....
```
- **Niveau 1 — Socle Transversal (`SPEC-SOCLE-[NUM]`)** : Invariants applicables à tous les cas d'usage (Règles d'organisation, TBox Master, contraintes SHACL globales et politiques TLP).
    
- **Niveau 2 — Cas d'Usage Métier (`SPEC-METIER-[UC]`)** : Déclinaison fonctionnelle dédiée aux analystes SOC et CTI (Kill Chains, scénarios d'attaque, requêtes SPARQL de détection).
    
- **Niveau 3 — Cas d'Usage Technique (`SPEC-TECH-[UC]`)** : Spécification d'implémentation pour l'équipe DevSecOps (triplets RDF, règles SWRL/Inférence, scripts Python et assertions Pytest).
    

## 📐 4. Spécifications Formelles & Règles Métier

### 4.1 Organisation, Architecture & Sobriété Hardware

- **Spec-Driven First [`EXG-FWK-P1-GOU_1`]** : Aucun code, script ou fichier ontologique ne peut être produit ou modifié sans une spécification formelle préalable (`SPEC-FWK`, `SPEC-MET` ou `SPEC-TEC`).
    
- **Parité Binaire Master/Snapshot [`EXG-FWK-P1-GOU_2`]** : Les données maîtres dans `02-Donnees/Master_Transversal/` doivent posséder une empreinte identique aux snapshots figés dans `02-Donnees/Snapshots_Phases/`.
    
- **Traçabilité par Phase [`EXG-FWK-P1-GOU_3`]** : Chaque phase dispose de son dossier dédié avec traçabilité complète à travers 4 briques (Framework, Instanciation, Data, Scripts).
    
- **Gatekeeper Inter-Phase [`EXG-FWK-P1-GOU_4`]** : L'ouverture d'une Phase N est conditionnée par la validation du formulaire de cadrage et le contrôle de clôture de la Phase N-1.
    
- **Source Unique de Vérité (SSOT) [`EXG-FWK-P1-GOU_5`]** : L'intégralité des chemins, namespaces RDF et seuils applicatifs doivent être importés exclusivement depuis `03-Application/config.py`. Aucun chemin _hardcodé_ n'est toléré.
    
- **Double Export Safe Sync [`EXG-FWK-P1-GOU_6`]** : Chaque pipeline produit d'abord son livrable dans `Snapshots_Phases/`, puis le synchronise vers `Master_Transversal/` en vérifiant l'impossibilité de conflit (`if snapshot.resolve() != master.resolve():`).
    
- **Inférence Économe & Air-Gapped [`EXG-FWK-P5-RUL_4`]** : L'inférence du POC (graphe, règles, NER, agent vectoriel) doit s'exécuter localement sur un PC standard (16 Go RAM, sans GPU dédié). Les accès externes au runtime sont strictly interdits.
    
- **Validation aux Frontières (Boundary Validation) [`EXG-FWK-P1-GOU_7`]** : Toute donnée structurée ou semi-structurée entrant dans l'application doit être validée et typée par un modèle Pydantic V2 (`BaseModel` ou `BaseSettings`) avant d'être convertie en triplets RDF/RDFLib ou consommée par les moteurs d'inférence.
    
- **Unicité et Conformité des Domaines [`EXG-FWK-P1-GOU_8`]** : Tout code de domaine utilisé dans le coffre Obsidian, le code Python ou les graphes RDF doit obligatoirement figurer dans la table de la section 4.4.
    
- **Formatage des Identifiants d'Exigences [`EXG-FWK-P1-GOU_9`]** : Tout identifiant d'exigence doit respecter la forme `EXG-[CODE_DOMAINE]-[INDEX]` où `CODE_DOMAINE` est un domaine officiel validé.
    

### 4.2 Sécurité & Cloisonnement TLP

- **Marquage TLP Obligatoire [`EXG-FWK-P1-GOU_11`]** : Tout artefact (document Markdown, graphe Turtle) doit arborer son tag TLP explicite (`TLP:CLEAR`, `TLP:AMBER`, `TLP:RED`).
    
- **Isolation des Snapshots [`EXG-FWK-P1-GOU_12`]** : Les snapshots de jalons validés sont figés et conservés de façon immuable.
    
- **Souveraineté & Modèles Locaux [`EXG-TEC-P5-NER_4`]** : Les modèles d'embeddings et de NER s'exécutent entièrement hors-ligne via le cache local `03-Application/models/cache/`.
    
### 4.3 Normes Sémantiques, TBox & Qualité 
> ⚠️ Rév. 2 : nomenclature alignée sur le registre des exigences (frontmatter YAML). 
> Les identifiants historiques `EXG-TB-*` / `EXG-QU-*` / `EXG-SH-*` sont retirés : 
> toute exigence citée dans ce document DOIT exister dans le frontmatter. 
 
- **Namespace & Séparateur [`EXG-FWK-P1-GOU_14`]** : Espace de noms racine unique avec séparateur `#` pour la TBox (T-RBox : `EXG-FWK-P1-T-R_1`). 
- **Typage OWL Strict [`EXG-FWK-P1-GOU_15`]** : Typage formel obligatoire (`owl:Class`, `owl:ObjectProperty`, `owl:DatatypeProperty`) — T-RBox : `EXG-FWK-P1-T-R_2`. 
- **Domaine & Portée Explicites [`EXG-FWK-P1-GOU_16`]** : Interdiction de déclarer une propriété sans `rdfs:domain` ni `rdfs:range` — T-RBox : `EXG-FWK-P1-T-R_3`. 
- **Inverses RBox [`EXG-FWK-P1-GOU_17`]** : Déclaration obligatoire de la propriété inverse via `owl:inverseOf` — T-RBox : `EXG-FWK-P1-T-R_4`. 
- **Couche Lexicale SKOS [`EXG-FWK-P1-GOU_18`]** : Présence obligatoire de `skos:prefLabel` (FR/EN) et `skos:definition` sur toute classe et propriété. 
- **Couverture SHACL [`EXG-FWK-P1-GOU_19`]** : Validation SHACL couvrante sur l'ensemble du schéma (T-RBox : `EXG-FWK-P1-T-R_6`). 
- **Conformité Données CWA [`EXG-FWK-P1-GOU_20`]** : Validation des datatypes, longueurs et plages sous Closed World Assumption. 
- **Sanity Check Automatisé [`EXG-FWK-P1-GOU_21`]** : Absence totale de violation de sévérité `sh:Violation`. 
- **Vocabulaire TBox First [`EXG-FWK-P1-GOU_22`]** : Zéro prédicat ou classe hors-TBox Master utilisé dans le projet (contrôlé par test NonReg). 
- **Shapes Structurales [`EXG-FWK-P1-GOU_23`]** : Méta-shapes de validation intégrées au schéma (T-RBox : `EXG-FWK-P1-T-R_7`).``

### 4.4 Taxonomie Officielle des Domaines & Conventions ID

#### 4.4.1 Référentiel des Domaines Autorisés (SSOT)

Tout composant, fichier de spécification, dictionnaire YAML ou code Python **doit obligatoirement** rattacher ses exigences à l'un des domaines officiels ci-dessous [`EXG-FWK-P1-GOU_8`]. L'ajout d'un nouveau domaine nécessite un amendement de cette spécification de Gouvernance.

| **Code Domaine** | **Nom Complet**             | **Description & Périmètre**                                                      | **Exemples de Périmètre**                                        |
| ---------------- | --------------------------- | -------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| **`CT`**         | Cyber Threat Intelligence   | Modélisation des données CTI externes, vulnérabilités et menaces.                | CVE, CWE, CAPEC, CISA KEV, scores CVSS.                          |
| **`HW`**         | Hardware & Infrastructures  | Contraintes matérielles, d'exécution locale et de performance système.           | Limites RAM 16 Go, absence de GPU, mode Air-Gapped.              |
| **`IN`**         | Inférence & Graph Analytics | Règles de raisonnement sémantique, déduction de liens et calculs de propagation. | Détection de cascade de risque, classe `HighRiskAsset`.          |
| **`OR`**         | Organisation & Processus    | Gouvernance du projet, méthodologie Spec-Driven et standards de livraison.       | Traçabilité des phases, conventions Git, parité Master/Snapshot. |
| **`QU`**         | Qualité & Conformité        | Règles de validation de la qualité des données et métriques d'intégrité.         | Contrôles pySHACL, fermetures CWA, 0 violation SHACL.            |
| **`SE`**         | Sécurité & Isolation        | Étanchéité, marquage TLP et politiques de contrôle d'accès aux graphes.          | Ségrégation TLP:CLEAR vs TLP:RED, isolation des snapshots.       |
| **`SH`**         | SHACL Shapes                | Modélisation abstraite et concrète des formes de validation de structures.       | `sh:NodeShape`, `sh:PropertyShape`, méta-shapes.                 |
| **`TB`**         | TBox & Ontologies Master    | Définition formelle des classes, propriétés, relations inverses et SKOS.         | Classes OWL, `rdfs:domain`/`range`, `owl:inverseOf`, SKOS.       |
| **`TEC`**        | Technique & Core Framework  | Socle applicatif, gestion des types de données, immutabilité et bas niveau.      | Schemas Pydantic V2, horodatage UTC, immutabilité payloads.      |

> ⚠️ **Règle de nettoyage 5S (Remplacement des codes obsolètes) :**
> 
> - Remplacer **`SEC`** par **`SE`** (Sécurité & Isolation).
>     
> - Remplacer **`IA`** par **`IN`** (Inférence) ou **`CT`** selon le cas d'usage.
>     
> - Le code temporaire **`XX`** est strictement interdit en version approuvée.
>     

#### 4.4.2 Convention de Nommage des IDs [`EXG-FWK-P1-GOU_9`]

Toute exigence doit respecter la forme regex : `^EXG-([A-Z]{2,4})-[0-9]{2,3}$` (exemples : `EXG-FWK-P1-T-R_1`, `EXG-TEC-P5-NER_4`, `EXG-FWK-P1-GOU_8`).

## 📊 5. Matrice Synthétique des Exigences (Index de Traçabilité)

<!-- GENERATED:TABLE_EXG ne pas éditer -->
| EXG | Domaine | Core | Titre | Critère | Test | Recette |
| :--- | :--: | :--: | :--- | :--- | :--- | :--: |
| `EXG-FWK-P1-GOU_1` | OR | ✅ | Spec-Driven Development | Mise à jour SPEC obligatoire avant toute modification de code. | Revue Git / Audit | inspection |
| `EXG-FWK-P1-GOU_2` | OR |  | Parité Master / Snapshot | Empreinte binaire identique entre Master et Snapshot. | Control Hash / CI | auto |
| `EXG-FWK-P1-GOU_3` | OR | ✅ | Standard Traçabilité Phase | Découpage strict des livrables selon les 4 briques projet. | Inspection Dossiers | inspection |
| `EXG-FWK-P1-GOU_4` | OR | ✅ | Gatekeeper Inter-Phase | Validation préalable du formulaire de cadrage inter-phase. | Validation Cadrage | inspection |
| `EXG-FWK-P1-GOU_5` | OR | ✅ | Architecture SSOT (config.py) | Centralisation stricte des répertoires et URIs dans config.py. | Test Python / AST | auto |
| `EXG-FWK-P1-GOU_6` | OR | ✅ | Double Export Anti-Collision | Synchronisation Snapshot -> Master sans erreur SameFileError. | Execution Script | auto |
| `EXG-FWK-P1-GOU_7` | OR | ✅ | Validation aux Frontières (Pydantic) | Validation stricte des données entrantes/configs via Pydantic V2 avant conversion RDF. | Pytest / Pydantic ValidationError | auto |
| `EXG-FWK-P1-GOU_8` | OR | ✅ | Unicité et Conformité des Domaines | Tout code de domaine utilisé doit obligatoirement figurer dans la taxonomie officielle. | Pytest / Pydantic Enum Check / Linter Spec | auto |
| `EXG-FWK-P1-GOU_9` | OR | ✅ | Formatage des IDs | Format strict ^EXG-(FWK|MET|TEC)-P[0-9]+-[A-Z0-9]+(?:[-_][A-Z0-9]+)*$ rattaché à un domaine officiel, unique dans le registre. | Linter Regex / CI AST Check | auto |
| `EXG-FWK-P1-GOU_11` | SE | ✅ | Marquage TLP Obligatoire | Tag TLP présent sur tout document ou graphe Turtle. | Linter / Pytest | auto |
| `EXG-FWK-P1-GOU_12` | SE | ✅ | Isolation des Snapshots | Immuabilité des snapshots de jalons validés. | Droits Fichiers | inspection |
| `EXG-FWK-P1-GOU_13` | SE | ✅ | Air-Gapped & Modèles Locaux | Exécution MLOps/NLP 100% locale sans accès Internet runtime. | Check Réseau / Cache | inspection |
| `EXG-FWK-P1-GOU_18` | TB | ✅ | Couche Lexicale SKOS | Labels multilingues (FR/EN) et définitions SKOS. | Validation SKOS | auto |
| `EXG-FWK-P1-GOU_20` | QU | ✅ | Contrôle Conformité Données | Datatypes, plages et formats validés sous CWA. | pySHACL CWA | auto |
| `EXG-FWK-P1-GOU_22` | QU | ✅ | Vocabulaire TBox First | 0 prédicat hors-TBox Master utilisé dans le projet.[cite: 1] | Pytest (test_00)[cite: 1] | auto |
| `EXG-FWK-P1-GOU_23` | OR | ✅ | Domicile unique des informations | Toute information de référence vit dans exactement un fichier (sa Référence) ; toute autre occurrence est une vue ou un renvoi. On ne recopie jamais une information de référence. | Revue documentaire / 5S | inspection |
| `EXG-FWK-P1-GOU_24` | OR | ✅ | Une vue ne recopie jamais | Un document de type vue ne recopie jamais le contenu de ses Références : il les projette sous une perspective déclarée en tête (Source, Angle, Zoom) ; un contenu manquant enrichit d'abord la Référence. | Revue documentaire | inspection |
| `EXG-FWK-P1-GOU_25` | OR | ✅ | Zéro donnée d'état recopiée | Aucune version, compteur ou statut n'est recopié dans un document de présentation : tout état renvoie à sa source (registres, Atelier). | Revue documentaire | inspection |
| `EXG-FWK-P1-GOU_26` | OR | ✅ | Un README par répertoire | Chaque répertoire du coffre porte sa carte locale (rôle, inventaire, renvois) ; le local renvoie au global, jamais l'inverse. | Revue arborescence | inspection |
| `EXG-FWK-P1-GOU_27` | OR | ✅ | Capitalisation FWK / TEC | FWK ne capitalise que des principes et contrats ; TEC instancie. Une promotion TEC vers FWK passe par arbitrage explicite (critère de réutilisabilité), jamais par déplacement silencieux. | arbitrages.json (contrôle des promotions) | auto |
| `EXG-FWK-P1-GOU_28` | OR | ✅ | Niveaux de test déclarés | Toute EXG peut porter test_niveau (unit|integration|nonreg) ; le registre des tests vérifie la cohérence marqueur/déclaration avant commit. | 04-Scripts/build_tests_registry.py | auto |
| `EXG-FWK-P1-GOU_29` | OR | ✅ | Noms de documents sans numéros | Les documents de pilotage portent des noms parlants en MAJUSCULES (casse signal), sans préfixe numérique ; l'ordre de lecture est porté par la CARTE, pas par les noms. | Revue arborescence | inspection |
| `EXG-FWK-P1-GOU_30` | OR | ✅ | La saga précède, les specs font foi | Le scénario est l'amont narratif de la Roadmap et ne déclare aucune exigence ; toute exigence vit dans les specs et le registre. | 04-Scripts/build_registry.py (aucune EXG hors specs) | auto |
| `EXG-FWK-P1-GOU_31` | OR | ✅ | Centralisation des arbitrages | Les décisions d'arbitrage vivent uniquement dans arbitrages.json ; les specs les matérialisent par ligne datée, UID barré et renvoi, sans dupliquer le motif. | 04-Scripts/build_registry.py (application des arbitrages) | auto |
| `EXG-FWK-P1-GOU_32` | OR | ✅ | Builder fail-fast | Frontmatter YAML invalide ou spec collectée avec zéro exigence interrompt le build ; aucune perte silencieuse n'est tolérée. | 04-Scripts/build_registry.py (code d'erreur) | auto |
| `EXG-FWK-P1-GOU_33` | OR | ✅ | Localisabilité et stabilité des fichiers de test | Tout fichier test_*.py possède un basename unique dans 03-Application/Test/ et est rangé dans la famille qui porte sa recette : assistance fonctionnelle, moteur/module/fonction, interface d’intégration ou socle transverse. La phase et les EXG recettées sont déclarées dans les docstrings et les registres, jamais déduites du nom du fichier. Tout déplacement suit un mapping arbitré et préserve les ancres. | 04-Scripts/build_tests_registry.py ; contrôles positif et négatifs dans 03-Application/Test/Socle_Transverse/test_dette_gouvernance.py | auto |
| `EXG-FWK-P1-GOU_34` | OR | ✅ | La preuve rejoint la déclaration | Un test qui recette un comportement déclaré nulle part n'est pas rattachable par complaisance : le comportement est d'abord déclaré dans la spec compétente, puis le test l'ancre. | 04-Scripts/build_vue_ancrages.py (ancres fantômes à zéro) | auto |
| `EXG-FWK-P1-GOU_35` | OR | ✅ | Giron unique des tests | Tout fichier test_*.py vit dans 03-Application/Test/ ; le registre scanne tout 03-Application et signale tout test hors giron. | 04-Scripts/build_tests_registry.py (violations giron) | auto |
| `EXG-FWK-P1-GOU_36` | OR | ✅ | Frontmatter = Référence unique | La déclaration d'une exigence vit une seule fois, dans le frontmatter de sa spec ; la table §4 est une vue générée (marqueurs GENERATED) jamais éditée ; même loi pour toute future représentation. | 04-Scripts/build_tables_specs.py (marqueurs GENERATED) | auto |
<!-- /GENERATED:TABLE_EXG -->
## 🛡️ 6. Outillage, CI/CD & Traçabilité Pytest

L'ensemble des exigences est vérifié automatiquement à chaque commit via la suite de tests unitaires et d'intégration[cite: 1] :

- **Centralisation de Configuration** : `03-Application/config.py`
    
    [cite: 1]
    
- **Moteur de Validation SHACL** : Executé via `pyshacl` sur la TBox Master et les ABox d'instances[cite: 1].
    
- **Suites de Tests Pytest** :
    
    - `tests/test_00_governance_and_tbox.py` (Vérifie `EXG-OR-*`, `EXG-TB-*`, `EXG-QU-04`)[cite: 1]
        
    - `tests/test_01_shacl_and_quality.py` (Vérifie `EXG-TEC-P5-NER_3` à `03`, `EXG-FWK-P1-T-R_7`)[cite: 1]
        
    - `tests/test_02_security_and_tlp.py` (Vérifie `EXG-MET-P3-SIL_2` à `03`)[cite: 1]
        

## 📚 7. Documents Liés & Références

- **[TEMPLATE_SPECIFICATION]** : Modèle unifié de rédaction des spécifications du projet.[cite: 1]
    
- **[SPEC-FWK-01]** : Spécification du Framework TBox, RBox et Contraintes SHACL Globale.[cite: 1]
    
- **[SPEC-MET-UC02]** : Scénario d'Attaque Silent Cascade (Description Métier SOC).[cite: 1]
    
- **[SPEC-TEC-UC03]** : Instanciation & Raisonnement (Propagation Silent Cascade).[cite: 1]