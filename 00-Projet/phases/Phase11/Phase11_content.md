**Scope (Roadmap)** : mise en œuvre SOC_1 & Arbitrage. Suite à l'arbitrage du 22/12 (GOU_4), la ROADMAP V4 se répartit sur **deux phases** : **P11 — Briques techniques & Arbitrage** (Gardien ABox, simulateur, abaque, benchmark, GO/NO-GO) puis **P11B — Intégration SOC_1** (rapport évolutionné, boucle remédiation, clôture, front, data&test). Aucun numéro de phase existant n'est réutilisé (stabilité des IDs EXG, ex. `EXG-MET-P12-COM_1` reste RGPD/V5).
**Positionnement** : cadrage du 2026-12-22 (session Vibe Work, pack complet : config.py, ROADMAP, SCENARIO, ATELIER, ARCHITECTURE, doctrine 02-Donnees, Phase10_content). Statut : 🔶 **CADRAGE — en attente des arbitrages restants puis du geste opérateur**.
**Gatekeeper** : P10 🟢 PASSED (clôture de scope 20/12, arbitrage n°5 GO acté, commit `b5eedaa` du 22/12) ; plancher NonReg **172 passed** ; registre **v2.35** idempotent (dry-run 0/0/0 vérifié ce jour) ; ancrage 77/125.

## 1. Vision — le SOC_1 devient observable

P9/P10 ont livré des briques PASSED isolées (sas, EOL, llm_bridge, métrique, atteignabilité). P11 arme le SOC_1 : le Gardien ABox fait passer la détection du mot-clé au formel raisonné, l'abaque chiffre les limites du standard W3C pur, et l'arbitrage GO/NO-GO (la « rupture ») est documée avec des chiffres, pas des intuitions. P11B consomme : le rapport rend la présence ≠ exploitabilité visible par contexte, la boucle de remédiation se referme (recommandation simulable → application opérateur seule → réévaluation → clôture vérifiée → régression surveillée). Le fil SCENARIO §6 (AB2/AB3/AB6, AB1 post-mitigation) est la ligne d'étape.

## 2. Découpage arbitré (22/12) — deux phases dans la Vague 4

| Phase | Contenu | Clôture |
|---|---|---|
| **P11 — Briques techniques & Arbitrage** | D-6 (geste dédié d'ouverture), Gardien ABox v0→v1, simulateur ETI, abaque 4 couches, benchmark, amorçage clone vierge | **GO/NO-GO chiffré** (l'arbitrage de rupture) |
| **P11B — Intégration SOC_1** | Rapport évolutionné, boucle remédiation, réévaluation, clôture vérifiée/MTTR/régression, consolidation AB6, adaptateur front EOL (EOL_4) | Démonstrateur SOC_1 complet (so2, CTXT1/2/3) |

Justification : l'inventaire GOU_4 comptait ~15-16 EXG candidates pour un budget ~10 ; le split est la loi, la matière est naturellement séquencée (les briques alimentent l'abaque et le rapport), et P11B peut consommer les résultats mesurés de P11 au lieu de les attendre.
**Question du naming close (22/12)** : « P11B » est acté ; les IDs des phases P12+ restent stables (`EXG-MET-P12-COM_1` inchangé).

## 3. Arbitrages actés du cadrage (22/12, à tracer en `arbitrages.json` à la pose)

1. **Split P11 / P11B dans V4** (opérateur, 22/12) : briques techniques puis intégration ; GOU_4 tenu par phase ; aucun ID de phase réutilisé.
2. **D-6 en geste dédié d'ouverture de P11** (opérateur, 22/12) : remise en sens des répertoires de données (structure cible de la doctrine : `Master_Graphes`, `Input_Socle`, `Terrains_Recette`, `Workset` sans suffixe), refactoring SSOT complet **en un seul geste avec dry-run témoin** (constantes, consommateurs, tests, références documentaires) ; la doctrine 02-Donnees passe du statut « pack de rédaction à valider » à « validée et exécutée ».
3. **Modèle local v1 du Gardien ABox inclus dans P11** (opérateur, 22/12, conformément à la ROADMAP) : garde-fous non négociables repris de l'architecture cible — propose-only, HITL obligatoire, workset uniquement, formel prime, preuve + confiance portées ; l'entraînement consomme l'audit trail accumulé (approbations ET rejets).
4. **Vérification GOU_4** : 10 EXG nouvelles en P11 (§6), ~6-7 en P11B (§7) + EOL_4 reportée. Split au cadrage appliqué.
5. **Benchmark : Oxigraph d'office** (opérateur, 22/12) : le benchmark oppose le W3C pur (rdflib) au store natif W3C (Oxigraph) ; Neo4j figure en **comparatif documentaire** (pertes sémantiques formalisées) **sans brique de traduction** ; la vraie question Neo4j reste conditionnée par la phase dédiée (P15).
6. **Naming : P11B** (opérateur, 22/12) : la phase d'intégration de la Vague 4 s'appelle **P11B — Intégration SOC_1** ; aucune renumérotation en cascade des phases P12+.

## 4. Enjeux du benchmark — matière de l'arbitrage n°4 (à trancher par l'opérateur)

Les trois candidats ne mesurent pas la même chose :

| Option | Ce qu'elle prouve | Coût/risque |
|---|---|---|
| **rdflib seul** | La ligne de base du standard pur (Python, lent, RAM élevée) ; dit où le socle actuel s'arrête | Faible ; mais ne répond pas à la question de la rupture |
| **+ Oxigraph** (store SPARQL natif) | Le gain d'un store **toujours 100% W3C** : RDF/SPARQL natif compilé, pas de perte sémantique, embarquable, pas d'enfer propriétaire. C'est l'option « rupture douce » | Modéré (un embed Python, protocole standard) |
| **+ Neo4j/n10s** (graphe de propriétés) | Le coût complet de la vraie rupture : mapping n10s, perte du raisonnement formel/SHACL natifs, verrouillage écosystème — c'est précisément ce que le projet veut **chiffrer et documenter** avant de l'envisager (ROADMAP P15 conditionnée) | Élevé : brique de traduction à écrire et recetter, maintenance |

**Recommandation (à arbitrer)** : inclure **Oxigraph d'office** (il teste la thèse de sobriété sans sortir du W3C) ; n'inclure Neo4j que comme **banc comparatif documentaire** (pertes sémantiques formalisées) sans brique de traduction — le GO/NO-GO de clôture P11 porte sur « W3C pur vs store natif », la vraie question Neo4j reste conditionnée (P15). L'abaque couche 4 (distribution) reste extrapolation déclarée.

## 5. Modélisation & inventaire SSOT (config.py)

**À réutiliser (aucun duplicata, GOU_23)** : `DemoConfig` personas (foyer 5 / startup 60 / pme 250 / eti 800 actifs — le simulateur ETI est déjà paramétré, `EXG-TEC-P8-SIM_1`), `SIMULATION_OUTPUT_DIR`, `DELTA_BUFFER_PATH` + `WORKSET_HITL_AUDIT_LOG_PATH` (audit trail = jeu d'entraînement v1), `hitm_gateway` (sas), seeds P9/P10 (`so2_terrain_v0` intact, `so2_exposition_v1`), `TLP_*_READ_GRAPH`, `EXTERNAL_SOURCES_*` (veille M2).

**Doctrine 02-Donnees cible (vision opérateur v2, actée 22/12 — remplace la proposition précédente)** : `02-Donnees` à quatre zones — `Source_Gene_Graph` (matière première des générateurs TTL), `Coffre` (références consommées par l'application : `Graph/{TLP_AMBER_TBox, TLP_RED_ABox_Int, TLP_CLEAR_ABox_Ext}` + `Non_Graph` pour catalogues et registres), `Configuration_init_terrains` (configurations épinglant fichier + `_vN`), `Workset` (dynamique, initialisé sur une configuration, mêmes trois sous-répertoires TLP). **Contrat de terrain** : la sélection TBox impose la conformité SHACL de la sélection, validée au montage (fail-fast GOU_32). **Inférences non persistées** (correction opérateur : constante `TLP_RED_Infered_Graph` héritée = fossile à auditer, jamais une zone du Coffre) ; sorties passerelle GREEN = produits runtime, pas du Coffre. Registres → `Coffre/Non_Graph` ; `.private` inchangé à la racine. **Figeage abrogé en faveur du pinning** : la duplication de seeds (TO_seeds) est remplacée par la sélection épinglée, le Coffre évolue par promotions arbitrées, le rejeu déterministe est garanti par l'épinglage + témoin de rejeu au commit. **Nommage fichiers** : `DKG_<Structure>_[<Terrain>]_<Complément>[_vN].ttl`, Structure ∈ {TBox, Rules, SHACL, SKOS, ABox-Int, ABox-Ext}. **Nommage terrains (révisé 22/12 soir)** : **`Ref` est une exception réservée aux fichiers `TLP_AMBER`** constituant l'ontologie de référence — un **pseudo-terrain**, pas un terrain nommé. Terrains nommés : `fonc_01` (résidentiel), `fonc_02` (hôte simulé), `fonc_03` (ex-so2 : recette EOL/exposition, terrain du récit SOC_1 pour P11B) ; famille `fonc` = terrains fonctionnels (tester/valider des fonctions d'assistance) ; famille `Int` = terrains d'intégration (**réservée, à définir au cadrage P11B** ; préfixe `Int`, pas `I`). **Terrain scanné** (aspect dynamique construit par l'application) : son graphe se construit sur l'ontologie de référence, les fichiers générés portent le pseudo-terrain `Ref`. Mapping complet acté — plus de point ouvert.

**Nouvelles constantes (D-6, alignées doctrine v2 — corrige le 23/12 : la liste précédente `DIR_MASTER_GRAPHES/DIR_INPUT_SOCLE/DIR_TERRAINS_RECETTE` relevait de la structure du 21/12 abrogée)** : `DIR_SOURCE_GENE_GRAPH`, `DIR_COFFRE`, `DIR_COFFRE_GRAPH` (sous-rép. `TLP_AMBER_TBox`, `TLP_RED_ABox_Int`, `TLP_CLEAR_ABox_Ext`), `DIR_COFFRE_NON_GRAPH`, `DIR_CONFIGURATION_INIT_TERRAINS`, `DIR_WORKSET` (sans suffixe de phase, 3 mêmes sous-rép. TLP) ; **P11 sans D-6** : `DIR_BENCH_OUTPUT` (volumes synthétiques situation 5, jetable), `ABAQUE_*_PATH` (sorties abaque), chemins du détecteur v1 (modèle local `dir_models / gardien_abox`). Détail complet (mapping fichiers + constantes + configs épinglées) : canvas « D-6 Seq0 — préparation du geste ».

**Modélisation sémantique P11** : aucune nouvelle TBox attendue en P11 (la TBox exposition est promue au Master depuis le GO du 22/12) ; le Gardien ABox travaille sur ABox Interne (TLP:RED) via delta workset ; l'abaque et le benchmark produisent des **données de mesure**, pas des triplets du Master. P11B : éventuel `dkg:MitigationState`/statuts de remédiation (AB2) — à cadrer précisément à la pose de la spec P11B (respect de l'additif jamais-mutation, vocabulaire fermé).

**Récit d'entrée (draft SCENARIO §4, patron 5 temps, à caler sur le canon)** : l'analyste ouvre le démonstrateur sur le terrain so2 enrichi ; le rapport classe les findings par contexte (foyer/périphérie/serveur = CTXT1/2/3) en deux colonnes vulnérabilité × exploitabilité (métrique P10) ; il simule en lecture seule le durcissement proposé (what-if), l'exploitabilité de CTXT1 tombe à zéro, la vulnérabilité reste tracée ; il applique la remédiation (seul), la réévaluation confirme ; le finding se clôt avec MTTR et rejoint la courbe de dette ; un rollback réintroduit l'exposition — le graphe réouvre le finding. La veille garde.

## 6. EXG candidates P11 (10 nouvelles, `recette` proposée)

| ID (proposé) | Titre | Critère (essence) | recette |
|---|---|---|---|
| `EXG-FWK-P11-REF_1` | Remise en sens des répertoires (D-6) | Structure cible posée via SSOT ; dry-run témoin : tests verts, registre idempotent, aucune référence morte | auto |
| `EXG-FWK-P11-GAR_1` | Gardien ABox — détection hybride v0 | Mot-clé v0 déterministe conservé en repli ; chaque décision HITL journalisée dans l'audit trail (approbations et rejets) | auto |
| `EXG-FWK-P11-GAR_2` | Gardien ABox — formalisation au sas | Proposition de delta ABox (vocabulaire TBox déclaré uniquement) via `hitm_gateway`, workset jamais les seeds ; le pass SPARQL formel prime ; jamais de double chemin de finding | auto |
| `EXG-FWK-P11-GAR_3` | Gardien ABox — modèle local v1 | Détecteur local (Ollama/vLLM 1-8B, LoRA) entraîné sur l'audit trail ; propose-only, preuve + confiance portées ; rejet en cascade du formel ; dégradé 0 token maintenu | auto |
| `EXG-TEC-P11-SIM_2` | Simulateur ETI aligné SSOT | Personas DemoConfig Foyer→ETI ; volumes synthétiques situation 5 ; sorties workset/simulation jetables | auto |
| `EXG-TEC-P11-ABA_1` | Abaque 4 couches data | Couches repos distants/fichiers/RAM/distribution chiffrées (extension GET /frugality) ; volumétrie déclarée par descripteur en Air-Gapped | auto |
| `EXG-TEC-P11-ABA_2` | Empreinte RAM réelle (D-4) | `empreinte_ram_branchement` mesurée au runtime inscrite à la couche 3, modèles IA locaux inclus | auto |
| `EXG-TEC-P11-BEN_1` | Benchmark storage | Même protocole de charge rejoué sur les stores retenus (voir arbitrage §4) ; résultats reproductibles par recette | auto |
| `EXG-FWK-P11-AMO_1` | Amorçage clone vierge (situation 4) | CI sur clone propre : workset gitignoré et `.private` absents ; tests tolérants ; amorçage testé | auto |
| `EXG-FWK-P11-ARB_1` | Arbitrage GO/NO-GO chiffré | Décision documentée (Synthèse de Clôture) : limites du standard pur, gains du store natif, conditions de la rupture ; « on ne s'engage qu'avec les chiffres » | inspection |

Réutilisées sans nouvelle EXG : SIM_1..4 (simulateur), AGE_2 (bilan max), GOU_13/DEM_2 (local-first), RES_1 (workset). EOL_4 reste `reportee_P11` jusqu'à la spec P11B.

## 7. EXG candidates P11B (aperçu, cadrage dédié après clôture P11)

`RAP_1` rapport évolutionné CTXT1/2/3 (visuelle) · `REM_1` boucle remédiation (what-if lecture seule, application opérateur seule) · `REM_2` réévaluation post-mitigation (exploitabilité→0, vulnérabilité tracée) · `CLO_1` clôture vérifiée (MTTR, dette, régression réouvre le finding) · `CON_2` consolidation périodique AB6 (courbe de dette) · EOL_4 adaptateur front (recette `prevue`). Cadrage détaillé de P11B = début de sa phase, consommateurs des chiffres P11.

## 8. Backlog rebaseliné (carnet de session P11)

| Item | EXG | Lot/Seq | Étape bornée |
|---|---|---|---|
| Refactoring répertoires D-6 | REF_1 | Seq0 | Ouverture : structure + dry-run témoin |
| Gardien ABox v0 (détection + audit trail) | GAR_1 | Seq1 | Brique |
| Gardien ABox v0 (formalisation au sas) | GAR_2 | Seq1 | Brique |
| Simulateur ETI + volumes situation 5 | SIM_2 | Seq2 | Brique |
| Abaque 4 couches + RAM réelle (D-4) | ABA_1, ABA_2 | Seq2 | Brique |
| Benchmark + GO/NO-GO | BEN_1, ARB_1 | Seq3 | Clôture (chiffres) |
| Gardien ABox v1 (modèle local) | GAR_3 | Seq4 | Brique (post-récolte audit trail) |
| Amorçage clone vierge | AMO_1 | Seq5 | Durabilité |
| Veille connaissances externes (carnet P10 §7) | — | continu | Catalogage M2, sans ingestion en bloc |

## 9. Journal de travail

- **2026-12-22 (cadrage)** : état des lieux (dry-run v2.35 idempotent 0/0/0, plancher 172, P10 PASSED confirmé au commit `b5eedaa`). Gatekeeper vert. Arbitrages §3 actés avec l'opérateur. Inventaire GOU_4 (~16 candidates → split 10 + 6/7). Question benchmark expliquée (§4), décision pendante. Rédaction des specs `SPC-FWK-P11-*` et publication **v2.36 en attente du geste opérateur** (dry-run relu avant pose, publication = acte versionné).
- **2026-12-22 (clôture du cadrage)** : arbitrages finaux actés — **benchmark Oxigraph** (Neo4j documentaire, sans brique de traduction) et **naming P11B**. Spec `SPC-FWK-P11-Briques_Techniques_01.md` rédigée (rév. 1, 10 EXG, statut 🔶 RECETTE PREVUE, TRANSVERSAL/). **Dry-run `--version 2.36` exécuté et relu** (instantané main + spec nouvelle) : `135 EXG déclarées · NOUVELLES (10) : AMO_1, ARB_1, GAR_1, GAR_2, GAR_3, REF_1, ABA_1, ABA_2, BEN_1, SIM_2 · DISPARUES (0) · CHAMPS MODIFIES (0) · aucun ⚠️`. GOU_4 tenu (10 EXG). Cadrage **complet** ; pose (commit + hook) = geste opérateur, publication v2.36 attendue.
- **2026-12-22 (vision 02-Donnees v2)** : l'opérateur reformule la cible D-6 (Source_Gene_Graph / Coffre{Graph, Non_Graph} / Configuration_init_terrains / Workset) — le terrain devient l'artefact central et la config le contrat de conformance (SHACL au montage, échec sonore) ; figeage abrogé en faveur du pinning fichier+version avec témoin de rejeu ; inférences non persistées (correction : `TLP_RED_Infered_Graph` = fossile à auditer) ; registres → `Coffre/Non_Graph` ; nommage fichiers et terrains acté. **Spec passée en rév. 2** (REF_1 réécrit, §3 doctrine cible ajouté) ; lint frontmatter valide (10 EXG, 0 tabulation, recettes valides). Le jeu d'IDs étant inchangé, le rapport v2.36 reste 10 nouvelles / 0 disparues / 0 modifiées ; dry-run canon à relire sur le poste avant pose.
- **2026-12-22 (naming terrains — clos)** : `Ref` = exception réservée aux fichiers `TLP_AMBER` de l'ontologie de référence (pseudo-terrain) ; le terrain scanné (aspect dynamique) se construit sur `Ref` (fichiers générés marqués `Ref`). Mapping acté : résidentiel → `fonc_01`, hôte simulé → `fonc_02`, **so2 → `fonc_03`** (terrain fonctionnel du récit SOC_1 : rapport CTXT1/2/3, boucle de remédiation, régression en P11B ; son usage recette backend reste — un terrain, plusieurs situations). Famille `Int` (intégration) réservée — préfixe `Int01, Int02...`, pas `I` — à définir au cadrage P11B. Spec canvases à jour ; **cadrage P11 complet, sans point ouvert**.
- **2026-12-23 (arbitrage recette clos)** : interprétation actée par l'opérateur — `recette: auto` = recette cible, **les tests restent à créer** (le ⚠️ du hook « auto sans test » est l'état nominal d'une phase ouverte) ; `recette: prevue` est réservée aux **exigences repoussées à des phases ultérieures** (ex. EOL_4 reportée). Convention à codifier à la prochaine révision de README_METHODE (leçon du 09/12 : aucune convention implicite). Frontmatter du renommage `SPC-FWK-P11-GardABox` corrigé et committé par l'opérateur.
- **2026-12-23 (BRIQUE_5S_1 préparée)** : diffs exacts rédigés pour ROADMAP (ligne V4, mermaid V4 `P10 → P11 → P11B`, classes, ligne P11 réécrite + insertion P11B), CARTE (datation 23/12, 3 renvois §8→§7), README_METHODE (contrat `auto`/`prevue` réécrit, convention BRIQUE_5S après RETRO/5S, règle TSV en Règles transverses n°4). Base vérifiée : `main` @ `b5eedaa` byte-à-byte identique aux uploads — **mais `1ada849` n'est pas encore poussé** (spec renommée et Phase11_content absents du remote). Livraison dans le canvas « BRIQUE_5S_1 — diffs de pose ». Grep de sûreté : zéro « §8 » restant, zéro « GO/NO-GO Neo4j », 4 occurrences P11B.

## 11. Plan de réalignement documentaire (23/12, renommé en BRIQUES_5S)

Deux **BRIQUES_5S** (étapes bornées de phase à livrable documentaire — remise en ordre du corpus ; nom acté 23/12 pour ne pas confondre avec les Vagues), selon que le contenu dépend ou non de l'exécution D-6 :

**BRIQUE_5S_1 — posable dès maintenant (indépendant des chemins)** :
1. **ROADMAP** : ligne V4 de la table des vagues (mentionner le split P11/P11B) ; ligne P11 réécrite (briques techniques : D-6, Gardien ABox 3 actes, simulateur ETI, abaque, benchmark **rdflib vs Oxigraph** avec Neo4j en comparatif documentaire, amorçage CI ; clôture = GO/NO-GO chiffré) ; insertion ligne **P11B** (intégration SOC_1 : rapport évolutionné CTXT1/2/3, boucle remédiation, réévaluation, clôture vérifiée/MTTR/régression, consolidation AB6, adaptateur front EOL_4) ; mermaid V4 (`P10 → P11 → P11B → P12`, class P11 active).
2. **CARTE_DOCUMENTS** : corriger le renvoi « ARCHITECTURE.md **§8** » → **§7** (Vue condensée corpus LLM) ; dater la dernière mise à jour ; vérifier l'inventaire (Phase11_content, spec renommée SPC-FWK-P11-GardABox).
3. **README_METHODE** : codifier la convention `auto`/`prevue` (voir journal ci-dessus) ; rien d'autre d'urgent.

**BRIQUE_5S_2 — au commit D-6 (les chemins changent ce jour-là)** :
4. **README racine** : quickstart « Placez vos données dans `02-Donnees/Input_Phases/` » → nouvelle structure (Source_Gene_Graph / Coffre / Configuration_init_terrains).
5. **README 02-Donnees** : réécriture sur la doctrine v2 — il enseigne aujourd'hui la pyramide Master/Seed/Workset et TO_seeds rév. 2, abrogées par le pinning (structure 4 zones, contrat de terrain, familles fonc/Int, pseudo-terrain Ref).
6. **ARCHITECTURE §3 (Les données) et §7 TSV** : la ligne `DATA PYRAMID` du corpus LLM (Master_Transversal → seed TO_seeds → workset) décrit la doctrine abrogée — à réécrire au même commit que D-6 (voir réponse du 23/12 sur l'urgence) ; incrémenter le stamp « canonique 2026-12-20 ».

**Règle proposée (à codifier)** : toute geste qui change la doctrine des données ou le référentiel des assistances met à jour le TSV corpus LLM dans le même commit — sinon le démarrage froid des sessions suivantes enseigne l'abrogé (le point ouvert « régénération » du §7 se referme par cette règle, sans builder). **Convention BRIQUE_5S à codifier en README_METHODE** (leçon 09/12 : aucune convention implicite) : une BRIQUE_5S = une étape bornée de phase dont le livrable est documentaire (remise en ordre du corpus), au même titre qu'une brique technique ; sa recette naturelle = dry-run témoin / grep de sûreté / relecture du renvoi.

## 10. Geste opérateur (pose) — checklist

1. Copier la spec depuis le canvas dédié vers `01-Principes_Spécifications/TRANSVERSAL/SPC-FWK-P11-Briques_Techniques_01.md`.
2. ROADMAP : insérer la ligne P11B dans la table micro (V4) ; mettre à jour la ligne P11 (briques techniques, clôture GO/NO-GO) et le mermaid V4 (`P10 --> P11["P11: Briques techniques & Arbitrage"] --> P11B["P11B: Intégration SOC_1"] --> P12`).
3. Doctrine 02-Donnees : statut « pack de rédaction à valider » → « validée 22/12, exécution D-6 en P11/Seq0 ».
4. `Phase_Content.md` P11 : créer depuis ce cadrage (zone vivante).
5. Dry-run local (canon PyYAML) : `python3 04-Scripts/build_registry.py --version 2.36 --dry-run --specs-dir ... --compare ...` → attendu 10 nouvelles / 0 disparues / 0 modifiées (vérifié ici sur l'instantané, à confirmer sur le poste).
6. Pose : `--version 2.36` sans dry-run + commit (hook pose les vues) ; P11 entre en Seq0 (D-6).