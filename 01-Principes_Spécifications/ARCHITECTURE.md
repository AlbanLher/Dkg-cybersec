---
cssclasses: doc-archi
TLP: CLEAR
---

![[NAV_DOCUMENTS]]

> **Rôle de ce document.** L'architecture décrit **comment l'application répond aux fonctions** du cas d'usage, et explicite **la localisation des fonctions dans les modules**. La trajectoire (vagues, phases) vit dans ROADMAP ; l'histoire dans SCENARIO ; l'état de la couverture dans ATELIER ; le mode d'emploi dans README_METHODE ; les missions de l'analyste, les régimes d'écriture (M1/M2/M3, pyramide de données) **et les assistances** (la boucle quotidienne de l'analyste) sont **déclarés dans SCENARIO** — ce document en consomme le résultat et en garde la lecture structurelle : le mapping assistance → outils (§ 7), les contraintes techniques, les conventions de calcul.

## 1. Vue d'ensemble

> Section embarquable : `![[ARCHITECTURE##Vue d'ensemble]]` — le rappel haut-niveau pour tout document qui en a besoin.

### Les quatre couches (des données à l'humain)

```mermaid
graph LR
    Humain[["👤 Humain — l'analyste arbitre (HITL)"]]
    subgraph HMI ["Couche Humaine — Intégration HMI"]
        Frontend["Frontend JS (Dashboard tri-panneau<br/>TBox AMBER · ABox RED · CTI CLEAR + bilan NL)"]
    end
    subgraph ACCESS ["Couche d'Accès — double exposition (même cœur)"]
        API["API FastAPI — contrat REST déterministe<br/>(routes de démo, audit, aucune logique de gouvernance)"]
        MCP["Serveur MCP — contrat d'outils<br/>(cadre d'extension pour tout agent externe)"]
    end
    subgraph CORE ["Cœur — Modules métier (03-Application/core/)"]
        HITM["hitm_gateway — passerelle HITL<br/>(SEUL point d'écriture validée : workset)"]
        Agents["Agents : Gardien TBox, Gardien ABox<br/>Moteurs : frugal_engine, mitm_engine, intégration EOL, simulator"]
        LLM["llm_bridge — propositionneur moulé<br/>(TTL/SPARQL, jamais d'écriture graphe)"]
        CONFIG["config.py — SSOT Pydantic V2<br/>(chemins, namespaces, seuils)"]
    end
    subgraph DATA ["Couche Données — 02-Donnees/ (segmentation TLP)"]
        AMBER["TLP:AMBER — TBox & SHACL Master"]
        RED["TLP:RED — ABox & .private/ (hors Git)"]
        CLEAR["TLP:CLEAR — ABox Externe<br/>(CTI · EOL · registres)"]
        WS["Seed & Workset<br/>(Master → seed → espace jetable)"]
    end

    Humain --> Frontend --> API
    AgentsExt["🤖 Agents externes (futur)"] --> MCP
    API --> HITM
    MCP --> HITM
    Agents --> HITM
    LLM --> Agents
    CONFIG --> Agents
    HITM --> RED
    Agents --> AMBER
    Agents --> CLEAR
    HITM --> WS
```

### Les deux portes : API et MCP

L'application expose **le même cœur** de deux façons complémentaires :

| Porte | Public | Nature | Rôle |
|---|---|---|---|
| **API FastAPI** | Humain (dashboard, recette curl) | Contrat REST déterministe | Auditer, piloter, vérifier — l'humain garde une entrée scriptable et vérifiable |
| **Serveur MCP** | Agents IA (Model Context Protocol) | Contrat d'outils découplé | Cadre d'extension : un nouvel agent est un **nouveau client MCP**, jamais une modification du cœur |

Règle structurante (décision A2) : **aucune logique de gouvernance ne vit dans les routes** — la passerelle HITL est une capacité du cœur, exposée par les deux portes.

### Arborescence applicative (backend ↔ frontend)

```text
├─ 02-Donnees/                              # Fonds de données RDF (Turtle) — segmentation TLP stricte
│   ├─ Master_Transversal/                  # Données capitalisées, l'étalon (replay gouverné)
│   │   ├─ TLP_AMBER_Socle_TBox/            # Ontologie TBox & shapes SHACL Master — le sens structurel
│   │   ├─ TLP_RED_Instances_ABox/          # ABox Interne : actifs du parc, composants, topologie (parc privé)
│   │   ├─ TLP_RED_Infered_Graph/           # Graphe déduit persisté (pipeline Phase 5), lu par la gateway TLP:RED
│   │   │                                   #   — régime live vs persisté à arbitrer au cadrage V4
│   │   ├─ TLP_CLEAR_Instances_ABox/          # ABox Externe : apports publics filtrés (CTI, EOL, registres)
│   │   └─ TLP_GREEN_API_Gateway/           # Zone applicative : journal d'audit HAB_3, résultats d'exécution
│   ├─ Raw_Data_Interne/                    # Fichiers bruts, logs et rapports à vectoriser/trancher
│   └─ Input_Phases/                        # Fonds de recette et seeds — le rejeu didactique
│       └─ PhaseX/
│           └── seed/                       # Seed de terrain (TLP-segmenté) : consommé à l'init du
│                                           #   workset ; le rejeu des phases = tags git phaseX-vN
│                                           #   (arbitrage TO_seeds rév. 2)
│
├─ 03-Application/                           # Tout l'outillage exécutable — aucune donnée de référence ici
│   ├─ core/                                # BACKEND — toute la logique métier : moteurs *_engine,
│   │                                       #   agents agent_*, hitm_gateway (sas HITL), config.py (SSOT)
│   ├─ api/                                 # Exposition REST : routes par phase — contrat déterministe,
│   │                                       #   zéro logique de gouvernance (elle vit dans core/)
│   ├─ static/                              # FRONTEND : index.html + app.js — dashboard tri-panneau
│   │                                       #   TBox AMBER / ABox RED / CTI CLEAR + bilan NL
│   ├─ models/                              # IA locale, air-gapped strict — jamais interrogée en ligne
│   │   ├─ fetch_models.py                  # Approvisionnement + vérification d'intégrité hors-ligne
│   │   └─ cache/
│   │       ├─ ner/                         # Modèles NER (GLiNER, fallback BERT) : texte brut → concepts TBox
│   │       └── embeddings/                  # Modèles vectoriels (sentence-transformers) : similarité cosinus
│   ├─ phases/                              # Scripts d'orchestration spécifiques de phase, non repris
│   │                                       #   dans core/ — candidats à la capitalisation par arbitrage
│   └─ Test/                                # Giron unique des tests pytest — ancre « Recette : EXG-… »
│                                           #   en docstring, marqueurs non_regression / integration
```

Hors arborescence capitalisée : le **workset** (espace jetable créé à l'exécution) et `.private/` (scans, hors Git).

### IA locale et ses enjeux (models/)

L'IA locale est la **proposition d'évolution sémantique** du système : elle capture l'ambiguïté du monde réel (texte brut CTI, logs) et la traduit vers les structures validées par SHACL — toujours en proposition, jamais en écriture. Trois familles :

- **embeddings** (sentence-transformers) : rapprochement sémantique cosinus → `skos:exactMatch` (MITM) ;
- **NER** (GLiNER, fallback BERT) : texte non structuré → concepts TBox ;
- **runtime LLM** (ollama/llama.cpp, via `llm_bridge`) : propositionneur moulé TTL/SPARQL, mode dégradé templates figés.

L'IA locale est **frugale par contrat** : l'empreinte RAM de chaque famille (embeddings, NER, runtime LLM) s'inscrit dans l'abaque frugalité (couche 3) — mesurée avant intégration, jamais subie.

Le détail (provisionnement, empreinte RAM, air-gapped) est en § 6 (Socle d'IA locale) ; le rôle sémantique est développé en § 2 (Portage du sens).

## 2. L'assistant IA applicatif : apports, contraintes structurelles, conventions de calcul

> **Deux assistants, deux terrains — ne pas confondre.**
> (1) L'**assistant de développement** est *hors système* : il lit le coffre (pack de démarrage, dont la vue condensée du § 8) et aide à produire specs, code, recettes ; il n'est jamais livré, jamais recetté, ne porte aucune EXG.
> (2) L'**Assistant SOC applicatif** est *dans le système* : incarné par l'orchestrateur et ses agents, appuyé sur les modèles locaux de `models/` — air-gapped, EXG tracées, recettés.
> **Ce chapitre ne parle que du second.** La vue condensée du § 8 ne parle que du premier.

### Les huit assistances (déclarées au SCENARIO)

> **Relogées au SCENARIO** (fin de vague V4, 2026-12-16) : la boucle quotidienne de l'analyste est du récit — voir ![[SCENARIO#Famille B — la boucle SOC de l'analyste (huit, acté 18/11/2026)]]#].
> Le présent document en garde la lecture **structurelle** : le mapping assistance → briques au § 7 (registre par scope), la contrainte de discrétion (§ Frugalité ci-dessous) et les étages de capacité.

**Frontières d'assistance (perspectives, à ne pas anticiper)** : navigation en langage naturel sur le graphe (V7 GraphRAG), vérification de conformité réglementaire (SOC_2), corrélation d'événements (SOC_3).

**Capacité d'assistance proportionnelle aux moyens alloués** : les aides se déclinent par niveau (détection mot-clé v0, NER local, embeddings, modèle local 1-8B fine-tuné via l'audit trail HITL). Le développement est **par étages**, conformément à la loi de séparation brique/application de la Roadmap : chaque étage d'assistance est une brique évaluée (spéc + recette + abaque de coût) avant son intégration — l'assistance se paie en ressources mesurées, jamais en hypothèses.

### Frugalité face aux volumes externes

Les assistances **AB7** (firewall) et **AB8** (durcissement OS) introduisent des référentiels externes **volumineux** (benchmarks complets, règles de filtrage, catalogues CVE). La logique frugale du Green Dev devient cruciale, sur **deux axes distincts** :

**Axe 1 — Ne pas tout télécharger (capture sélective)**. Le catalogue de sources (M2) décrit la volumétrie **par descripteur** avant tout téléchargement : on capture un delta ciblé à haute densité sémantique, jamais le référentiel complet. Pour les benchmarks : un **sous-ensemble de contrôles frugal** (question ouverte P9), pas le check complet ; pour la CTI : les deltas, pas le NVD intégral ; pour le firewall : l'état des règles **du parc concerné**, pas la base de règles du distributeur.

**Axe 2 — Ne pas tout tenir en mémoire vive (traitement par tâches)**. Même capturé frugalement, un delta peut dépasser la RAM d'une machine réduite. Le traitement se découpe donc en **tâches séquentielles bornées** : chaque étape lit un lot, le transforme, écrit sur disque, libère la mémoire, puis passe au suivant. Aucune tâche ne nécessite le volume total en RAM — la compatibilité « ressources réduites » est une propriété **structurelle** du pipeline, pas un réglage.

**Principes de l'architecture de découpage fonctionnel** :
1. **Une tâche = une brique déterministe avec sa recette** (loi brique/application) : capture, tri sémantique, mapping source→TBox, validation SHACL, ingestion — chacune testée isolément, remplaçable indépendamment.
2. **Le disque est le médium, la RAM est bornée** : chaque tâche traite par lots (streaming), le tampon de delta (`frugal_delta_buffer.ttl`) est un fichier, pas une structure en mémoire.
3. **Reprise sur point de contrôle (checkpoint)** : chaque lot validé est journalisé ; une interruption (machine éteinte, alimentation coupée) reprend au dernier lot, jamais depuis zéro — le mode Air-Gapped et les ressources réduites tolèrent l'arrêt.
4. **Ordonnancement séquentiel par défaut** : les tâches s'enchaînent sans parallélisme tant que le volume l'accepte ; la parallélisation n'est une optimisation mesurée (abaque), jamais un prérequis.

```mermaid
flowchart LR
    subgraph EXT["Sources externes (volumétriques)"]
        SRC1["Benchmarks durcissement<br/>(CIS, ANSSI...)"]
        SRC2["Catalogues CTI<br/>(NVD, KEV)"]
        SRC3["État règles firewall<br/>du parc"]
    end

    subgraph CAP["1. Capture sélective (M2)"]
        CATALOG["Catalogue : volumétrie<br/>par descripteur"]
        DELTA["Capture du seul delta utile<br/>(haute densité sémantique)"]
        CATALOG --> DELTA
    end

    BUFFER[("Tampon de deltas sur disque<br/>frugal_delta_buffer.ttl<br/>(pas de RAM intégrale)")]

    subgraph TACHES ["2. Tâches séquentielles bornées (RAM bornée, par lots)"]
        T1["Tâche tri sémantique<br/>descripteur par descripteur"]
        T2["Tâche mapping<br/>source → TBox"]
        T3["Tâche validation<br/>SHACL"]
    end

    ABOX["ABox Externe<br/>(TLP:CLEAR)"]
    CKPT["Journal de lots<br/>(reprise sur checkpoint)"]

    SRC1 --> CATALOG
    SRC2 --> CATALOG
    SRC3 --> CATALOG
    DELTA --> BUFFER
    BUFFER --> T1 --> T2 --> T3
    T1 -.-> CKPT
    T2 -.-> CKPT
    T3 --> ABOX
    CKPT -. "reprise au dernier lot validé" .-> T1
```

**Lecture du schéma** : le volume ne traverse jamais une frontière en RAM totale — il est **arbitré au catalogue** (axe 1), **tamponné sur disque**, puis **réduit en lots** par des tâches interchangeables (axe 2). La confrontation avec le parc (ABox Interne) intervient ensuite en local, par requêtes SPARQL sur le graphe ingéré — elle n'est jamais dans le pipeline de volume.

### Conventions de calcul (P10 — à figer en spec au cadrage)

Il n'existe pas de métrique canonique de surface d'attaque, seulement des **conventions de pondération** (comptage pondéré de points d'exposition, graphes d'attaque probabilistes, métriques environnementales CVSS, couverture de contrôles). Le projet retient la convention la plus frugale et la plus **calculable dans le graphe** — pas de score probabiliste invérifiable :

- **Exploitabilité(finding, contexte) = atteignable ? × (sévérité × facteurs de contrôle)**
- **Atteignabilité** : existe-t-il un chemin (zone réseau × règle de filtrage × service exposé) vers le composant vulnérable ? Booléen SPARQL sur le raccord formel `Asset --exposes--> Service --providedBy--> SoftwareComponent` (OPT-1), langue-neutre, déterministe — requête d'atteignabilité (brique P10).
- **Sévérité** (convention figée) : max(CVSS base score /10 ; KEV → 1.0 ; EOL `non-supported` → 0.7) — données sourcées de l'ABox Externe.
- **Facteurs de contrôle** (convention figée) : produit des facteurs des contrôles actifs fermant le vecteur — {absent = 1.0 ; partiel = 0.5 ; fermé = 0.1}, plancher 0.1 — posture de durcissement = donnée du parc (AA8, saisie M1).

**Modélisation (OPT-1)** : `dkg:Service` première classe (TBox AMBER) ; `dkg:exposes` (Asset→Service, 0..n), `dkg:providedBy` (Service→SoftwareComponent, 1..n, `inverseOf runsOn`) ; `dkg:FilteringRule` et `dkg:HardeningPosture` = instances de l'ABox Interne (TLP:RED), **saisie opérateur M1** via `hitm_gateway` (SHACL, provenance+timestamp). Le littéral `dkg:exposesService` survit comme plancher de jointure (dépréciation progressive — le formel prime après approbation).

### Portage du sens : sémantique, relations et multilinguisme

Le sens ne vit pas au même endroit selon sa nature, et cette distinction fonde le partage de travail entre standards et modèles :

- **Le sens structurel est porté par les relations du graphe** (TBox) : classes, `rdfs:subClassOf`, `owl:inverseOf`, domaines/ranges. Il est **indépendant de la langue** : « l'actif héberge le composant qui porte la vulnérabilité » se déduit de la structure, que les étiquettes soient en français, en anglais ou absentes. Le raisonnement SPARQL opère sur ce socle, donc **langue-neutre et déterministe**.
- **Le sens lexical est porté par la sémantique linguistique** : le texte brut (CTI, logs, notices) ne parle pas la langue du graphe. Le NER et les embeddings rapprochent le monde textuel du monde conceptuel ; **SKOS fait le pivot** — `skos:prefLabel`/`skos:altLabel`/`skos:hiddenLabel` par langue (`@fr`, `@en`), `skos:exactMatch`/`skos:closeMatch` entre concepts, synonymes et jargons métier.

**Contexte international multilingue** : le graphe structurel est unique ; chaque langue s'attache par ses étiquettes SKOS. Les sources CTI sont majoritairement anglophones, les analystes pas nécessairement : le NER/embeddings absorbe la langue des sources, SKOS rend les concepts adressables dans la langue de l'analyste, et le bilan/les recommandations sont rendus dans sa langue via les labels. Le fine-tuning sur l'audit trail HITL (boucle vertueuse) assimile en outre le vocabulaire propre de l'organisation, qui peut être lui-même multilingue (filiales, partenaires).

### Où les modèles interviennent : contribution des standards et des modèles à chaque aide

| Aide | Standards mobilisés | Modèles mobilisés | Apport multilingue |
|---|---|---|---|
| 1. Cohérence TBox | OWL2 (axiomes, `inverseOf`), SHACL (CWA) | Gardien + recommandations d'alignement | SKOS : labels FR/EN par concept, `exactMatch` entre registres métier |
| 2. Cohérence ABox interne | TBox (domaines/ranges), SHACL | NER + embeddings : littéral textuel → concept TBox, via mappings SKOS | Un littéral dans toute langue est rattaché au même concept unique |
| 3. Sobriété & discrétion CTI | SKOS (`exactMatch` des catalogues), filtrage frugal | Densité sémantique (embeddings) pour le tri des deltas | Indexation locale multilingue des deltas, requêtes discrètes indépendantes de la langue des sources |
| 4. Superposition des graphes | SPARQL (langue-neutre), RBox (règles métier) | Bilan NL : rendu dans la langue de l'analyste via labels | Findings identiques pour tous, lisibles dans la langue de chacun |

**Règle de fond** : plus le contexte est multilingue, plus le poids doit se déplacer vers les standards (structure et SKOS, langues-neutres et vérifiables), les modèles IA restant cantonnés au rapprochement texte→concept, jamais à la garde du sens.

## 3. Vocabulaire canonique et Qui Fait Quoi

Précision de vocabulaire **à respecter dans tout le corpus** (specs, code, docs) :
### Vocabulaire

| Terme                                     | Définition                                                                                                                                                       | Exemples canoniques                                                                                                                                    |
| ----------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Source**                                | Référentiel de **données** externe ou interne, à ingérer. Une source n'a ni but ni comportement.                                                                 | NVD, CISA KEV, MITRE ATT&CK, **base EOL**, scan du parc (M1)                                                                                           |
| **Moteur / module (outil)** (`*_engine`)  | Brique de code **déterministe, sans but propre**, réutilisable, appelée par les agents ou les routes. Ne fait que ce qu'on lui demande, avec recette vérifiable. | frugal_engine, mitm_engine, simulator, hitm_gateway, llm_bridge, **intégration EOL**                                                                   |
| **Agent**(`agent_*`)                      | **Assistant spécialisé** : il a un **but**, mobilise des moteurs **partagés** (outils communs, via MCP), **propose** — jamais ne décide ni n'écrit le graphe.    | Gardien TBox, Gardien ABox                                                                                                                             |
| **Orchestrateur**                         | **L'Assistant SOC lui-même** : coordonne agents et moteurs, expose le tout à l'humain. Ne décide pas : l'humain arbitre.                                         | soc_engine + mcp_server (socle d'orchestration)                                                                                                        |
| **`V<vague>-P<phase>-BQ<brique>-Seq<n>`** | Positionnement des travaux : vague-phase-brique-séquence et cycle en V                                                                                           | **`V4-P9-BQ2-Seq2`** (RECETTE_BACKEND) : GTW_2 — régime M2 traversé ;<br>**`V4-P9-BQ3-Seq1`** (DEV_DATA) : socle llm_bridge (autodétection + dégradé)` |

**Corrections apportées par ce vocabulaire** :
- Le dénommé « agent EOL » devient **intégration EOL** : un **moteur** d'ingestion de la **source** EOL vers le graphe (dates d'obsolescence sourcées sur SoftwareComponent). Si un besoin d'assistance dédiée émerge (veille d'obsolescence, recommandations de migration), un **agent veille** pourra mobiliser ce moteur — l'agent ne possède jamais le moteur, il l'utilise.
- Le graphe TLP:CLEAR est rebaptisé **ABox Externe** : ses instances (CVE, CWE, EOL à venir, registres de conformité) sont des instances de la TBox au même titre que l'ABox Interne (TLP:RED). L'axe de segmentation est la **provenance + le TLP** (Interne/RED vs Externe/CLEAR), pas le domaine métier (CTI, EOL) — la CTI n'est qu'un apport de l'ABox Externe, elle n'en est pas le nom. Vocabulaire canonique : **ABox Interne (TLP:RED)** · **ABox Externe (TLP:CLEAR)**.
- Les moteurs vivent dans `core/` et sont exposés comme **outils** via MCP : ajouter un agent = ajouter un client MCP qui combine des outils existants, sans modifier le cœur.
- La règle anti-dérive : **un agent se reconnaît à son but, un moteur à sa recette**. Si un composant n'a ni boucle d'assistance ni but autonome, c'est un moteur — ne pas le baptiser agent.
-  littéral `dkg:exposesService` : plancher de jointure toléré, dépréciation progressive — le formel prime après approbation

### Le « Qui Fait Quoi »

```mermaid
graph LR
    ORCH["⚓ Orchestrateur = l'Assistant SOC<br/>(soc_engine + MCP) — coordonne, ne décide pas"]
    subgraph AGENTS ["Agents — assistants spécialisés, PROPOSEURS (jamais d'écriture)"]
        GT["Gardien TBox (agent_tbox_guardian)<br/>supervise l'ingestion des deltas externes"]
        GA["Gardien ABox — détection hybride (mot-clé v0 → modèle local v1),<br/>propose un delta ABox avec preuve & confiance"]
    end
    subgraph MOTEURS ["Moteurs — outils communs (déterministes, sans but propre)"]
        FRU["Frugal Engine — filtrage à haute densité sémantique"]
        MITM["MITM Engine — rapprochement sémantique (skos:exactMatch)"]
        EOL["Intégration EOL — ingère la source EOL vers le graphe"]
        SIM["Simulateur — mesure de charge, abaques Green"]
    end
    HITM["🛡️ hitm_gateway — validation humaine,<br/>audit trail, fusion idempotente"]
    GRAPH["DKG (TBox + ABox + CTI)<br/>le pass SPARQL formel PRIME toujours"]

    ORCH --> GT & GA
    GT & GA --> FRU & MITM & EOL
    GT & GA -- propositions --> HITM
    HITM -- "approbation only" --> GRAPH
    FRU & MITM & EOL -- "lecture/ingestion graphe" --> GRAPH
    LLMx["LLM local (via llm_bridge — moteur)<br/>propose en TTL/SPARQL moulé"] --> GA & MITM
```

### Principes d'articulation (non négociables)

1. **Un agent propose, jamais n'écrit.** L'écriture validée passe uniquement par `hitm_gateway`, vers le workset.
2. **Le formel prime.** Après approbation, le pass SPARQL formel s'applique ; le mot-clé ne traite que ce qui n'est pas encore formalisé.
3. **Chaque proposition porte sa preuve** (provenance CTI + confiance + audit trail).
4. **La boucle vertueuse** : l'audit trail HITL accumule les paires (littéral, entité, décision humaine) = futur jeu d'entraînement du détecteur v1. Les rejets délimitent la politique autant que les approbations l'affinent.
5. **Dégradation gracieuse** : sans runtime LLM, `llm_bridge` bascule sur des templates figés — zéro token, service maintenu.

## 4. Règles de nommage des scripts (acté 23/11/2026)

La nature d'un fichier doit se lire depuis l'arborescence, sans l'ouvrir. Un script Python = un ensemble de fonctions groupées par cohérence de maintenabilité ; l'architecture agentique/API/MCP n'ajoute pas de fonctions, elle **expose** celles des scripts (routes REST pour l'appli, tools MCP pour les autres modèles) ; l'orchestrateur coordonne et publie. Marques canoniques :

| Nature | Marque | Conformité actuelle |
|---|---|---|
| Moteur (déterministe, recette) | suffixe `_engine` | ✔ frugal_engine, mitm_engine, audit_engine, soc_engine, scan_engine |
| **Agent** (but, propose) | **préfixe `agent_`** | ✔ agent_tbox_guardian, agent_local_host_abox (renommages Lot A faits) |
| Vue générée | suffixe `_views` | ✔ mermaid_views |
| Sas HITL | suffixe `_gateway` | ✔ hitm_gateway |
| Ingestion de source | suffixe `_intake` | ✔ cti_intake (futur `eol_intake`, renommage arbitré P10) |
| Accès aux données | suffixe `_volumes` | ✔ local_volumes |
| Banc d'essai | suffixe `_simulator` | ✔ simulator |
| Orchestrateur | nom de rôle explicite | ✔ mcp_server (GATEWAY d'exposition), soc_engine (ORCHESTRATEUR) |

Deux règles d'entretien associées : (1) **docstring d'en-tête obligatoire** pour tout fichier de `core/` — `"""NATURE — rôle — recette/EXG tracés"""` avec NATURE ∈ `MOTEUR|AGENT|VUE|GATEWAY|INTAKE|SIMULATOR|ORCHESTRATEUR|SSOT` — l'humain sait en une ligne ce qu'il peut demander au fichier, et le builder `04-Scripts/build_modules_registry.py` en génère le registre ; (2) **un fichier = un seul groupe cohérent** au service d'une seule intention ; le test anti-monolithe (dette B8 du backlog P9 : « aucun module de `core` n'importe `phases` ») vaut aussi contrôle du groupement. Le nommage canonique suit la même loi que l'arborescence : le nouveau venu se repère sans documentation.

## 5. Les données

### Socle de données (02-Donnees/)

- **`Master_Transversal` (segmentation TLP)** :
  - **TLP:AMBER** (Socle TBox & Règles) : `DKG_TBox_Master.ttl`, shapes SHACL, rôles d'inférence (RBox-rôles). Les règles métier (RBox règles) s'ajoutent à partir de P11.
  - **TLP:RED** (Instances ABox & données privées) : actifs du parc (M1), inférences (graphe déduit persisté — régime à arbitrer au cadrage V4), données résidentielles/hôtes, `.private/` hors Git (scans).
  - **TLP:CLEAR — ABox Externe** : instances d'origine publique rattachées à la TBox (CTI filtrée, fonds EOL de recette, registres de conformité).
  - **TLP:GREEN — API_Gateway** : passerelle applicative démo (acté P6/P7, reprise) : journal HAB_3 `api_gateway_audit.log` versionné dans Git (exception .gitignore), `execution_results.json`.
- **`Raw Data Interne`** : fichiers bruts, logs et rapports à vectoriser/trancher.
- **`Snapshots_Phases/`** : **ABROGÉ** (reprise 2026-11-25, a015a37 → `06-Archives/Snapshots_Phases_Historique` ; constantes SSOT abrogées le 2026-12-16, chantier 5 G1-bis/G1-ter). La consolidation se fait désormais en **delta Master direct** ; le rejeu des phases se fait par **tags git** (`phaseX-vN`), les seeds de terrain et fonds de recette vivent en `Input_Phases/PhaseX/seed/` (arbitrage `TO_seeds` rév. 2).

> 📝 **Note de migration (à jour 2026-12-16)** : le renommage conceptuel « ABox Externe » est acté au niveau vocabulaire et documents. Les renommages **physiques** (dossier `TLP_CLEAR_Instances_ABox`, fichiers `DKG_ABox_CTI_External*.ttl`, namespace `dkg-cti`, variables `DIR_CTI_*` du SSOT) restent arbitrés en vague P10 — la brique BQ2 « intégration EOL » est livrée et PASSED (`eol_engine`, 2026-11-25) ; spec d'abord, avec rejeu des données et non-régression des tests, jamais à chaud.

### Les Communs externes — sources publiques de référence (M2)

Pour le cas d'usage SOC, les communs sont les bases externes de confiance identifiées par le SOC, recensant par exemple les menaces et vulnérabilités : **MITRE ATT&CK**, **CVE/NVD**, **CISA KEV**, **CAPEC**, feeds CTI, bases EOL. Rôle : matière brute externe, **jamais téléchargée en masse en Air-Gapped** — le catalogue décrit la volumétrie par descripteur, le filtrage frugal n'en capture que les deltas à haute densité sémantique, au seul bénéfice du rapprochement avec le parc (ABox INTERSECT CTI).

## 6. Les scripts

### Cœur applicatif (03-Application/core/)

Toute la logique métier vit ici ; les couches d'accès (voir plus bas) n'en contiennent aucune.

**Fondations**
- ✔ **`config.py`** (SSOT Pydantic V2) : chemins, namespaces `dkg:`, seuils, profils et personas simulateur (`DemoConfig`). Un seul config.py ; aucun chemin codé en dur.
- ✔ **`hitm_gateway.py`** (option A2) : validation rdflib, audit trail, fusion idempotente — **seul point d'entrée des propositions d'agents** vers le workset, en module `core/`, exposé via API démo ET MCP. Aucune logique de gouvernance dans les routes.

**Moteurs (par mission)**
- ✔ **`frugal_engine.py`** (M2) : filtrage frugal en amont des catalogues externes.
- ✔ **`mitm_engine.py`** (M3) : rapprochement sémantique cosinus → `skos:exactMatch`.
- ✔ **`simulator.py`** (M3/abaques) : DKGSimulator, montée en charge, personas Foyer→ETI, abaques Green-by-Design.
- ✔ **`soc_engine.py`** (M3) : orchestrateur d'audits, contraintes SHACL, rapports.
- ✔ **`agent_tbox_guardian.py`** (M2/M3) : supervise l'ingestion des deltas externes, prépare les propositions d'enrichissement.
- ✔ **`eol_engine.py`** (brique BQ2, **PASSED 2026-11-25**) : moteur d'ingestion de la source EOL, dates d'obsolescence sourcées sur SoftwareComponent (statut non-supported ⇒ source obligatoire), greffon `audit_engine`, route `/api/phase8/eol/ingest`, recette `test_eol_engine.py` (11 tests). Contrat findings figé, consommé par la vague EOL P10.
- ◻ **Gardien ABox** (architecture cible actée) : détection hybride mot-clé v0 → modèle local v1 ; propose un delta ABox (vocabulaire TBox uniquement, preuve + confiance) ; après approbation HITL, **le pass SPARQL formel prime** sur le mot-clé.
- ✔ **`llm_bridge.py`** (brique BQ3 — **socle P9**, arbitrage OPT-2 du 16/12) : propositionneur moulé (lecture seule, propose via hitm_gateway), autodétection ollama/llama.cpp (LLM_2), mode dégradé templates figés (LLM_3) ; moulage LLM_1 renvoyé au cadrage P10 (TBox exposition, spec rév. 5, recette prevue) ; runtime LLM ◻ maintenu (empreinte RAM à inscrire à l'abaque couche 3 avant branchement).
- ◻ **Générateur de playbooks** (M3, acté 17/11) : recommandations de remédiation détaillées par finding — amorce de la vague SOAR (V8).

### Vue détaillée des flux

```mermaid
graph TD
    Op[("👤 Opérateur SOC")]
    subgraph Communs ["Les Communs (Sources Publiques)"]
        Feeds["Catalogues externes (ATT&CK, CVE, CISA KEV, EOL)"]
    end
    subgraph Data ["02-Donnees (SSOT externe)"]
		AMB["TLP:AMBER — TBox & SHACL<br/>(+ exposition P10 : dkg:Service, règles, postures)"]
        RED["TLP:RED — ABox parc & .private"]
        CLR["TLP:CLEAR — ABox Externe<br/>(CTI · EOL · registres)"]
        GRN["TLP:GREEN — API_Gateway<br/>(journal HAB_3 versionné)"]
        WS["Seed / Workset"]
    end
    subgraph Core ["core/ (toute la logique métier)"]
        CFG["config.py — SSOT"]
        FRU["frugal_engine (M2)"]
        TG["agent_tbox_guardian (M2/M3)"]
        MITM["mitm_engine (M3)"]
        GA["Gardien ABox ◻"]
        EOL["Intégration EOL ✔ (eol_engine, P9-BQ2 PASSED)"]
        LLM["llm_bridge ✔ socle (P9, OPT-2) — propose, n'écrit jamais"]
        PB["Playbooks ◻"]
        SIM["simulator"]
        SOC["soc_engine (M3)"]
        HITM["hitm_gateway — seul sas des propositions d'agents"]
    end
    subgraph Access ["Accès (aucune logique métier)"]
        API["API FastAPI (REST)"]
        MCP["Serveur MCP (agents)"]
        UI["Frontend opérateur"]
    end

    Op -->|M1 : écriture directe SHACL -parc, règles de filtrage & postures P10-| RED
    Op --> UI --> API --> HITM
    Agents["🤖 Agents externes"] --> MCP --> HITM
    Feeds --> FRU --> CLR
    FRU --> TG
    TG --> HITM
    GA --> HITM
    LLM --> GA
    LLM --> MITM
    EOL --> HITM
    HITM -->|approbation only| WS
    MITM -->|lecture graphe| RED
    SOC --> RED
    SOC --> PB
    SIM --> SOC
    CFG --> Core
```

**Flux de saisie M1 (règles de filtrage & postures, P10)** : l'opérateur saisit ses règles de filtrage (zone, service, port, direction) et postures de durcissement (profil, contrôles frugaux) — `hitm_gateway` valide SHACL sur la TBox exposition, écrit dans le workset avec provenance + timestamp ; les référentiels publics (CIS, ANSSI) restent des sources M2 cataloguées, jamais ingérés en bloc (« ce qui ne joint pas ne reste pas »).

### Exposition et tests (api/ · static/ · Test/)

**Double porte, même cœur** (cadre d'extension acté — voir § 1) :
- ✔ **API FastAPI** (`api_backend.py` + extensions de routes par phase, ex. `routes_phase8.py`) : contrat REST déterministe pour l'humain et la recette curl. *Note de nettoyage P9 : les emplacements historiques (`stage_2_decoupled_api/`, `frontend_js/`) sont remplacés par `api/` + `static/` ; les versions obsolètes listées au handover doivent être effacées.*
- ✔ **Serveur MCP** (`mcp_server.py`) : registre d'outils pour agents IA en mode Air-Gapped. **Un nouvel agent = un nouveau client MCP, jamais une modification du cœur.**
- ✔ **Frontend opérateur** (`static/index.html`, `app.js`) : dashboard tri-panneau TBox AMBER / ABox RED / CTI CLEAR + bilan NL ; toggles réseau et sources externes.
- ✔ **`Test/`** (pytest) : suites par phase, marquage NonReg, traçabilité EXG dans les docstrings, domaines officiels via `conftest.py` (voir ATELIER).

### Socle d'IA locale (03-Application/models/)

Air-Gapped strict : tout modèle est provisionné localement, jamais interrogé en ligne.
- ✔ **`fetch_models.py`** : approvisionnement et vérification d'intégrité hors-ligne.
- ✔ **`cache/embeddings/`** : modèle vectoriel local (sentence-transformers) pour la similarité cosinus (MITM).
- ✔ **`cache/ner/`** : modèles NER (GLiNER, fallback BERT) pour la structuration du texte.
- ◻ Runtime LLM local (ollama/llama.cpp) pour `llm_bridge` et le détecteur v1 du Gardien ABox ; empreinte RAM à inscrire dans l'abaque frugalité (couche 3).

### Registre des modules (généré)

La table de vérité **module → nature → rôle → EXG tracées** est **générée** par `04-Scripts/build_modules_registry.py` depuis les docstrings d'en-tête du `core/` : `![[registry_modules]]` (vue `registry_modules.md` dans 01-Principes_Spécifications — **générée, ne jamais éditer**). La prose ci-dessus la lit et la raconte ; sa complétude se lit comme la couverture des tests — un module « aucune EXG tracée » est une **dette de traçabilité indexée**, pas une anomalie.


### Séquence d'orchestration ( flux nominal)
La vue ci-dessus montre les dépendances ; celle-ci montre l'**ordre du déroulé nominal** de l'orchestration P8 (scope Groupe 1) :



```mermaid
sequenceDiagram
    autonumber
    actor Analyste as Analyste (HitM)
    participant MCP as mcp_server.py (MCP)
    participant Frugal as frugal_engine.py (Ext. Data)
    participant Guardian as tbox_guardian.py (Gardien TBox)
    participant MITM as mitm_engine.py (Rapprochement)
    participant Sim as simulator.py (Green-by-Design)

    Note over Analyste, Sim: Phase 8 - Scope Groupe 1 (Actifs, Vulnérabilités & Menaces)

    MCP->>Frugal: Déclenche la capture des sources publiques ("Les Communs")
    Frugal-->>MCP: Retourne le subset frugal (TLP:CLEAR)
    
    MCP->>Guardian: Soumet le subset pour analyse d'écart ontologique
    Guardian-->>MCP: Formule une proposition formelle d'enrichissement TBox
    
    MCP->>Analyste: Expose la proposition sur le Dashboard HitM
    Analyste->>MCP: Valide ou amende la proposition d'alignement
    
    MCP->>MITM: Lance le rapprochement sémantique (TBox enrichie vs ABox TLP:RED)
    MITM-->>MCP: Confirme l'alignement des menaces sur les actifs du foyer
    
    MCP->>Sim: Exécute le benchmark de charge (Green-by-Design)
    Sim-->>Analyste: Restitue les abaques de performance et le statut d'exécution
```




## 7. Registre agents & outils par scope SOC (registre évolutif)

Chaque scope SOC se lit comme : **des agents (assistants avec un but) mobilisant des outils (briques techniques partageables)**. Les briques s'ajoutent au fil des vagues : un agent démarre avec l'outillage disponible (assistance v0) et monte en gamme à mesure que ses briques passent le statut PASSED — l'agent, lui, ne change pas de mission.

**Articulation avec le registre des modules** : cette table est la lecture **par scope** (curation humaine, état par vague) ; la vue `registry_modules` (§ 6) est la lecture **par implémentation** (générée, EXG tracées). Les deux se croisent : l'état ✔/🚧/◻ ci-dessous se vérifie dans la vue générée, la traçabilité EXG se lit uniquement dans la vue générée. Les huit assistances alimentant chaque agent sont **déclarées au SCENARIO**.

**État des outils** : ✔ disponible · 🚧 en cours · ◻ à développer (vague indiquée).

| Scope (Vague) | Agent — son but | Outils mobilisés (briques) |
|---|---|---|
| **SOC_1** (V4) | **Gardien TBox** — superviser l'ingestion des deltas externes, garantir la cohérence de l'ontologie | frugal_engine ✔ · intégration EOL ✔ (P9-BQ2 PASSED) · SHACL/TBox ✔ · hitm_gateway ✔ (sas commun) |
| **SOC_1** (V4) | **Gardien ABox** — détecter les liens implicites du parc, proposer un delta ABox avec preuve | mitm_engine ✔ (mot-clé v0 / cosinus) · embeddings ✔ · llm_bridge ✔ socle (P9, OPT-2 — moulage P10) · modèle local v1 ◻ (P11+) · hitm_gateway ✔ |
| **SOC_1** (V4) | **Assistant SOC / orchestrateur** — auditer la superposition, hiérarchiser, recommander ; porte les huit assistances du SCENARIO (réévaluation, suivi des remédiations, what-if, hygiène du graphe, santé des sources, bilan de posture, assistance firewall, assistance durcissement OS) | soc_engine ✔ · simulateur ✔ · abaque 4 couches ◻ (P11) · générateur de playbooks ◻ (P11) · bilan NL ✔ · what-if ◻ (P11) · suivi MTTR/dette ◻ (P11) · modélisation des règles de filtrage ◻ (P10) · modélisation de la posture OS ◻ (P10) · métrique d'exploitabilité (SPARQL) ◻ (P10) |
| **SOC_2** (V5) | *Agent conformité (à cadrer en V5)* — RGPD/NIS2, taxonomies SKOS, i18n | hitm_gateway (réutilisé) · SKOS poly-hiérarchies & labels multilingues ◻ (P12) · registres TLP:CLEAR ✔ |
| **SOC_3** (V6) | *Agent surveillance (à cadrer en V6)* — montée en charge logs, seuils | simulateur ✔ · méthode abaque (produite en P11) · ingestion logs par deltas ◻ (P13) |

**Règle de dépendance** : un agent ne peut être recetté qu'avec des outils PASSED ; si un outil manque, l'agent fonctionne en **assistance v0** (moteurs disponibles, mode dégradé) — jamais en mode suspendu.

**Périmètre des assistances** : les huit assistances SOC_1 sont définies au SCENARIO ; les assistances frontalières (NL-to-graph = V7 GraphRAG, conformité réglementaire = SOC_2, corrélation d'événements = SOC_3) restent en **perspectives** et ne doivent pas être anticipées.

**État d'outillage du démonstrateur** (lecture projet) :

| Outil | État dans la démo aujourd'hui | Cible |
|---|---|---|
| hitm_gateway | ✔ Sas en module `core/` (audit trail, fusion idempotente) | Exposition API+MCP consolidée (P9) |
| Détection implicites | Mot-clé `CONTAINS` v0 | Modèle local v1 + SPARQL formel premier (P11) |
| llm_bridge | ✔ Socle P9 (autodétection + dégradé templates figés, propose-only ; arbitrage OPT-2) | Moulage LLM_1 + branchement runtime (P10) |
| Intégration EOL | ✔ Moteur recetté (P9-BQ2 : eol_engine, contrat findings figé) | Consommé par le front P10 (adaptateur pur) |
| Abaque & playbooks | Non couverts | Abaque 4 couches + playbooks détaillés (P11) |
| TBox exposition (OPT-1) | ◻ Cadrée P10 : spec rév. 2 + REVUE_ARCHI 18/12 (Service première classe, règles/postures données M1, métrique figée) | Réalisation P10 : seed so2 enrichi (DEV_DATA), requête d'atteignabilité + moulage LLM_1M (IMPL/RECETTE) |

## 8. Vue condensée pour l'assistant de développement (corpus LLM)

> **Périmètre — à lire avant tout usage.** Cette vue est la nourriture de l'**assistant de développement** (pack de démarrage, voir CARTE_DOCUMENTS) : un condensé de démarrage *hors système*, jamais livré, jamais recetté, sans EXG. Elle ne décrit **pas** l'IA applicative (models/, llm_bridge), qui est une brique du système — voir § 2 pour la distinction « deux assistants, deux terrains ».
> Si générée par le builder, conserver le marqueur GENERATED et ne jamais l'éditer ; si tenue à la main, sa régénération est un point ouvert (elle dérive sinon).

```tsv
[CONTEXT: DKG-CyberSec — Architecture & Assistant SOC_1 (canonique 2026-12-16)]
- TWO LLM ROLES (do not confuse): (1) DEVELOPMENT ASSISTANT — outside the system (reads this corpus for cold start, helps author specs/docs/tests; never shipped, no EXG). (2) APPLICATIVE RUNTIME MODELS — inside the system (models/: embeddings, NER, local LLM via llm_bridge; air-gapped, EXG-traced, propose-only, graceful degradation to fixed templates). This corpus serves the former only.
- GOAL: SOC Assistant (scope SOC_1). Three missions:
  * M1 maintain machine & network inventory (operator DIRECT graph writes, SHACL-validated, provenance+timestamp; no HITL loop for human edits).
  * M2 maintain curated external sources catalog (governed add/remove, TLP:CLEAR) + frugal delta filtering.
  * M3 confront park x sources: identify, prioritize (CVSS/CISA-KEV/WAN-exposure/EOL), recommend + DETAILED remediation playbooks (SOAR seed, acted 2026-11-17).
- AI ASSISTANCE (helps, never decides): TBox coherence (guardian role, alignment recommendations), internal ABox coherence (ABox guardian, implicit-link formalization), external ABox coherence AND SOBRIETY (frugal filtering; DISCRETION: no overly targeted public queries that would leak the private park — wide periodic delta capture, local-only park x sources crossing), graph superposition analysis (formal SPARQL pass + implicit keyword/cosine). Eight daily/periodic assistances DECLARED IN SCENARIO (re-assessment of existing, remediation tracking & verified closure, what-if impact analysis, park graph hygiene, source catalog health, posture & trend report, firewall configuration assistance, OS hardening assistance). Assistance level scales with allocated means (keyword v0 -> NER -> embeddings -> local fine-tuned model); developed IN STAGES per brick/application separation law.
- MEANING CARRIERS: structural meaning lives in graph RELATIONS (TBox axioms, inverseOf — language-neutral, deterministic SPARQL reasoning); lexical meaning is carried by NER/embeddings bridging raw text to concepts, with SKOS as the multilingual pivot (prefLabel/altLabel per language @fr/@en, exactMatch/closeMatch across languages & jargons). International context: single structural graph, per-language SKOS labels; sources mostly English, analyst's language may differ; findings rendered via labels in analyst language. The more multilingual the context, the more weight on standards (verifiable, language-neutral) over models — models bridge text-to-concept, never guard meaning.
- TWO WRITE REGIMES: operator direct write (M1, SHACL-validated) vs hitm_gateway sas for ALL agent proposals (TBox enrichment, ABox deltas). Agents never write; the formal SPARQL pass always prevails; LLM is a molded proposer (TTL/SPARQL) with degraded fixed-template mode, 0 token without need.
- EXPOSITION MODELING (P10, OPT-1 arbitrated 2026-12-18): dkg:Service first-class (TBox AMBER); Asset --exposes--> Service --providedBy--> SoftwareComponent (inverseOf runsOn); dkg:FilteringRule + dkg:HardeningPosture = PARK DATA (ABox Interne RED) entered by operator M1 via hitm_gateway (SHACL, provenance+timestamp); literal dkg:exposesService = tolerated join floor, progressive deprecation, formal prevails after approval; metric Exploitability(finding, context) = reachable ? x (severity x control factors) with severity = max(CVSS/10, KEV=1.0, EOL=0.7), factors {1.0 absent, 0.5 partial, 0.1 closed, floor 0.1}, no absolute score; reachability = deterministic bool SPARQL path (zone x rule x service).  
- DATA PYRAMID & ABOX VOCABULARY: Master_Transversal (TLP: AMBER TBox / RED internal ABox + .private / CLEAR EXTERNAL ABOX / GREEN API gateway zone) -> seed (phase replay via git tags phaseX-vN + terrain seed dirs Input_Phases/PhaseX/seed/, resettable — TO_seeds rev.2) -> workset (only writable space). Canonical: ABox Interne (TLP:RED) vs ABox Externe (TLP:CLEAR) — segmentation axis is provenance+TLP, not business domain; CTI is one feed of the external ABox, not its name.
- CORE (03-Application/core/): config.py (SSOT Pydantic V2), hitm_gateway (sas module in core/: audit trail, idempotent merge; no governance logic in routes), frugal_engine, agent_tbox_guardian, mitm_engine (cosinus -> skos:exactMatch), simulator (personas Foyer->ETI, green abacuses), soc_engine, eol_engine (EOL source ingestion, PASSED, frozen findings contract), scan_engine + agent_local_host_abox (real non-intrusive host scan, TLP:RED, .private/), audit_engine (NL SOC audit + TBox guardian vocabulary control), ABox Guardian agent (planned: keyword v0 -> local model v1, HITL-validated delta, provenance+confidence), llm_bridge (socle livré P9 — moulage P10), playbook generator (planned). Module nature/role/EXG truth lives in the GENERATED registry (registry_modules.md — never edit by hand).
- CANONICAL VOCABULARY: SOURCE = data reference (no goal, no behaviour). ENGINE/module = deterministic reusable tool with a recipe ("a goal makes an agent, a recipe makes an engine"). AGENT = specialized assistant with a GOAL, uses shared engines via MCP, proposes — never decides/writes. ORCHESTRATOR = the SOC Assistant itself (soc_engine + mcp_server), does not decide — the human arbitrates. Adding an agent = adding an MCP client combining existing tools, core untouched.
- AI LAYER (models/): fetch_models.py, cached embeddings (sentence-transformers), NER (GLiNER); local LLM runtime for llm_bridge (planned, RAM footprint in abacus layer 3). Local AI is frugal BY CONTRACT: measured before integration, never suffered.
- ACCESS LAYER (no business logic): FastAPI (api_backend + per-phase routes) + MCP server (new agent = new MCP client) + operator frontend (static/, tri-pane TLP dashboard + NL bilan) + pytest Test/ (EXG traceability, NonReg).
```