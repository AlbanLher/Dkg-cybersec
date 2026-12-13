Voici la mise à jour intégrale et harmonisée de la **Roadmap Produit DKG-CyberSec**, structurée pour donner du sens, créer de l'adhésion et intégrer formellement **l'ensemble des exigences (EXG)** ainsi que les orientations issues de la Phase 7 (Mémo Contexte 1, 2 et 3).

## 📐 Principes Directeurs & Logique d'Évolution

```
[V1..3 - Phase 1-7 : Socle PoC & Métier] ➔ [V4 : Poly-hiérarchies & Green IT] ➔ [V5 : GraphRAG & Multi-Engine] ➔ [V6 : SOAR & Scalabilité Industrialisée]
```

1. **Combinaison Didactique & Applicative :** Chaque vague équilibre le développement de briques techniques pédagogiques (ex. inférence, vectorisation, hybridation SPARQL/Cypher) et de démonstrateurs métiers très concrets (SOC PME, PC centralisateur, audit RGPD/NIST).
    
2. **Architecture SOC Décentralisée & Distribuée (PC Central + Relais) :** Le PC SOC local agit comme nœud centraliseur de connaissance (DKG), assisté par des agents légers/relais (Windows, Android) qui collectent les logs/télémétrie, soulagent les ressources et réinjectent le contexte.
    
3. **Manifeste "Green-by-Design" :** Re-vectorisation incrémentale, calculs locaux frugaux (Air-Gapped, PC 16 Go RAM) et arbitrages d'échelle systématiques (`EXG-GREEN-01` à `03`).
    
4. **Croissance Sémantique & Internationalisation :** Évolution de la TBox vers l'anglais/multilingue (SKOS), montée en finesse des nuances taxonomiques et versioning sans perte.
    
5. **Stratégie Multi-Moteurs & Hybridation Neo4j / Triple Store :** Conservation de la rigueur ontologique W3C (CWA/SHACL/OWL2) en stockage local (`.ttl`/`rdflib`) et pontage vers Triple Store serveur / Neo4j (n10s) pour les besoins de requêtage lourd, tout en explicitant la perte sémantique/contraintes lors de la migration.
    

## 🗺️ Roadmap Globale par Vagues (Vision Synthétique)

|**Vague**|**Titre & Orientation**|**Principes Pédagogiques (P#) & Exigences Clés**|**Statut**|
|---|---|---|---|
|**V1**|**Socle Structurel & Cartographie Interne**|**P1** Standards OWL2/SHACL/CWA, **P2** Confidentialité native (`TLP:AMBER`/`RED`).<br><br>  <br><br>_EXG-OR-01..09, EXG-TB-01..05, EXG-QU-01..04, EXG-SH-01, EXG-SE-01..02_.|🟢 **PASSED**|
|**V2**|**Ingestion CTI, NER & Alignement Primitif**|**P3** Superposition de graphes, **P4** Alignment NER/Cosine (`all-MiniLM-L6-v2`).<br><br>  <br><br>_EXG-CT-01..03, EXG-MITM-01..02, EXG-IN-01..02, EXG-HW-01_.|🟢 **PASSED**|
|**V3**|**Industrialisation, Gateway & Cas Foyer/PME**|**P5** Structure IA Agentique, API REST agnostique, Pydantic V2.<br><br>  <br><br>_EXG-P7-01..06, EXG-SE-01..03, EXG-TE-01..02_.|🟢 **PASSED**|
|**V4**|**SKOS Avancé, HITL, Green IT & Traçabilité RGPD**|**P6** Finesse taxonomique, **Green IT** (`EXG-GREEN-01..03`), Arbitrage Humain (HITL), Audit de conformité RGPD / ISO.|🟡 **ACTIVE**|
|**V5**|**Agent Copilot SOC, GraphRAG & Multi-Moteurs (Neo4j / Jena)**|**P7** Assistant explicable local (NL-to-SPARQL), migration/hybridation Triple Store & Neo4j (n10s) avec mesure d'impact sémantique.|⚪ **Planifié**|
|**V6**|**SOC Distribué Temps Réel, Streaming & SOAR Adaptatif**|**P8** Architecture PC SOC Centraliseur + Agents Relais (Android/Windows), analyse de logs distribuée et playbooks YARA/Sigma.|⚪ **Planifié**|

## 📊 Tableau Détaillé des Vagues & Phases (Niveau Micro)

Extrait de code

```mermaid
graph TB
    classDef passed fill:#d4edda,stroke:#28a745,stroke-width:2px,color:#155724;
    classDef active fill:#fff3cd,stroke:#ffc107,stroke-width:2px,color:#856404;
    classDef planned fill:#f8f9fa,stroke:#6c757d,stroke-width:1px,stroke-dasharray: 5 5,color:#383d41;

    subgraph V1 ["🌊 Vague 1 : Socle Structurel (🟢 PASSED)"]
        direction LR
        P1["P1: TBox & SHACL CWA"] --> P2["P2: ABox Interne"]
    end

    subgraph V2 ["🌊 Vague 2 : CTI & Alignement (🟢 PASSED)"]
        direction LR
        P3["P3: CTI Structurée"] --> P4["P4: NER Unstructured"] --> P5["P5: Inférence & MITM"]
    end

    subgraph V3 ["🌊 Vague 3 : Gateway & Foyer/PME (🟢 PASSED)"]
        direction LR
        P6["P6: API Gateway Cross-TLP"] --> P7["P7: Agent Foyer & WAN Expo"]
    end

    subgraph V4 ["🌊 Vague 4 : SKOS, Green IT & Compliance (🟡 ACTIVE)"]
        direction LR
        P8["P8: Multi-Logs SOC & Compliance RGPD/NIST"] --> P9["P9: SKOS Int. & Poly-hiérarchies"] --> P10["P10: MITM Human-in-the-Loop & Green-by-Design"]
    end

    subgraph V5 ["🌊 Vague 5 : GraphRAG & Multi-Engine Neo4j (⚪ Planifié)"]
        direction LR
        P11["P11: GraphRAG & NL-to-SPARQL"] --> P12["P12: Pont Neo4j/n10s & Benchmarks Sémantiques"]
    end

    subgraph V6 ["🌊 Vague 6 : SOC Distribué & SOAR (⚪ Planifié)"]
        direction LR
        P13["P13: Architecture PC SOC + Relais Multi-OS"] --> P14["P14: Streaming SIEM & Playbooks SOAR"]
    end

    V1 ==> V2 ==> V3 ==> V4 ==> V5 ==> V6

    class P1,P2,P3,P4,P5,P6,P7 passed;
    class P8,P9,P10 active;
    class P11,P12,P13,P14 planned;
```

### Détail des Phases & Mapping Exigences (EXG)

|**Phase**|**Intitulé Fonctionnel & Technique**|**Objectif, Livrables & Matrice d'Exigences**|**Statut**|
|---|---|---|---|
|**P1**|Socle TBox & SHACL CWA|Ontologie Master OWL2, Validation SHACL sous CWA, SSOT (`config.py`).<br><br>  <br><br>_(EXG-OR-01..05, EXG-TB-01..03, EXG-QU-01..03, EXG-SH-01)_|🟢 **PASSED**|
|**P2**|Cartographie ABox Interne|Modélisation des actifs locaux et vulnérabilités (`TLP:RED`).<br><br>  <br><br>_(EXG-OR-06, EXG-SE-02, EXG-QU-04)_|🟢 **PASSED**|
|**P3**|Ingestion CTI Structurée|Flux NVD, CAPEC, CISA KEV (`TLP:CLEAR`).<br><br>  <br><br>_(EXG-CT-01..03, EXG-SE-01)_|🟢 **PASSED**|
|**P4**|Ingestion CTI Textuelle (NER)|Extractor NLP Air-Gapped, validation SHACL du NER.<br><br>  <br><br>_(EXG-CT-01..02, EXG-QU-01, EXG-SE-03)_|🟢 **PASSED**|
|**P5**|Agent MITM & Inférence Cascade|Inférence local économe, réconciliation cosinus ($\ge 0.85$), matérialisation cascade.<br><br>  <br><br>_(EXG-MITM-01..02, EXG-IN-01..02, EXG-HW-01)_|🟢 **PASSED**|
|**P6**|API Gateway & Ségrégation TLP|Contrôle d'accès strict TLP (CLEAR/AMBER/RED), audit log.<br><br>  <br><br>_(EXG-SE-01..03, EXG-OR-07..09)_|🟢 **PASSED**|
|**P7**|Micro-Agents & Box Résidentielle|Inventaire 5 actifs, analyse exposition WAN, contrat API REST.<br><br>  <br><br>_(EXG-P7-01..06, EXG-TE-01..02)_|🟢 **PASSED**|
|**P8**|**SOC Dashboard, Replay & Compliance RGPD**|**Didactique & Métier :** Corrélation de logs système/réseau, tableau de bord dynamique et module de justification/preuve de conformité (RGPD / NIS2 / ISO 27001).<br><br>  <br><br>_(EXG-SOC-01, EXG-COMP-01)_|🟡 **ACTIVE**|
|**P9**|**Taxonomies SKOS, Multi-langue & Nuances**|**Sémantique :** Internationalisation complète (FR/EN via `skos:prefLabel`/`altLabel`), poly-hiérarchies métiers, gestion du versioning ontologique incrémental.<br><br>  <br><br>_(EXG-TB-05, EXG-ONT-01, EXG-SKOS-02)_|⚪ **Planifié**|
|**P10**|**Agent MITM HITL & Green-by-Design**|**Pédagogique & Frugalité :** Interface d'arbitrage Humain-in-the-Loop ($0.65 \le \text{Score} < 0.85$), pipeline de re-vectorisation incrémentale à faible empreinte carbone.<br><br>  <br><br>_(EXG-GREEN-01..03, EXG-MITM-03)_|⚪ **Planifié**|
|**P11**|**GraphRAG & Copilot SOC Explicable**|**IA Applicative :** Assistant conversationnel local (NL-to-SPARQL), génération de sous-graphes RDF de preuves pour chaque réponse d'analyse.<br><br>  <br><br>_(EXG-RAG-01, EXG-EXP-01)_|⚪ **Planifié**|
|**P12**|**Multi-Engine Storage : Hybridation Neo4j / Triple Store**|**Technique Didactique :** Support modulaire Triple Store (Jena/Fuseki) vs Graph Database (Neo4j/n10s). **Etude comparative :** Illustration formelle des pertes de caractéristiques W3C (CWA, typage strict OWL, SHACL) lors du passage à Neo4j.<br><br>  <br><br>_(EXG-ENG-01, EXG-NEO-01)_|⚪ **Planifié**|
|**P13**|**Architecture SOC Décentralisée & Relais Multi-OS**|**Infrastructures :** Modèle PC SOC centraliseur sur LAN + agents relais légers (Windows, Android) partageant l'effort d'analyse et remontant leurs télémétries.<br><br>  <br><br>_(EXG-DIST-01, EXG-AGENT-01)_|⚪ **Planifié**|
|**P14**|**Streaming SIEM & SOAR Adaptatif**|**Réactivité Temps Réel :** Ingestion continue d'événements, boucle de réaction courte, génération automatique de scripts de remédiation (YARA/Sigma/Ansible).<br><br>  <br><br>_(EXG-SOAR-01, EXG-STREAM-01)_|⚪ **Planifié**|

## 📋 Nouveaux Blocs d'Exigences à Intégrer au Backlog

### 1. Manifeste Green IT & Sobriété (`EXG-GREEN`)

- **`EXG-GREEN-01` (Frugalité CPU/GPU Local) :** Exécution garantie sur PC 16 Go RAM sans GPU dédié, respectant un budget mémoire strict en mode Air-Gapped.
    
- **`EXG-GREEN-02` (Re-vectorisation Incrémentale) :** Interdiction des recalculs globaux des embeddings ; seules les entités modifiées lors d'un update TBox/ABox sont ré-indexées.
    
- **`EXG-GREEN-03` (Audit Empreinte Énergétique) :** Évaluation formelle du coût carbone lors du basculement d'un stockage local `.ttl` vers un Triple Store serveur.
    

### 2. Multi-Engine & Hybridation Neo4j (`EXG-ENG` / `EXG-NEO`)

- **`EXG-ENG-01` (Persistence Abstraction) :** Implémentation d'un pattern DAO permettant de basculer de `rdflib` local vers un SPARQL Endpoint externe sans modifier la couche métier.
    
- **`EXG-NEO-01` (Ponte Sémantique Neo4j & n10s) :** Synchronisation du DKG vers Neo4j via _Neosemantics_.
    
- **`EXG-NEO-02` (Analyse de Perte Sémantique) :** Rapport automatisé identifiant la perte de contraintes (ex: Open World vs Closed World Assumption, SHACL validation non native, pertes d'inverses `owl:inverseOf`) lors du requêtage sous Cypher.
    

### 3. Architecture SOC Distribuée & Compliance (`EXG-SOC` / `EXG-COMP`)

- **`EXG-SOC-01` (Relais Télémétrie Multi-Postes) :** Capacité d'ingestion de flux légers provenant de nœuds secondaires (agents Windows / Android) pour l'analyse centrale sur le PC SOC.
    
- **`EXG-COMP-01` (Evidence Matrix RGPD / Standards) :** Module de requêtage SPARQL générant une preuve formelle de conformité aux articles RGPD (tracé des données personnelles dans l'ABox) et référentiels de sécurité.
    

## ❓ Question de suivi