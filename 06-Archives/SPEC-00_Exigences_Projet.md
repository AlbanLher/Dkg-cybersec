# 📜 SPEC-00 — Cadre Global de Gouvernance & Matrice des Exigences Projet

> **Classification** : `TLP:AMBER`  
> **Statut** : 🟢 Approuvé  
> **Domaine Principal** : Meta-Framework & Gouvernance DKG (`OR`, `SE`, `HW`)  
> **Matrice de Rattachabilité** : `EXG-OR-*`, `EXG-SE-*`, `EXG-HW-*`, `EXG-TB-*`, `EXG-QU-*`, `EXG-SH-*`

---

## 📖 1. Glossaire des Acronymes

| Acronyme | Définition Complète | Contextualisation DKG |
| :--- | :--- | :--- |
| **DKG** | Dynamic Knowledge Graph | Graphe de connaissances dynamique unifiant CTI, SI et vulnérabilités. |
| **SDD** | Spec-Driven Development | Développement intégralement piloté par les spécifications formelles. |
| **SSOT** | Single Source of Truth | Source de vérité unique centralisée dans `03-Application/config.py`. |
| **MITM** | Man-In-The-Middle Agent | Agent d'alignement vectoriel local vérifiant la conformité ontologique. |
| **SLM** | Small Language Model | Modèle de langage compact (ex: Mistral 7B) exécutable en local/Air-Gapped. |
| **CWA** | Closed World Assumption | Hypothèse du monde fermé appliquée pour les validations de contraintes SHACL. |
| **TLP** | Traffic Light Protocol | Standard de classification de la sensibilité des données (`CLEAR`, `AMBER`, `RED`). |

---

## 🎯 2. Objet & Portée

La présente spécification constitue le **document cadre (spécification mère)** du projet DKG-CyberSec. Elle fixe :
1. Les exigences fondamentales de gouvernance, de qualité, d'architecture MLOps et de sécurité applicables à l'ensemble du dépôt.
2. Les contraintes d'exécution stricte en environnement souverain **100% Air-Gapped / Offline** et sobre en ressources (PC 16 Go RAM sans GPU dédié pour l'inférence).
3. Les critères d'acceptabilité pour la validation automatisée (Pytest, SHACL, parité Master/Snapshot, alignement TBox).
4. Le sas de qualification (**Gatekeeper**) régissant la transition entre les différentes phases/vagues du projet.

---

## 🏷️ 3. Conventions de Nommage & Identifiants

Pour garantir une traçabilité sans faille entre les exigences, le code source et les artefacts RDF, les conventions de nommage suivantes sont rendues obligatoires :

### 3.1 Identifiants d'Exigences (`EXG-[DOMAINE]-[NUMERO]`)
* **Format** : `EXG-[XX]-[09]` (ex: `EXG-OR-01`, `EXG-TB-03`, `EXG-AG-02`).
* **Règle** : Toute règle ou critère d'acceptation doit utiliser le code sur 2 lettres correspondant à son domaine officiel (voir Annexe A).

### 3.2 Représentation dans le Code Python
* **Scripts & Modules** : Nommage en `snake_case` préfixé par la phase ou le composant (ex: `generate_phase5_inference.py`, `mitm_agent.py`).
* **Fonctions de Test Pytest** : Nommage explicite intégrant le domaine ou l'identifiant (ex: `test_EXG_QU_04_tbox_vocabulary()` ou `test_00_strict_tbox_vocabulary_compliance()`).
* **Variables de Configuration** : Constantes système en `UPPER_SNAKE_CASE` dans `config.py` (ex: `TBOX_MASTER_PATH`, `MITM_SIMILARITY_THRESHOLD`).

### 3.3 URIs & Termes Ontologiques (TBox / ABox)
* **Classes OWL & Datatypes** : `PascalCase` (ex: `dkg:HighRiskAsset`, `dkg:ThreatActor`, `dkg:SoftwareComponent`).
* **Propriétés & Relations** : `camelCase` (ex: `dkg:hasThreatPattern`, `dkg:exploitsVulnerability`).
* **Instances (ABox)** : `snake_case` ou identifiants uniques alphanumériques préfixés (ex: `dkg_data:asset_srv_web_01`).

---

## 📐 4. Spécifications Formelles & Règles Métier

### 4.1 Organisation, Architecture & Sobriété Hardware
* **Spec-Driven First** `[EXG-OR-01]` : Aucun code, script ou fichier ontologique ne peut être produit ou modifié sans une spécification formelle préalable (`SPEC-XX` ou `SPEC-UC-XX`).
* **Parité Binaire Master/Snapshot** `[EXG-OR-02]` : Les données maîtres dans `02-Donnees/Master_Transversal/` doivent posséder une empreinte identique aux snapshots figés dans `02-Donnees/Snapshots_Phases/`.
* **Traçabilité par Phase** `[EXG-OR-03]` : Chaque phase dispose de son dossier dédié avec traçabilité complète à travers 4 briques (Framework, Instanciation, Data, Scripts).
* **Gatekeeper Inter-Phase** `[EXG-OR-04]` : L'ouverture d'une Phase/Vague $N$ est conditionnée par la validation du formulaire de cadrage et le contrôle de clôture de la Phase $N-1$.
* **Source Unique de Vérité (SSOT)** `[EXG-OR-05]` : L'intégralité des chemins, namespaces RDF et seuils applicatifs doivent être importés exclusivement depuis `03-Application/config.py`. Aucun chemin hardcodé n'est toléré.
* **Double Export Safe Sync** `[EXG-OR-06]` : Chaque pipeline produit d'abord son livrable dans `Snapshots_Phases/`, puis le synchronise vers `Master_Transversal/` en vérifiant l'impossibilité de conflit `SameFileError` (`if snapshot.resolve() != master.resolve():`).
* **Inférence Économe & Air-Gapped** `[EXG-HW-01]` : L'inférence du POC (graphe, règles, NER, agent vectoriel) doit s'exécuter localement sur un PC standard (16 Go RAM, sans GPU dédié). Les accès externes au runtime sont strictement interdits.

### 4.2 Sécurité & Cloisonnement TLP
* **Marquage TLP Obligatoire** `[EXG-SE-01]` : Tout artefact (document Markdown, graphe Turtle) doit arborer son tag TLP explicite (`TLP:CLEAR`, `TLP:AMBER`, `TLP:RED`).
* **Isolation des Snapshots** `[EXG-SE-02]` : Les snapshots de jalons validés sont figés et conservés de façon immuable.
* **Souveraineté & Modèles Locaux** `[EXG-SE-03]` : Les modèles d'embeddings et de NER s'exécutent entièrement hors-ligne via le cache local `03-Application/models/cache/`.

### 4.3 Normes Sémantiques, TBox & Qualité
* **Namespace & Séparateur** `[EXG-TB-01]` : Espace de noms racine unique avec séparateur `#` pour la TBox.
* **Typage OWL Strict** `[EXG-TB-02]` : Typage formel obligatoire (`owl:Class`, `owl:ObjectProperty`, etc.).
* **Domaine & Portée Explicites** `[EXG-TB-03]` : Interdiction de déclarer une propriété sans `rdfs:domain` ni `rdfs:range`.
* **Inverses RBox** `[EXG-TB-04]` : Déclaration obligatoire de la propriété inverse via `owl:inverseOf`.
* **Couche Lexicale SKOS** `[EXG-TB-05]` : Présence obligatoire de `skos:prefLabel` (FR/EN) et `skos:definition`.
* **Couverture SHACL** `[EXG-QU-01]` : Validation SHACL couvrante sur l'ensemble du schéma.
* **Conformité Données CWA** `[EXG-QU-02]` : Validation des datatypes, longueurs et plages sous Closed World Assumption.
* **Sanity Check Automatisé** `[EXG-QU-03]` : Absence totale de violation de sévérité `sh:Violation`.
* **Vocabulaire TBox First** `[EXG-QU-04]` : $0$ prédicat ou classe hors-TBox Master utilisé dans le projet (contrôlé par `test_00`).
* **Shapes Structurales** `[EXG-SH-01]` : Méta-shapes de validation intégrées au schéma.

---

## 📊 5. Matrice Synthétique des Exigences (Index de Traçabilité)

| Identifiant | Domaine | Intitulé de l'Exigence | Description & Critères d'Acceptation |
| :--- | :---: | :--- | :--- |
| **EXG-OR-01** | **`OR`** | **Spec-Driven Development** | Mise à jour SPEC obligatoire avant toute modification de code. |
| **EXG-OR-02** | **`OR`** | **Parité Master / Snapshot** | Empreinte binaire identique entre Master et Snapshot. |
| **EXG-OR-03** | **`OR`** | **Standard Traçabilité Phase** | Découpage strict des livrables selon les 4 briques projet. |
| **EXG-OR-04** | **`OR`** | **Gatekeeper Inter-Phase** | Validation préalable du formulaire de cadrage inter-phase. |
| **EXG-OR-05** | **`OR`** | **Architecture SSOT (`config.py`)** | Centralisation stricte des répertoires et URIs dans `config.py`. |
| **EXG-OR-06** | **`OR`** | **Double Export Anti-Collision** | Synchronisation Snapshot -> Master sans erreur `SameFileError`. |
| **EXG-HW-01** | **`HW`** | **Inférence Local Économe** | Exécution PC 16 Go RAM sans GPU dédié, Air-Gapped strict. |
| **EXG-SE-01** | **`SE`** | **Marquage TLP Obligatoire** | Tag TLP présent sur tout document ou graphe Turtle. |
| **EXG-SE-02** | **`SE`** | **Isolation des Snapshots** | Immuabilité des snapshots de jalons validés. |
| **EXG-SE-03** | **`SE`** | **Air-Gapped & Modèles Locaux** | Exécution MLOps/NLP 100% locale sans accès Internet runtime. |
| **EXG-TB-01** | **`TB`** | **Espace de Noms & Séparateur URI** | Namespace TBox unique avec séparateur `#`. |
| **EXG-TB-02** | **`TB`** | **Typage OWL Strict** | Typage formel obligatoire (`owl:Class`, `owl:ObjectProperty`, etc.). |
| **EXG-TB-03** | **`TB`** | **Déclaration Domaine & Portée** | `rdfs:domain` et `rdfs:range` obligatoires sur toute propriété. |
| **EXG-TB-04** | **`TB`** | **Sémantique RBox & Inverses** | Rôles inverses obligatoires via `owl:inverseOf`. |
| **EXG-TB-05** | **`TB`** | **Couche Lexicale SKOS** | Labels multilingues (FR/EN) et définitions SKOS. |
| **EXG-QU-01** | **`QU`** | **Couverture SHACL** | Validation SHACL couvrante sur l'ensemble du schéma. |
| **EXG-QU-02** | **`QU`** | **Contrôle Conformité Données** | Datatypes, plages et formats validés sous CWA. |
| **EXG-QU-03** | **`QU`** | **Sanity Check Automatisé** | $0$ violation `sh:Violation` au contrôle pySHACL. |
| **EXG-QU-04** | **`QU`** | **Vocabulaire TBox First** | $0$ prédicat hors-TBox Master utilisé dans le projet. |
| **EXG-SH-01** | **`SH`** | **Shapes Structurales Abstraites** | Méta-shapes de validation intégrées au schéma. |

---

## 🛡️ 6. Gouvernance, Outillage & Validation

* **Validation Automatisée** : Suite Pytest globale (`python -m pytest 03-Application/Test/`).
* **Seuil de Tolérance CI/CD** : $0$ erreur de parité binaire, $0$ violation SHACL, $100\%$ de tests verts.
* **Artefacts Produits** : `PhasesProjet.md`, `Cadrage_Checklist.md`, Rapports Markdown avec métriques RDF et schémas Mermaid.

---

## 📚 7. Pour aller plus loin (Ressources Pédagogiques)

* **[FIRST] Traffic Light Protocol (TLP) Standard** : [FIRST TLP v2.0](https://www.first.org/tlp/)
* **[W3C] SHACL Recommendation** : [W3C SHACL](https://www.w3.org/TR/shacl/)

---

## 📑 Annexe A : Index Officiel des Domaines d'Exigences (`EXG-[XX]-##`)

|   Code   | Catégorie              | Libellé du Domaine            | Périmètre & Description                                                                                        |
| :------: | :--------------------- | :---------------------------- | :------------------------------------------------------------------------------------------------------------- |
| **`OR`** | **Méta / Gouvernance** | Organisation & Processus      | Spec-Driven Development, SSOT (`config.py`), parité Master/Snapshot, Gatekeepers, double export safe.          |
| **`SE`** | **Méta / Gouvernance** | Sécurité, TLP & Souveraineté  | Cloisonnement TLP (`CLEAR`, `AMBER`, `RED`), isolation des Snapshots, exécution 100% Air-Gapped / Offline.     |
| **`HW`** | **Méta / Gouvernance** | Hardware & Ressources Local   | Exécution sur PC 16 Go RAM sans GPU dédié (inférence), GPU réservé au Fine-Tuning SLM.                         |
| **`TB`** | **Knowledge Graph**    | TBox & Ontologie Master       | Classes OWL2, propriétés, domaines/portées, hiérarchies, inverses RBox, métadonnées SKOS.                      |
| **`QU`** | **Knowledge Graph**    | Qualité, SHACL & Conformité   | Formes SHACL sous CWA, absence de `sh:Violation`, règle "TBox First" (0 prédicat orphelin).                    |
| **`CT`** | **Knowledge Graph**    | Ingestion CTI & Superposition | Référentiels externes (NVD, MITRE ATT&CK, CISA KEV), superposition sémantique cross-TLP.                       |
| **`IN`** | **Knowledge Graph**    | Inférence & Raisonnement      | Moteur pySHACL Advanced, règles SPARQL CONSTRUCT / SWRL, déductions `HighRiskAsset`, héritage TLP.             |
| **`NE`** | **Agent & Runtime IA** | Extraction NER & Text Mining  | Extraction d'entités/relations depuis bulletins bruts (PDF/blogs), mapping RDF, seuil de confiance $\ge 0.85$. |
| **`EM`** | **Agent & Runtime IA** | Embeddings & Vectorisation    | Indexation sémantique des sous-graphes, bases vectorielles locales, Agent MITM d'alignement.                   |
| **`AG`** | **Agent & Runtime IA** | Agent Copilot & GraphRAG      | Natural Language to SPARQL, Fine-Tuning SLM, explicabilité (traces de preuves en triples RDF), Ragas.          |
| **`RT`** | **Agent & Runtime IA** | Real-Time Streaming & SOAR    | Ingestion continue SIEM/EDR en RDF, génération de playbooks Sigma/YARA, boucle *Human-in-the-Loop*.            |