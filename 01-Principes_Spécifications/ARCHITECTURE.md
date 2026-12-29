---
cssclasses: doc-archi
TLP: CLEAR
---

![[NAV_DOCUMENTS]]

> **Rôle de ce document.** L'architecture décrit **comment l'application répond aux fonctions** du cas d'usage, et explicite **la localisation des fonctions dans les modules**. La trajectoire (vagues, phases) vit dans ROADMAP ; l'histoire dans SCENARIO ; l'état de la couverture dans ATELIER ; le mode d'emploi dans README_METHODE. **Les missions de l'analyste (Mis1..Mis5), les régimes d'écriture et les assistances (AA1-3, AB1-8) sont déclarés dans SCENARIO** — c'est là que SCENARIO alloue chaque mission à son assistance (règle de traçabilité) ; ce document en consomme le résultat : le **référentiel assistance**, le mapping assistance → outils (§ 6), les contraintes techniques, les conventions de calcul. **Aucune référence missionnelle ne vit ici** : l'architecture parle assistances et régimes d'écriture.

## 1. Vue d'ensemble
Section embarquable : `![[ARCHITECTURE##Vue d'ensemble]]` — le rappel haut-niveau pour tout document qui en a besoin.
Précision de vocabulaire **à respecter dans tout le corpus** (specs, code, docs) :
### Vocabulaire
principaux termes et règle de nommage

| Terme                                     | Définition                                                                                                                     | Exemples canoniques                 |
| ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------- |
| **TBox**   _(données)_                    | **T**erminologie du Graphe de connaissance, représentée en format Turtle _(.ttl)_. La structure des connaissances.               | `DKG_TBox_Master.ttl`               |
| **ABox**                                  | **A**ssertion/Instance du Graphe de connaissance, les connaissances elles-mêmes                                               | `DKG_ABox_CTI_External.ttl`         |
| **Assistance** (`AA*`/`AB*`)              | Fonction d'aide déclarée dans **SCENARIO** (famille A gouvernance / famille B boucle SOC) ; SCENARIO alloue les missions aux assistances. **Entrée de l'architecture** : ce document en fait la lecture structurelle, il ne les redéclare jamais. | AA1..AA3, AB1..AB8 |
| **Orchestrateur**   _(code)_              | **L'Assistant SOC** : coordonne les agents, expose le tout à l'humain. Ne décide pas : l'humain arbitre.                       | `soc_engine.py, mcp_server.py`      |
| **Agent**(`agent_*`)                      | **Assistant spécialisé** : met en œuvre les moteurs et ponts IA, pour assister le SOC — jamais ne décide ni n'écrit le graphe. | `agent_tbox_guardian.py`            |
| **Moteur** (`*_engine`)                   | Module de code Python **déterministe** représentant la boîte à outils partagée par les agents ou les routes.                   | `frugal_engine.py`, `mitm_engine.py` |
| **Pont de modèle IA** (`*_bridge`)        | Pont de modèle IA (moule, propositionneur, propose-only), complétant les moteurs avec les capacités NLP, NER                    | `llm_bridge.py`                     |
| **`V<vague>-P<phase>-BQ<brique>-Seq<n>`** | Positionnement des travaux : vague-phase-brique-séquence et cycle en V                                                         | `V4-P9-BQ3-Seq1` : socle llm_bridge |
| **Source**                                | Référentiel de **données** externe ou interne, à ingérer. Une source n'a ni but ni comportement.                               |                                     |

1. **Un agent propose, jamais n'écrit.** L'écriture validée passe uniquement par `hitm_gateway`, vers le workset.
2. **Le formel prime.** Après approbation, le pass SPARQL formel s'applique ; le mot-clé ne traite que ce qui n'est pas encore formalisé.
3. **Chaque proposition porte sa preuve** (provenance CTI + confiance + audit trail).
4. **La boucle vertueuse** : l'audit trail HITL accumule les paires (littéral, entité, décision humaine) = futur jeu d'entraînement du détecteur v1.
   Les rejets délimitent la politique autant que les approbations l'affinent.
5. **Dégradation gracieuse** : sans runtime LLM, `llm_bridge` bascule sur des templates figés — zéro token, service maintenu.

### Vue de principe

```mermaid
graph LR
    U["👤 Utilisateur (l'analyste)<br/>assisté par les agents et leurs assistances (SCENARIO)"]
    ORCH["⚓ Orchestrateur — coordonne les agents,<br/>ne décide pas"]
    subgraph AGENTS ["Agents (A) — un but, proposent, jamais n'écrivent"]
        A1["A1"]
        A2["A2"]
    end
    subgraph MOTEURS ["Moteurs (E) — une recette, consomment"]
        E1["E1"]
        E2["E2"]
        E3["E3"]
    end
    HITM["🛡️ HITM (hitm_gateway)<br/>le SEUL point d'écriture validée"]
    subgraph DKG ["DKG — connaissance de référence validée"]
        TBOX["TBox + SHACL"]
        ABX["ABox Interne (RED) · ABox Externe (CLEAR)<br/>l'enjeu : données externes → connaissance validée"]
    end
    SRC["Sources externes (catalogue curaté)"]

    U -- assisté par les agents --> ORCH
    U --> arbitre --> HITM
    ORCH --> A1 & A2
    A1 & A2 --> E1 & E2 & E3
    A1 & A2 -- propositions --> HITM
    HITM -- "seule écriture (approbation only)" --> DKG
    DKG -- "lecture — les moteurs consomment" --> E1 & E2 & E3
    E1 -. capture frugale des deltas .-> SRC
```

> **Lecture et cas d'illustration.**
> Une seule flèche vers le DKG (HITM, approbation) ;
> Les moteurs consomment en lecture (flèches du graphe vers les moteurs). Le cas d'illustration :
> **A1 = Gardien TBox** (`agent_tbox_guardian` ✔),         **A2 = Gardien ABox** (`agent_abox_guardian` ◻),
> **E1 = frugal_engine ✔**,            **E2 = mitm_engine ✔**,     **E3 = eol_engine ✔** (l'ingestion d'une source par un moteur passe le sas HITM comme toute proposition).
> Les modèles IA locaux (NER, embeddings, LLM via `llm_bridge`) sont des **outils** mobilisés par les agents.

### Deux portes : API et MCP

L'application expose **le même cœur** de deux façons complémentaires :

| Porte | Public | Nature | Rôle |
|---|---|---|---|
| **API FastAPI** | Humain (dashboard, recette curl) | Contrat REST déterministe | Auditer, piloter, vérifier — l'humain garde une entrée scriptable et vérifiable |
| **Serveur MCP** | Agents IA (Model Context Protocol) | Contrat d'outils découplé | Cadre d'extension : un nouvel agent est un **nouveau client MCP**, jamais une modification du cœur |

Règle structurante (décision A2) : **aucune logique de gouvernance ne vit dans les routes** — la passerelle HITL est une capacité du cœur, exposée par les deux portes.

### Arborescence des répertoires du coffre (premier niveau)

```text
├─ 00-Projet/                         # Non abordé ici
├─ 01-Principes_Spécifications/       # Non abordé ici
├─ 02-Donnees/                        # données RDF (Turtle), segmentation TLP                       — détail § 3
├─ 03-Application/                    # outillage exécutable, aucune donnée de référence             — détail § 4
├─ 04-Scripts/                        # builders (registres, vues, hook), utilitaires de rejeu
└─ 06-Archives/                       # Non abordé ici
```
Le **Workset** est une zone gitignorée de `02-Donnees/`, réinitialisable à l'exécution. `.private/` reste hors Git pour les scans et données locales sensibles.

### IA locale et ses enjeux (models/)

L'IA locale est la **proposition d'évolution sémantique** du système : elle capture l'ambiguïté du monde réel (texte brut CTI, logs) et la traduit vers les structures validées par SHACL — toujours en proposition, jamais en écriture. Trois familles :

- **embeddings** (sentence-transformers) : rapprochement sémantique cosinus → `skos:exactMatch` (MITM) ;
- **NER** (GLiNER, fallback BERT) : texte non structuré → concepts TBox ;
- **runtime LLM** (ollama/llama.cpp, via `llm_bridge`) : propositionneur moulé TTL/SPARQL, mode dégradé templates figés.

L'IA locale est **frugale par contrat** : l'empreinte RAM de chaque famille (embeddings, NER, runtime LLM) s'inscrit dans l'abaque frugalité (couche 3) — mesurée avant intégration, jamais subie.

Le détail (provisionnement, empreinte RAM, air-gapped) est en § 4 (models/) ; le rôle sémantique est développé en § 2 (Portage du sens).


## 2. L'assistant IA

> **Deux assistants, deux terrains — ne pas confondre.**
> (1) L'**assistant de développement** est *hors système* : il lit le coffre (pack de démarrage, dont la vue condensée du § 7) et aide à produire specs, code, recettes ; il n'est jamais livré, jamais recetté, ne porte aucune EXG.
> (2) L'**Assistant SOC applicatif** est *dans le système* : incarné par l'orchestrateur et ses agents, appuyé sur les modèles locaux de `models/` — air-gapped, EXG tracées, recettés.
> **Ce chapitre ne parle que du second.** La vue condensée du § 7 ne parle que du premier.

### Les assistances déclarées au SCENARIO

**la boucle quotidienne de l'analyste, décrite dans SCENARIO** ![[SCENARIO#Famille B — la boucle SOC de l'analyste (huit, acté 18/11/2026)]]
**La gouvernance de graphe de connaissance, décrite dans SCENARIO** ![[SCENARIO#Famille A — gouvernance du DKG (le bien commun)]]

**Capacité d'assistance proportionnelle aux moyens alloués** : les aides se déclinent par niveau (détection mot-clé v0, NER local, embeddings, modèle local 1-8B fine-tuné via l'audit trail HITL). Le développement est **par étages**, conformément à la loi de séparation brique/application de la Roadmap : chaque étage d'assistance est une brique évaluée (spéc + recette + abaque de coût) avant son intégration — l'assistance se paie en ressources mesurées, jamais en hypothèses.

### Frugalité face aux volumes externes

Les assistances **AB7** (Assistance de posture — firewall) et **AB8** (Assistance de posture — durcissement OS) introduisent des référentiels externes **volumineux** (benchmarks complets, règles de filtrage, catalogues CVE). La logique frugale du Green Dev devient cruciale, sur **deux axes distincts** :

**Axe 1 — Ne pas tout télécharger (capture sélective)**. Le catalogue de sources décrit la volumétrie **par descripteur** avant tout téléchargement : on capture un delta ciblé à haute densité sémantique, jamais le référentiel complet. Pour les benchmarks : un **sous-ensemble de contrôles frugal** (question ouverte P9), pas le check complet ; pour la CTI : les deltas, pas le NVD intégral ; pour le firewall : l'état des règles **du parc concerné**, pas la base de règles du distributeur.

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

    subgraph CAP["1. Capture sélective (catalogue, descripteur par descripteur)"]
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

### Architecture de fonction : comment une assistance calcule

Une assistance du quotidien (famille B) ne fait jamais de calcul ad hoc : elle joue toujours la même partition en trois temps —

1. **Superposition** : croiser le graphe du parc (ABox Interne) avec le graphe des connaissances externes (ABox Externe) par requête SPARQL langue-neutre — les findings naissent de la superposition, jamais d'une intuition ;
2. **Atteignabilité × sévérité × contrôles** : chaque finding passe la convention de calcul (ci-dessous) — existe-t-il un chemin d'exposition ? quelle sévérité sourcée ? quels contrôles ferment le vecteur ?
3. **Bilan NL** : le résultat se rend en langue naturelle dans la langue de l'analyste, via les labels SKOS — la machine calcule, l'humain lit une phrase.

Les assistances se distinguent par le **moment** où elles jouent cette partition (à l'état, en prospective pour le what-if AB3, après remédiation pour AB2) et par les **données** mobilisées — jamais par une algorithmique propre. Un zoom d'assistance ne se rédige que lorsqu'il apporte une partition différente ; les zooms s'ajoutent à mesure que leurs briques passent PASSED (§ 5).

### Algorithmique implémentée & Conventions de calcul

#### Surface d'attaque
Il n'existe pas de métrique canonique de surface d'attaque, seulement des **conventions de pondération** (comptage pondéré de points d'exposition, graphes d'attaque probabilistes, métriques environnementales CVSS, couverture de contrôles). Le projet retient la convention la plus frugale et la plus **calculable dans le graphe** — pas de score probabiliste invérifiable :

- **Exploitabilité(finding, contexte) = atteignable ? × (sévérité × facteurs de contrôle)**
- **Atteignabilité** : existe-t-il un chemin (zone réseau × règle de filtrage × service exposé) vers le composant vulnérable ? Booléen SPARQL sur le raccord formel `Asset --exposes--> Service --providedBy--> SoftwareComponent` (OPT-1), langue-neutre, déterministe — requête d'atteignabilité (brique P10).
- **Sévérité** (convention figée) : max(CVSS base score /10 ; KEV → 1.0 ; EOL `non-supported` → 0.7) — données sourcées de l'ABox Externe.
- **Facteurs de contrôle** (convention figée) : produit des facteurs des contrôles actifs fermant le vecteur — {absent = 1.0 ; partiel = 0.5 ; fermé = 0.1}, plancher 0.1 — posture de durcissement = donnée du parc (**AB8**, saisie opérateur en régime direct).

**Modélisation (OPT-1)** : `dkg:Service` première classe (TBox AMBER) ; `dkg:exposes` (Asset→Service, 0..n), `dkg:providedBy` (Service→SoftwareComponent, 1..n, `inverseOf runsOn`) ; `dkg:FilteringRule` et `dkg:HardeningPosture` = instances de l'ABox Interne (TLP:RED), **saisie opérateur (régime direct)** via `hitm_gateway` (SHACL, provenance+timestamp). Le littéral `dkg:exposesService` survit comme plancher de jointure (dépréciation progressive — le formel prime après approbation).

### Portage du sens : sémantique, relations

Le sens ne vit pas au même endroit selon sa nature, et cette distinction fonde le partage de travail entre standards et modèles :

- **Le sens structurel est porté par les relations du graphe** (TBox) : classes, `rdfs:subClassOf`, `owl:inverseOf`, domaines/ranges. Il est **indépendant de la langue** : « l'actif héberge le composant qui porte la vulnérabilité » se déduit de la structure, que les étiquettes soient en français, en anglais ou absentes. Le raisonnement SPARQL opère sur ce socle, donc **langue-neutre et déterministe**.
- **Le sens lexical est porté par la sémantique linguistique** : le texte brut (CTI, logs, notices) ne parle pas la langue du graphe. Le NER et les embeddings rapprochent le monde textuel du monde conceptuel ; **SKOS fait le pivot** — `skos:prefLabel`/`skos:altLabel`/`skos:hiddenLabel` par langue (`@fr`, `@en`), `skos:exactMatch`/`skos:closeMatch` entre concepts, synonymes et jargons métier.

**Contexte international multilingue** : le graphe structurel est unique ; chaque langue s'attache par ses étiquettes SKOS. Les sources CTI sont majoritairement anglophones, les analystes pas nécessairement : le NER/embeddings absorbe la langue des sources, SKOS rend les concepts adressables dans la langue de l'analyste, et le bilan/les recommandations sont rendus dans sa langue via les labels. Le fine-tuning sur l'audit trail HITL (boucle vertueuse) assimile en outre le vocabulaire propre de l'organisation, qui peut être lui-même multilingue (filiales, partenaires).

### Où les modèles interviennent : contribution des standards et des modèles à chaque aide

| Aide                         | Standards mobilisés                                 | Modèles mobilisés                                                     | Apport multilingue                                                                                  |
| ---------------------------- | --------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| 1. Cohérence TBox (AA1)      | OWL2 (axiomes, `inverseOf`), SHACL (CWA)            | Gardien + recommandations d'alignement                                | SKOS : labels FR/EN par concept, `exactMatch` entre registres métier                                |
| 2. Cohérence ABox interne (AA2) | TBox (domaines/ranges), SHACL                    | NER + embeddings : littéral textuel → concept TBox, via mappings SKOS | Un littéral dans toute langue est rattaché au même concept unique                                   |
| 3. Sobriété & discrétion CTI (AA3) | SKOS (`exactMatch` des catalogues), filtrage frugal | Densité sémantique (embeddings) pour le tri des deltas              | Indexation locale multilingue des deltas, requêtes discrètes indépendantes de la langue des sources |
| 4. Superposition des graphes (famille B) | SPARQL (langue-neutre), RBox (règles métier) | Bilan NL : rendu dans la langue de l'analyste via labels        | Findings identiques pour tous, lisibles dans la langue de chacun                                    |

## 3. Les données

**Doctrine v2 issue de D-6.** `03-Application/core/config.py` est la source unique de vérité des chemins. La structure ci-dessous distingue les éléments présents au canon des familles réservées.

```text
02-Donnees/
├── Source_Gene_Graph/
│   ├── CTI_structuree/
│   ├── CTI_textuelle/
│   ├── Scan_poste/
│   ├── Gateway_payloads/
│   └── Residentiel/
├── Coffre/
│   ├── Graph/
│   │   ├── TLP_AMBER_TBox/
│   │   ├── TLP_RED_ABox_Int/
│   │   ├── TLP_CLEAR_ABox_Ext/
│   │   └── TLP_GREEN_Com_Interne/
│   └── Non_Graph/
├── Configuration_init_terrains/
│   ├── fonc_01.json
│   ├── fonc_02.json
│   └── fonc_03.json
├── Workset/
│   ├── TLP_AMBER_TBox/
│   ├── TLP_RED_ABox_Int/
│   └── TLP_CLEAR_ABox_Ext/
└── README.md
```

### Les quatre zones

- **`Source_Gene_Graph/`** : matière première des générateurs TTL, en lecture seule pour l'application.
- **`Coffre/`** : références épinglées et promotions arbitrées. Son `Graph/` contient **quatre zones TLP**, AMBER, RED, CLEAR et GREEN. `Non_Graph/` porte les catalogues et registres non RDF.
- **`Configuration_init_terrains/`** : manifestes et pinning fichier + version. Seuls `fonc_01.json`, `fonc_02.json` et `fonc_03.json` sont présents au canon.
- **`Workset/`** : espace d'exécution gitignoré et réinitialisable. Le SSOT lui donne **trois sous-répertoires**, AMBER, RED et CLEAR. Il n'a pas de zone GREEN au canon.

La zone `Coffre/Graph/TLP_GREEN_Com_Interne/` est bien une zone du Coffre. Le SSOT y épingle notamment `api_gateway_audit.log` et `execution_results.json`. Elle ne doit pas être confundue avec le Workset.

### Terrains et nommage

- Terrains fonctionnels : préfixe `fonc_XX`, avec `fonc_01`, `fonc_02`, `fonc_03` au canon.
- Terrains d'intégration : manifestes JSON en `int_XX`, famille réservée au cadrage P11B. Aucun manifeste Int n'est présent au canon.
- Ontologie de référence : marque documentaire `Ref_`, réservée à TLP:AMBER. Le pseudo-terrain `Ref` reste le terme du SSOT.
- Les identifiants de récit `so1`, `so2`, `so3` ne sont pas des manifestes. La correspondance actée est `so2` → `fonc_03`.
- Fichiers RDF : `DKG_<Structure>_[<Terrain>]_<Complément>[_vN].ttl`.

### Contrats de données

1. La sélection TBox impose la conformité SHACL au montage du terrain, en fail-fast.
2. Les inférences ne sont pas persistées : le delta déduit vit en mémoire.
3. La production et les fixtures résolvent les terrains par les constantes SSOT.
4. L'absence d'une source externe dégrade un enrichissement, jamais l'exposition locale.
5. Un terrain d'exécution et un livrable de recette ne sont fusionnés que si leurs contrats et contenus sont identiques.
6. `.private/` reste hors Git pour les scans et données locales sensibles.

### Abrogé par D-6

Les éléments suivants ne décrivent plus la structure courante. Ils sont conservés uniquement pour l'historique :

- `Master_Transversal/` ;
- `Raw_Data_Interne/` ;
- `Input_Phases/`, ses seeds et la doctrine `TO_seeds` ;
- `Snapshots_Phases/` ;
- `TLP_RED_Infered_Graph/` comme graphe déduit persisté ;
- `Workset_P8/` et les anciens répertoires de registres à la racine.

Le figeage par copie est remplacé par le pinning fichier + version et un témoin de rejeu. Le détail des corrections et de leurs preuves est capitalisé dans `00-Projet/phases/Phase11/bilan-5s-1-doctrine-des-données-v2.md`.

### Les données publiques à ingérer

Les sources publiques de référence sont cataloguées dans `Source_Gene_Graph/` et `Coffre/Non_Graph/` selon leur nature. Pour le cas d'usage SOC, les communs sont les bases externes de confiance identifiées par le SOC : **MITRE ATT&CK**, **CVE/NVD**, **CISA KEV**, **CAPEC**, feeds CTI et bases EOL.

Rôle : matière brute externe, **jamais ingérée en masse depuis un support ou en ligne si non autorisé**. Le catalogue décrit la volumétrie par descripteur, le filtrage frugal ne capture que les deltas à haute densité sémantique, au seul bénéfice du rapprochement avec le parc.

## 4. Les scripts
```text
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

### Backend - Cœur applicatif _( ./03-Application/core/ )_

Toute la logique métier vit ici ; les couches d'accès (voir plus bas) n'en contiennent aucune.

**Fondations**
- ✔ **`config.py`** (SSOT Pydantic V2) : chemins, namespaces `dkg:`, seuils, profils et personas simulateur (`DemoConfig`). Un seul config.py ; aucun chemin codé en dur.
- ✔ **`hitm_gateway.py`** (option A2) : validation rdflib, audit trail, fusion idempotente — **seul point d'entrée des propositions d'agents** vers le workset, en module `core/`, exposé via API démo ET MCP. Aucune logique de gouvernance dans les routes.

**Agents**
- ✔ **`agent_tbox_guardian.py`** (assistance AA1) : supervise l'ingestion des deltas externes, prépare les propositions d'enrichissement.
- ◻ **`agent_abox_guardian.py`** (assistance AA2, architecture cible actée) : détection hybride mot-clé v0 → modèle local v1 ; propose un delta ABox (vocabulaire TBox uniquement, preuve + confiance) ; après approbation HITM, **le pass SPARQL formel prime** sur le mot-clé.

**Moteurs**
- ✔ **`frugal_engine.py`** (assistance AA3) : filtrage frugal en amont des catalogues externes.
- ✔ **`mitm_engine.py`** (assistance AA2) : rapprochement sémantique cosinus → `skos:exactMatch`.
- ✔ **`soc_engine.py`** (orchestrateur — porte les assistances de la famille B) : orchestration d'audits, contraintes SHACL, rapports.
- ✔ **`eol_engine.py`** (brique BQ2, **PASSED 2026-11-25**) : moteur d'ingestion de la source EOL, dates d'obsolescence sourcées sur SoftwareComponent (statut non-supported ⇒ source obligatoire), greffon `audit_engine`, route `/api/phase8/eol/ingest`, recette `test_eol_engine.py` (11 tests). Contrat findings figé, consommé par la vague EOL P10.

**Bridge de modèle IA**
- ✔ **`llm_bridge.py`** (brique BQ3 — **socle P9**, arbitrage OPT-2 du 16/12) : propositionneur moulé (lecture seule, propose via hitm_gateway), autodétection ollama/llama.cpp (LLM_2), mode dégradé templates figés (LLM_3) ; moulage LLM_1 renvoyé au cadrage P10 (TBox exposition, spec rév. 5, recette prévue) ; runtime LLM ◻ maintenu (empreinte RAM à inscrire à l'abaque couche 3 avant branchement).

**Autres**
- ◻ **Générateur de playbooks** (levier de la confrontation, acté 17/11) : recommandations de remédiation détaillées par finding — amorce de la vague SOAR (V8).
- ✔ **`simulator.py`** (abaques) : DKGSimulator, montée en charge, personas Foyer→ETI, abaques Green-by-Design.

### Flux de saisie opérateur (règles de filtrage & postures, P10)

L'opérateur saisit ses règles de filtrage (zone, service, port, direction) et postures de durcissement (profil, contrôles frugaux) — `hitm_gateway` valide SHACL sur la TBox exposition, écrit dans le workset avec provenance + timestamp ; les référentiels publics (CIS, ANSSI) restent des **sources cataloguées**, jamais ingérés en bloc (« ce qui ne joint pas ne reste pas »). C'est le régime d'écriture **direct opérateur** déclaré au SCENARIO : écriture graphe validée SHACL, provenance + horodatage, pas de boucle HITL (l'humain écrit lui-même).

**Zoom d'une séquence**
```mermaid
graph LR
    subgraph ZOOMA2 ["Zoom A2 — Gardien ABox (agent_abox_guardian ◻)"]
        LIT["Littéraux textuels<br/>(logs, CTI, notices)"]
        DET["Détection hybride<br/>mot-clé v0 → modèle local v1"]
        PROP["Proposition de delta ABox<br/>vocabulaire TBox uniquement<br/>+ preuve + confiance"]
        LIT --> DET --> PROP
    end
    PROP -- "via HITM (approbation humaine)" --> WS["Workset<br/>(le pass SPARQL formel PRIME<br/>après approbation)"]
```

### Frontend _( ./03-Application/api/ · static/ )_ 

**Frontend — le dashboard opérateur** (`static/index.html` + `app.js`, exposé par `api/`) :
- ✔ Démo P8 : dashboard tri-panneau TLP — TBox AMBER / ABox Interne RED / ABox Externe CLEAR — plus le bilan NL ; toggles réseau et sources externes.
- Trois règles de front, sans exception :
  1. **Zéro logique métier** : le front consomme les contrats REST, jamais les moteurs ; la gouvernance vit dans `core/`, exposée par les deux portes (§ 1).
  2. **Rendu dans la langue de l'analyste** via les labels SKOS — findings identiques pour tous, lisibles dans la langue de chacun (§ 2).
  3. **Consommateur, jamais source** : aucune donnée de référence dans `static/`.
- Projection P11B/INTÉGRATION : panneaux what-if (composite atteignabilité × exploitabilité, lecture seule — § 2) ; adaptateur EOL pur (case « source EOL » consommant le contrat findings figé, zéro logique métier — arbitrage EOL_4 du 19/12).
### Tests  _( ./03-Application/Test/ )_
**Tests — le giron unique pytest** (`Test/`) :
- ✔ Preuves locales fournies le 2026-12-26 sur le canon `686dfb2` : **136 passed, 36 deselected** pour NonReg, puis **172 passed** pour la suite complète. Le hook reste le contrôle à chaque commit.
- **Traçabilité** : ancre « Recette : EXG-… » en docstring. Au 28/12/2026, les métadonnées générées indexent **78 EXG ancrées / 134 EXG au registre et 176 ancres** ; ces statistiques ne sont pas une preuve d'exécution. Les vues générées se lisent comme la couverture, jamais éditées à la main.
- **Domaines officiels** : marquage automatique via le mapping conftest — *tout renommage de fichier de test touche le conftest dans le même geste* (leçon du 19/12).
- **Discipline** : lecture pure par défaut — un test qui écrit ne touche qu'un workset jetable, jamais le Coffre ni les manifestes de terrain ; les recettes SPARQL sont déterministes (rejeu idempotent) ; la conformité SHACL (TBox + seeds) se recette elle-même (test_phase2_abox, test_phase3_shacl_conformance).

### Règles des scripts
#### Règles de nommage
La nature d'un fichier doit se lire depuis l'arborescence, sans l'ouvrir. Un script Python = un ensemble de fonctions groupées par cohérence de maintenabilité ; l'architecture agentique/API/MCP n'ajoute pas de fonctions, elle **expose** celles des scripts (routes REST pour l'appli, tools MCP pour les autres modèles) ; l'orchestrateur coordonne et publie. Marques canoniques :

| Nature                                                   | Marque                | Conformité actuelle                                                   |
| -------------------------------------------------------- | --------------------- | --------------------------------------------------------------------- |
| Orchestrateur                                            | nom de rôle explicite | ✔ mcp_server (GATEWAY d'exposition), soc_engine (ORCHESTRATEUR)       |
| **Agent** (but, propose)                                 | **préfixe `agent_`**  | ✔ agent_tbox_guardian, agent_local_host_abox (renommages Lot A faits) |
| Moteur (déterministe, recette)                           | suffixe `_engine`     | ✔ frugal_engine, mitm_engine, audit_engine, soc_engine, scan_engine   |
| Pont de modèle IA (moule, propositionneur, propose-only)  | suffixe `_bridge`     | ✔ llm_bridge (socle P9)                                               |
| Sas HITL                                                 | suffixe `_gateway`    | ✔ hitm_gateway                                                        |
| Vue générée                                              | suffixe `_views`      | ✔ mermaid_views                                                       |
| Ingestion de source                                      | suffixe `_intake`     | ✔ cti_intake (futur `eol_intake`, renommage arbitré P10)              |
| Accès aux données                                        | suffixe `_volumes`    | ✔ local_volumes                                                       |
| Banc d'essai                                             | suffixe `_simulator`  | ✔ simulator                                                           |

#### Règles de contenu
1) :  **docstring d'en-tête obligatoire** pour tout fichier de `core/` — `"""NATURE — rôle — recette/EXG tracés"""` avec NATURE ∈ `MOTEUR|AGENT|VUE|GATEWAY|INTAKE|SIMULATOR|ORCHESTRATEUR|SSOT` — l'humain sait en une ligne ce qu'il peut demander au fichier, et le builder `04-Scripts/build_modules_registry.py` en génère le registre ;
2) **un fichier = un seul groupe cohérent** au service d'une seule intention ; le test anti-monolithe (dette B8 du backlog P9 : « aucun module de `core` n'importe `phases` ») vaut aussi contrôle du groupement. Le nommage canonique suit la même loi que l'arborescence : le nouveau venu se repère sans documentation.

### Liste des modules générés

**quoi et où ?** `./01-Principes_Spécifications/registry_modules.md`
**comment ?**   `04-Scripts/build_modules_registry.py`   génère la table de vérité **module → nature → rôle → EXG tracées** depuis les docstrings d'en-tête du `core/` : `![[registry_modules]]`

### Exemple de séquence d'orchestration (flux nominal)
la boucle qui transforme les sources externes en connaissance de référence — les autres séquences se replient sur celle-ci.

```mermaid
sequenceDiagram
    autonumber
    participant Src as Sources externes (catalogue curaté)
    participant E1 as E1 · extraction frugale sémantique
    participant A2 as A2 · Gardien ABox
    participant A1 as A1 · Gardien TBox
    participant HITM as HITM · hitm_gateway
    participant DKG as DKG (connaissance de référence)

    Src->>E1: Lecture des données externes (delta à haute densité)
    E1->>A2: Subset frugal (TLP:CLEAR)
    A2->>A2: Confrontation ABox (parc × sources)
    alt écart ontologique détecté
        A2->>A1: Si besoin — proposition d'évolution TBox pour enrichir
        A1->>HITM: Proposition formelle d'enrichissement
    end
    A2->>HITM: Propositions de liens implicites (preuve + confiance)
    HITM->>DKG: Approbation — SEULE écriture validée
```


## 5. Zoom par Assistance
À écrire — chaque zoom ne se rédige que lorsqu'une assistance apporte une partition différente de la partition canonique du § 2 (voir règle d'extension).
Zoom documenté **quand l'assistance se réalise** (règle du chantier 5S ARCHITECTURE). P10 réalise la chaîne de formalisation : voici son algorithmique de similitude, telle que posée et recetée (session 20/12).
### Zoom AA2 — cohérence ABox interne : la chaîne de formalisation des implicites (P10 ✔)

**Pourquoi un zoom** : la partition canonique (superposition → pondération →
bilan NL) ne dit rien du rapprochement entre un littéral du parc et un
record des connaissances externes. Depuis la chaîne LKG (P10), AA2 joue une
partition propre en quatre temps : **signaler → proposer → arbitrer →
primauté du formel** — et y apporte une algorithmique de similitude
explicite, là où le canon n'en a pas.

**Design (articulation, lecture N2)** :
1. **Statut de jointure visible** (LKG_1) : tout finding enrichi porte un champ `linkage` à vocabulaire fermé (`chemin_graphe` |   `implicite_litteral`), amendement rétro-compatible du contrat findings   P9 — l'implicite n'est jamais silencieux ;
2. **Proposition** (LKG_2) : pour tout `implicite_litteral`, le moteur produit une proposition de delta formalisant l'implicite — littéral    source, record matché, TTL candidat (raccord OPT-1  `Asset --exposes--> Service --providedBy--> Composant`), confiance ;
   lecture pure, finding jamais muté ;
3. **Sas** : la proposition transite par `hitm_gateway` (régime HITL) — jamais d'écriture directe ; le rejet est journalisé et n'est pas une perte (proposition rejouable à l'identique) ;
4. **Primauté du formel après approbation** : le finding reste    `implicite_litteral` par nature (le champ décrit la jointure qui l'a produit) ; la primauté se lit au re-audit sur le raccord approuvé.

**Algorithmique (posée et recetée, session 20/12, `core/linkage_formaliser.py` + greffon `llm_bridge.py`)** :
- **Confiance par paliers** (arbitrage 20/12) : `1.0` = égalité stricte littéral source / `productName` du record ; `0.5` = match par mot-clé (tokens alphanumériques ≥ 3 chars, insensible à la casse, tokens du record ⊆ tokens du littéral) ; **aucune proposition en dessous** — pas de score flottant invérifiable, même philosophie que la convention   d'exploitabilité du § 2 ;
- **Homonymie contextuelle** : plusieurs composants candidats sur l'actif → `ambiguite: True`, le contexte différenciateur (actif, hostname, composants avec versions) est embarqué dans la proposition et le  `ttl_candidat` reste vide — jamais de fusion aveugle ;
- **Moulage « (b) bornée » (LLM_1M)** : le candidat TTL est contraint au vocabulaire `dkg:` **déclaré** dans la TBox exposition (extraction SPARQL des `owl:Class` / propriétés ; built-ins W3C tolérés comme infrastructure) ; terme hors TBox → verdict `non_conforme` **sonore** + proposition d'évolution de vocabulaire sur preuve du graphe, journalisée au sas — jamais d'écriture directe, l'humain garant de la TBox (AA1) ;
- **Déterminisme** : propositions rejouables bit-à-bit, échecs nommés (jamais de faux positif muet : le témoin conforme détecte le faux négatif de l'extracteur — leçon n°10 du carnet).

**Régularisation** : les autres assistances de rapprochement (AA3 / `mitm_engine` cosinus → `skos:exactMatch` ; Gardien ABox modèle local v1, P11) ne sont pas zoomées à la clôture P10 — le gabarit ci-dessus s'appliquera à chacune quand sa brique passera PASSED (dette D-5, arbitrée P11).
## 6. État d'avancement et perspectives

Développement AGILE : les fonctionnalités SOC sont décomposées et assignées à des briques de développement dans les phases du projet.
Les briques permettent de créer ou mettre à jour les modules Python du backend (agents, moteurs, ponts…) pour ajouter ou améliorer les fonctions d'assistance. Les dernières phases d'une vague assurent l'intégration des nouvelles briques avec les anciennes, ainsi que le frontend. **Les agents mobilisent des outils issus des briques techniques.**

**Articulation avec le registre des modules** : cette table est la lecture **par assistance** (curation humaine, état par vague) ;
la vue `registry_modules` (§ 4) est la lecture **par implémentation** (générée, EXG tracées).
Les deux se croisent : l'état ✔/🚧/◻ ci-dessous se vérifie dans la vue générée,
la traçabilité EXG se lit uniquement dans la vue générée.
Les huit assistances alimentant chaque agent sont **déclarées au SCENARIO**.

| Agent — son but                                                                                                                 | Outils mobilisés (briques)                                                                                                                                                                                                      |
| ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Assistant SOC / orchestrateur** — auditer la superposition, hiérarchiser, recommander ; porte les huit assistances (SCENARIO) | soc_engine ✔ · simulateur ✔ · **règles de filtrage ✔ (P10-BQ4)** · **métrique d'exploitabilité ✔ (P10-BQ5)** · **atteignabilité/what-if ✔ (P10-BQ6)** · abaque 4 couches ◻ (P11) · playbooks ◻ (P11) · suivi MTTR/dette ◻ (P11B) |
| **Gardien TBox** — superviser l'ingestion des deltas externes, garantir la cohérence de l'ontologie                             | frugal_engine ✔ · intégration EOL ✔ · SHACL/TBox ✔ · hitm_gateway ✔                                                                                                                                                             |
| **Gardien ABox** — détecter les liens implicites du parc, proposer un delta ABox avec preuve                                    | mitm_engine ✔ · embeddings ✔ · llm_bridge ✔ socle · modèle local v1 ◻ (P11+) · hitm_gateway ✔                                                                                                                                   |
| *Agent conformité (V5)*                                                                                                         | hitm_gateway (réutilisé) · SKOS poly-hiérarchies ◻ (P12)                                                                                                                                                                        |
| *Agent surveillance (V6)*                                                                                                       | simulateur ✔ · ingestion logs ◻ (P13)                                                                                                                                                                                           |

**État des outils** :                 ✔ disponible       ·        🚧 en cours      ·      ◻ à développer (vague indiquée).

## 7. Vue condensée pour l'assistant de développement (corpus LLM)

> **Périmètre — à lire avant tout usage.** Cette vue est la nourriture de l'**assistant de développement** (pack de démarrage, voir CARTE_DOCUMENTS) : un condensé de démarrage *hors système*, jamais livré, jamais recetté, sans EXG. Elle ne décrit **pas** l'IA applicative (models/, llm_bridge), qui est une brique du système — voir § 2 pour la distinction « deux assistants, deux terrains ».
> Si générée par le builder, conserver le marqueur GENERATED et ne jamais l'éditer. Si tenue à la main, la mettre à jour dans le même commit que toute évolution de doctrine ou du référentiel des assistances.

```tsv
[CONTEXT: DKG-CyberSec — Architecture & Assistant SOC_1 `(canonique 2026-12-26, D-6 doctrine 02-Donnees v2, 5S-2)`]
- PHASE STATUS (2026-12-26): P11 ACTIVE (technical bricks and arbitrations); P11B PLANNED (SOC_1 integration). P10 PASSED. Documentary brick 5S-2 creates no new EXG.
- TWO LLM ROLES (do not confuse): (1) DEVELOPMENT ASSISTANT — outside the system (reads this corpus for cold start, helps author specs/docs/tests; never shipped, no EXG). (2) APPLICATIVE RUNTIME MODELS — inside the system (models/: embeddings, NER, local LLM via llm_bridge; air-gapped, EXG-traced, propose-only, graceful degradation to fixed templates). This corpus serves the former only.
- MISSIONS vs ASSISTANCES (canonical articulation): the analyst's five missions (Mis1..Mis5) are DECLARED IN SCENARIO ONLY, which maps each mission to its assistance (traceability rule, no orphan assistance). The architecture and this corpus consume the ASSISTANCE referential only: FAMILY A governance (AA1 TBox coherence, AA2 internal ABox coherence, AA3 external ABox coherence & sobriety) and FAMILY B daily SOC loop (AB1 re-assessment of existing, AB2 remediation tracking & verified closure, AB3 what-if impact analysis, AB4 park graph hygiene, AB5 source catalog health, AB6 posture & trend report, AB7 posture assistance — firewall, AB8 posture assistance — OS hardening).
- AI ASSISTANCE (helps, never decides): graph superposition analysis (formal SPARQL pass + implicit keyword/cosine); DISCRETION (AA3): no overly targeted public queries that would leak the private park — wide periodic delta capture, local-only park x sources crossing. Assistance level scales with allocated means (keyword v0 -> NER -> embeddings -> local fine-tuned model); developed IN STAGES per brick/application separation law.
- MEANING CARRIERS: structural meaning lives in graph RELATIONS (TBox axioms, inverseOf — language-neutral, deterministic SPARQL reasoning); lexical meaning is carried by NER/embeddings bridging raw text to concepts, with SKOS as the multilingual pivot (prefLabel/altLabel per language @fr/@en, exactMatch/closeMatch across languages & jargons). International context: single structural graph, per-language SKOS labels; sources mostly English, analyst's language may differ; findings rendered via labels in analyst language. The more multilingual the context, the more weight on standards (verifiable, language-neutral) over models — models bridge text-to-concept, never guard meaning.
- TWO WRITE REGIMES: operator direct write (SHACL-validated graph writes with provenance+timestamp, no HITL loop for human edits — park data incl. filtering rules & hardening postures) vs hitm_gateway sas for ALL agent proposals (TBox enrichment, ABox deltas). Agents never write; the formal SPARQL pass always prevails; LLM is a molded proposer (TTL/SPARQL) with degraded fixed-template mode, 0 token without need.
- EXPOSITION MODELING (P10, OPT-1 arbitrated 2026-12-18): dkg:Service first-class (TBox AMBER); Asset --exposes--> Service --providedBy--> SoftwareComponent (inverseOf runsOn); dkg:FilteringRule + dkg:HardeningPosture = PARK DATA (ABox Interne RED) entered by operator via the direct-write regime through hitm_gateway (SHACL, provenance+timestamp); literal dkg:exposesService = tolerated join floor, progressive deprecation, formal prevails after approval; metric Exploitability(finding, context) = reachable ? x (severity x control factors) with severity = max(CVSS/10, KEV=1.0, EOL=0.7), factors {1.0 absent, 0.5 partial, 0.1 closed, floor 0.1}, no absolute score; reachability = deterministic bool SPARQL path (zone x rule x service). Posture confrontation pattern (AB7/AB8): posture = park data, public benchmarks = catalogued sources, single gate confrontation.py, recommendation only, what-if simulation (AB3).
- DATA DOCTRINE V2 & ABOX VOCABULARY: Source_Gene_Graph (sources des générateurs) -> Coffre/Graph with FOUR TLP zones (AMBER, RED, CLEAR, GREEN; pinned references and arbitrated promotions) + Coffre/Non_Graph (registries) + Configuration_init_terrains (file+version pinning, SHACL fail-fast at mount) -> Workset (gitignored runtime with THREE SSOT subdirectories: AMBER, RED, CLEAR; no GREEN at canon). Non-persisted inferences (delta in memory). Canonical: ABox Interne (TLP:RED, functional terrains fonc_XX; integration manifests int_XX reserved for P11B, none present at canon) vs ABox Externe (TLP:CLEAR). Segmentation axis is provenance+TLP, not business domain. Documentary mark Ref_ reserved for the TLP:AMBER reference ontology; pseudo-terrain Ref remains the SSOT term.
- CORE (03-Application/core/): config.py (SSOT Pydantic V2), hitm_gateway (sas module in core/: audit trail, idempotent merge; no governance logic in routes), frugal_engine, agent_tbox_guardian, mitm_engine (cosinus -> skos:exactMatch), simulator (personas Foyer->ETI, green abacuses), soc_engine, eol_engine (EOL source ingestion, PASSED, frozen findings contract), scan_engine + agent_local_host_abox (real non-intrusive host scan, TLP:RED, .private/), audit_engine (NL SOC audit + TBox guardian vocabulary control), ABox Guardian agent (planned: keyword v0 -> local model v1, HITL-validated delta, provenance+confidence), llm_bridge (socle livré P9 — moulage P10), playbook generator (planned). Module nature/role/EXG truth lives in the GENERATED registry (registry_modules.md — never edit by hand).
- CANONICAL VOCABULARY: SOURCE = data reference (no goal, no behaviour). ENGINE/module = deterministic reusable tool with a recipe ("a goal makes an agent, a recipe makes an engine"). AGENT = specialized assistant with a GOAL, uses shared engines via MCP, proposes — never decides/writes. ORCHESTRATOR = the SOC Assistant itself (soc_engine + mcp_server), does not decide — the human arbitrates. Adding an agent = adding an MCP client combining existing tools, core untouched. ASSISTANCE (AA*/AB*) = declared in SCENARIO, entry point of the architecture.
- AI LAYER (models/): fetch_models.py, cached embeddings (sentence-transformers), NER (GLiNER); local LLM runtime for llm_bridge (planned, RAM footprint in abacus layer 3). Local AI is frugal BY CONTRACT: measured before integration, never suffered.
- ACCESS LAYER (no business logic): FastAPI (api_backend + per-phase routes) + MCP server (new agent = new MCP client) + operator frontend (static/, tri-pane TLP dashboard + NL bilan) + pytest Test/ (EXG traceability, NonReg).
```