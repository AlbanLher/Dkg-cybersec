# Doctrine des répertoires de données `02-Donnees/`

**Statut : pack de rédaction, à valider avant tout geste.** Aucun fichier du repo n'est modifié. Ce pack documente l'existant tel quel (pas de refactoring des chemins), conformément aux arbitrages du 21/12 : rédaction d'abord, geste ensuite ; SSOT de référence `core/config.py`.

## 1. Objet

Le README §6 dit aujourd'hui seulement « Consulter les données dans `02-Donnees/` » et « Placez vos données dans `02-Donnees/Input_Phases/` ». La sémantique des zones (qui vit, qui est figé, qui écrit, qui se reset) n'est documentée nulle part en un seul endroit. Ce pack pose cette doctrine.

## 2. Rappel des sources (SSOT, rien d'inventé)

- `config.py` : `Master_Transversal` (TLP_AMBER_Socle_TBox, TLP_RED_Instances_ABox, TLP_CLEAR_Instances_ABox, TLP_RED_Infered_Graph, TLP_GREEN_API_Gateway) ; `Input_Phases/PhaseX` (JSON + `seed/`) ; `Workset_P8` avec le commentaire : « Workset vivant relogé hors snapshots (doctrine 24/11) : runtime, gitignoré, jamais figé » ; `Registres/` ; `.private/` (TLP:RED non versionné).
- Doctrine TO_seeds (P9 Seq6, P10 Seq1) : les seeds sont des terrains de recette figés, en lecture seule. Le terrain so2 v0 « reste intact » ; le terrain P10 est un enrichi v1 séparé.
- Doctrine du 24/11 : plus de `snapshot_phase` ; le versionnement est porté par Git.

## 3. Doctrine clarifiée : trois zones, deux circuits, une remontée

### 3.0 L'histoire en une page (première lecture)

Au jour 0 du projet, `Master_Transversal/` est presque vide. Chaque phase apporte sa matière brute figée dans `Input_Phases/PhaseX/` (feed CTI JSON, scan d'hôtes, environnement résidentiel...) ; le script de la phase transforme cette matière en triplets RDF et fusionne l'écart constaté dans le Master. Le Master est donc **le produit accumulé du pipeline**, pas un référentiel reçu tout constitué.

À l'exécution, l'application ne lit jamais les Input_Phases : elle lit le Master (graphes de lecture `TLP_*_READ_GRAPH`, SSOT §5). Master = référence de lecture, mais cette référence est le **résultat** du circuit d'écriture, elle n'existe pas avant lui.

En une image : Input_Phases = matières premières congelées ; scripts = machines de production ; Master = entrepôt de produits finis (fusion d'écarts uniquement). Workset = l'atelier d'entraînement qui se remet à zéro sur le seed à chaque lancement.

Un rejeu de script sans changement d'entrée constate un écart nul : le Master reste strictement inchangé (fusion idempotente, module `hitm_gateway`, « idempotent merge » ARCHITECTURE §4).

### 3.0.bis Genèse du seed vs règle opératoire (le figeage)

Le seed P8 a été **constitué une fois** à partir de la TBox de référence du Master et des terrains d'instances (genèse). La règle opératoire depuis est le **figeage** (doctrine TO_seeds) : le workset se réinitialise sur le seed, jamais sur le Master vivant. Le Master continue d'évoluer (promotions arbitrées, deltas) ; le seed, lui, ne bouge plus. C'est ce figeage qui garantit le rejeu témoin à delta nul et le déterminisme des tests : si le workset se resetait sur « Master + entrées », la recette dériverait à chaque évolution du Master.

La seule voie de resynchronisation seed → Master est la **promotion arbitrée GO/NO-GO** (ex. arbitrage n°5 de la clôture P10 : TBox exposition). Nuance : la TBox du seed est une copie de la TBox Master *au moment du figeage*, pas un lien vivant vers elle.

Chronologie : **T0** (une fois, passé) constitution du seed depuis le Master ; **T1** (chaque lancement, et à la demande via la route `/reset`) copie seed → workset, le Master n'est pas dans la boucle ; **T2** (arbitré) promotion seed prouvé → Master. Fusionner T0 et T1 (« le Master sert de seed et est recopié dans le workset ») est l'inversion à éviter : le Master a servi à fabriquer le seed, il ne sert pas au reset.

Vue par le sélecteur de terrain (porte d'entrée IHM) : à l'ouverture, le démonstrateur propose les terrains ; ils partagent une TBox de départ commune (`DKG_TBox_DemoRef.ttl` + RBox + SHACL) et ont chacun une ABox de départ (`DKG_ABox_Residential.ttl` foyer, `DKG_ABox_Master.ttl` hôte, terrains so2 en P9/P10). Ces fichiers de départ sont le **seed de terrain** (Input_Phases/seed, figé), pas le Master_Transversal. Le bouton RESET recopie le seed dans le workset ; seule la copie workset évolue. Étymologie : « Transversal » = les graphes traversent les phases (P3, P4, P6, P7, P8...), pas « transversal aux terrains » ; le seed est né du Master (version de référence calibrée démo, suffixe `DemoRef`), donc « le Master a fabriqué le seed », jamais « le Master est un seed ».

Le recouvrement Master/seed est voulu (photographie, T0) : deux objets au cycle de vie opposé (vivants consolidés / photographie figée) se distinguent par **qui peut les modifier et quand**, pas par leur contenu. Analogie : tag Git (figé) vs branche (vivante). Le recouvrement initial devient divergence gouvernée : autorité par contexte (en recette le seed fait foi, au runtime du socle le Master fait foi), canal unique de resynchronisation = promotion arbitrée GO/NO-GO. Éliminer le recouvrement casserait soit le déterminisme (recette qui dérive avec le Master), soit l'autorité.

Preuve de code (21/12) : `api/routes_phase8.py` (`ensure_workset_initialized` de `hitm_gateway`, route `/reset` → `reset_demo`) ; test `test_phase8_demonstrateur.py` (RES_1) : « les seeds sont dupliqués en tmp », duplication de `SEED_TBOX_DEMO_PATH`/`SEED_RULES_DEMO_PATH` vers le workset. Aucune lecture du Master dans le reset.

Modèle de lecture proposé (Alban, 21/12) : séparation `input_source_Master` (entrées du circuit socle : feed CTI, scans...) vs `input_sources_autres` (seeds de terrain, fonds de recette). Reformulation pertinente de l'existant, mais réorganisation de répertoires = refactoring SSOT : rejoint la dette D-6, arbitrage P11.

### 3.0.quinquiens Remise en sens des noms (dette D-6, arbitrage P11)

Constat (Alban, 21/12) : des noms ont perdu leur capacité à porter du sens.

- `Master_Transversal` : « Transversal » ne se décode plus (intention d'origine « traverse les phases » ; lecture spontanée erronée « transversal aux terrains »). Sens actuel : stock consolidé **commun à toutes les phases**, ni par phase ni par terrain. `Master` garde son sens (opposition master référencé / workset copie de travail, comme en Git).
- `Input_Phases/Phase8_Compliance` : double dérive ; « Phase8 » alors que P9/P10 y posent aussi seeds et fonds ; « Compliance » alors que la conformité RGPD n'y est plus que marginale : devenu de fait le garde-meuble des terrains de recette.

Définition actuelle de `Master_Transversal` (SSOT) : stock des graphes vivants consolidés, TLP-segmenté (AMBER TBox, RED ABox, CLEAR CTI/EOL, RED inféré, GREEN passerelle). Trois fonctions : source de lecture unique de l'application (graphes `TLP_*_READ_GRAPH`), avaloir des écritures arbitrées (deltas idempotents, promotions GO/NO-GO), mémoire pérenne versionnée Git.

Candidats de renommage (tous les chemins passant par le SSOT `config.py`, GOU_5, le coût est mécanique : constantes + consommateurs + tests + dry-run témoin) :

| Actuel | Candidat | Sens porté |
| --- | --- | --- |
| `Master_Transversal` | `Master_Graphes` ou `Master_InterPhases` | stock consolidé, sans le faux « transversal terrains » |
| `Input_Phases/Phase8_Compliance` | `Input_Terrains_Recette` | terrains et fonds figés, indépendamment de la phase d'origine |
| `Input_Phases` (autres) | inchangé | entrées figées par phase, lisibles pour le socle |

Hors périmètre du geste documentaire : arbitrage P11, versé à la dette D-6 (« remise en sens des répertoires de données », avec le regroupement des sources externes et la séparation input_source_Master / input_sources_autres).

### 3.0.sexies Abrogation du rôle de versionnage de « Phase » dans les données (accord 21/12, dette D-6)

Détricottage historique : `Input_Phases/PhaseX` portait trois rôles ; (1) **versionnage du rejeu par phase** (snapshot) : rôle mort depuis l'abrogation du 25/11 (ARCHITECTURE l.243 : « le rejeu des phases se fait par tags git » ; checkout du tag `phaseX-vN` = jeu complet de la version, données comprises) ; (2) regroupement par nature ; (3) traçabilité de provenance (spec, EXG).

Accord (Alban/Vibe, 21/12) : la phase n'a plus à être le principe de versionnage ni le critère de tri des jeux de données ; les noms `PhaseX_...` (et le suffixe de `Workset_P8`) sont des vestiges de l'ère snapshot. La phase **descend au rang de métadonnée** (docstrings SSOT, specs, EXG) : elle reste indispensable comme traçabilité de provenance, mais quitte les noms de répertoires ; le tri des données se fait **par nature, pas par origine temporelle**.

Structure cible candidate (arbitrage P11, refactoring SSOT complet en un seul geste avec dry-run témoin : constantes, consommateurs, tests, références documentaires) :

```
02-Donnees/
  Master_Graphes/        ex-Master_Transversal : vivants consolidés inter-phases
  Input_Socle/           entrées du circuit socle (CTI, scans, payloads) - ex Phase3/4/6/7
  Terrains_Recette/      seeds et fonds figés - ex Phase8/9/10 seeds
  Registres/             dont le registre des sources externes par domaine
  Workset/               ex-Workset_P8, sans suffixe de phase
```

### 3.0.septies Les situations consommatrices de données (cadrage P11)

Cinq situations, dont trois posées par Alban (21/12) et deux déclinaisons :

| # | Situation | Objectif | Données |
| --- | --- | --- | --- |
| 1 | Initialisation application (terrains) | Illustrer les fonctionnalités d'assistance | Seeds des terrains copiés dans le workset |
| 2 | Recette backend | Prouver les contrats des briques | Terrains de recette figés, fonds dédiés, écritures en espace temporaire |
| 3 | Jeux de tests pytest | Vérifier le comportement (plancher) | Contenu minimal synthétique en dur dans les fixtures, dupliqué en tmp_path |
| 4 | CI (GitHub Actions) | Plancher sur environnement vierge | Clone propre : workset gitignoré et .private absents ; tests tolérants, amorçage testé |
| 5 | Benchmarks et simulateur (P11) | Mesurer charge, RAM, Green (D-4, W3C vs Oxigraph) | Volumes synthétiques générés (personas Foyer→ETI), sorties workset/simulation, jetables |

Écartées : formation contributeur (= situation 1), rejeu historique (= tag Git), archives (abrogées).

**Communs (cinq, partout)** : adressage SSOT unique (GOU_5) ; matière première en amont = photographies du Master ou Master ; garanties formelles (TLP, SHACL, W3C) ; isolement strict (aucune écriture dans les vivants ni les seeds) ; déterminisme du rejeu.

**Différences (quatre axes)** : fidélité (réalisme / contrat / minimal / tolérance aux absents / volumétrique), taille (modérée / bornée / minuscule / minuscule / grande), écriture (workset / temporaire / tmp_path + monkeypatch / tmp_path / workset-simulation jetable), cycle (reset à la demande / rejeu par tag / régénéré à chaque run / à chaque push / par mesure).

Conséquence pour la cible D-6 : `Terrains_Recette` sert les situations 1 et 2 uniquement ; les tests portent leurs propres fixtures minimales (rapidité, indépendance) ; les benchmarks génèrent leurs volumes. Le magasin de terrains n'est pas « les données pour tout le monde » : chaque situation a sa règle d'approvisionnement. À inscrire au cadrage P11 : test d'amorçage sur clone vierge (situation 4), briques benchmark/simulateur (situation 5).

**Structure des terrains (ratifiée 21/12)** : partie **commune** = la TBox (RBox + SHACL), socle partagé par tous les terrains et toutes les consommations (app, recette, tests) ; partie **spécifique** = l'ABox par terrain (foyer, hôte, so2). Reset : oui dans l'app (workset, `/reset`) ; en backend, terrains en lecture pure, le figeage tient le rôle du reset. **La partie commune est partagée au-delà de l'app** (preuve test P10 : TBox = DemoRef P8 + Exposition P10 ; terrains so2 et foyer dans les mêmes tests ; route `/audit` mode so2 côté app) : mêmes fonds, consommations différentes, frontière app/backend saine. Versionnement des terrains : **additif** (so2_terrain_v0 INTACT + so2_exposition_v1 enrichi), jamais de mutation d'une version figée. Garde-fou : la partie commune n'évolue que par promotion arbitrée (GO/NO-GO), sinon les terrains cessent d'être chargeables partout.

**Anatomie d'une requête `/audit` (vérifié sur pièces 21/12)** : le backend n'a pas de graphe persistant connecté ; il réassemble le graphe **en mémoire à chaque requête** à partir de quatre sources : TBox du **workset** (copie évolutive avec fusions HITL), ABox du terrain **relue depuis le seed** via le champ `mode` du payload (équivalent programmatique du sélecteur IHM : `foyer` défaut, `hote`, `so2`, `scan`), tampon CTI du **workset**, volume EOL du **Master CLEAR** (lecture pure, chaîne vide si absent). Conséquence doctrinale : **le terrain ABox ne transite jamais par le workset** ; le workset est la copie de travail de ce qui évolue (TBox arbitrée, CTI sélectionnée), pas de ce qui se rejoue (terrains, EOL). Exception : `mode=scan` lit dans `.private/` (TLP:RED, poste réel, observation durable jamais purgée par le reset). Recette backend par curl = même porte que l'IHM : `POST /api/phase8/audit {"mode": "so2"}` (test EXG-LKG_1).

**Mode = substitution de terrain, pas complément (clarifié 21/12)** : le mode remplace le parc entier (foyer = seed Foyer seul, so2 = seeds so2 seuls, scan = `.private`), il n'existe **pas d'ABox interne de référence** dans le démonstrateur ; la seule partie commune est la TBox, chaque terrain est autosuffisant (ses propres actifs, logiciels, vulnérabilités). Le vrai complément est **interne à la famille so2** : `so2_exposition_v1` complète `so2_terrain_v0` (mêmes URIs), pas le Residential. « Fusion » = **union RDF en mémoire** par rdflib (parse des deux fichiers dans le même Graph, l.65-82 de local_volumes) : fichiers sur disque intacts (v0 INTACT), règles exécutées sur l'union, autres terrains inchangés. C'est le versionnement additif en acte : v0 figé, v1 enrichissement, l'union est une vue, jamais un fichier.

**Configuration des modes (constat 21/12, corrigé le même jour)** : l'aiguillage mode → fichiers vit aujourd'hui **dans le code** (`_load_abox_by_mode`, chaîne if/elif pointant les constantes SSOT). Le mode sélectionne **l'ABox du terrain**, entité logique matérialisée par **une liste ordonnée de fichiers, pas nécessairement un singleton** : 1 fichier pour `foyer`/`hote`/`scan`, **2 fichiers pour `so2`** (`so2_terrain_v0.ttl` + `so2_exposition_v1.ttl`, union rdflib en mémoire, câblage LKG_1, local_volumes.py l.57-73). TBox, CTI et EOL restent fixes quel que soit le mode. C'est précisément parce qu'un terrain est une liste de fichiers que le manifeste déclaratif ci-dessous est le bon outil : chaque mode y déclare sa liste (`"abox": [v0, v1]`). Candidat P11 (versé à D-6) : **manifeste déclaratif des terrains** (JSON validé Pydantic) énumérant, par mode, l'ensemble des fichiers à assembler ; le manifeste référence des symboles SSOT (jamais de chemins en dur), ajout d'un terrain = changement de données sans code, cohérent avec l'exigence « application soumise à des données nouvelles » (§7.6). Arbitrage : aiguillage code (explicite, typé) vs manifeste (extensible) ; les deux respectent le SSOT.

### 3.0.noviens Marquage TLP des résidences de graphes (principe ratifié 21/12)

Tout fichier `DKG_*` s'inscrit dans un répertoire à marquage TLP : Master (5 zones `TLP_*`), seeds P8/P10 (3 zones), workset (3 zones). Le marquage n'est pas décoratif : il pilote l'empilement des graphes de lecture (`TLP_CLEAR_READ_GRAPH` ⊂ `TLP_AMBER_READ_GRAPH` ⊂ `TLP_RED_READ_GRAPH`). Triptyque de nommage : le préfixe `DKG_` dit la **nature**, la zone TLP dit la **sensibilité**, la résidence dit le **cycle de vie**.

Exception apparente : `.private/` héberge des `DKG_*` sans marquage `TLP_` dans le nom, mais est **RED par nature** (sécurisé, non versionné) : marquage implicite, à documenter comme tel.

Réciproque fausse à ce jour : du contenu de graphe vit hors marquage TLP (`so2_terrain_v0.ttl` à la racine de `Phase9_Briques_Coeur/seed/`, `eol_fonds_recette.ttl` à la racide de `Phase8_Compliance/`) : fonds et terrains de recette. À ratifier en P11 dans D-6 : généraliser (tout fichier graphe dans une zone TLP) ou codifier l'exception des fonds de recette.

**Constat décisif (Alban, 21/12) : le couplage zone TLP → graphe est une ÉNUMÉRATION SSOT, pas un mécanisme**. La composition des graphes de lecture est faite de listes explicites dans `config.py` (`TLP_RED_READ_GRAPH = TLP_AMBER_READ_GRAPH + [ABOX_MASTER_PATH, ABOX_INFERED_PATH]`). Déposer un `.ttl` dans une zone TLP ne l'intègre à rien tant qu'une constante ne l'énumère pas : les répertoires sont des étiquettes, le code est le mécanisme, les règles de nommage actuelles sont de la documentation. But structurel visé (Alban) : la zone TLP doit permettre d'ajouter un fichier RDF qui **s'intègre mécaniquement** au graphe de son niveau, cumulativement, liens découverts par SPARQL. Arbitrage P11 : (a) composition par scan déterministe des zones TLP (ordre trié, exclusions, dry-run témoin ; les noms deviennent porteurs) ou (b) assumer l'énumération SSOT comme mécanisme (verrouillé, explicite ; noms = lisibilité seule).

**Obsolescence des photographies (Alban, 21/12)** : le seed P8 (`DKG_TBox_DemoRef.ttl`) est obsolète par rapport à la TBox Master AMBER vivante : divergence gouvernée par design (rejeu reproductible), mais elle doit être **visible**. Règle proposée : toute photographie porte la version de sa source (tag Git au figeage), ex. `DKG_TBox_Master_Photo@phase8-v3.ttl`. Resynchronisation uniquement par **re-photographie arbitrée** (P11 si la démo doit refléter la TBox courante), jamais de copie silencieuse.

**`DKG_MITM_Test_Alignment.ttl` (clarifié 21/12)** : corpus d'étalonnage du moteur MITM (`mitm_engine.py`, moteur M3/E2, assistance AA2, pipeline P5 : « rapprochement sémantique cosinus → `skos:exactMatch` », embeddings sentence-transformers locaux, mission « aligner les menaces sur les actifs »). SSOT : `MITM_ALIGNMENT_DEMO_PATH` + seuil `MITM_SIMILARITY_THRESHOLD`. Recette : `test_phase5_mitm.py` (EXG-MITM_01 vectorisation/similarité, MITM_02 seuil de réconciliation, SKOS_01 consolidation taxonomique, SKOS_02 ségrégation TLP, HW_01 performance) + `test_dkg_pipeline.py::test_mitm_engine_indexing`. Statut : matière de démonstration/recette du socle P5, logée dans la zone des vivants AMBER avec le préfixe `DKG_` : logement défendable (s'aligne sur la TBox AMBER, produit du SKOS AMBER) mais nom trompeur (`Test_...` en zone vivante). En cible : vers `Terrains_Recette/Fonds/` avec renommage explicite. Versé au lot D-6. Précision à confirmer sur `mitm_engine.py`/`test_phase5_mitm.py` (pas encore fournis) : contenu exact des paires et valeurs-seuils.

**Règle doctrine : paramètre vs connaissance (clarifié 21/12)** : le seuil MITM n'est PAS dans le TTL — `MITM_SIMILARITY_THRESHOLD` vit dans `config.py` (Pydantic), le TTL ne contient que le corpus d'alignement (la matière). Tri : un **réglage d'ingénierie** (seuil, tolérance) vit en config, jamais en triplet ; un **paramètre mérite le graphe seulement s'il doit être raisonné, gouverné, proposé par un agent et arbitré HITL** (règle métier versionnée avec le graphe). Preuves du bon choix dans le projet : seuil MITM en config ; règle R1 de filtrage P10 en graphe (« donnée du parc, SHACL-validée », test TBX_1) car le droit métier du SOC doit être visible du raisonnement.

**Anomalie relevée (Alban, 21/12) : score de calcul gravé dans le corpus source** : `DKG_MITM_Test_Alignment.ttl` contient des triplets `dkg:alignmentScore "0.6331..."^^xsd:float` : un **résultat du moteur** (cosinus, dépendant de la version du modèle d'embeddings) stocké comme une **donnée sourcée**, à 16 décimales de fragilité (faux silencieusement au premier changement de modèle, indétectable). Règle doctrine qui en découle — le tri des trois lieux : **corpus source TTL** = les entrées de l'alignement (libellés, paires candidates), jamais les scores ; **sorties du moteur** = éphémères (proposition de delta au workset avec preuve : version du modèle, score calculé, audit trail) ; **graphe persistant** = uniquement l'arbitré (`skos:exactMatch` approuvé HITL) + le score **comme attribut de la preuve de la décision**, jamais gravé à l'avance dans le corpus. Témoin de test correct : déterminisme relatif (même entrée + même modèle → même score) et comportement de seuil, pas une valeur absolue. Correction à inscrire au lot D-6 (P11).

### 3.0.octies Taxonomie : dans le graphe / hors graphe (accord 21/12)

Vue depuis le graphe, deux statuts seulement (intégré / hors), format courant : Turtle (.ttl) pour les contenus de graphe, JSON pour le reste. Deux raffinements :

1. **Le critère n'est pas l'extension, c'est la porte** : « dans le graphe » = a franchi la validation SHACL et vit dans un graphe consolidé (Master ou workset). Le feed JSON devient graphe après script + fusion ; inversement un .ttl peut rester hors graphe vivant (seeds = photographies, fonds de recette). Le .ttl est un indicateur du statut, pas sa définition.
2. **La catégorie « autre » se scinde** : matière d'entrée (vocation : devenir graphe via scripts + SHACL) vs métadonnées système (registres de preuves, registre de conformité, configs : vocation : ne jamais entrer dans le graphe ; données *sur* le système, pas connaissances *dans* le système).

| Catégorie | Devient graphe ? | Exemples | Statut |
| --- | --- | --- | --- |
| Contenus de graphe | l'est déjà | .ttl des vivants et du workset | connaissance gouvernée W3C |
| Matière d'entrée | oui, via script + SHACL | feeds JSON, scans, payloads | matière première |
| Métadonnées système | jamais | registres, configs, preuves | gouvernance et réglage |
| Documentation | jamais | .md compagnons, specs | lisibilité humaine |

### 3.0.ter Règles de nommage de fait

Convention du préfixe (ratifiée 21/12) : **`DKG_*` = source directe du graphe (contenu RDF conforme aux standards), quelle que soit sa résidence**. On trouve des `DKG_*` aux trois adresses : Master (vivants : `DKG_TBox_Master.ttl`, `DKG_EOL_Source.ttl`...), seed (photographies : `DKG_TBox_DemoRef.ttl`, `DKG_ABox_Master.ttl`...) et workset (runtime : `DKG_TBox_Working.ttl`, `DKG_Rules_Working.ttl`). Le préfixe dit la **nature** (graphe), la résidence dit le **cycle de vie** (vivant / photographie / copie de travail) : deux informations orthogonales.

**Sans préfixe `DKG_` aujourd'hui** : les terrains (`so2_terrain_v0.ttl`, `so2_exposition_v1.ttl`) et fonds (`eol_fonds_recette.ttl`). **Règle ratifiée (Alban, 21/12)** : l'extension `.ttl` dit le **format** (Turtle) uniquement ; le préfixe `DKG_` dit l'**appartenance** (constituant de notre graphe : conforme TBox, franchit notre porte SHACL). Un `.ttl` issu d'un autre graphe, non validé contre notre TBox, n'est pas un constituant. Conséquence : `so2_terrain_v0.ttl`, `so2_exposition_v1.ttl` et `eol_fonds_recette.ttl` sont validés par nos shapes SHACL en recette, donc **sont des constituants** et devraient porter le préfixe : c'est un écart à la règle, pas une exception à codifier.

Ratification proposée (P11, D-6) : **format** = extension `.ttl` ; **appartenance** = préfixe `DKG_` (constituant validé TBox/SHACL) ; **identité du terrain** = jeton dans le nom. Candidats : `DKG_ABox_So2_Terrain_v0.ttl`, `DKG_ABox_So2_Exposition_v1.ttl`, `DKG_ABox_EOL_Fonds_Recette.ttl` (restauration de la règle sur les écarts constatés). Renommages de fichiers = constantes SSOT + consommateurs + tests, un seul geste avec dry-run témoin.

### 3.0.quater Sources externes : « compliance » et dispersion actuelle

« Compliance » vient de la Phase 8 « Compliance » : conformité **réglementaire** (RGPD, vocabulaire W3C DPV, `compliance_steward_agent.py`) de chaque source externe candidate à l'ingestion, avant que le Gardien TBox ne l'ingère. Le registre enregistre l'état de conformité par source (marquage TLP, usage autorisé, preuve), pas la conformité du format.

L'information « sources externes » est aujourd'hui dispersée en quatre endroits :

| Fichier | Rôle | Emplacement |
| --- | --- | --- |
| `external_sources_catalog.json` | Catalogue descriptif (volumétrie par descripteur) | `Input_Phases/Phase7_Residential_Box/` |
| `external_sources_config.json` | Configuration d'ingestion | `Input_Phases/Phase7_Residential_Box/` |
| `external_sources_compliance_registry.json` | État de conformité réglementaire | `Registres/` |
| `eol_fonds_recette.ttl` / `DKG_EOL_Source.ttl` | Fonds EOL de recette / volume EOL vivant | `Input_Phases/Phase8_Compliance/` / Master CLEAR |

Proposition (Alban, 21/12) : un répertoire « registre des sources externes » avec un fichier par domaine (CTI, EOL...). Refactoring SSOT avec impact consommateurs (`frugal_engine`, `agent_tbox_guardian`, `eol_engine`, tests) : hors périmètre du geste documentaire, **candidat arbitrage P11** (dette D-6 proposée).

### Les zones de `02-Donnees/`

1. **`Master_Transversal/` : les vivants consolidés.** Stock inter-phases (transversal, aucun périmètre par phase), segmenté TLP. Écrit uniquement par deltas idempotants issus de gestes arbitrés. Jamais réinitialisé, jamais écrit directement par l'application ni par le LLM.
2. **`Input_Phases/PhaseX.../` : les entrées figées de recette.** Contient à la fois les entrées non-TTL (JSON : feed NVD/CAPEC, configs et catalogue de sources externes, payloads API, env résidentielle) et les terrains TTL (`seed/`, lecture seule, doctrine TO_seeds). Versionné Git, jamais écrit par l'application.
3. **`Workset_P8/` : le runtime.** Le seul espace écrit par l'application (démonstrateur, simulateur, tampon delta, rapports). Gitignoré, jamais figé, se réinitialise sur le seed à chaque lancement.

Annexes : **`Registres/`** (registre de conformité des sources externes) et **`.private/`** (TLP:RED sécurisés, non versionnés).

### Les deux circuits

```mermaid
flowchart LR
  subgraph recette["Circuit recette (P8 et suivantes)"]
    seed["Input_Phases/PhaseX/seed<br/>terrain figé, lecture seule"] -->|reset à chaque lancement| workset["Workset_P8<br/>runtime, gitignoré, seul espace écrit"]
  end
  subgraph socle["Circuit socle (P1 a P7)"]
    inputs["Input_Phases/PhaseX<br/>JSON et TTL figés"] -->|scripts de phase, deltas idempotents| master["Master_Transversal<br/>vivants consolidés, inter-phases"]
  end
  seed -->|promotion arbitee GO/NO-GO| master
```

**Remontée :** le contenu d'un seed prouvé entre au Master uniquement par promotion arbitrée explicite (GO/NO-GO), jamais automatiquement, jamais dans l'autre sens : on ne régénère pas un seed depuis le Master.

### Règles opérationnelles (une par zone)

| Zone | Vit ? | Écrit par | Versionné | Reset |
| --- | --- | --- | --- | --- |
| Master_Transversal | Oui (deltas) | Gestes arbitrés uniquement | Git | Jamais |
| Input_Phases (JSON + seed) | Non (figé) | Personne après figeage | Git | Jamais |
| Workset_P8 | Oui (runtime) | Application seule | Non (gitignoré) | Sur le seed, à chaque lancement |
| Registres | Oui | Gestes de conformité | Git | Jamais |
| .private | Oui | Gestes sécurisés | Non | Jamais |

## 4. Texte exact à poser dans README.md

Insertion en tête du §6 « Pour installer et/ou utiliser le démonstrateur en local », juste après le titre de section, avant « Manipuler le demonstrateur ». Un seul ajout, aucun autre changement dans le README.

```markdown
### Cartographie de `02-Donnees/`

Le dossier `02-Donnees/` obéit à une doctrine stricte de séparation des zones :

1. **`Master_Transversal/` : les graphes vivants consolidés.** Stock transversal (partagé entre toutes les phases), segmenté par niveau TLP (AMBER TBox, RED ABox, CLEAR ABox externe, RED graphe inféré, GREEN passerelle API). Il n'est jamais écrit directement : il évolue uniquement par deltas idempotants issus de gestes arbitrés, et n'est jamais réinitialisé.
2. **`Input_Phases/PhaseX/` : les entrées figées de recette.** Données d'entrée de chaque phase, en lecture seule : flux JSON (feeds CTI, configurations de sources externes, payloads API) et terrains TTL de recette (`seed/`, doctrine TO_seeds). Ces terrains sont figés une fois pour toutes : jamais régénérés depuis les vivants, jamais modifiés par l'application.
3. **`Workset_P8/` : l'espace de travail runtime.** Le seul répertoire écrit par l'application (démonstrateur, simulateur, tampon de deltas, rapports d'audit). Non versionné (gitignoré), il se réinitialise sur le seed à chaque lancement.

Le flux de données suit deux circuits :

- **Circuit socle (P1 à P7) :** les entrées figées alimentent les scripts de phase, qui consolident les vivants du Master par deltas idempotents.
- **Circuit recette (P8 et suivantes) :** le workset se réinitialise sur le seed figé ; les manipulations de l'application ne touchent que le workset.

Le contenu d'un seed ne rejoint le Master que par une promotion explicitement arbitrée (GO/NO-GO), jamais automatiquement. Le versionnement des zones Git est assuré par l'historique du dépôt : il n'existe plus de snapshots de phase.
```

## 5. Note de carnet associée (leçon, à reporter au carnet §7 au moment du geste)

> Doctrine des répertoires clarifiée le 21/12 (doc de l'existant, pas de refactoring) : Master_Transversal = vivants consolidés inter-phases (deltas idempotents arbitrés) ; Input_Phases = entrées figées de recette, JSON et seeds TTL confondus (TO_seeds) ; Workset = runtime gitignoré, seul espace écrit, reset sur le seed. Deux circuits (socle, recette) et une remontée unique : seed prouvé -> Master par promotion arbitrée GO/NO-GO. Le versionnement est porté par Git depuis la doctrine du 24/11 (plus de snapshot_phase). Trois inversions corrigées par rapport à la formulation initiale : le Master n'est pas par phase, la flèche ne va pas du Master vers les seeds, et Input_Phases contient aussi du TTL. Règles de nommage de fait ajoutées (DKG_ = graphe Master, nom de terrain = seed) ; dispersion de l'information « sources externes » en quatre endroits constatée, regroupement proposé en arbitrage P11 (dette D-6).

## 6. Après validation : le geste

- Le geste documentaire ne s'exécute **qu'après la clôture P10** (pack de clôture v2 d'abord, ses 3 fichiers et ses attendus ne changent pas), en ouverture de P11.
- Geste proposé : un commit documentaire pur, 1 fichier (README.md), note de carnet à inscrire dans le carnet réel au moment du geste.
- Attendus inchangés : dry-run 0/0/0, plancher 172 passed, ancrage 77/125, 175 ancres, 33 auto.
- Tout écart : STOP, diagnostic sur pièces.

## 7. Arborescence cible proposée pour `02-Donnees/` (proposition, arbitrage P11, dette D-6)

**Statut : proposition à arbitrer au cadrage P11.** Aucun renommage exécuté. Tous les chemins passant par le SSOT `config.py` (GOU_5), la migration est mécanique : constantes + consommateurs + tests + dry-run témoin, un seul geste. Principe directeur : le nom d'un répertoire porte la **fonction**, le nom d'un fichier porte la **nature et l'objet**, la phase reste **métadonnée** (specs, EXG, docstrings).

### 7.1 L'arborescence

```
02-Donnees/
├── Master_Graphes/                        # Les vivants consolidés (aucun reset, écriture arbitrée seule)
│   ├── TLP_AMBER_TBox/                    # Ontologie de référence : axiomes, règles, shapes, SKOS
│   │   ├── DKG_TBox_Master.ttl
│   │   ├── DKG_Rules_Master.ttl
│   │   ├── DKG_SHACL_Master.ttl
│   │   └── DKG_SKOS_Master.ttl
│   ├── TLP_RED_ABox_Int/                  # Instances sensibles du parc réel (ABox interne)
│   │   ├── DKG_ABox-Int_Parc.ttl          # ex DKG_ABox_Master.ttl
│   │   ├── DKG_ABox-Int_Residential.ttl
│   │   └── DKG_ABox-Int_HostScan.ttl
│   ├── TLP_CLEAR_ABox_Ext/                # Connaissances publiques ingérées (ABox externe)
│   │   ├── DKG_ABox-Ext_CTI.ttl           # ex DKG_ABox_CTI_Externe.ttl
│   │   ├── DKG_ABox-Ext_CTI_U.ttl         # ex DKG_ABox_CTI_U_Externe.ttl
│   │   └── DKG_ABox-Ext_EOL_Source.ttl    # ex DKG_EOL_Source.ttl
│   ├── TLP_RED_Graphe_Inferé/             # RÉGIME À ARBITRER (V4, canon §2 l.239) : persisté aujourd'hui (pipeline P5, lu par la gateway RED) ; candidat target : inférence LIVE à la lecture, non persistée (réduction du risque, seule la donnée CLEAR frugale persistée). Si l'arbitrage retient le live, la zone disparaît du Master.
│   │   └── DKG_ABox-Int_Inferé.ttl        # (si le régime persisté est retenu)
│   └── TLP_GREEN_Passerelle_API/          # Preuves d'exécution de la passerelle
│       ├── api_gateway_audit.log
│       └── execution_results.json
│
├── Terrains_Recette/                      # Photographies figées, lecture seule, resettables
│   ├── TLP_AMBER_TBox/                    # Partie commune à tous les terrains (photographies : nom de la source + _Photo)
│   │   ├── DKG_TBox_Master_Photo.ttl      # ex DKG_TBox_DemoRef.ttl : photographie de DKG_TBox_Master.ttl
│   │   ├── DKG_Rules_Master_Photo.ttl     # ex DKG_Rules_DemoRef.ttl
│   │   ├── DKG_SHACL_Master_Photo.ttl     # ex DKG_SHACL_DemoRef.ttl
│   │   ├── DKG_TBox_Exposition.ttl        # extension exposition (pas une photo : création P10, promotion arbitrée n°5)
│   │   └── DKG_SHACL_Exposition.ttl
│   ├── TLP_RED_ABox_Int/                 # Partie spécifique : un sous-répertoire par terrain
│   │   ├── So1/                           # Terrain So1 (libellé « Foyer » : voir lexique)
│   │   │   └── DKG_ABox-Int_Residential_Photo.ttl   # ex DKG_ABox_Residential.ttl (seed) : photo du Residential du Master
│   │   ├── So2/
│   │   │   ├── DKG_ABox-Int_So2_Terrain_v0.ttl     # ex so2_terrain_v0.ttl (INTACT) : parc fictif, PAS une photo (rien à photographier)
│   │   │   └── DKG_ABox-Int_So2_Exposition_v1.ttl  # ex so2_exposition_v1.ttl
│   │   └── So3/                           # À confirmer : So3 = Hôte
│   │       └── DKG_ABox-Int_So3.ttl       # ex DKG_ABox_Master.ttl (seed)
│   └── Fonds/                             # Fonds de recette hors terrains applicatifs
│       ├── DKG_ABox-Ext_EOL_Fonds_Recette.ttl   # ex eol_fonds_recette.ttl
│       └── DKG_ABox-Ext_Compliance_Standards.ttl
│
├── Entrees_Socle/                          # Matière d'entrée du circuit socle (vocation : devenir graphe)
│   ├── CTI/                               # ex Phase3_CTI + Phase4_CTI
│   │   └── feed_nvd_capec.json            # ex external_nvd_capec_feed.json
│   ├── Passerelle_API/                    # ex Phase6_API_Gateway
│   │   └── payloads_requetes.json
│   └── Parc_Residentiel/                  # ex Phase7_Residential_Box
│       ├── env_famille_residentielle.json
│       └── scan_hote.json
│
├── Entrees_Application/                   # Entrées figées non-graphe de l'application (resettables, copiées au workset)
│   └── Sources_Externes/                  # Registre SOC des sources externes fiables (voir §7.6)
│       ├── catalogue_sources_externes.json
│       ├── config_ingestion_cti.json
│       ├── config_ingestion_eol.json
│       └── conformite_sources_externes.json   # État INITIAL ; l'état courant vit dans le workset
│
└── Workset/                               # ex Workset_P8 : runtime gitigné, reset sur Terrains_Recette
    ├── TLP_AMBER_TBox/
    │   ├── DKG_TBox_Working.ttl
    │   └── DKG_Rules_Working.ttl
    ├── TLP_RED_ABox_Int/
    ├── TLP_CLEAR_ABox_Ext/
    │   └── tampon_cti_selectionne.ttl
    ├── etat_conformite_sources.json      # État courant (si app-écrit, à vérifier P11)
    ├── tampon_delta_frugal.ttl
    └── simulation/                        # Sortie benchmarks et simulateur (jetable)
```

`.private/` (hors `02-Donnees/`, TLP:RED implicite, non versionné) : inchangé.

### 7.2 Correspondances principales (ancien → cible)

| Ancien | Cible | Raison |
| --- | --- | --- |
| `Master_Transversal/` | `Master_Graphes/` | « Transversal » illisible ; le nom dit le contenu |
| `TLP_RED_Instances_ABox/` | `TLP_RED_ABox_Int/` | « Instances » redondant avec ABox ; Int/Ext dit l'axe (parc interne vs connaissances publiques) |
| `Input_Phases/Phase8_Compliance/seed/` | `Terrains_Recette/` | la phase n'est plus le critère de tri ; le nom dit la fonction |
| `seed/DKG_ABox_Master.ttl` | `Terrains_Recette/TLP_RED_ABox_Int/So3/DKG_ABox-Int_So3.ttl` | supprime la collision de sens avec le vrai Master |
| `so2_exposition_v1.ttl` | `DKG_ABox-Int_So2_Exposition_v1.ttl` | restaure la règle du préfixe DKG_ (constituant SHACL-validé) |
| `eol_fonds_recette.ttl` | `Fonds/DKG_ABox-Ext_EOL_Fonds_Recette.ttl` | idem + regroupement des fonds |
| `Input_Phases/Phase3..7` (JSON) | `Entrees_Socle/{CTI,Passerelle_API,Parc_Residentiel}/` | tri par nature, phase en métadonnée |
| `Registres/external_sources_compliance_registry.json` + `Input_Phases/Phase7/external_sources_*.json` | `Entrees_Application/Sources_Externes/` | pas des constituants du graphe : entrées applicatives figées ; `Registres/` disparaît de `02-Donnees` (les registres exigences/tests restent dans `01-Principes_Specifications`, métadonnées générées) |
| `Workset_P8/` | `Workset/` | le suffixe de phase est un vestige (sert P9 et P10) |

### 7.3 Lexique des termes

- **Graphe (le)** : la mémoire de connaissances du projet, au format RDF conforme aux standards W3C (OWL2, SKOS, SHACL). Unique et consolidée.
- **Constituant** : fichier contenant une partie du graphe, conforme à la TBox et validé par la porte SHACL. Identifié par le préfixe `DKG_`. Un `.ttl` non validé contre notre TBox (issu d'un autre graphe) n'est pas un constituant.
- **Master (`Master_Graphes`)** : les vivants consolidés, communs à toutes les phases. Trois fonctions : source de lecture unique de l'application, avaloir des écritures arbitrées, mémoire pérenne versionnée Git. Jamais réinitialisé, jamais écrit directement par l'application ni par le LLM.
- **Terrain** : un jeu d'instances (ABox) reconstituant un contexte d'usage. Identifiant canonique `SoX` (So1 = Foyer, So2 = recette/exposition ; So3 = Hôte à confirmer), libellé sémantique dans le nom de fichier (`DKG_ABox_So1_Foyer.ttl`). Structure : partie commune (TBox, RBox, SHACL) + partie spécifique (ABox). Resettable dans l'application, figé en recette. Versions additives (v0 INTACT, v1 enrichi), jamais de mutation d'une version figée. Ordre de priorité des consommations : Recette, Tests, CI, Bench, App (un terrain naît pour la recette, les autres usages en dérivent).
- **Photographie (seed)** : copie figée de contenus du Master, constituée une fois (T0), servant de point de départ rejouable. Le Master a fabriqué la photographie ; la photographie n'est pas le Master. Analogie : tag Git vs branche.
- **Fonds** : matière graphique figée de recette rattachée à un thème (EOL, standards de conformité) plutôt qu'à un terrain applicatif.
- **Workset** : le seul espace écrit par l'application. Copie de travail gitignorée, réinitialisable à la demande sur les terrains, jamais versionnée.
- **Reset** : recopie de la photographie dans le workset (à chaque lancement et via `/reset`). Ne lit jamais le Master.
- **Entrée socle (`Entrees_Socle`)** : matière première non graphe (JSON : feeds, scans, payloads) transformée en constituants par les scripts de phase, via la porte SHACL.
- **Registre** : métadonnée **sur** le système. Deux familles : les registres exigences/tests, générés par la chaîne Spec-Driven, vivant dans `01-Principes_Specifications` (métadonnées de spécification, jamais dans `02-Donnees`) ; et la liste des sources externes interrogeables, qui n'est pas un constituant du graphe (aucun triplet, pas de validation SHACL) : entrée applicative figée, copiée au workset et resettable. À distinguer d'un **état courant** (conformité constatée en exécution), qui vit dans le workset.
- **Delta idempotent** : écart constaté entre une entrée et l'état courant du graphe, fusionné de sorte qu'un rejeu sans changement d'entrée laisse le Master inchangé (delta nul). Fondement du rejeu témoin.
- **Promotion (GO/NO-GO)** : unique canal de remontée d'un contenu prouvé (terrain, fonds) vers le Master. Arbitrage explicite, jamais automatique.
- **Figeage** : acte de déclarer un terrain ou un fonds immuable. Après figeage : lecture seule, version suivante additive.
- **Rejeu témoin** : relance en lecture pure des gestes, attendu delta nul. Preuve de non-dérive ; tout écart : STOP et diagnostic.
- **Zone TLP** : répertoire à marquage de sensibilité (`TLP_CLEAR`, `TLP_AMBER`, `TLP_RED`, `TLP_GREEN`) pilote l'empilement des graphes de lecture. Exception implicite : `.private/` (RED par nature).
- **Circuit socle** : Entrées_Socle → scripts de phase → fusion de deltas dans le Master.
- **Circuit recette** : Terrains_Recette → copie → Workset (application) ou lecture pure (backend, tests).
- **Phase** : étape du développement (P1, P2...). Depuis l'abrogation des snapshots, la phase n'est plus un principe de versionnage ni un critère de tri des données : c'est une métadonnée de traçabilité (specs, EXG, docstrings). Le rejeu d'une version = checkout du tag Git.
- **Tag de rejeu** (`phaseX-vN`) : étiquette Git identifiant le jeu complet d'une version (code et données).
- **Métadonnée** : information qui décrit (provenance, spécification, exigence) sans jamais être ingérée dans le graphe.

### 7.4 Règle de nommage des constituants et carte des usages (ratifiée 21/12)

Deux axes à distinguer : l'**axe d'identité** (le terrain : So2, Foyer, Hote) est une propriété intrinsèque, une par fichier : **dans le nom**. L'**axe d'utilisation** (app, recette, tests, CI, bench) est une relation plusieurs-à-plusieurs (preuve 21/12 : so2 consommé par l'app, la recette et les tests ; foyer par l'app et les tests) : **jamais dans le nom** (un suffixe unique ment, une énumération pourrit et impose des renommages à chaque nouvelle consommation), mais dans une **carte d'usages déclarative** : table dans la doctrine (ou `USAGES.md` dans `Terrains_Recette/`), complétée par les docstrings SSOT de `config.py` ; si un outil doit la lire, elle devient un JSON généré. Deux usages qui divergent = deux versions additives (v0/v1), jamais une mutation ni un renommage.

Gabarit de nommage (rév. 2, Alban 21/12) :

```
DKG_<Structure>_[<Terrain>]_<Complément>[_vN].ttl
     │       │        │          │
     │       │        │          └─ version additive (si le terrain évolue)
     │       │        └─ identifiant canonique du terrain (So1, So2, So3) ; ABSENT pour la structure (TBox, Rules, SHACL, SKOS)
     │       └─ structure : TBox / Rules / SHACL / SKOS / ABox-Int / ABox-Ext
     └─ préfixe : constituant du graphe (conforme TBox, franchit SHACL)
```

Le libellé sémantique du terrain (« Foyer », « Hôte ») est **redondant avec l'identifiant SoX** : il ne figure plus dans le nom de fichier, il vit dans le lexique et la carte des usages. L'axe **interne/externe** (ABox-Int : instances du parc et des terrains ; ABox-Ext : connaissances publiques ingérées) remplace le suffixe « _Externe » dispersé et rend la structure lisible en toutes lettres. Séparateurs : le tiret lie les jetons internes d'une position (ABox-Int), le underscore sépare les positions.

Le préfixe dit l'appartenance, la structure dit l'axe ontologique, le terrain l'objet, le complément le sujet (Exposition, Terrain, Parc, CTI, EOL...), la version l'évolution, la résidence le cycle de vie, la zone TLP la sensibilité, la carte des usages les consommateurs.

Carte des usages (exemple, à compléter au cadrage P11) — **ordre des colonnes = ordre de priorité doctrinal** (Alban, 21/12) : Recette d'abord (ce sont les premières données qui s'imposent au front end), puis Tests, CI, Bench, et enfin App. L'ordre de priorité guide la conception des terrains : un terrain naît pour la recette, les autres consommations en dérivent.

| Fichier | Recette (de quoi) | Tests | CI | Bench | App |
| --- | --- | --- | --- | --- | --- |
| `DKG_ABox-Int_So2_Terrain_v0.ttl` | recette EOL (BQ2), recette LKG_2 | P9 | ✔ | ◻ | mode so2 |
| `DKG_ABox-Int_So1.ttl` | ◻ | LKG_1 | ✔ | ◻ | profil foyer |
| `DKG_ABox-Ext_EOL_Fonds_Recette.ttl` | recette EOL (BQ2) | P9 | ✔ | ◻ | ◻ |

**Règle de précision** : toute mention de « recette » doit dire **de quoi** elle est la recette (la brique, le contrat, l'EXG) : « recette EOL (BQ2) », « recette LKG_2 ». « Recette » seul est incomplet : une recette prouve un contrat nommé sur un fond figé nommé.

### 7.5 Lexique des jetons de nommage (répertoires et fichiers)

**Jetons des noms de répertoires** :

| Jeton | Sens |
| --- | --- |
| `Master` | vivants consolidés, écriture arbitrée seule, jamais reset |
| `Graphes` | contenu RDF conforme aux standards W3C |
| `Terrains_Recette` | photographies figées servant les recettes et l'application |
| `Entrees_Socle` | matière première du circuit socle, vocation : devenir graphe |
| `Entrees_Application` | configuration applicative figée, non-graphe, copiée au workset |
| `Sources_Externes` | sources de connaissances interrogeables pour enrichir le graphe |
| `Fonds` | matière graphique figée rattachée à un thème, pas à un terrain |
| `Workset` | runtime : seul espace écrit par l'application, gitigné, resettable |
| `simulation` | sorties jetables du simulateur et des benchmarks |
| `TLP_<niveau>` | marquage de sensibilité du répertoire (CLEAR, AMBER, RED, GREEN) |
| `TBox` / `ABox` | axe ontologique du répertoire (terminologie / instances) |
| `Parc` | les actifs et composants du périmètre surveillé |
| `Externe` | connaissances publiques ingérées depuis l'extérieur |
| `Inferé` | déductions matérialisées par le raisonnement |
| `Passerelle_API` | le service d'exposition HTTP et ses preuves d'exécution |
| `So1`, `So2`, `So3` | identifiants canoniques des terrains (So1 = Foyer, So3 = Hôte à confirmer) |

**Jetons des noms de fichiers, par position dans le gabarit `DKG_<Rôle>_<Objet>[_vN].ttl`** :

| Position | Jeton | Sens |
| --- | --- | --- |
| Préfixe | `DKG_` | constituant du graphe : conforme TBox, franchit la porte SHACL |
| Rôle | `TBox` | terminologie (classes, propriétés, axiomes) |
| Rôle | `Rules` | règles d'inférence |
| Rôle | `SHACL` | shapes de validation (CWA) |
| Rôle | `SKOS` | registre skos:exactMatch de consolidation |
| Rôle | `ABox` | assertions d'instances |
| Rôle | `ABox-Int` | assertions d'instances **internes** : parc, terrains, déductions |
| Rôle | `ABox-Ext` | assertions d'instances **externes** : connaissances publiques ingérées (CTI, EOL) |
| Objet | `Master` | la référence consolidée du rôle (ex. TBox_Master = l'ontologie de référence) |
| État | `<Source>_Photo` | photographie d'un constituant du Master : **même nom de base que la source + jeton `_Photo`** (DKG_TBox_Master_Photo.ttl = photo de DKG_TBox_Master.ttl). Règle : ne s'applique qu'aux vraies photographies ; un terrain fictif sans équivalent Master (So2) garde son identité propre, jamais de `_Photo` sur ce qui n'est la photo de rien |
| Objet | `Working` | la copie de travail du workset |
| Objet | `Exposition` | l'extension exposition (filtrage, postures, OPT-1) |
| Objet | `Parc` | instances du périmètre surveillé |
| Objet | `SoX` | identifiant canonique du terrain (So1, So2, So3) ; le libellé sémantique (« Foyer », « Hôte ») est redondant : il vit dans le lexique, pas dans le nom |
| Objet | `CTI_Externe`, `CTI_U_Externe` | menace extérieure publique / non qualifiée |
| Objet | `EOL_Source`, `EOL_Fonds_Recette` | volume EOL vivant / fonds EOL de recette |
| Objet | `Residential`, `HostScan`, `Inferé`, `Compliance_Standards` | instances résidentielles, scan d'hôte, déductions, standards de conformité |
| Version | `_vN` | version additive ; une version figée n'est jamais mutée |
| Suffixe | `.ttl` | format Turtle (le format ne dit pas l'appartenance) |

**Qualificatifs de cycle de vie dans le nom de fichier** : `Master` (vivant consolidé), `_Photo` (photographie figée d'un constituant du Master, même nom de base que la source), `Working` (copie de travail). Ils portent le cycle de vie en toutes lettres et doivent toujours être cohérents avec la résidence : `Master` ne vit que dans `Master_Graphes/`, `_Photo` que dans `Terrains_Recette/`, `Working` que dans `Workset/`. Un écart entre qualificatif et résidence = anomalie de nommage. Le jeton `DemoRef` est abrogé dans la cible (remplacé par `_Photo`, qui reprend les termes du Master photographié).
### 7.6 Le registre des sources externes fiables : propriété SOC, figé aujourd'hui, évolutif demain (Alban, 21/12, à cadrer P11)

Le registre des sources externes fiables est **à définir par le SOC** : c'est lui qui garantit qu'une source est digne d'être interrogée pour enrichir le graphe (fiabilité, marquage TLP, usage autorisé). **Aujourd'hui il est figé** (entrée applicative, `Entrees_Application/Sources_Externes/`).

**Il faut se préparer à ce qu'il évolue par l'application**, et donc à soumettre l'application à des **données nouvelles**. La doctrine impose pour cela la même règle que pour les graphes (symétrie photographie/vivant) :

1. **Référence figée** (aujourd'hui) : le registre SOC de référence, versionné Git, état initial copié au workset au lancement ;
2. **État courant** : les évolutions constatées par l'application (nouvelles sources candidates, états de conformité) s'écrivent dans le **workset** (`etat_conformite_sources.json`), jamais dans la référence ;
3. **Promotion arbitrée** : une source nouvelle ne rejoint la référence que par arbitrage explicite GO/NO-GO (sas HITL, piste d'audit), jamais par écriture directe : même loi que la TBox (« l'application propose, le SOC arbitre, la référence garantit ») ;
4. **Soumettre l'application à des données nouvelles** = le contrat de robustesse qui en découle : l'application doit tolérer une source absente du registre figé (état courant enrichi), un descripteur inconnu (validation Pydantic à la porte, équivalent JSON de SHACL), et un registre qui grandit entre deux versions.

À cadrer P11 : quel module porte l'évolution du registre (candidat naturel : l'agent Gardien des sources, extension du `compliance_steward_agent`), quelle est la piste d'audit, et le test de robustesse « donnée nouvelle » (situation consommatrice à part entière, cf. §3.0.septies).
## 8. Lot D-6 consolidé : inventaire des écarts et statut bloquant (décision Alban, 21/12)

**Décision** (révisée 22/12) : on ne peut pas commencer P11 et la clore sans avoir nettoyé ces écarts. Le nettoyage n'est **pas une note de doctrine data** : c'est un **5S et une reprise méthodologique**, qui fait l'objet d'une ou plusieurs **briques à part entière** (voir §9.1 pour le séquencement en deux étapes). Aucun renommage au fil de l'eau : un seul geste séquencé, SSOT + consommateurs + tests, rejeu témoin après chaque sous-geste.

| # | Écart | Correction cible | Statut |
| --- | --- | --- | --- |
| 1 | `Master_Transversal/` illisible, zones `Instances_ABox` redondantes | `Master_Graphes/` + zones `TLP_RED_ABox_Int`, `TLP_CLEAR_ABox_Ext` | à arbitrer P11 |
| 2 | La phase comme critère de tri des données (vestige snapshot) | tri par nature : `Terrains_Recette/`, `Entrees_Socle/`, `Entrees_Application/` ; phase = métadonnée | ratifié 21/12 |
| 3 | Terrains sans préfixe `DKG_` (`so2_*`, `eol_fonds`) alors que constituants SHACL-validés | `DKG_ABox-Int_So2_*`, `DKG_ABox-Ext_EOL_Fonds_Recette` | ratifié 21/12 |
| 4 | Collision de sens : seed `DKG_ABox_Master.ttl` ≠ Master | `DKG_ABox-Int_So3.ttl` (So3 = Hôte à confirmer) | à arbitrer P11 |
| 5 | Photographies sans lien lisible avec leur source (`DemoRef`) | `<Source>_Photo` + **version de la source** (tag au figeage) ; obsolescence visible | ratifié 21/12 |
| 6 | Fichiers graphe hors zone TLP (`so2_terrain_v0.ttl` racine seed, `eol_fonds_recette.ttl` racine Phase8) | intégration aux zones TLP cibles | à arbitrer P11 |
| 7 | `Registres/` ambigu dans `02-Donnees` (registres exigences/tests générés en 01-Principes_Specifications ; registre sources = entrée) | `Registres/` supprimé ; sources externes → `Entrees_Application/Sources_Externes/` | ratifié 21/12 |
| 8 | Registre des sources fiables figé, non prêt pour des données nouvelles (propriété SOC) | référence figée + état courant workset + promotion arbitrée ; validation Pydantic à la porte | à cadrer P11 (§7.6) |
| 9 | `DKG_MITM_Test_Alignment.ttl` : matière de recette en zone vivante, nom trompeur | vers `Terrains_Recette/Fonds/` + renommage | à arbitrer P11 |
| 10 | **Scores de calcul gravés dans le corpus** (`dkg:alignmentScore "0.633..."`) : résultat maquillé en source, faux silencieux au premier changement de modèle | corpus = entrées seules ; score éphémère → proposition HITL avec preuve (libellés, score, version du modèle) ; persistance = décision arbitrée uniquement | ratifié 21/12 |
| 11 | `Workset_P8/` : suffixe de phase vestige (sert P9/P10) | `Workset/` | à arbitrer P11 |
| 12 | Couplage zone TLP → graphe = énumération SSOT, pas un mécanisme (« tout ne tient que par le code ») | arbitrage structurant : scan déterministe des zones vs énumération assumée | à arbitrer P11 |
| 13 | Modes/terrains câblés en if/elif ; terrain = liste de fichiers non déclarée | manifeste déclaratif des terrains (JSON Pydantic, symboles SSOT) vs aiguillage code | à arbitrer P11 |
| 14 | Inférence persistée (`TLP_RED_Infered_Graph`) vs doctrine live | arbitrage V4 déjà ouvert au canon ; si live : zone supprimée du Master | arbitrage V4 |
| 15 | Absence de carte des usages et de lexique de nommage | §7.3, §7.4, §7.5 du présent canvas → à verser dans la doctrine de P11 | rédigé 21/12 |

**Critères de sortie de la brique** (gate de clôture P11) : chaque écart fermé ou explicitement arbitré (décision tracée, pas de résidu muet) ; rejeu témoin 0/0/0 ; plancher de tests ; ancres ; aucune référence en dur résiduelle (GOU_5) ; la structure finale **lisible et partageable avec un humain** : un lecteur qui rencontre un chemin sait décoder chaque jeton (lexique), chaque résidence (cycle de vie), chaque zone (sensibilité).
## 9. Intégration de fin de vague : données et tests (doctrine Alban, 22/12)

**Principe** : l'abrogation des snapshots a supprimé la phase comme versionnage, pas comme rythme d'intégration. La dernière phase d'une vague (ou le début de la première phase de la suivante) porte une **étape d'intégration** couvrant données ET tests. Proposition : BQ0 de P11 devient la **brique d'intégration de vague** (données + ventilation des tests + identification des terrains par assistance).

**Données — deux familles de jeux** :
- **Jeux fonctionnels** : les terrains du démonstrateur, proches des scénarios SCENARIO ; canonique au **Master** (zones TLP, promotion arbitrée) + photographies pour la recette ; **communs** aux scénarios de démo et aux tests fonctionnels. Règle : un test fonctionnel n'invente pas ses données, il rejoue le scénario d'assistance sur le terrain (déjà vrai en acte : test LKG_1 rejoue le mode so2 de la démo).
- **Jeux d'intégration** : données restreintes, spécifiques, ciblées interfaces/morceaux de fonctions ; fixtures locales des modules ; jamais communes.

**Identification des terrains par assistance** : identité canonique `SoX` conservée ; association aux assistances du SCENARIO (AA*, AB*) déclarée dans la **carte des usages** (colonne Assistance) ; libellé explicite optionnel quand un terrain naît pour une assistance précise. L'assistance est une relation déclarée, pas un suffixe de nom (même règle que les modes).

**Ventilation des tests** (à l'étape d'intégration, depuis les blocs de développement de phase) :
- tests **fonctionnels** → rangés par **Assistance** (module intégrateur AB*/AA* du SCENARIO) ;
- tests **d'intégration** → rangés par **Moteur/sous-composant et leurs interfaces** (frugal_engine, mitm_engine, eol_engine...), sur jeux restreints spécifiques.
- Mécanique : les registres sont générés (conftest → registry_tests.json), la ventilation est une opération générée et vérifiable. Impact : les attendus d'ancrage (175, 77/125) bougent → **recalibrage arbitré** avec rejeu témoin, jamais subi.

**Gate inchangée** (§8) : chaque écart fermé ou arbitré, rejeu témoin 0/0/0, plancher de tests recalibré par arbitrage, structure lisible et partageable avec un humain.
### 9.1 Séquencement révisé : l'étape d'intégration APRÈS les briques de développement ; le 5S en deux briques (Alban, 22/12)

**Ordre des étapes** :

1. L'étape d'intégration de vague **ne peut venir qu'après les dernières briques intégrant du développement** de la vague (finir les briques en cours de P10 avant toute intégration : l'intégration consolide du réel, pas de l'intention).
2. Le **5S P1..P7** (toutes les phases antérieures à la vague actuelle) est **indépendant** des briques en cours : il peut être spécifié et exécuté dès la clôture P10, sans attendre la fin de la vague.
3. Puis l'**application de la méthodologie à la vague en cours** (P8..P10), puis l'étape d'intégration de vague (données + ventilation des tests + identification des terrains par assistance).

**Le 5S appliqué au projet** (mapping avec le lot D-6) :

| 5S | Sens projet | Contenu concret |
| --- | --- | --- |
| **Seiri** (trier) | éliminer l'inutile | doublons, seeds morts, résidus de phases consommées (P1..P7 d'abord), scores gravés inutiles |
| **Seiton** (ranger) | une place pour chaque chose | arborescence cible : zones TLP, terrains par SoX, Entrées par nature, photographies `_Photo` |
| **Seiso** (nettoyer) | enlever la saleté résiduelle | scores de calcul gravés, MITM mal logé, références en dur, vestiges de phase dans les noms |
| **Seiketsu** (standardiser) | rendre la propreté la norme | règles de nommage `DKG_<Structure>_<Terrain>_<Complément>`, lexique des jetons, carte des usages, manifeste des terrains, validation à la porte |
| **Shitsuke** (sustainer) | discipline tenue dans le temps | rejeu témoin systématique, registres générés, gate de clôture (§8), re-5S à chaque fin de vague |

**Conséquence** : le lot D-6 (§8) devient le **backlog** de la brique 5S-1 (P1..P7) et de la brique 5S-2 (vague en cours) ; l'inventaire des 15 écarts se ventilera entre les deux au cadrage. Chaque brique 5S suit la méthode (spéc, recette, dry-run témoin, attendus recalibrés par arbitrage). À terme, le 5S de fin de vague devient un **rituel standard** (Shitsuke) : l'étape d'intégration §9 incorpore son propre 5S.
### 9.2 Structure cible des scripts de test (le Seiton de 03-Application/Test, complété 22/12)

La ventilation (§9) concernait le classement ; il faut aussi la **structure cible des scripts** et le lien aux jeux de données. Inventaire actuel (registry_tests) : 21 fichiers, nommés par phase.

```
03-Application/Test/
├── conftest.py                        # Giron unique : ancres EXG, marqueurs, génération des registres
├── Fonctionnel_Assistances/           # Tests fonctionnels : UN test prouve une assistance du SCENARIO
│   ├── AA1_Gouvernance/                # (aiguillage des tests par assistance, à ventiler au cadrage)
│   ├── AB*_*/
│   └── ...                             # rejouent les scénarios de démo sur les TERRAINS (jeux communs, cf. §9)
├── Integration_Moteurs/               # Tests d'intégration : UN test prouve une interface
│   ├── frugal_engine/                 # + ses fixtures restreintes (jeux spécifiques, jamais communs)
│   ├── mitm_engine/
│   ├── eol_engine/
│   ├── llm_bridge/
│   ├── hitm_gateway/
│   └── scan_engine/
├── Socle/                              # Tests structurels (transverses, ni assistance ni moteur seul)
│   ├── architecture_separation.py     # loi de séparation brique/app
│   ├── dette_gouvernance.py
│   ├── mcp_server.py
│   └── dkg_pipeline.py                 # le pipeline de bout en bout (intégration générale)
└── Fixtures/                           # Jeux d'intégration restreints, rangés avec leur moteur
```

**Mapping proposé des 21 fichiers actuels vers la cible** (à trancher au cadrage, fichier par fichier sur registry_tests) :

| Fichier actuel | Famille cible | Nature |
| --- | --- | --- |
| `test_phase8_demonstrateur.py`, `test_phase8_confrontation.py`, `test_routes_phase8.py` | Fonctionnel_Assistances (DEM_*, RES_1) | rejouent les scénarios de démo sur terrains |
| `test_phase1_quality.py`, `test_phase2_abox.py`, `test_phase3_*`, `test_phase5_inference.py`, `test_phase7_residential.py` | Socle (pipeline consommé) ou archives 5S-1 | selon tri Seiri P1..P7 |
| `test_phase5_mitm.py` | Integration_Moteurs/mitm_engine | jeux restreints propres |
| `test_phase9_eol_engine.py`, `test_phase9_llm_bridge.py`, `test_phase9_hitm_gateway.py` | Integration_Moteurs/eol_engine, llm_bridge, hitm_gateway | interfaces moteurs |
| `test_phase8_local_volumes.py` | Integration_Moteurs (SSOT volumes) ou Socle | à trancher |
| `test_agent_local_host_abox.py`, `test_phase4_ner_validation.py` | selon assistance/moteur visé | à trancher |
| `test_dkg_pipeline.py`, `test_mcp_server.py`, `test_architecture_separation.py`, `test_dette_gouvernance.py` | Socle | structurels transverses |
| `test_phase10_*.py` (4 suites) | selon EXG : fonctionnel (LKG_1 chaîne) ou intégration (BQ4-BQ6 briques) | ventilation EXG par EXG |

**Règles** :
- un test fonctionnel porte l'EXG de son assistance et rejoue le terrain commun ; un test d'intégration porte l'EXG de son interface et apporte ses fixtures restreintes (jamais communes) ;
- conftest.py reste le **giron unique** : ancres EXG, marqueurs, génération des registres ; la ventilation ne casse ni les ancres ni la génération (les domaines du conftest suivent le déplacement) ;
- les attendus (plancher, ancrages 175, 77/125) sont **recalibrés par arbitrage** après ventilation, avec rejeu témoin ;
- les noms de fichiers suivent la même logique que les données : le préfixe `test_phaseX_` (vestige) disparaît au profit du rangement par assistance/moteur/socle ; l'ancre EXG dans la docstring porte la traçabilité de phase (la phase reste métadonnée, pas nommée).
### 9.3 Cadence de promotion Master, terrains incomplets pour les AA, ancrage des arbitrages (Alban, 22/12)

**Promotion Master** : position d'Alban — promouvoir la TBox Master après chaque phase, voire chaque brique ; **cadence non encore définie, à arbitrer au cadrage P11**. Contrainte inverse à réconcilier : les recettes des assistances AA (gouvernance du graphe, AA1 Gardien TBox...) exigent des TBox **volontairement incomplètes** que l'assistant complète — un Master toujours complet + des photographies fidèles priveraient l'assistant de matière. Réconciliation (cohérente avec la règle `_Photo`) : **la photographie n'est pas obligatoirement fidèle** ; les terrains de recette des AA sont des photographies **délibérément amputées** (variantes `_Photo_Tronquee` ou photos prises avant une promotion datée, la version visible dans le nom). L'incomplétude devient un choix de recette outillé, pas un accident de retard.

**Ancrage des arbitrages — constat 22/12 (sur pièces)** : le registre `arbitrages.json` s'arrête au 19/12 ; au moins quatre arbitrages postérieurs cités comme « motif daté arbitrages.json » dans les specs/docs sont **absents du registre** : champ `linkage` au contrat findings (rév. 6, 18/12), moulage « (b) bornée » (18/12), Zoom AA2/historisation (commit 9f4d829), arbitrage n°5 du 22/12 (fusion workset). Même pathologie que le fossile EXG-CONF_1 : citations de registre sans entrée de registre.

**Règles actées (à contrôler mécaniquement au cadrage P11)** :
1. **Un arbitrage n'existe que s'il est écrit dans `arbitrages.json`** — la décision de session sans entrée datée est une intention, pas un arbitrage ; l'écriture fait partie de l'arbitrage ;
2. **Rituel** : toute session close par un arbitrage est close par l'entrée au registre, même fenêtre que le commit ;
3. **Garde au hook** : étendre la mécanique « EXG citée introuvable » aux arbitrages — toute occurrence de « arbitrages.json » comme motif daté dans une spec/revue doit correspondre à une entrée datée du registre, sinon dry-run rouge.

**Portée de l'arbitrage n°5 (22/12)** : GO côté workset démontré et prouvé (audit trail, idempotence NOOP, 172 passed) ; **promotion Master explicitement différée au cadrage P11** (cadence à définir), entrée `portee` rédigée en ce sens dans le registre.