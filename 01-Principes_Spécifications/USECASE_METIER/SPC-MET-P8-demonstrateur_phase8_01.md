---
type: spec
reference: SPC-MET-P8-demonstrateur_phase8_01
revision: 2
titre: Spécification d'IHM et Démonstrateur Phase 8
titre_court: demonstrateur_phase8
description: Spécification d'intégration fonctionnelle, IHM et d'orchestration pour le démonstrateur Phase 8 (Ciblage réseau, tri-boîtes TTL, Green IT et validation HITL).
phase_code: P8
phase_nom: Orchestration MCP & Moteurs d'Agents Souverains
statut: 🟢 PASSED
portee: USECASE_METIER
public_vise:
  - Architectes Ontologues
  - Développeurs DevSecOps
  - Analystes CTI / SOC
  - Lead Tech IHM
exigences:
  - id: EXG-MET-P8-DEM_1
    domaine: MET
    core: true
    titre: Agencement Tri-Boîtes TTL & Bilan NL
    critere: Visualisation IHM des 3 zones TTL côte à côte (TBox, ABox, CTI) et génération du bilan de risques/obsolescence sous les boîtes.
    test: E2E Playwright / Pytest UI
    recette: auto
  - id: EXG-MET-P8-DEM_2
    domaine: TEC
    core: true
    titre: Consigne de Ciblage Réseau IHM
    critere: "Les cases à cocher agissent comme consigne réseau. Si 0 case cochée : 0 requête HTTP émise sur le réseau."
    test: Pytest Mock Network Logs
    recette: auto
  - id: EXG-MET-P8-DEM_3
    domaine: SE
    core: true
    titre: Gatekeeper HITL pour Extension TBox
    critere: Toute proposition de Delta TBox (obsolescence/CVE) reste en attente de la validation explicite [Approuver & Fusionner].
    test: Pytest / SPARQL Assert
    recette: auto
  - id: EXG-MET-P8-DEM_4A
    domaine: MET
    core: true
    titre: Message didactique unique
    critere: Un message didactique en tête de page explicite chaque étape (« ce qui s'est passé / à retenir »), mis à jour à chaque action (connexion, toggle, coche, analyse, approbation).
    test: Pytest UI
    recette: auto
  - id: EXG-MET-P8-DEM_4B
    domaine: MET
    core: true
    titre: Vue graphique dynamique Mermaid
    critere: La TBox propose une vue graphique (classes) ET la vue superposition par alerte (flowchart TD vertical, nœuds internes TLP:RED / externes TLP:CLEAR, nature de liaison formelle vs implicite ⚠️).
    test: Pytest / endpoint /superposition/graph
    recette: auto
  - id: EXG-MET-P8-DEM_4C
    domaine: SE
    core: true
    titre: Exclusion .private/ (TLP:RED)
    critere: Le mode « PC Hôte » écrit toute donnée de scan dans .private/ (DIR_PRIVATE_RED), exclu du versionnement Git (".private" in .gitignore) et des métriques de frugalité.
    test: Pytest / gitignore
    recette: auto
  - id: EXG-MET-P8-DEM_4D
    domaine: MET
    core: true
    titre: Carte Bulletin repliée
    critere: La carte « Bulletin Brut Ingesté » est repliée par défaut, dépliable en un clic.
    test: Recette visuelle
    recette: visuelle
  - id: EXG-MET-P8-DEM_4E
    domaine: MET
    core: true
    titre: Lisibilité fond sombre
    critere: Tout texte reste lisible sur fond sombre (contraste ≥ AA).
    test: Recette visuelle
    recette: visuelle
  - id: EXG-MET-P8-RES_1
    domaine: OR
    core: true
    titre: "Seed/Reset : les seeds ne sont jamais modifiés"
    critere: Toute écriture de démonstration vit dans un workset séparé ; POST /reset restaure le workset depuis les seeds et purge le buffer CTI ; les fichiers seed restent byte-identiques avant/après (recette vérifiée par test).
    test: Pytest / fixtures workset tmp
    recette: auto
  - id: EXG-MET-P8-DEM_5
    domaine: OR
    core: true
    titre: Audit trail HITL journalisé
    critere: Chaque décision HITL (APPROVE / REJECT / NOOP) est journalisée avec horodatage dans hitl_validation_audit.log (workset) ; le journal atteste l'absence d'écriture automatique (DEM_3).
    test: Pytest / lecture du log
    recette: auto
  - id: EXG-MET-P8-DEM_6
    domaine: SE
    core: true
    titre: Passerelle HITL unique (CLI + API)
    critere: "La décision de fusion vit dans UN SEUL endroit : core/hitm_gateway.py (approve_and_merge) ; les routes /tbox/merge et /tbox/reject sont des adaptateurs purs ; statut REJECTED uniforme 422 (delta vide OU non parsable) — le refus n'est jamais décidé côté route."
    test: Pytest / mock de la passerelle
    recette: auto
  - id: EXG-MET-P8-DEM_7
    domaine: TEC
    core: true
    titre: "Découpage v2 : adaptateurs purs"
    critere: "routes_phase8.py ne porte aucune logique métier : l'audit vit dans core/audit_engine.py, la confrontation dans core/confrontation.py, les vues Mermaid dans core/mermaid_views.py, les métriques de frugalité dans core/frugality_metrics.py — chaque module porte l'UID de son exigence en tête."
    test: Audit code / revue NonReg
    recette: inspection
  - id: EXG-MET-P8-CON_1
    code_exigence: EXG-P8-13
    domaine: MET
    domaine_nom: Démonstrateur & Confrontation
    core: true
    phase: P8
    titre: Confrontation Locale Exacte
    critere: Les findings ne proviennent QUE de la confrontation scan×CTI (l'inventaire local ne porte aucune vulnérabilité) ; le matching par version exacte ne produit aucun finding sur un composant non affecté.
    test: Pytest (test_phase8_confrontation.py)
    recette: auto
  - id: EXG-MET-P8-CON_2
    code_exigence: EXG-P8-14
    domaine: MET
    domaine_nom: Démonstrateur & Confrontation
    core: true
    phase: P8
    titre: Réversibilité & Idempotence de la Confrontation
    critere: purge_findings restaure l'inventaire pur (findings et fonds retirés) ; rejouer CONFRONTATION_1 ne duplique aucun finding.
    test: Pytest (test_phase8_confrontation.py)
    recette: auto
mise_a_niveau: "2026-11-23 — S1 : suppression des 6 re-déclarations malformées (titres cassés) ; les déclarations mères vivent dans leurs spec d'origine"
renvois:  # exigences déclarées canoniquement ailleurs — non dupliquées ici
  - EXG-FWK-P8-AGE_1
  - EXG-FWK-P8-AGE_2
  - EXG-FWK-P1-GOU_11
  - EXG-FWK-P1-GOU_13
  - EXG-FWK-P1-GOU_22
  - EXG-FWK-P1-GOU_5

---
# 📜 Spécification d'IHM et Démonstrateur Phase 8
## 📖 1. Résumé Exécutif & Glossaire
	
### 1.1 Objectif
Cette spécification définit l'architecture d'intégration et l'IHM du **démonstrateur de la Phase 8**. Elle concrétise l'orchestration souveraine entre la **TBox Master**, l'**ABox de l'équipement** (Foyer ou Scan local `127.0.0.1`), et le **fonds CTI TLP:CLEAR local**. Elle introduit un modèle d'ingestion économe piloté par l'IHM et un mécanisme de validation humaine **HITL (Human-In-The-Loop)** pour l'extension de l'ontologie.
	
### 1.2 Glossaire Métier & Technique

| Acronyme / Concept | Définition              | Contexte DKG                                                           |
| :----------------- | :---------------------- | :--------------------------------------------------------------------- |
| **DKG**            | Dynamic Knowledge Graph | Graphe de connaissances dynamique du projet.                           |
| **HITL**           | Human-In-The-Loop       | Validation humaine obligatoire avant modification de la TBox.          |
| **EOL**            | End-of-Life             | Statut d'obsolescence matérielle ou logicielle (ex: `endoflife.date`). |
| **CWA**            | Closed World Assumption | Validation SHACL stricte sans hypothèse d'information manquante.       |
| **SSOT**           | Single Source of Truth  | Source de vérité unique portée par `03-Application/config.py`.         |
	
---
	
## 🏗️ 2. Périmètre & Rôle de la Spécification
- **Positionnement dans l'Architecture** : Spécification d'Application / Cas d'Usage Métier (`USECASE_METIER`) articulant les briques `SPC-FWK-P8-agent_gardien_references_externes_01`, `SPC-FWK-P1-GOUV_01` et `SPC-TEC-P08-green_development_framework_01`.
- **Gouvernance & Validation** : Validé par l'Architecte Ontologue, le Lead Dev IHM et l'Analyste SOC.
	
	```mermaid
	graph TD
	    classDef clear fill:#e2f0cb,stroke:#388e3c,stroke-width:2px,color:#1b5e20;
	    classDef process fill:#e1f5fe,stroke:#0288d1,stroke-width:2px,color:#01579b;
	    classDef registry fill:#fff9c4,stroke:#fbc02d,stroke-width:2px,color:#f57f17;
	
	    JSON["external_sources.json<br>(Index du Catalogue)"]:::registry
	    IHM["IHM Démonstrateur<br>(Toggle Mode & Cases à Cocher)"]:::process
	    Agent["Agent Gardien & Ingestion"]:::process
	    
	    TBox["1. TBox Master (.ttl)"]:::clear
	    ABox["2. ABox Instance (.ttl)"]:::clear
	    CTI["3. CTI TLP CLEAR Local (.ttl)"]:::clear
	    
	    RAM["Moteur d'Inférence RAM<br>(Sous-Graphe Minimal ABox ∩ CTI)"]:::process
	    UI_Bilan["Rendu UI : Bilan NL & Validation HITL"]:::clear
	
	    JSON -->|Lecture Tooltips & Sources| IHM
	    IHM -->|Consigne Réseau -Si Coché-| Agent
	    Agent -->|Mise à Jour / Ingestion| CTI
	    
	    TBox --> RAM
	    ABox --> RAM
	    CTI -->|Triplets Locaux Pertinents| RAM
	    
	    RAM --> UI_Bilan
	```
	
	
## 📐 3. Spécifications Formelles & Règles
### 3.1 Axiomes, Layout IHM & Scénario Métier
	
1. Disposition Visuelle IHM (Layout Tri-Boîtes TTL)
	L'interface présente dans sa partie supérieure trois zones côte à côte de gauche à droite permettant de visualiser directement le code Turtle RDF :
	
	- Boîte 1 (Gauche) — TBox (Ontologie Master) : Vocabulaire dkg: décrivant les classes et propriétés.
	- Boîte 2 (Centre) — ABox (Instances) : Équipements instanciés selon le mode choisi (Toggle : Snapshot Foyer ou Scan Local 127.0.0.1).
	- Boîte 3 (Droite) — Données Externes TLP CLEAR : Fonds documentaire CTI/EOL local chargé à partir de TLP_CLEAR_CTI_External/*.ttl.
	
2. Découplage Stricte Réseau vs Raisonnement Local (Air-Gapped First)
	
	- Cases à cocher IHM (Consigne Réseau) : Elles n'agissent que comme une consigne d'interrogation distante. Seules les sources cochées déclenchent des requêtes web par l'Agent Gardien pour mettre à jour les fichiers .ttl locaux.
	- Raisonnement sur la Base Locale : Le moteur s'appuie toujours sur les fichiers .ttl locaux déjà disponibles sur disque.
	
	- Règle Frugale (0 source cochée) :
			❌ Réseau : 0 requête réseau émise.
			🟢 Mémoire RAM : Seuls les triplets CTI locaux pertinents pour l'ABox active sont chargés en mémoire (ABox∩CTI locale).
	
3. Bilan Synthétique NL & Validation HITL (Gatekeeper)
	
	- Bilan Synthétique NL (Sous les 3 boîtes) : Tableau récapitulatif identifiant l'Équipement, le Composant/Service, le Statut EOL / Menace CTI, et le Niveau de Gravité Rehaussé.
	- Boucle HITL d'Extension TBox : Si une vulnérabilité ou obsolescence est détectée, l'Agent Gardien propose un Delta TTL TBox. L'extension n'est injectée dans la TBox Master qu'après action explicite de l'opérateur via [Approuver & Fusionner].
4. Layout
L'onglet **« Audit & Raisonnement »** s'articule en 3 colonnes principales et 2 bandeaux inférieurs :

```
+-----------------------------------------+------------------------------+------------------------------+
| [Bandeau Supérieur] Toggle              | Checkboxes CTI (Dynamiques)  | [Bouton Lancer l'Analyse]    |
| (Foyer/Hôte)                            | ...                          | [RESET DEMO]                 |
|                                         | ...                          |                              |
[+------------------------------------+---+------------------------------+------------------------------+
| COLONNE 1 (GAUCHE)                 | COLONNE 2 (CENTRE)                | COLONNE 3 (DROITE)           |
| Ontologie TBox & Agent Gardien     | Instance ABox (TLP:RED)           | Menaces & Frugalité          |
|                                    |                                   |                              |
| - Pre: TBox Transversale (.ttl)    | - Pre: Graph ABox (.ttl)          | - Pre: Graph CTI (.ttl)      |
| - Card: Delta Agent Gardien (HITM) |   (Bordure Rouge TLP:RED)         | - Footer: Métriques octets/  |
|   [Approuver] / [Rejeter]          |   Mise à jour directe au Toggle   |   taux de frugalité          |
+------------------------------------+-----------------------------------+------------------------------+
| [Carte Bilan] Bilan Synthétique en Langage Naturel & Diagnostic                                       |
+-------------------------------------------------------------------------------------------------------+
| [Carte Bulletin] Bulletin Brut Ingesté (Affiché si source CTI cochée)                                 |
+-------------------------------------------------------------------------------------------------------+
| [Graph mermaid]                                                                                       |
+-------------------------------------------------------------------------------------------------------+


```



### 3.2 Directives d'Implémentation Code & Scripts
	
- Centralisation des Chemins (config.py) : Utilisation des variables SSOT pour accéder au catalogue external_sources.json et au répertoire TLP_CLEAR_CTI_External/.
- Projections ABox Conformes : Les objets ABox générés par le scan local 127.0.0.1 ou le JSON Foyer doivent strictement respecter la structure dkg: déclarée dans la TBox Master (EXG-FWK-P1-GOU_22).



## 📊 4. Matrice des Exigences & Plan de Tests d'Intégration (EXG-)
Cette section regroupe l'ensemble des exigences vérifiées lors de la recette du démonstrateur : les **exigences héritées** des briques transversales et les **exigences propres** à l'IHM/intégration.
### 4.1 Exigences Propres au Démonstrateur (Nouvelles Exigences Métier & IHM)
	
| **UID**           | **ID**              | **Domaine** | Core/Non-Core | **Intitulé**                                   | **Description & Critère d'Acceptation**                                                                                                                                                                                                                                                           | **Mode de Test**                       |
| ----------------- | ------------------- | :---------: | :-----------: | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| EXG-MET-P8-DEM_1  | `EXG-MET-P8-DEM_1`  |    `MET`    |     Core      | Agencement Tri-Boîtes TTL & Bilan NL           | Visualisation IHM des 3 zones TTL côte à côte (TBox, ABox, CTI) et génération du bilan de risques/obsolescence sous les boîtes.                                                                                                                                                                   | E2E Playwright / Pytest UI             |
| EXG-MET-P8-DEM_2  | `EXG-MET-P8-DEM_2`  |    `TEC`    |     Core      | Consigne de Ciblage Réseau IHM                 | Les cases à cocher agissent comme consigne réseau. Si 0 case cochée : **0 requête HTTP émise** sur le réseau.                                                                                                                                                                                     | Pytest Mock Network Logs               |
| EXG-MET-P8-DEM_3  | `EXG-MET-P8-DEM_3`  |    `SE`     |     Core      | Gatekeeper HITL pour Extension TBox            | Toute proposition de Delta TBox (obsolescence/CVE) reste en attente de la validation explicite `[Approuver & Fusionner]`.                                                                                                                                                                         | Pytest / SPARQL Assert                 |
| EXG-MET-P8-DEM_4A | `EXG-MET-P8-DEM_4A` |    `MET`    |     Core      | Message didactique unique                      | Un message didactique en tête de page explicite chaque étape (« ce qui s'est passé / à retenir »), mis à jour à chaque action (connexion, toggle, coche, analyse, approbation).                                                                                                                   | Pytest UI                              |
| EXG-MET-P8-DEM_4B | `EXG-MET-P8-DEM_4B` |    `MET`    |     Core      | Vue graphique dynamique Mermaid                | La TBox propose une vue graphique (classes) ET la vue superposition par alerte (flowchart TD vertical, nœuds internes TLP:RED / externes TLP:CLEAR, nature de liaison formelle vs implicite ⚠️).                                                                                                  | Pytest / endpoint /superposition/graph |
| EXG-MET-P8-DEM_4C | `EXG-MET-P8-DEM_4C` |    `SE`     |     Core      | Exclusion .private/ (TLP:RED)                  | Le mode « PC Hôte » écrit toute donnée de scan dans .private/ (DIR_PRIVATE_RED), exclu du versionnement Git (".private" in .gitignore) et des métriques de frugalité.                                                                                                                             | Pytest / gitignore                     |
| EXG-MET-P8-DEM_4D | `EXG-MET-P8-DEM_4D` |    `MET`    |     Core      | Carte Bulletin repliée                         | La carte « Bulletin Brut Ingesté » est repliée par défaut, dépliable en un clic.                                                                                                                                                                                                                  | Recette visuelle                       |
| EXG-MET-P8-DEM_4E | `EXG-MET-P8-DEM_4E` |    `MET`    |     Core      | Lisibilité fond sombre                         | Tout texte reste lisible sur fond sombre (contraste ≥ AA).                                                                                                                                                                                                                                        | Recette visuelle                       |
| EXG-MET-P8-RES_1  | `EXG-MET-P8-RES_1`  |    `OR`     |     Core      | Seed/Reset : les seeds ne sont jamais modifiés | Toute écriture de démonstration vit dans un workset séparé ; POST /reset restaure le workset depuis les seeds et purge le buffer CTI ; les fichiers seed restent byte-identiques avant/après (recette vérifiée par test).                                                                         | Pytest / fixtures workset tmp          |
| EXG-MET-P8-DEM_5  | `EXG-MET-P8-DEM_5`  |    `OR`     |     Core      | Audit trail HITL journalisé                    | Chaque décision HITL (APPROVE / REJECT / NOOP) est journalisée avec horodatage dans hitl_validation_audit.log (workset) ; le journal atteste l'absence d'écriture automatique (DEM_3).                                                                                                            | Pytest / lecture du log                |
| EXG-MET-P8-DEM_6  | `EXG-MET-P8-DEM_6`  |    `SE`     |     Core      | Passerelle HITL unique (CLI + API)             | La décision de fusion vit dans UN SEUL endroit : core/hitm_gateway.py (approve_and_merge) ; les routes /tbox/merge et /tbox/reject sont des adaptateurs purs ; statut REJECTED uniforme 422 (delta vide OU non parsable) — le refus n'est jamais décidé côté route.                               | Pytest / mock de la passerelle         |
| EXG-MET-P8-DEM_7  | `EXG-MET-P8-DEM_7`  |    `TEC`    |     Core      | Découpage v2 : adaptateurs purs                | routes_phase8.py ne porte aucune logique métier : l'audit vit dans core/audit_engine.py, la confrontation dans core/confrontation.py, les vues Mermaid dans core/mermaid_views.py, les métriques de frugalité dans core/frugality_metrics.py — chaque module porte l'UID de son exigence en tête. | Audit code / revue NonReg              |
| EXG-MET-P8-CON_1  | `EXG-MET-P8-CON_1`  |    `MET`    |     Core      | Confrontation Locale Exacte                    | Les findings ne proviennent QUE de la confrontation scan×CTI (l'inventaire local ne porte aucune vulnérabilité) ; le matching par version exacte ne produit aucun finding sur un composant non affecté. | Pytest (`test_phase8_confrontation.py`) |
| EXG-MET-P8-CON_2  | `EXG-MET-P8-CON_2`  |    `MET`    |     Core      | Réversibilité & Idempotence de la Confrontation| `purge_findings` restaure l'inventaire pur (findings et fonds retirés) ; rejouer CONFRONTATION_1 ne duplique aucun finding. | Pytest (`test_phase8_confrontation.py`) |


### 4.2 Exigences Héritées à Vérifier lors des Tests d'Intégration (Briques Parentes)

Ces exigences proviennent des spécifications transversales (`SPC-FWK-*`, `SPC-TEC-*`) et doivent être **re-validées end-to-end** au sein du démonstrateur :

| UID               | **Spec Source**      | **Domaine** | **Intitulé Hérité**               | **Condition de Succès dans le Démonstrateur**                                                                                             | **Type de Test**            |
| :---------------- | :------------------- | :---------- | :-------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| EXG-FWK-P8-AGE_1  | `SPC-FWK-P8_AGE_1`   | `SE`        | Ingestion Frugale & Base Locale   | L'agent raisonne sur les fichiers `.ttl` locaux existants (`TLP_CLEAR_CTI_External/*.ttl`) sans perte de données.                         | Integration Pytest / SPARQL |
| EXG-FWK-P8-AGE_2  | `SPC-FWK-P8_AGE_2`   | `TEC`       | Sobriété & Performance (Green IT) | Extraction du sous-graphe minimal ($\text{ABox} \cap \text{CTI}_{\text{locale}}$) et calcul du bilan NL en **< 1 seconde** sur RAM 16 Go. | Benchmark / Performance     |
| EXG-FWK-P1-GOU_11 | `SPC-FWK-P1-GOUV_01` | `SE`        | Marquage TLP Obligatoire          | Ingestion et affichage isolés des flux CTI étiquetés strictement en **`TLP:CLEAR`**.                                                      | Pytest RDFlib / SHACL       |
| EXG-FWK-P1-GOU_13 | `SPC-FWK-P1-GOUV_01` | `SE`        | Air-Gapped & Modèles Locaux       | Le démonstrateur fonctionne de manière 100 % autonome sans accès Web lorsque le réseau est coupé.                                         | Isolation Test (Offline)    |
| EXG-FWK-P1-GOU_22 | `SPC-FWK-P1-GOUV_01` | `QU`        | Vocabulaire *TBox First*          | L'ABox projetée (Mode Foyer ou Scan local `127.0.0.1`) utilise exclusivement les classes/propriétés `dkg:`.                               | Validation pySHACL          |
| EXG-FWK-P1-GOU_5  | `SPC-FWK-P1-GOUV_01` | `OR`        | Architecture SSOT (`config.py`)   | L'IHM et l'Agent lisent le catalogue `external_sources.json` via les chemins centralisés de `config.py`.                                  | Audit Code / Pytest         |

## 🛡️ 5. Outillage, CI/CD & Traçabilité Pytest
- Scripts de Génération / Exécution :
		- API & Routes IHM : 03-Application/api/routes_phase8.py
		- Catalogue Maître JSON : 02-Donnees/Input_Phases/Phase8_Compliance/external_sources.json
		- Vivier CTI Local : 02-Donnees/Master_Transversal/TLP_CLEAR_CTI_External/*.ttl
- Suites de Tests Associées :
		- 03-Application/Test/test_phase8_demonstrator.py
		- 03-Application/Test/test_phase8_compliance.py
	
- Critères d'Acceptation :
		- Absence de requêtes HTTP lorsque le dictionnaire de toggles est vide ({}).
		- Conformité du sous-graphe extrait par rapport au profil pySHACL (sh:Violation = 0).
	
- Artefacts Produits :
		- Proposition Delta TBox : 02-Donnees/Master_Transversal/delta_tbox_proposed.ttl
	
## 📚 6. Documents Liés & Références
	
- SPC-FWK-P8-agent_gardien_references_externes_01 : Spécification Transversale de l'Agent Gardien des Références Externes.
- SPC-FWK-P1-GOUV_01 : Spécification de Gouvernance, Format RDF Turtle, Green IT & Matrice TLP.
- SPC-TEC-P08-green_development_framework_01 : Framework de Développement Frugal et FinOps Sémantique.
- SPC-MET-P07-assistant_soc_foyer_01 : Cartographie et Analyse d'Exposition Résidentielle (ABox).
	
	---

## 🤖 7. Context Anchor pour Assistant LLM (Prompt-Ready)

> **Instructions pour l'Humain / Développeur :**  
> Copier-coller l'intégralité du bloc ci-dessous dans l'amorce (System Prompt ou 1er message) d'une nouvelle session LLM pour itérer sur le code, les tests Pytest ou les refactorisations sans perte de contexte.

### 7.1 Matrice d'Invariants & Rules (TSV)
```tsv
UID	ID	DOMAIN	TYPE	RULE_SUMMARY	TEST_ASSERTION
EXG-MET-P8-DEM_1	EXG-MET-P8-DEM_1	MET	CORE	Layout Tri-Boîtes TTL (TBox, ABox, CTI) + Bilan NL	UI_Render_3_TTL_Zones == True
EXG-MET-P8-DEM_2	EXG-MET-P8-DEM_2	TEC	CORE	Toggle IHM = Consigne Réseau. Si 0 coche -> 0 HTTP req	HTTP_Requests_Count == 0 if selected_sources == []
EXG-MET-P8-DEM_3	EXG-MET-P8-DEM_3	SE	CORE	Gatekeeper HITL obligatoire pour merge Delta TBox	TBox_Master_Modified == True ONLY IF user_click == 'APPROVE'
EXG-FWK-P8-AGE_1	EXG-FWK-P8-AGE_1	SE	CORE	Raisonnement Local-First sur base TTL TLP:CLEAR	Load_SubGraph(ABox INTERSECT CTI_Local)
EXG-FWK-P1-GOU_22	EXG-FWK-P1-GOU_22	QU	CORE	Typage ABox First & respect strict vocabulaire dkg:	pySHACL_Violations_Count == 0

AGE_2 : `Bilan_Computation_Time < 1s` ;
GOU_11 : `CTI_Ingested_TLP == "CLEAR" ONLY`
GOU_13 : `Offline_Mode == True`
GOU_5 : `paths from config.py SSOT`).
```

### 7.2 Index des Dépendances & Specs Liées (Pointers TSV)

Extrait de code

```tsv
SPEC_REF	RELATION	TARGET_PATH	KEY_EXG_TO_FETCH
SPC-FWK-P8-agent_gardien_references_externes_01	PARENTE	01-Specs/SPC-FWK-P8_Agent_Gardien_RefExt_01.md	EXG-FWK-P8-AGE_1, EXG-FWK-P8-AGE_2
SPC-FWK-P1-GOUV_01	SOCLE	01-Specs/SPC-FWK-P1-GOUV_01.md	EXG-FWK-P1-GOU_5, EXG-FWK-P1-GOU_11, EXG-FWK-P1-GOU_22
SPC-TEC-P08-green_development_framework_01	METHODE	01-Specs/SPC-TEC-P08-green_dev_01.md	EXG-TEC-P08-GR_2
```

### 7.3 System Prompt d'Amorce pour le LLM (Template à copier)

Plaintext

```tsv
Tu es l'Expert-Lead DevSecOps et Ontologue du projet DKG-CyberSec.
Nous travaillons sur l'implémentation de la spec [SPC-MET-P8-demonstrateur_phase8_01].
Voici le contexte d'invariants formels et de dépendances que tu DOIS respecter à 100% :

[Coller ici les blocs 7.1 et 7.2]

Règles de travail pour cette session :
1. Chaque ligne de code ou de test Pytest produite doit citer l'UID de l'exigence qu'elle couvre (ex: `# Exécute EXG-MET-P8-DEM_2`).
2. Aucune modification de TBox Master ne doit être faite automatiquement (Gatekeeper HITL EXG-MET-P8-DEM_3).
3. Si une modification d'architecture touche une spec parente (ex: SPC-FWK-P8-agent_gardien...), alerte-moi immédiatement.
```

### 8. Sequence de l'apprenant

```mermaid
sequenceDiagram
    autonumber
    actor L as Apprenant (Opérateur SOC)
    participant UI as IHM Tri-Boîtes
    participant GW as Gateway API (routes_phase8)
    participant AG as Agent Gardien (frugal_engine)
    participant FS as Fichiers locaux 02-Donnees/
    participant NET as Réseau (sources externes)

    Note over L,UI: ÉTAPE 1 — Découverte : la TBox est déjà affichée
    L->>UI: Connexion (GET /)
    UI->>GW: GET /api/phase8/tbox
    GW->>FS: lecture DKG_TBox_Master.ttl
    GW-->>UI: TBox nettoyée (affichage) + lien « Vue Mermaid »
    UI-->>L: Panneau GAUCHE encadré AMBRE (TLP:AMBER) + bouton [Vue graphique]

    Note over L,UI: ÉTAPE 2 — Choix du terrain : ABox locale
    L->>UI: Toggle « Family » ou « PC Hôte (scan 127.0.0.1) »
    UI->>GW: consigne mode (aucune requête réseau)
    GW->>FS: ABox snapshot Foyer OU scan local → .private/
    GW-->>UI: ABox projetée
    UI-->>L: Panneau CENTRE encadré ROUGE (TLP:RED)
    Note right of FS: PC Hôte : données TLP:RED dans .private/,<br/>exclu du versionnement Git

    Note over L,AG: ÉTAPE 3 — Consigne réseau (Air-Gapped par défaut)
    L->>UI: Coche une source CTI (ex: CISA KEV)
    UI-->>L: Badge « N requête(s) réseau » (ou « 0 : Air-Gapped »)
    UI->>GW: POST /cti/select (sélection + buffer local)
    GW->>AG: consigne d'ingestion ciblée
    AG->>NET: rafraîchit UNIQUEMENT les sources cochées
    NET-->>AG: bulletin CTI brut
    AG->>FS: enrichit TLP_CLEAR_CTI_External/*.ttl + buffer sélection
    AG-->>UI: bulletin ingéré (carte « Bulletin Brut »)
    UI-->>L: Panneau DROIT encadré VERT (TLP:CLEAR) + météo frugalité

    Note over L,AG: ÉTAPE 4 — Audit & raisonnement local
    L->>UI: [Lancer l'Analyse]
    UI->>GW: POST /api/phase8/audit
    GW->>AG: jointure ABox ∩ CTI locale (sous-graphe minimal)
    AG->>FS: lit uniquement les .ttl locaux (zéro réseau)
    AG-->>GW: Bilan NL + Delta TBox éventuel
    GW-->>UI: Tri-Boîtes actualisées + Bilan + proposition

    alt Vulnérabilité / écart TBox détecté (ex: SMBv1 / exposesService)
        UI-->>L: Fenêtre HITL AU-DESSUS de la TBox : « Modifications recommandées »
        L->>UI: [Approuver & Fusionner] (Gatekeeper EXG-MET-P8-DEM_3)
        UI->>GW: POST /tbox/merge (delta validé rdflib, idempotent)
        GW->>FS: fusion dans DKG_TBox_Master.ttl (TLP:AMBER)
        GW-->>L: message pédagogique « TBox consolidée — l'écart est résorbé »
    else Aucun écart
        UI-->>L: Bilan NL « Graphe conforme — aucune extension requise »
    end
```


## 9. mermaid TBox

```mermaid
classDiagram
    class Asset {
        +assetId : string
        +hostname : string
        +exposesService* : string
    }
    class SoftwareComponent {
        +componentId : string
    }
    class Vulnerability {
        +cveId : string
        +cvssScore : float
    }
    class Weakness {
        +cweId : string
    }
    class ThreatPattern
    class TLPMarking

    Asset "1" --> "*" SoftwareComponent : hasInstalledComponent
    SoftwareComponent "1" --> "*" Vulnerability : hasVulnerability
    Vulnerability "*" --> "1" Weakness : hasWeakness
    Weakness "*" --> "*" ThreatPattern : hasThreatPattern*
    owl_Thing ..> TLPMarking : hasTLPMarking

    note for Asset "hasThreatPattern* / exposesService* :\\nproposés via Delta HITL\\n(EXG-MET-P8-DEM_3) —\\nabsents de la TBox Master"
```

