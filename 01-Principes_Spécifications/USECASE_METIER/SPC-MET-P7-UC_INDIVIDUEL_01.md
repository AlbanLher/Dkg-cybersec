---
type: spec
reference: SPC-MET-P07-assistant_soc_foyer_01
revision: 4
titre: Assistant SOC du Foyer et Analyse de Risque Résidentiel
titre_court: assistant_soc_foyer
description: Cadrage métier, modélisation comportementale et règles décisionnelles (Agent Conseil) pour la sécurité d'un réseau domestique.
phase_code: P7
phase_nom: P7 (Micro-Agents Télémétrie PME)
statut: 🟢 ACTIVE
portee: USECASE_METIER
public_vise:
  - Analystes CTI / SOC, Lead Tech
  - Utilisateurs / Propriétaires de l'infrastructure
exigences:
  - id: EXG-MET-P7-01
    domaine: MET
    core: true
    phase: P7
    spec_source: SPC-MET-P07-assistant_soc_foyer_01
    titre: Cartographie Résidentielle
    critere: Ingestion et validation des 5 actifs du foyer.
    test: PyTest / Schéma Pydantic V2
    recette: auto
  - id: EXG-MET-P7-02
    domaine: MET
    core: true
    phase: P7
    spec_source: SPC-MET-P07-assistant_soc_foyer_01
    titre: Analyse d'Exposition WAN
    critere: Détection des services exposés couplée aux flux TLP:CLEAR.
    test: PyTest / Validation SPARQL
    recette: auto
  - id: EXG-MET-P7-03
    domaine: MET
    core: true
    phase: P7
    spec_source: SPC-MET-P07-assistant_soc_foyer_01
    titre: Restitution & Agent Conseil
    critere: Génération du rapport de risque et arbitrage de pré-installation.
    test: Validation Markdown / Test API
    recette: auto
---


# 📜 Assistant SOC du Foyer et Analyse de Risque Résidentiel

## 📖 1. Résumé Exécutif & Glossaire

### 1.1 Objectif
Cette spécification définit le cadre métier permettant à un particulier d'auditer et de sécuriser son réseau domestique hétérogène (5 actifs)[cite: 5] à l'aide d'un assistant agentique, tout en bénéficiant d'un **Agent Conseil proactif** capable de statuer sur l'installation de nouveaux logiciels en amont.

### 1.2 Glossaire Métier & Technique
| Acronyme / Concept | Définition | Contexte DKG |
| :--- | :--- | :--- |
| **Actif Résidentiel** | Équipement connecté au réseau local (PC, IoT, tablette, thermostat)[cite: 5]. | Entité ABox de niveau TLP:RED. |
| **Agent Conseil** | Module décisionnel d'aide à l'installation logicielle. | Évalue le dépôt, la CTI et propose des alternatives. |
| **Chemin de Compromission** | Séquence logique reliant une vulnérabilité externe à un point d'entrée faible[cite: 5]. | Corrélation multi-agents (Local + CTI). |

## 🏗️ 2. Spécification & Modélisation
```mermaid
graph TD
    subgraph Foyer_TLP_RED [Environnement Domestique - TLP:RED]
        A1[PC Windows 10 - SMB] -->|Télémétrie| B[Local_Inventory_Agent]
        A2[PC Fedora 44 - Plex WAN] -->|Télémétrie| B
        A3[Caméra IP - Telnet] -->|Télémétrie| B
        A4[Tablette Android] -->|Télémétrie| B
        A5[Thermostat API] -->|Télémétrie| B
    end

    subgraph CTI_TLP_CLEAR [Catalogues Externe - TLP:CLEAR]
        C1[(NVD / CISA KEV / CERT-FR)] -->|Requête CVE/CWE| D[External_CTI_Agent]
    end

    B -->|ABox Locale Validée| E[Home_SOC_Orchestrator]
    D -->|Menaces & Failles| E

    E -->|Corrélation & Risques| F[Correlation_Agent]
    F -->|Évaluation Pré-installation| G[Advisor_Agent / API Agnostique]
    
    G -->|Verdict & Recommandation| H[Utilisateur du Foyer]
```
## 📐 3. Spécifications Formelles & Règles Métier

### 3.1 Scénario de Vie & Règle de l'Agent Conseil

Avant toute installation de logiciel sur un actif du foyer, l'Agent Conseil exécute la séquence métier suivante :

1. **Consultation de l'Actif Cible :** Vérification du niveau de patch et du rôle de la machine (LAN vs WAN).
    
2. **Vérification du Dépôt source :** Analyse de la réputation de l'URL ou du miroir de téléchargement.
    
3. **Croisement CTI Live :** Interrogation des bases structurées et non structurées (chargées via le fichier de configuration externe).
    
4. **Verdict Métier :**
    
    - _BLOQUER_ si une faille critique (ex: CISA KEV) est liée au logiciel ou si le dépôt n'est pas sûr.
        
    - _AUTORISER_ si le risque est maîtrisé.
        
    - _SUGGÉRER_ un équivalent logiciel plus sécurisé si une alternative existe.

### 3.2 Contrat de recette de l'arbitrage

L'API Python `AdvisorAgent.evaluate_preinstallation(...)` reçoit l'actif, le logiciel, l'URL du dépôt, le niveau de patch, la liste `trusted_repositories` et, le cas échéant, `safer_alternative`. Le niveau de patch est une preuve explicite fournie par l'appelant, car les modèles P7 actuels ne portent pas ce champ.

Le verdict est `BLOQUER` en présence d'un croisement CTI, d'un patch inconnu ou obsolète, ou d'un dépôt hors liste de confiance. Il est `AUTORISER` si tous les contrôles sont favorables et `SUGGÉRER` si une alternative plus sûre est fournie sans motif de blocage. Une alternative ne masque jamais un verdict `BLOQUER`.

Le résultat structuré porte `verdict`, `cve_ids`, `matched_threats`, `repository_trusted`, `patch_level`, `safer_alternative` et `recommendation`. `generate_markdown_report(..., preinstallation=resultat)` ajoute cet arbitrage au rapport de risque. Cette preuve utilise l'API Python et ne crée pas de route REST, qui reste du ressort distinct de `EXG-TEC-P07-MI_3`.

## 📊 4. Matrice d'Exigences & Critères d'Acceptation (EXG-)

<!-- GENERATED:TABLE_EXG ne pas éditer -->
| EXG | Domaine | Core | Titre | Critère | Test | Recette |
| :--- | :--: | :--: | :--- | :--- | :--- | :--: |
| `EXG-MET-P7-01` | MET | ✅ | Cartographie Résidentielle | Ingestion et validation des 5 actifs du foyer. | PyTest / Schéma Pydantic V2 | auto |
| `EXG-MET-P7-02` | MET | ✅ | Analyse d'Exposition WAN | Détection des services exposés couplée aux flux TLP:CLEAR. | PyTest / Validation SPARQL | auto |
| `EXG-MET-P7-03` | MET | ✅ | Restitution & Agent Conseil | Génération du rapport de risque et arbitrage de pré-installation. | Validation Markdown / Test API | auto |
<!-- /GENERATED:TABLE_EXG -->
## 🛡️ 5. Outillage & Traçabilité

- **Scripts d'Orchestration :** `03-Application/phases/Phase7/home_soc_orchestrator.py` et `03-Application/phases/Phase7/residential_agent.py`
    
- **Artefacts :** chemins portés par `03-Application/core/config.py`. La déduplication des deux pipelines et la relocation éventuelle de `DKG_ABox_Residential.ttl` restent arbitrées dans la brique 5S3.