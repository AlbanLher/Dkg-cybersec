# Phase 11 : carnet unique de pilotage et de capitalisation

| Champ | Valeur |
|---|---|
| Projet | DKG_CyberSec |
| Phase | **P11 active**, briques techniques et arbitrage |
| Phase suivante | **P11B planifiée**, intégration SOC_1 |
| Canon de référence au cadrage | GitHub `686dfb23f69535461dc9b63f4bd35587a67fc967` |
| Registre courant P7 | **v2.38 publiée localement le 28/12/2026 : 134 EXG uniques, 34 arbitrages déclarés, 10 appliqués**. Dry-run post-écriture historique **0/0/0**, puis dry-run MI_3 du 28/12/2026 également **0/0/0**, sans métadonnée modifiée. Aucun commit ni push |
| Nomenclature 5S | **5S1 `./02-Donnees/`**, **5S2 `./03-Application/Test/`**, **5S3 `./03-Application/phases/`** |
| Brique 5S1, données | **CLOSE** : D-6, Lot A et Lot B intégrés dans le commit `a3c7a477dacf59fa07cad51157e2b3c239098a26`, présent sur `main` et `origin/main` |
| Brique 5S2 Tests | **ACTIVE** : ré-ancrage SSOT, preuves P7, fossiles du conftest, mapping de **26 fichiers** puis déplacement borné de P7 vers `Moteurs_Modules_Fonctions/residential/` **appliqué et recetté le 28/12/2026** ; racine `Test/` sans `test_*.py`. Ancrage de MI_3 **recetté fonctionnellement en 10.12** : 172 tests, 176 ancres, 78 EXG et **41 dettes `auto`**. Nettoyage documentaire : **recette fonctionnelle verte en 10.14.4 (113 puis 172 passed, registre 0/0/0, 28 specs), apply/verify réels sur 27 fichiers, revue Git et clôture suspendues à trois qualifications** |
| Prochaine étape | **Qualifier avant clôture** : statut Git réel de `03-Application/models/fetch_models.py` absent du status, diffs des registres/vues régénérés, et statut du rapport non suivi `00-Projet/phases/Phase11/inventory_5s2_cleanup.md`. Recette fonctionnelle déjà verte. Aucun commit, push, suppression ou publication de registre |
| Briques suivantes | **Poursuite de 5S2 Tests**, puis **5S3 phases/scripts** |
| Nature de cette version | Version canonique restaurée depuis `a3c7a477dacf59fa07cad51157e2b3c239098a26`, puis réalignée le 28/12/2026 avec le cadrage 5S2, le correctif P7 sur place, la publication locale v2.38, le nettoyage du conftest, l’application bornée du mapping à 26 fichiers, la correction du consommateur de domaines, les recettes fournies par l’opérateur, l’arbitrage du déplacement P7 puis son application et sa recette réelles, la préparation et la recette fonctionnelle réelle de l’ancrage MI_3, le pré-inventaire outillé puis **l’inventaire réel du clone, la spécification de 5S2-CLEAN-1, la validation sur fixture de son outil, le refus sans écriture du dry-run initial, la livraison corrigée, le dry-run réel relu puis apply et verify réels en sections 10.14 à 10.14.3**. **Les 27 corrections sont appliquées et vérifiées, la recette fonctionnelle est verte en section 10.14.4, mais la revue Git reste ouverte avant clôture.** Aucun nouveau commit ou push n’est consigné. |

## 1. Transition : un seul carnet de phase

`00-Projet/phases/Phase11/Phase11_content.md` est le **support unique d’échange, de mise à jour et de capitalisation** des démarches, briques, gestes, arbitrages et recettes de P11.

Règles de transition actées pour éviter la dispersion :

1. Les propositions, index, bilans et scripts de travail sont synthétisés dans le présent carnet. Ils ne sont plus des supports parallèles à mettre à jour.
2. Chaque information est qualifiée **Active**, **Historique** ou **À arbitrer**. Une preuve datée ne devient pas un état courant par simple recopie.
3. Les anciens exports restent préservés hors commit tant que l’opérateur n’a pas décidé de leur sort. Leur contenu arbitré est désormais consolidé ici. Aucune suppression automatique n’est proposée.
4. Les contrôles Git accompagnent un geste explicitement demandé. Ils ne doivent pas devenir une succession de vérifications secondaires sans valeur ajoutée.
5. Le Lot B de clôture de la brique 5S1 sera traité dans ce carnet avant les autres briques 5S. La brique 5S2 Tests utilisera ensuite ce même carnet pour son inventaire, son mapping, ses arbitrages et ses preuves. Aucun fichier satellite n’est nécessaire.

## 2. État courant et témoins

### 2.1 Positionnement

- **P10 : PASSED.**
- **P11 : ACTIVE**, briques techniques et arbitrage chiffré.
- **P11B : Planifiée**, intégration SOC_1 après consommation des briques P11 PASSED.
- **Brique 5S1 `./02-Donnees/` : CLOSE.** D-6, le Lot A et le Lot B sont intégrés dans le commit `a3c7a477dacf59fa07cad51157e2b3c239098a26`. Ce commit est présent sur `main` et `origin/main`.
- **Lot A de 5S1 : terminé.** Les échanges sur sa clôture ont masqué l’avancement réel du Lot B.
- **Lot B de 5S1 : recetté le 26/12/2026.** Registre v2.37 régénéré, **32 tests réussis** sur les six fichiers ciblés et dry-run final **0/0/0** avec compteurs stables **9/33**. C’est une subdivision de clôture de 5S1, pas la brique 5S2.
- **Brique 5S2 `./03-Application/Test/` : ACTIVE.** Le cadrage et le mapping ont été arbitrés le 27/12/2026. Le ré-ancrage SSOT, le correctif borné des quatre preuves P7, le nettoyage des fossiles du conftest, le mapping de **26 fichiers** puis le déplacement borné de P7 ont été recettés le 28/12/2026. **P7 rejoint `Moteurs_Modules_Fonctions/residential/` avec SHA-256 `2a132d6f7652e50f289e9cde06ab9d783a770aeb1968a4e2c4f79c89d07ed278` préservé**, et la racine `Test/` ne contient plus aucun `test_*.py`. La recette réelle produit **4 passed in 0.19s**, **172 passed in 10.93s** puis `VERIFY OK` sur 27 destinations. Le registre des exigences **v2.38 reste publié localement**, sans réécriture pendant le mapping, le geste P7 ou le geste MI_3. L’ancrage de MI_3 sur `test_exg_dem2_audit_foyer_bilan_nl` est **recetté fonctionnellement en section 10.12** : **1 passed in 0.43s**, **14 passed in 0.66s**, **172 passed in 11.43s**, dry-run **0/0/0**, puis **172 tests / 176 ancres / 78 EXG / 134 EXG / 41 dettes `auto`**. MI_3 est absente de la liste des 41 dettes. Les vues sont régénérées et le registre des modules est inchangé par idempotence. `git diff --check` est silencieux. Le nettoyage documentaire fait l’objet d’un **pré-inventaire en section 10.13**, puis de l’**inventaire réel et de l’outil 5S2-CLEAN-1 en sections 10.14 à 10.14.2** : dry-run initial refusé sans écriture, version corrigée validée sur fixture puis dry-run réel relu, 27 remplacements bornés, **apply/verify réels en section 10.14.3 et recette fonctionnelle verte en section 10.14.4, revue Git encore ouverte**. Aucun commit ni push.
- **Brique 5S3 `./03-Application/phases/` : planifiée** après clôture de 5S2.

### 2.2 Preuves conservées

| Témoin | Résultat conservé | Portée et limite |
|---|---|---|
| D-6, 23/12/2026 | 172 tests réussis, registre 0/0/0, 77 EXG ancrées, 175 ancres, aucun test nu ni ancre fantôme | Preuve historique du commit `47e95dc` |
| Canon de cadrage | `686dfb2`, registre v2.36, 135 EXG | Référence distante retenue le 25/12 |
| Dry-run du Lot A de 5S1 | 135 EXG, v2.36, **0 nouvelle / 0 disparue / 0 modifiée**, rejoué après le Lot A | Ne clôt pas les alertes de fond du registre |
| Plancher NonReg après Lot A | **136 passed, 36 deselected** | Résultat local fourni par l’opérateur |
| Suite complète après Lot A | **172 passed** | Résultat local fourni par l’opérateur |
| `git diff --check` après Lot A | Aucune erreur affichée | Contrôle documentaire, pas une preuve fonctionnelle |
| Couverture générée au canon | **77/135 EXG, 175 ancres** | Statistique générée, distincte des preuves d’exécution |
| Double dry-run du Lot B, 26/12/2026 | Candidat v2.37 : **0 nouvelle / 1 disparue / 13 champs modifiés** contre v2.36 ; rejeu contre candidat : **0/0/0**, sans métadonnée modifiée. Les deux fichiers : **134 EXG, declared 33, applied 9** | Preuve locale d’idempotence du builder après correction du compteur |
| Régénération du Lot B, 26/12/2026 | Registre du dépôt passé en **v2.37, 134 EXG uniques**, ABL_1 absente, `arbitrations_declared: 33`, `arbitrations_applied: 9` ; JSON valide et `git diff --check` propre | Écriture effectuée par le builder dans le clone de l’opérateur, sauvegarde préalable dans `/tmp` |
| Tests ciblés du Lot B, 26/12/2026 | **32 passed in 1.26s** sur les six fichiers P9/P10 et gouvernance demandés | Preuve locale ciblée, pas une nouvelle exécution de la suite complète |
| Dry-run post-écriture du Lot B, 26/12/2026 | **0 nouvelle / 0 disparue / 0 champ modifié**, aucune métadonnée modifiée, compteur **9/33** | Rejeu contre le registre v2.37 réellement écrit dans le clone |
| Suite après ré-ancrage SSOT, 28/12/2026 | **172 passed in 11.54s** depuis la racine du Workspace | Preuve d’amorçage autonome avec `03-Application/conftest.py` |
| Sonde en sous-répertoire, 28/12/2026 | **8 passed in 0.07s** pour `test_phase1_quality.py` copié dans `Test/_probe/`, puis sonde supprimée | Preuve d’indépendance à la profondeur pour ce fichier |
| Dry-run après ré-ancrage, 28/12/2026 | **134 EXG, 0/0/0, 9/33**, aucune métadonnée modifiée, sortie `/tmp/registry_dryrun.json` | Commande à chemins absolus. À cette étape, v2.38 était candidate non publiée et le registre courant restait v2.37 |
| Dry-runs P7 avant publication, 28/12/2026 | **134 EXG, 0 nouvelle / 0 disparue / 3 champs modifiés** sur MI_2 (`critere`, `recette`, `test`) ; compteurs **33 → 34** et **9 → 10** | Résultat initial puis rejeu après correction documentaire de `valeur_spec` à `inspection`. Aucun fichier du dépôt modifié pendant ces dry-runs |
| Publication locale v2.38, 28/12/2026 | Registre écrit par le builder après autorisation explicite : **134 EXG uniques, 34/10, MI_2 `auto`**. Sauvegarde `/tmp/registry_exigences.before-p7-v2.38.json`. Rejeu post-écriture : **0/0/0**, aucune métadonnée modifiée, compteur stable **10/34** | Publication locale seulement, sans commit ni push |
| Recette pytest finale après v2.38, 28/12/2026 | **4 passed in 0.17s** sur `test_phase7_residential.py`, puis **172 passed in 11.11s** sur `03-Application/Test` | Exécution locale dans le venv `mlops_314`. La première recette avant publication avait produit 4 passed in 0.21s et 172 passed in 14.62s |
| Régénération finale des vues après v2.38, 28/12/2026 | **28 specs régénérées**, **172 tests**, **175 ancres**, **77/134 EXG ancrées**, **0 fantôme / 0 non conforme / 0 test nu** ; registre des modules inchangé par idempotence | `registry_tests.json` est régénéré contre v2.38. `git diff --check` sans sortie. Les **42 EXG `auto` sans test** restent une dette distincte et inchangée |
| Nettoyage borné du conftest, 28/12/2026 | Contrôle AST : **27 clés uniques**, doublon identique supprimé, en-tête réancré et aucun `EXG-OR` dans le fichier. Recette opérateur : **4 passed in 0.17s**, puis **172 passed in 10.96s** ; **28 specs régénérées**, compteurs **172/175/77** et zéro défaut d’ancrage | Preuve locale dans `mlops_314`, détaillée en section 10.8. Vues à jour, registre des modules inchangé, **42 dettes `auto` inchangées** et `git diff --check` propre. Aucune écriture de registre ni nouveau dry-run lors de ce geste |
| Application bornée du mapping 5S2, 28/12/2026 | Dry-run puis **26 déplacements**, SHA-256 préservé pour chaque fichier. Recette : **2 passed in 0.19s**, **4 passed in 0.17s**, **172 passed in 11.57s**, puis `VERIFY OK`. **28 specs**, compteurs **172/175/77**, zéro défaut d’ancrage et 42 dettes inchangées | Preuve locale détaillée en section 10.9. P7 reste sur place. Domaines corrigés : **AR 4, CT 4, HW 12, IN 4, MET 25, QU 29, SE 33, SH 12, TEC 49**. `registry_tests.json` régénéré, `registry_exigences.json` v2.38 non réécrit, `git diff --check` propre |
| Application et recette P7, 28/12/2026 | Dry-run puis **un déplacement réel**, SHA-256 `2a132d6f7652e50f289e9cde06ab9d783a770aeb1968a4e2c4f79c89d07ed278` préservé. Recette opérateur : **4 passed in 0.19s**, **172 passed in 10.93s**, **28 specs**, compteurs **172/175/77/134/42**, zéro défaut d’ancrage puis `VERIFY OK` sur **27 destinations** | Preuve réelle dans `mlops_314`, détaillée en section 10.11. Racine `Test/` sans `test_*.py`, domaines inchangés, registre des modules non reposé par idempotence, `registry_exigences.json` v2.38 non réécrit, `git diff --check` propre. Aucun commit ni push |
| Préparation MI_3 sur l’existant, 28/12/2026 | Fichier complet de **275 lignes**, SHA-256 `fd84db0b7a67a41f0ad0fcc7a462692a2d622c599a5a261ddd08425deca9b38f`. Contrôle AST : **14 tests inchangés**, seule `test_exg_dem2_audit_foyer_bilan_nl` modifiée, ancre MI_3 détectée par la regex du builder et en-tête `# Exécute` conforme aux **11 EXG** couvertes. Simulation initiale : **172/176/78/134/41** | Preuve de préparation historique en section 10.12. À cette étape, aucun pytest réel n’était revendiqué et FastAPI était absent du sandbox. Recette réelle consignée dans le témoin suivant |
| Recette fonctionnelle MI_3, 28/12/2026 | **1 passed in 0.43s**, **14 passed in 0.66s**, **172 passed in 11.43s**. Dry-run : **134 EXG, 0/0/0**, **34 déclarés / 10 appliqués**, sortie `/tmp/registry_dryrun.json`, aucun fichier du dépôt modifié par ce dry-run. `build_all.py` : **28 specs**, **172 tests / 176 ancres / 78 EXG / 134 EXG / 41 dettes**, zéro fantôme, non-conformité ou test nu | Preuve réelle dans `mlops_314`, section 10.12. MI_3 absente des 41 dettes. Registre des modules inchangé par idempotence, vues à jour et `git diff --check` silencieux. Hash du fichier destination et décompte détaillé des domaines non fournis dans le journal. Aucun commit ni push |
| Pré-inventaire du nettoyage 5S2, 28/12/2026 | Outil Python de **383 lignes**, SHA-256 `de7d9285d6fd0348490571b45d637aa21e5bab2255c86656e26344804920c646`. Fixture synthétique de **10 fichiers** et reconstruction de **47 fichiers dont 37 Python et 27 tests**, empreintes avant/après identiques. Pré-inventaire : **16 chemins complets différents + 1 basename**, **1 référence de spec**, **2 lignes config.py**, **4 prose + 1 métrique à revoir**, **0 import legacy top-level** dans les sources examinées | **Préparé sur copies fournies, non confirmé dans le clone**, section 10.13. Aucun nettoyage, pytest, dry-run registre ou Git réel revendiqué pour ce geste. Les registres n’étaient pas inclus dans la reconstruction |
| Fichier swap `.config.py.bkpswp` | Supprimé au canon `686dfb2` | Point historique clos |

Les tests du Lot A de 5S1 ont été exécutés sur un arbre de travail contenant des modifications locales. Ils ne constituent pas une preuve isolée du HEAD propre. La présente consolidation documentaire n’a pas rejoué ces contrôles et ne leur attribue pas de nouvelle date d’exécution.

## 3. Vision et découpage de la Vague 4

P9 et P10 ont livré des briques isolées : sas HITL, EOL, `llm_bridge`, métrique et atteignabilité. P11 arme les briques techniques restantes. P11B les consomme pour rendre le SOC_1 observable de bout en bout.

| Phase | Statut | Contenu | Clôture |
|---|---|---|---|
| **P11, briques techniques et arbitrage** | **ACTIVE** | D-6 réalisée, Gardien ABox, simulateur ETI, abaque 4 couches, benchmark, amorçage clone vierge | **GO/NO-GO chiffré** |
| **P11B, intégration SOC_1** | **Planifiée** | Rapport CTXT1/2/3, boucle de remédiation, réévaluation, clôture vérifiée, MTTR, non-régression, consolidation AB6, adaptateur front EOL_4 | Démonstrateur SOC_1 complet sur `fonc_03` |

Le split répond à GOU_4 : environ 15 à 16 EXG candidates initiales pour un budget d’environ 10, puis 10 EXG P11 et un aperçu P11B séparé. Le nom **P11B** est acté. Aucun identifiant P12+ n’est réutilisé ou renuméroté.

Le rapport évolutionné, la boucle de remédiation et la clôture vérifiée appartiennent à **P11B**, pas à P11.

### Récit cible de P11B

L’analyste ouvre le démonstrateur sur `fonc_03` (ancien récit `so2`). Le rapport classe les findings par contexte CTXT1/2/3 selon vulnérabilité et exploitabilité. Il simule un durcissement en lecture seule, applique lui-même la remédiation retenue, réévalue, puis clôt avec MTTR et courbe de dette. Une régression réintroduit l’exposition et rouvre le finding. La veille des connaissances externes reste une activité continue de catalogage M2, sans ingestion en bloc.

## 4. Arbitrages actés

### 4.1 Cadrage P11

1. **Split P11 / P11B** : briques techniques puis intégration, sans réutilisation des IDs de phase.
2. **D-6 exécuté** : la structure courante est `Source_Gene_Graph`, `Coffre`, `Configuration_init_terrains`, `Workset`. Les anciennes cibles `Master_Graphes`, `Input_Socle`, `Terrains_Recette` et `Entrees_Application` sont abrogées.
3. **Gardien ABox v1 inclus dans P11** : propose-only, HITL obligatoire, Workset uniquement, primauté du formel, preuve et confiance portées. L’entraînement consomme les approbations et les rejets de l’audit trail.
4. **GOU_4** : 10 EXG P11 au registre v2.36, aperçu P11B séparé.
5. **Benchmark** : rdflib contre Oxigraph, store SPARQL natif restant W3C. Neo4j/n10s reste un comparatif documentaire des pertes sémantiques et du verrouillage écosystème, sans brique de traduction. La question Neo4j réelle reste conditionnée par P15.
6. **Abaque couche 4** : la distribution reste une extrapolation déclarée. Le GO/NO-GO porte sur des mesures rejouables, pas sur une intuition.

| Option de benchmark | Ce qu’elle prouve | Décision |
|---|---|---|
| rdflib seul | Ligne de base du standard pur, limites Python et RAM | Conservé comme référence |
| rdflib + Oxigraph | Gain d’un store natif tout en restant W3C | **Retenu** |
| Neo4j/n10s | Coût d’une rupture vers un graphe de propriétés | Comparatif documentaire seulement |

### 4.2 Doctrine des données et nommage courants

| Sujet | Décision active |
|---|---|
| Coffre | **Quatre zones TLP** : AMBER, RED, CLEAR, GREEN |
| Workset | **Trois zones SSOT** : AMBER, RED, CLEAR, **sans GREEN** |
| Terrains fonctionnels | Manifestes `fonc_01.json`, `fonc_02.json`, `fonc_03.json` présents au canon |
| Terrains d’intégration | Manifestes **`int_XX`**, famille réservée à P11B, aucun manifeste présent au canon |
| Ontologie de référence | Marque documentaire **`Ref_`**, pseudo-terrain **`Ref`** dans le SSOT |
| Fichiers RDF | `DKG_<Structure>_[<Terrain>]_<Complément>[_vN].ttl` |
| Récit et terrains | `so1`, `so2`, `so3` sont des identifiants de récit, pas des manifestes. **`so2` correspond à `fonc_03`** |
| Versionnement | Git et tags de rejeu. La phase est une métadonnée de traçabilité, pas un principe de tri ou de version des données |
| Pinning | Fichier + version dans les manifestes, promotions arbitrées, pas de copie silencieuse |
| Contrat de terrain | Conformité SHACL de la sélection validée au montage, fail-fast |
| Inférences | Non persistées dans la doctrine livrée par D-6 |

### 4.3 Conventions méthode conservées

- Une **phase** peut se décomposer en **briques techniques**, puis en **briques 5S** lorsque des chantiers de remise en sens sont nécessaires. Une brique 5S est bornée par un périmètre et peut porter sur la documentation, les données, le code ou les tests. Elle ne se confond ni avec une phase ni avec une vague.
- Les **lots A et B** sont des subdivisions internes de clôture de la **brique 5S1**. Ils ne sont ni des phases ni des briques 5S2 ou 5S3.
- Les lots A et B de 5S1 n’ont créé **aucune nouvelle EXG**. Leur rattachement documentaire est `EXG-FWK-P11-REF_1`.

| Brique 5S | Périmètre canonique | Objet |
|---|---|---|
| **5S1** | `./02-Donnees/` | Doctrine, structure et consommateurs des données, puis clôture par les lots A et B |
| **5S2** | `./03-Application/Test/` | Capitalisation et ventilation des tests |
| **5S3** | `./03-Application/phases/` | Remise en sens des modules et scripts de phases |

- Convention tracée le 23/12 : `recette: auto` désigne une **recette cible dont le test reste à créer** ; `prevue` réserve le statut aux exigences repoussées à une phase ultérieure ; `inspection` et `visuelle` décrivent les recettes non automatisées. Les valeurs réellement présentes et leurs écarts sont traités en section 8, sans correction automatique.
- Une dette `auto sans test` peut être nominale pendant une phase ouverte, mais elle doit être fermée ou explicitement arbitrée à la consolidation de fin de vague.
- Toute évolution de la doctrine des données ou du référentiel des assistances met à jour le **TSV corpus LLM d’ARCHITECTURE §7 dans le même geste**, afin qu’une session suivante n’enseigne pas l’abrogé.
- Aucune convention implicite. Les registres générés ne sont jamais édités manuellement.

## 5. Modélisation et inventaire SSOT

### 5.1 Structure courante

```text
02-Donnees/
├── Source_Gene_Graph/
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
└── Workset/
    ├── TLP_AMBER_TBox/
    ├── TLP_RED_ABox_Int/
    └── TLP_CLEAR_ABox_Ext/
```

La source unique de vérité est `03-Application/core/config.py`. Ne pas l’importer pour une inspection documentaire read-only : son import peut créer des répertoires.

Constantes à réutiliser sans duplicata : `DIR_SOURCE_GENE_GRAPH`, `DIR_COFFRE`, `DIR_COFFRE_GRAPH`, `DIR_COFFRE_NON_GRAPH`, `DIR_CONFIGURATION_INIT_TERRAINS`, `DIR_WORKSET`, les constantes de terrains et les chemins épinglés existants.

### 5.2 Contrats transverse issus de D-6

- Pinning fichier + version et promotions arbitrées pour le Coffre.
- Résolution de la production et des fixtures par les **mêmes constantes**.
- Union hors ligne : une source externe absente ne supprime jamais l’exposition locale.
- Double référence conservée pour `fonc_02` : `ABOX_INT_FONC_02_PATH` pour l’inventaire pur et `ABOX_P2_CYBERCHAIN_PATH` pour le livrable CyberChain. Même sujet métier ne signifie pas contrat identique.
- Workset jetable, sans zone GREEN au canon. Le Coffre GREEN contient les produits explicitement épinglés par le SSOT.
- `.private/` reste à la racine, TLP:RED implicite et non versionné.

### 5.3 Modélisation sémantique P11 / P11B

- Aucune nouvelle TBox n’est attendue en P11 dans le cadrage consolidé. Le Gardien ABox travaille sur l’ABox Interne via un delta Workset.
- L’abaque et le benchmark produisent des **données de mesure**, pas des triplets du Master.
- Le simulateur réutilise `DemoConfig` : foyer 5, startup 60, pme 250, eti 800 actifs, ainsi que `SIMULATION_OUTPUT_DIR`, `DELTA_BUFFER_PATH` et `WORKSET_HITL_AUDIT_LOG_PATH`.
- P11B devra cadrer précisément tout ajout éventuel comme `dkg:MitigationState`, dans un vocabulaire fermé et additif. Ce point n’est pas acté par la présente consolidation.
- La resynchronisation éventuelle entre la référence Demo et le Socle reste une promotion arbitrée distincte, candidate à P11B, jamais une copie silencieuse.

## 6. EXG P11 et séquencement

Les dix EXG suivantes sont **existantes au registre v2.36**, non candidates.

| ID | Essence du contrat | Recette au registre |
|---|---|---|
| `EXG-FWK-P11-REF_1` | Structure D-6 posée via le SSOT, aucune référence morte, rejeu témoin | `auto` |
| `EXG-FWK-P11-GAR_1` | Détection hybride v0, repli déterministe et audit HITL des approbations/rejets | `auto` |
| `EXG-FWK-P11-GAR_2` | Delta ABox proposé via `hitm_gateway`, vocabulaire déclaré, formel premier | `auto` |
| `EXG-FWK-P11-GAR_3` | Modèle local v1 propose-only, preuve et confiance, dégradé sans token | `auto` |
| `EXG-TEC-P11-SIM_2` | Simulateur ETI aligné SSOT, volumes synthétiques et sorties jetables | `auto` |
| `EXG-TEC-P11-ABA_1` | Abaque 4 couches chiffré, volumétrie déclarée en Air-Gapped | `auto` |
| `EXG-TEC-P11-ABA_2` | Empreinte RAM réelle mesurée, modèles IA locaux inclus | `auto` |
| `EXG-TEC-P11-BEN_1` | Protocole de charge rejoué et résultats reproductibles | `auto` |
| `EXG-FWK-P11-AMO_1` | Amorçage sur clone vierge, Workset absent et `.private` absent | `auto` |
| `EXG-FWK-P11-ARB_1` | Décision GO/NO-GO documentée à partir des mesures | `inspection` |

| Étape bornée | Contenu | État consolidé |
|---|---|---|
| Seq0 | D-6, `REF_1` | **Réalisée**, témoin `47e95dc` |
| Seq1 | Gardien ABox v0, `GAR_1`, `GAR_2` | Pilotage et recette technique à renseigner ici |
| Seq2 | Simulateur ETI et abaque, `SIM_2`, `ABA_1`, `ABA_2` | Pilotage et recette technique à renseigner ici |
| Seq3 | Benchmark et GO/NO-GO, `BEN_1`, `ARB_1` | Clôture chiffrée à renseigner ici |
| Seq4 | Gardien ABox v1, `GAR_3` | Après récolte suffisante de l’audit trail |
| Seq5 | Amorçage clone vierge, `AMO_1` | Durabilité CI à recetter |
| Continu | Veille des connaissances externes, catalogage M2 | Sans nouvelle EXG ni ingestion en bloc |

Les lots A et B de la brique 5S1 ne modifient pas ce tableau. Toute correction du champ `recette` passe par la spec source, un arbitrage écrit et un dry-run séparé.

## 7. P11B : aperçu planifié

- `RAP_1` : rapport évolutionné CTXT1/2/3.
- `REM_1` : boucle de remédiation, what-if en lecture seule et application opérateur seule.
- `REM_2` : réévaluation post-mitigation, exploitabilité à zéro tandis que la vulnérabilité reste tracée.
- `CLO_1` : clôture vérifiée, MTTR, dette et réouverture sur régression.
- `CON_2` : consolidation périodique AB6 et courbe de dette.
- Adaptateur front EOL_4 : prévu dans le découpage P11B, tandis que sa valeur `recette` et son rattachement exact restent à régulariser dans le backlog de gouvernance.

Le cadrage détaillé de P11B s’ouvrira après clôture de P11, en consommant les chiffres réellement produits.

## 8. Synthèse de la brique 5S1 : D-6 et lots de clôture

### 8.1 D-6 : résultat historique de la brique 5S1

| Indicateur | Avant | Après D-6 |
|---|---:|---:|
| Collecte des tests | 20 erreurs | 0 erreur |
| Suite complète | Non jouable | 172 réussites, 0 échec |
| Exigences au registre | 135 | 135 |
| Nouvelles / disparues / modifiées | À vérifier | 0 / 0 / 0 |
| Ancres fantômes et tests sans exigence | À vérifier | 0 / 0 |
| Volumes de données | Dispersés | Coffre unique par zone de diffusion |

Le commit témoin `47e95dc` contient 103 fichiers changés, 2 150 insertions et 1 015 suppressions. Il a été commité et poussé sur `main` le 23/12/2026.

| Étape 5S | Résultat observable |
|---|---|
| **Seiri, trier** | Anciens emplacements, constantes abrogées et artefacts redondants sortis du pilotage courant |
| **Seiton, ranger** | Graphes regroupés par diffusion, terrains déclarés, Workset isolé |
| **Seiso, nettoyer** | Références résiduelles, exports manquants, messages et métriques corrigés |
| **Seiketsu, standardiser** | Noms épinglés, configuration centrale et chargement par manifeste |
| **Shitsuke, entretenir** | Dry-run, tests, vues générées et rejeu témoin exigés |

Défauts structurels corrigés et leçons durables :

1. Une migration commence par l’inventaire des **consommateurs**, pas par le déplacement des fichiers.
2. La source unique de vérité expose **tous** les chemins consommés, sous une forme directement importable.
3. Production et fixtures résolvent les données par le **même mécanisme**. Les tests patchent des constantes, pas des répertoires contournés.
4. Une source CTI absente dégrade un enrichissement, jamais l’exposition locale.
5. Un terrain d’exécution et un livrable de recette ne sont fusionnables que si leurs contenus et contrats sont identiques.
6. Une métrique doit rendre visible une perte de périmètre, pas seulement une erreur d’exécution. Le repli sur attribut absent distingue « absent sur ce déploiement » et « abrogé par migration ».
7. Toute suppression ou fusion de fichiers se prouve par un `diff` sur les contenus versionnés.
8. Les contrôles de fin de migration couvrent le code, les messages utilisateur et la documentation.
9. Un chantier n’est clos que par des témoins rejoués : tests, registre, vues et état Git lorsque ce dernier est pertinent pour le geste demandé.

**Limite conservée :** D-6 n’a pas audité individuellement chaque fichier des phases 1 à 7.

### 8.2 Lot B de clôture de 5S1 : diagnostic, corrections et recette

Le Lot A a été implémenté localement par l’opérateur sur six fichiers : README racine, README `02-Donnees`, ARCHITECTURE, ROADMAP, SCENARIO et présent carnet. Le bilan canonique de la brique 5S1 a été restauré depuis HEAD après détection d’une suppression dans le staging.

**Le Lot B est recetté localement le 26/12/2026.** Les contrôles de fin de Lot A avaient masqué son avancement réel. Le diagnostic initial ci-dessous est une **lecture historique au canon `686dfb2`**. Les dry-runs successifs sont conservés pour la chronologie en section E ; la recette finale et sa portée sont consignées en section F. La mention « revue Git de clôture reste à faire » décrivait l’état au 26/12, avant le commit `a3c7a477dacf59fa07cad51157e2b3c239098a26`.

#### A. Constat sur la métadonnée `16 / 26`

- `arbitrages.json` contient **26 entrées** au canon ; `registry_exigences.json` porte encore **`arbitrations_applied: 16`**.
- Dans `build_registry.py`, cette métadonnée est produite par `len(arbitrations)`. Elle compte donc les **entrées déclarées**, pas les décisions effectivement appliquées aux EXG.
- `compare_to_current()` compare les champs des EXG, mais **pas cette métadonnée**. Le dry-run `0/0/0` ne détecte donc pas cette dérive.
- Chronologie constatée : `b5eedaa` = 16 entrées / métadonnée 14 ; `47e95dc` = 23 / 16 ; `e13efe9` et `686dfb2` = 26 / 16. Le registre a été généré avec une version plus ancienne du fichier d’arbitrages, puis celui-ci a été enrichi sans régénération synchronisée.
- Sur les 26 entrées, **9 sont des instructions machine reconnues** par `apply_arbitrations` (entrées 1 à 7, 13 et 14) et **17 sont documentaires ou non reconnues**. Une instruction reconnue ne prouve pas encore qu’elle a modifié une EXG.

**Décision arbitrée le 26/12 :** distinguer `arbitrations_declared` (total des entrées) et `arbitrations_applied` (opérations réellement appliquées, comptabilisées par `apply_arbitrations`), puis faire comparer ces métadonnées par le dry-run. Une simple régénération à `26` est écartée, car elle reproduirait le défaut de sens du nom actuel.

#### B. Preuves et sort proposé des six EXG

Le contrat de méthode est explicite : `auto` désigne une recette automatisée cible, dont le test peut rester à créer ; `prevue` signifie **reportée à une phase ultérieure** ; `inspection` et `visuelle` décrivent les recettes non automatisées.

| EXG | Constat et preuve lue | Correction proposée | État |
|---|---|---|---|
| `EXG-FWK-P10-ABL_1` | `recette = absorbee_par_BQ4`, valeur hors contrat. Le critère renvoie à TBX_1/TBX_2 ; les tests de `test_phase10_exposition.py` ancrent TBX_1/TBX_2, pas ABL_1 directement. Le reliquat agent résidentiel est porté par LKG. | **Supprimer le bloc ABL_1 et toutes ses occurrences dans les fichiers `SPC-*.md`**, y compris les renvois et mentions historiques. Tracer une décision `absorbee` dans `arbitrages.json`, avec TBX_1/TBX_2 comme EXG absorbantes et le reliquat LKG. ABL_1 disparaît du registre à la régénération. **Aucune valeur `absorbee` dans `recette`.** | **Appliqué : ABL_1 absente des specs et du registre v2.37** |
| `EXG-FWK-P10-EOL_4` | `recette = reportee_P11`, valeur hors contrat. Le carnet courant rattache l’adaptateur front à **P11B**. | `recette: prevue`, titre/critère et champ `test` alignés sur **P11B/INTÉGRATION**. | **Appliqué : `prevue`, report P11B** |
| `EXG-FWK-P10-MET_1` | Le nom de fichier est dans `recette`, champ `test` vide. Quatre tests lisent sévérité effective, couverture des contrôles avec SHACL/SPARQL, score borné, what-if et plancher. | `recette: auto` ; déplacer `test_phase10_exploitability.py` et sa description dans `test`. | **Appliqué et recetté le 26/12** |
| `EXG-FWK-P10-REQ_1` | Le nom de fichier est dans `recette`. Quatre tests lisent booléen déterministe, deux lectures du chemin, composite contextuel, what-if et lecture pure. | `recette: auto` ; conserver la description dans `test` en y ajoutant `test_phase10_reachability.py`. | **Appliqué et recetté le 26/12** |
| `EXG-FWK-P10-FOND_1` | `recette: prevue` alors que l’exigence est courante en P10. Le test indexé prouve la structure du record SMBv1, ses huit prédicats, TLP:CLEAR, la source, la date et six records homogènes. Il ne prouve pas à lui seul **tout le SHACL du jeu**, le **rejeu idempotent d’eol_engine** ni toute la **séparation EOL/menace** exigés par le critère. | `recette: auto` comme **cible encore partielle**, avec les trois compléments explicitement listés dans `test` et transférés à 5S2. Ne pas déclarer le critère clôturé sur la seule ancre existante. | **Appliqué : `auto` cible partielle, compléments explicitement conservés en 5S2** |
| `EXG-FWK-P9-LLM_1` | **Le besoin est fait.** Le test P9 prouve le socle propose-only. Les quatre tests de `test_phase10_moulage.py` prouvent le moulage TTL sur le vocabulaire déclaré, l’échec sonore hors vocabulaire avec évolution via le sas HITL, le mode dégradé déterministe et l’absence d’écriture directe. P10 est close ; il ne faut pas rouvrir P9 ou P10. | Passer `recette` à **`auto`**, avec un champ `test` qui renvoie aux preuves P9 et P10-LLM_1M. **Aucun report en P11 ou P11B**, aucune nouvelle EXG. | **Appliqué et recetté : besoin fait, aucun report P11/P11B** |

#### C. Plan pratique appliqué, fichier par fichier

Le plan suivant a été appliqué dans le clone local du projet. Les sections historiques sont conservées, sauf les occurrences de l’EXG absorbée, qui sont retirées des fichiers `SPC-*.md`. **Règle arbitrée par l’opérateur : une EXG absorbée n’apparaît plus dans une spec et ne conserve aucun statut. Elle est retirée du registre ; sa trace reste dans `arbitrages.json` et les EXG absorbantes portent seules sa couverture.**

| Ordre | Fichier | Action exacte |
|---:|---|---|
| 1 | `00-Projet/README_METHODE.md` | **Ne pas ajouter de valeur `absorbee` à `recette`.** Ajouter la règle de gestion : une EXG absorbée est retirée de sa spec et disparaît du registre ; l’arbitrage d’absorption nomme les EXG absorbantes et le reliquat éventuel ; seules celles-ci portent la couverture. |
| 2 | `01-Principes_Spécifications/TRANSVERSAL/SPC-FWK-P10-Exposition_01.md` | **MET_1** : ajouter dans `test` le fichier `test_phase10_exploitability.py` et ses quatre objets de preuve, puis mettre `recette: auto`. **REQ_1** : ajouter `test_phase10_reachability.py` dans `test`, puis mettre `recette: auto`. **ABL_1** : retirer toutes ses occurrences, y compris son entrée dans `renvois`, sa mention dans le critère de sortie et la référence dans le test LKG_2 ; formuler ce dernier sur les relations Service/SoftwareComponent sans identifiant absorbé. |
| 3 | `01-Principes_Spécifications/TRANSVERSAL/SPC-FWK-P10-EOL.md` | **FOND_1** : `recette: auto` ; dans `test`, conserver le test de structure existant et lister comme restant en 5S2 le SHACL complet, le rejeu idempotent d’eol_engine et la séparation EOL/menace. **ABL_1** : supprimer tout le bloc `exigences` la concernant et sa mention dans l’historique de la spec, sans la remplacer par un statut. **EOL_4** : `recette: prevue` ; aligner description active, titre, critère et `test` sur **P11B/INTÉGRATION**. |
| 4 | `01-Principes_Spécifications/TRANSVERSAL/SPC-FWK-P9-Briques_Coeur_01.md` | **LLM_1** : `recette: auto` ; dans `test`, référencer le test propose-only P9 et les quatre tests de `test_phase10_moulage.py` portant LLM_1M. Écrire **besoin fait, aucun report P11/P11B**. Ne pas rouvrir les autres EXG P9/P10. |
| 5 | `01-Principes_Spécifications/arbitrages.json` | Conserver les 26 entrées existantes. Ajouter **six entrées datées**, une par EXG concernée. Pour ABL_1, ajouter `decision: absorbee`, les EXG absorbantes TBX_1/TBX_2 et le reliquat LKG ; cette décision succède à l’entrée 13 sans l’effacer. Ajouter les cinq autres corrections et **une entrée documentaire** pour les compteurs du builder. Total attendu : **33 entrées déclarées**. |
| 6 | `04-Scripts/build_registry.py` | Faire renvoyer par `apply_arbitrations` le nombre d’opérations machine réellement traitées et la liste des entrées non appliquées. Générer `arbitrations_declared = len(arbitrations)` et `arbitrations_applied = <compteur réel>`. Reconnaître `decision: absorbee` comme **retrait de l’EXG du registre avec renvoi vers les EXG absorbantes**, distinct d’une abrogation métier et sans statut de recette. Étendre le dry-run pour comparer les métadonnées, afficher les entrées non appliquées et ne pas signaler ABL_1 comme disparition non arbitrée. Définir « appliquée » : override sur une EXG de la collecte, abrogation ou absorption d’une EXG présente dans cette collecte, conservation effectivement réinsérée ; une entrée documentaire n’est pas comptée. Le compteur doit être indépendant du registre comparé pour rester identique lors des dry-run consécutifs. |

#### D. Commande historique de dry-run, sans écrire le registre

```bash
python3 04-Scripts/build_registry.py \
  --version 2.36 \
  --specs-dir 01-Principes_Spécifications \
  --arbitrations 01-Principes_Spécifications/arbitrages.json \
  --compare 01-Principes_Spécifications/registry_exigences.json
```

Résultat attendu à relire : **0 EXG nouvelle, 1 EXG disparue (`EXG-FWK-P10-ABL_1`, absorption arbitrée)** et **134 EXG** dans le registre temporaire. Les cinq autres EXG corrigées et les métadonnées d’arbitrages doivent être les seuls autres changements. Le fichier temporaire produit hors du dépôt et la sortie de commande sont à coller dans ce carnet.

**Consigne historique dépassée.** À cette étape, seule la lecture du dry-run était autorisée. L’opérateur a ensuite donné explicitement l’autorisation de régénérer le registre en v2.37 et de lancer les six fichiers de tests. Leur résultat est consigné en section F. Aucun commit n’a été autorisé.

**Statut dans l’environnement de conversation :** aucun clone local ni PyYAML n’y est disponible ; les modifications et commandes ci-dessous ont été exécutées par l’opérateur dans son propre clone.

#### E. Premier dry-run réel de l’opérateur : résultat partiel historique

Contrôles obtenus dans le clone de l’opérateur :

- `arbitrages.json` est un JSON valide ;
- `grep` ne trouve plus `EXG-FWK-P10-ABL_1` dans les fichiers `SPC-*.md` ;
- la collecte trouve **134 EXG déclarées** ;
- le registre temporaire contient **134 EXG** et **ABL_1 est absente** ;
- le rapport affiche **0 nouvelle / 1 disparue (`ABL_1`) / 1 champ modifié (`EXG-FWK-P10-LKG_2.test`)**.

Points bloquants constatés :

1. **Le builder n’est pas encore corrigé.** `arbitrations_declared` vaut `None` et `arbitrations_applied` vaut **27**, ce qui correspond à l’ancien calcul `len(arbitrations)`. Le fichier contient donc actuellement **27 entrées**, et non les 33 prévues après toutes les additions.
2. **L’absorption n’est pas encore reconnue par le builder.** L’ancienne entrée 13 produit `OVERRIDE sur EXG absente des specs : EXG-FWK-P10-ABL_1`, et le rapport termine par l’avertissement de disparition non arbitrée.
3. **Les cinq autres corrections de specs ne sont pas encore visibles dans le diff** : EOL_4, MET_1, REQ_1, FOND_1 et LLM_1. Seule la correction de `LKG_2.test` apparaît, en plus du retrait d’ABL_1.

**Décision de pilotage initial : ne pas régénérer v2.37 avant un dry-run complet avec le builder corrigé.**

Suivi des étapes dans le clone de l’opérateur :

- **Étape 1 terminée** : les trois specs ont été modifiées par le script contrôlé pour MET_1, REQ_1, FOND_1, EOL_4 et LLM_1.
- **Étape 2 terminée** : `arbitrages.json` est valide, contient **33 entrées** et les sept décisions datées du 26/12 attendues.
- **Étape 3 terminée** : le builder a été patché, sa syntaxe Python est valide, les fonctions `absorbee` et les deux compteurs sont présents, et `git diff --check` ne signale rien.
- **Étape 4, README terminée** : l’ancienne définition `absorbee` a été supprimée et la règle de retrait est présente.
- **Dry-run fonctionnel obtenu** : 134 EXG, 0 nouvelle / 1 disparue / 13 champs modifiés attendus, `arbitrations_declared: 33`, ABL_1 absente et aucun avertissement bloquant.
- **Correctif de rejeu alors encore requis** : le premier compteur corrigé dépendait du registre comparé et serait passé de 10 à 9 après régénération. Ce point a été résolu puis recetté en section F.

#### F. Recette finale du Lot B, 26/12/2026

- **Compteur rendu indépendant du registre comparé** : `existed = bool(entry)`. La syntaxe Python a été validée par `ast.parse`.
- **Double dry-run temporaire concluant** : contre v2.36, le candidat affiche **0 nouvelle / 1 disparue (`ABL_1`) / 13 champs modifiés**, avec les métadonnées attendues. Le rejeu contre ce candidat affiche **0/0/0**, sans ligne `MÉTADONNÉE`. Les deux JSON contiennent **134 EXG**, `arbitrations_declared: 33` et `arbitrations_applied: 9`. Les **24 entrées non appliquées** sont historiques ou documentaires.
- **Registre réellement régénéré par le builder** : `registry_exigences.json` est passé en **v2.37**, avec **134 EXG uniques**, ABL_1 absente et les compteurs **33/9**. Le contrôle JSON et `git diff --check` sont verts. Sauvegarde préalable : `/tmp/registry_exigences.before-lotb-v2.37.json`.
- **Tests ciblés verts** : `test_phase10_exploitability.py`, `test_phase10_reachability.py`, `test_dette_gouvernance.py`, `test_phase9_llm_bridge.py`, `test_phase10_moulage.py` et `test_phase10_exposition.py` produisent **32 passed in 1.26s**. Journal : `/tmp/dkg-lotb-pytest.txt`.
- **Dry-run post-écriture vert** : contre le registre v2.37 réellement écrit, le builder produit **0 nouvelle / 0 disparue / 0 champ modifié**, aucune modification de métadonnée et le même compteur **9/33**. Sortie temporaire : `/tmp/registry_lotb_postwrite.json`.
- **Portée** : preuves obtenues dans l’arbre de travail local de l’opérateur. Les six fichiers de tests constituent une recette ciblée, pas une nouvelle suite complète. Aucun commit ni push n’a été effectué.

**Conclusion historique au 26/12/2026 : le Lot B est recetté localement.** Les critères fonctionnels de sortie sont satisfaits. Les dettes `42 auto`, `candidate_99`, les compléments de FOND_1 en 5S2 et le report d’EOL_4 en P11B restent explicitement ouverts et hors de cette recette.

**Rectificatif de statut au 28/12/2026 :** le commit de clôture a depuis été confirmé sur `main` et `origin/main`. Le Lot A et le Lot B sont intégrés dans `a3c7a477dacf59fa07cad51157e2b3c239098a26`, présent sur `main` et `origin/main`. Les mentions antérieures « revue à faire » et « aucun commit ni push » décrivent uniquement l’état avant ce commit.

### 8.3 Dettes explicitement hors des lots A/B de 5S1

| Dette | Périmètre | Disposition |
|---|---|---|
| Dette globale de 41 exigences `auto` sans test après MI_3 | Hors lots A/B de 5S1, sauf les cas explicitement listés en section 8.2. Solde antérieur : 42 avant la recette MI_3 | Backlog de gouvernance dédié, sans masquer le solde |
| Contenu `candidate_99` dans `DKG_SKOS_Ref_Socle.ttl` | Hors lots A/B de 5S1 | Arbitrage métier avec le consolidateur SKOS, analyse SPARQL/rdflib, pas grep de contenu TTL |

Ces deux dettes ne doivent pas être ajoutées silencieusement au périmètre du Lot B. Leur traitement fera l’objet d’arbitrages dédiés.

## 9. Devenir des fichiers fournis

| Source fournie | Synthesis retenue |
|---|---|
| `proposition-5s-2-carnet-phase11.md` | Base récente intégrée, avec statuts obsolètes mis à jour |
| `Phase11_content.md` et `Phase11_content_old.md` | Doublons exacts de l’ancien cadrage. Apports encore utiles intégrés : personas, récit, critères EXG, séquence et conventions. Statuts v2.35 et anciennes cibles abrogés |
| `5s-2-index-des-propositions-et-recette.md` | Version la plus récente de l’index. Preuves, limites et alertes intégrées |
| `Brique_5s2_index-des-propositions.md`, `Brique_5s2_index-des-propositions_2.md`, `Brique_5s2_cadrage.md` | Versions antérieures du même index. Aucun contenu unique actif supplémentaire retenu |
| `bilan-5s-1-doctrine-des-données-v2.md` et `Brique_5s1_bilan_v2.md` | Doublons exacts. Témoin D-6 synthétisé une seule fois en section 8.1 |
| `Brique_5s2_bilan5s1_réédité.md` | Réédition intégrée sous son nom historique. Points actualisés : swap résolu, Lot A de 5S1 implémenté, **Lot B de 5S1 non traité et prioritaire** |
| Pack `doctrine-des-répertoires-de-données-02-donnees...` | Proposition antérieure à D-6. Chemins `Master_Graphes`, `Terrains_Recette`, `SoX` et anciennes règles de photographie non réintroduits. Principes durables et proposition de tests conservés comme matière à arbitrer |
| `d-6-seq0-préparation-du-geste...` | Préparation historique. Arbitrages A-1 à A-6 traités par D-6. Ce n’est plus un mode opératoire courant |
| `d-6-script-de-migration-complet...` | Script one-shot historique supersédé par le commit `47e95dc`. Son code n’est pas réintroduit dans le carnet |
| `brique_5s.md` | Ancien plan de diffs BRIQUE_5S_1. Conventions encore utiles intégrées, diffs non réappliqués |

**Note de nomenclature.** Les noms de fichiers sources contenant `5s2`, ainsi que les anciennes appellations « 5S-2 documentation » et « 5S-4 Tests », sont conservés uniquement pour la traçabilité historique. Ils ne définissent plus le pilotage. La nomenclature active est **5S1 Données, 5S2 Tests, 5S3 phases**, avec les lots A et B internes à 5S1.

Les anciennes mentions `Master_Transversal`, `Input_Phases`, `Workset_P8`, `TLP_RED_Infered_Graph`, `Int01`, `TO_seeds` et les anciennes affectations du rapport ou de la boucle à P11 restent uniquement des repères historiques datés. Elles ne décrivent plus la cible.

## 10. Brique 5S2 : `./03-Application/Test/`

**Statut au 28/12/2026 : brique ACTIVE.** Le cadrage et le mapping ont été arbitrés le 27/12. Le ré-ancrage SSOT, le correctif borné des preuves P7, le nettoyage du conftest et l’application du mapping ont été recettés le 28/12. **26 fichiers à destination fixe ont été déplacés sans renommage, suppression ou fusion. `test_phase7_residential.py` reste sur place en attente d’un arbitrage séparé.** Les commentaires de chemins et certaines références de prose restent à nettoyer par un geste borné. La brique 5S3 portera ensuite sur `./03-Application/phases/`, y compris la déduplication des deux pipelines P7.

### 10.1 Objectif

Introduire trois familles complémentaires et les consolider à la fin de chaque vague :

| Famille | Ce qu’elle prouve | Données et fixtures |
|---|---|---|
| **Tests fonctionnels** | Une assistance ou un comportement métier du SCENARIO, de bout en bout du point de vue utilisateur | Terrains canoniques `fonc_XX` et contrats communs. Le test rejoue le scénario, il ne l’invente pas |
| **Tests moteurs, modules et fonctions** | Un contrat unitaire, de module ou de fonction, avec des résultats déterministes | Fixtures locales restreintes et explicites, jamais des terrains communs par commodité |
| **Tests d’intégration** | Interfaces et enchaînements entre modules, puis parcours consolidés de fin de vague | Jeux spécifiques à l’interface. Si un terrain canonique est nécessaire, famille `int_XX` à cadrer, réservée à P11B |

Les tests structurels de gouvernance et d’architecture restent dans un espace **Socle transverse**. Cet espace n’est pas une quatrième famille métier.

### 10.2 Implantation recettée et cibles restantes

**L’implantation réelle et recettée du conftest unique est `03-Application/conftest.py`, à la racine applicative, et non `03-Application/Test/conftest.py`.** Les fixtures de session et `FILE_DOMAIN_MAPPING` y sont préservés. Le marquage par basename permet un déplacement sans renommage sans modifier ce mapping.

L’arborescence ci-dessous est l’**implantation réelle recettée après le mapping de 26 fichiers puis le déplacement P7 le 28/12/2026**. Chaque fichier conserve son basename et ses ancres. Les hashes sont préservés pendant chaque déplacement ; les deux corrections de contenu documentées en section 10.9 sont antérieures au mapping, et le geste P7 de la section 10.11 n’a édité aucun contenu. Les répertoires nécessaires aux **27 destinations** ont été créés.

```text
03-Application/
├── conftest.py
└── Test/
    ├── Fonctionnel_Assistances/
    │   ├── test_phase8_confrontation.py
    │   └── test_phase8_demonstrateur.py
    ├── Integration_Interfaces/
    │   ├── interfaces/
    │   │   └── test_routes_phase8.py
    │   └── parcours_de_bout_en_bout/
    │       └── test_dkg_pipeline.py
    ├── Moteurs_Modules_Fonctions/
    │   ├── eol_engine/
    │   │   └── test_phase9_eol_engine.py
    │   ├── exposition/
    │   │   ├── test_phase10_exploitability.py
    │   │   ├── test_phase10_exposition.py
    │   │   └── test_phase10_reachability.py
    │   ├── formalisation/
    │   │   ├── test_phase10_formalisation.py
    │   │   ├── test_phase10_linkage.py
    │   │   └── test_phase10_moulage.py
    │   ├── gateway/
    │   │   └── test_phase6_gateway.py
    │   ├── hitm_gateway/
    │   │   └── test_phase9_hitm_gateway.py
    │   ├── llm_bridge/
    │   │   └── test_phase9_llm_bridge.py
    │   ├── local_volumes/
    │   │   └── test_phase8_local_volumes.py
    │   ├── mitm_engine/
    │   │   └── test_phase5_mitm.py
    │   ├── reasoning_engine/
    │   │   └── test_phase5_inference.py
    │   ├── residential/
    │   │   └── test_phase7_residential.py
    │   └── scan_engine/
    │       └── test_agent_local_host_abox.py
    └── Socle_Transverse/
        ├── test_architecture_separation.py
        ├── test_dette_gouvernance.py
        ├── test_mcp_server.py
        └── shacl_conformance/
            ├── test_phase1_quality.py
            ├── test_phase2_abox.py
            ├── test_phase3_cti_validation.py
            ├── test_phase3_shacl_conformance.py
            └── test_phase4_ner_validation.py
```

Les répertoires `AA1_Gouvernance/`, `AB*_Assistance/` et `frugal_engine/` ne sont pas créés. **`residential/` est désormais créé et contient P7**, comme le confirme le `VERIFY OK` de la section 10.11. La racine `Test/` ne contient plus aucun `test_*.py`. Les autres cibles non arbitrées restent hors périmètre.

Les fixtures locales restent **colocalisées avec leur famille ou leur moteur** lors de la ventilation future, sans recréer un magasin commun de fixtures d’intégration. Les trois fixtures de session actuelles, `master_dir`, `tbox_graph` et `shacl_graph`, restent dans le conftest racine.

### 10.3 Règles de geste et gate de fin de vague

1. **Inventaire d’abord** : fichiers, EXG ancrées, marqueurs, fixtures et consommateurs dans le présent carnet.
2. **Mapping avant déplacement** : chaque fichier reçoit une destination et une justification. Les cas ambigus restent explicitement « À arbitrer ».
3. **Traçabilité conservée** : ancres EXG et docstrings portent la phase. Le préfixe `test_phaseX_` n’est plus le principe de rangement cible, mais **aucun renommage n’est autorisé dans le mapping actuel**.
4. **`conftest.py` unique à la racine applicative `03-Application/`** : ancres EXG, marqueurs, fixtures et `FILE_DOMAIN_MAPPING` sont préservés.
5. **Même mécanisme de configuration** pour la production et les fixtures, conformément à D-6.
6. **Aucune suppression ou fusion silencieuse** : diff de contenu et témoins pytest requis.
7. **Attendus recalibrés par arbitrage** : 172 tests, 175 ancres et 77 EXG ancrées au 27/12 sont des références datées, pas des quotas à forcer.
8. **Consolidation de fin de vague** : interfaces classées, parcours rejoués, registres régénérés, pytest vert et écarts arbitrés dans ce carnet.
9. **Capitalisation dans `PhaseX_content.md` uniquement** : pas de nouveau fichier d’index parallèle.

### 10.4 Inventaire daté du 27/12/2026

**Vue datée.** Sources : `registry_tests.json`, `registry_exigences.json` v2.37, `conftest.py` et les 27 fichiers fournis. Angle : ouverture de 5S2. Zoom : fichiers, tests, fixtures, consommateurs et destination.

- **27 fichiers, 172 tests, 175 ancres, 77 EXG ancrées et 42 EXG `auto` sans test**, avec **0 test nu et 0 ancre fantôme** au registre.
- À cette date, les **77 EXG ancrées incluaient quatre EXG P7 dont les ancres étaient non probantes** en raison des coquilles `assert True`. Ce constat est historique : les preuves ont été réécrites et recettées en section 10.7, sans modification des compteurs. Les 42 exigences `auto` sans test constituent une dette séparée et inchangée.
- **Fixtures** : trois fixtures de session dans le conftest racine et fixtures locales `tmp_path` / `monkeypatch` colocalisées. Aucun magasin commun de fixtures à créer.
- **Marquage** : `FILE_DOMAIN_MAPPING` est clé par basename. Un déplacement sans renommage préserve les marqueurs `domain`.
- **Dépendance 5S3** : les consommateurs dans `phases/Phase5` et `phases/Phase6` doivent être séquencés avec la remise en sens des modules, sans mélanger les deux briques.

### 10.5 Mapping arbitré le 27/12/2026, appliqué le 28/12 pour 26 fichiers

Le mapping est acté **sans renommage et sans fusion**. Les destinations ci-dessous sont des répertoires ; les basenames et ancres restent inchangés. Après choix explicite de l’opérateur, les **26 destinations fixes ont été appliquées le 28/12/2026**, avec diff, hashes et témoins pytest consignés en section 10.9. **P7 est resté sur place lors de cette application**, car sa destination `residential/` n’était pas encore arbitrée ; l’arbitrage, puis l’application et la recette ultérieures sont consignés en section 10.11 sans modifier rétroactivement la preuve de la section 10.9.

**Lecture des compteurs, calculés depuis `registry_tests.json`** : `Tests` et `Ancres` totalisent respectivement **172** et **175**. `EXG distinctes` compte les EXG propres à chaque fichier ; une même EXG peut apparaître dans plusieurs fichiers. Leur union donne **77 EXG globales distinctes**, et non la somme des valeurs par fichier.

| Fichier | Tests | Ancres | EXG distinctes | Destination arbitrée ou à arbitrer | Base de décision |
|---|---:|---:|---:|---|---|
| `test_architecture_separation.py` | 4 | 4 | 1 | `Socle_Transverse/` | Structurel, ré-ancrage SSOT préalable recetté |
| `test_dette_gouvernance.py` | 11 | 11 | 6 | `Socle_Transverse/` | Gouvernance et compléments FOND_1 |
| `test_mcp_server.py` | 4 | 4 | 1 | `Socle_Transverse/` | Interface MCP transverse |
| `test_phase5_mitm.py` | 5 | 6 | 5 | `Moteurs_Modules_Fonctions/mitm_engine/` | Moteur dédié, dépendance 5S3 |
| `test_phase9_eol_engine.py` | 11 | 11 | 6 | `Moteurs_Modules_Fonctions/eol_engine/` | Moteur EOL et audit |
| `test_phase9_hitm_gateway.py` | 14 | 15 | 7 | `Moteurs_Modules_Fonctions/hitm_gateway/` | Passerelle HITL |
| `test_phase9_llm_bridge.py` | 5 | 5 | 3 | `Moteurs_Modules_Fonctions/llm_bridge/` | Moteur socle P9 |
| `test_agent_local_host_abox.py` | 8 | 8 | 4 | `Moteurs_Modules_Fonctions/scan_engine/` | Scan local arbitré le 27/12 |
| `test_phase8_local_volumes.py` | 6 | 6 | 2 | `Moteurs_Modules_Fonctions/local_volumes/` | Nouveau répertoire arbitré |
| `test_phase10_exploitability.py` | 4 | 4 | 1 | `Moteurs_Modules_Fonctions/exposition/` | Boîte à outils exposition |
| `test_phase10_reachability.py` | 4 | 4 | 1 | `Moteurs_Modules_Fonctions/exposition/` | Boîte à outils exposition |
| `test_phase10_exposition.py` | 4 | 4 | 2 | `Moteurs_Modules_Fonctions/exposition/` | Boîte à outils exposition |
| `test_phase10_linkage.py` | 5 | 5 | 1 | `Moteurs_Modules_Fonctions/formalisation/` | Boîte à outils formalisation |
| `test_phase10_formalisation.py` | 5 | 5 | 1 | `Moteurs_Modules_Fonctions/formalisation/` | Boîte à outils formalisation |
| `test_phase10_moulage.py` | 4 | 4 | 1 | `Moteurs_Modules_Fonctions/formalisation/` | Boîte à outils formalisation |
| `test_phase8_demonstrateur.py` | 18 | 18 | 8 | `Fonctionnel_Assistances/` | Assistance métier P8 |
| `test_phase8_confrontation.py` | 7 | 7 | 4 | `Fonctionnel_Assistances/` | Assistance métier P8 |
| `test_routes_phase8.py` | 14 | 14 | 10 | `Integration_Interfaces/interfaces/` | TestClient et contrats d’interface |
| `test_dkg_pipeline.py` | 5 | 5 | 4 | `Integration_Interfaces/parcours_de_bout_en_bout/` | Parcours consolidé |
| `test_phase1_quality.py` | 8 | 8 | 8 | `Socle_Transverse/shacl_conformance/` | Socle commun, tri Seiri préalable |
| `test_phase2_abox.py` | 6 | 7 | 6 | `Socle_Transverse/shacl_conformance/` | Socle commun, tri Seiri préalable |
| `test_phase3_shacl_conformance.py` | 2 | 2 | 1 | `Socle_Transverse/shacl_conformance/` | Socle commun, import `core.config` corrigé dans le geste de la section 10.9 |
| `test_phase3_cti_validation.py` | 4 | 4 | 3 | `Socle_Transverse/shacl_conformance/` | Socle commun, tri Seiri préalable |
| `test_phase4_ner_validation.py` | 3 | 3 | 2 | `Socle_Transverse/shacl_conformance/` | Socle commun, tri Seiri préalable |
| `test_phase5_inference.py` | 4 | 4 | 4 | `Moteurs_Modules_Fonctions/reasoning_engine/` | Nouveau moteur dédié, dépendance 5S3 |
| `test_phase6_gateway.py` | 3 | 3 | 3 | `Moteurs_Modules_Fonctions/gateway/` | Nouveau moteur dédié, dépendance 5S3 |
| `test_phase7_residential.py` | 4 | 4 | 4 | `Moteurs_Modules_Fonctions/residential/` **appliqué et recetté en 10.11** | Déplacement pur avec SHA-256 préservé ; tests de modules/fonctions à fixtures locales, imports absolus et chemins SSOT ; **4 passed**, suite **172 passed** et exception procédurale close |

Pour P10, le découpage suit la cohérence fonctionnelle pour les agents et la volumétrie : `exposition/` regroupe **12 tests et 4 EXG**, `formalisation/` regroupe **14 tests et 3 EXG**. Ce regroupement en répertoires ne fusionne aucun fichier.


### 10.6 Geste DEV borné : ré-ancrage SSOT recetté le 28/12/2026

**Autorisation et périmètre.** Seul le ré-ancrage des chemins sur `core.config.DIR_APP` et l’amorçage unique de `sys.path` dans `03-Application/conftest.py` ont été autorisés. Le geste couvre `EXG-FWK-P1-GOU_5` et `EXG-FWK-P11-REF_1`, sans modifier les ancres `EXG-FWK-P1-GOU_9`. Il ne clôt pas `EXG-FWK-P1-GOU_34`.

**Correction d’implantation.** La première version livrée supposait à tort `Test/conftest.py` et calculait `parent.parent`. Elle est **historique, ne pas utiliser**. La version canonique, placée dans `03-Application/conftest.py`, utilise `_APP_DIR = Path(__file__).resolve().parent` et échoue explicitement si `core/config.py` est introuvable. Les fixtures et `FILE_DOMAIN_MAPPING` sont inchangés.

Neuf fichiers de tests ont été livrés en versions complètes avec leurs docstrings et ancres préservées : `test_dette_gouvernance.py`, `test_phase1_quality.py`, `test_phase2_abox.py`, `test_phase3_cti_validation.py`, `test_phase5_inference.py`, `test_phase5_mitm.py`, `test_phase6_gateway.py`, `test_architecture_separation.py` et `test_mcp_server.py`.

**Recette depuis la racine du Workspace :**

```bash
cd /data/SyncData/Projets/T2C_1/Workspace
python -m pytest 03-Application/Test -q

mkdir -p 03-Application/Test/_probe
cp 03-Application/Test/test_phase1_quality.py 03-Application/Test/_probe/
python -m pytest 03-Application/Test/_probe/test_phase1_quality.py -q
rm -rf 03-Application/Test/_probe
```

Résultats fournis par l’opérateur : **172 passed in 11.54s**, puis **8 passed in 0.07s**. Contrairement au premier essai lancé depuis `03-Application`, ces contrôles ne peuvent pas être expliqués par la seule présence du dossier courant dans `sys.path`.

**Dry-run retenu, avec chemins absolus :**

```bash
cd /data/SyncData/Projets/T2C_1/Workspace
python3 04-Scripts/build_registry.py \
  --version 2.38 \
  --specs-dir "$PWD/01-Principes_Spécifications" \
  --arbitrations "$PWD/01-Principes_Spécifications/arbitrages.json" \
  --compare "$PWD/01-Principes_Spécifications/registry_exigences.json"
```

Résultat à cette étape : **134 EXG, 9 opérations appliquées / 33 entrées déclarées, 0 nouvelle / 0 disparue / 0 champ modifié**, aucune ligne de métadonnée modifiée. Sortie limitée à `/tmp/registry_dryrun.json`. **La v2.38 n’était alors pas publiée et le registre courant restait v2.37.** La publication ultérieure est consignée en section 10.7.

**Anomalie de chemins relatifs conservée pour diagnostic.** Un premier dry-run relatif a signalé `arbitrages.json` absent et produit une génération brute avec deux critères modifiés et des métadonnées `33 -> 0`, `9 -> 0`. Ce résultat est écarté. Les contrôles ultérieurs ont établi que le fichier existe, est un fichier régulier et est suivi par Git. Le rejeu à chemins absolus, avec le même builder de SHA-256 `3ad18396f2bb6cdad1c8f84e02978d176a28e05c1f446eb7b53513a020b7fa54`, charge bien les 33 arbitrages. **La cause de l’anomalie relative n’est pas établie ; aucune modification du builder n’est justifiée par ces éléments.**

**Limites de la recette.** Elle valide uniquement le ré-ancrage SSOT. Elle ne valide ni le mapping, ni une ventilation. Les preuves P7 font l’objet du geste distinct consigné en section 10.7. Aucun registre ou vue générée n’a été édité manuellement. Aucun nouveau commit ou push n’est consigné.

### 10.7 Geste DEV borné : preuves P7 corrigées sur place et recettées le 28/12/2026

**Autorisation et périmètre.** L’opérateur a choisi **« Corriger P7 sur place, sans déplacement »**. Les quatre coquilles de `03-Application/Test/test_phase7_residential.py` ont été remplacées par des preuves hors ligne, avec les mêmes noms de tests et les mêmes ancres. Aucun module ou test n’a été déplacé, renommé, supprimé ou fusionné. Les deux pipelines P7 incompatibles sont conservés : leur déduplication reste en **5S3**. `config.py`, `residential_models.py` et `external_sources_catalog.json` sont inchangés.

#### Preuves obtenues par ancre

| Ancre conservée | Test | Preuve réellement exécutée |
|---|---|---|
| `EXG-MET-P7-01` | `test_local_inventory_loading` | Validation Pydantic V2 des **5 actifs**, de leurs identifiants, OS, adresses IP et de la passerelle ; refus d’une mutation d’un modèle frozen et d’un actif sans `asset_id` |
| `EXG-MET-P7-02` | `test_family_inventory_loading` | Pipeline hors ligne sur fichiers temporaires, puis requête SPARQL sur les graphes RED et CLEAR combinés : une ligne relie l’actif Fedora, le service Plex et la CVE ; le marquage CLEAR de la CVE n’est pas copié dans le graphe RED |
| `EXG-TEC-P07-MI_2` | `test_external_cti_feed` | Sources JSON temporaires et HTTP simulé : relecture dynamique de la configuration et du catalogue, puis refus d’une source ou d’un catalogue hors `TLP:CLEAR` **avant tout appel réseau supplémentaire** ; le fichier RED témoin reste intact |
| `EXG-MET-P7-03` | `test_advisor_agent_risk_evaluation` | Risque critique et CVE dans le rapport, verdicts `BLOQUER`, `AUTORISER` et `SUGGÉRER`, blocage si patch inconnu ou dépôt non fiable, alternative plus sûre et présence de l’arbitrage dans le Markdown avec topologie Mermaid |

#### Correctifs bornés des modules et specs

- `residential_agent.py` réutilise la constante SSOT existante `ABOX_INT_FONC_01_MD_PATH`. Le graphe RED porte `riskAsset`, `riskService` et `sourceTLP`, sans copier le marquage CLEAR des CVE. `generate_markdown_report(..., preinstallation=...)` intègre l’arbitrage.
- `CorrelationAgent` consomme réellement `cti_entries`. `RiskPath` porte `cve_id`, `source_tlp` et `service_name`. Les risques locaux restent disponibles hors ligne.
- `AdvisorAgent` accepte les deux modèles P7 et expose `evaluate_preinstallation(...)`. Le niveau de patch est une preuve explicite fournie par l’appelant. Il s’agit d’une **API Python**, pas d’une nouvelle route REST : `EXG-TEC-P07-MI_3` restait séparée et sans test **à cette étape**. Sa vérification puis son ancrage sur un test existant ont été préparés puis recettés fonctionnellement en section 10.12, sans créer de route pour `evaluate_preinstallation`.
- `ExternalCTIAgent` relit les JSON à chaque appel et refuse toute source live ou catalogue sans `target_tlp: TLP:CLEAR` avant réseau. Fichier absent ou JSON illisible : log visible et liste vide. `external_sources_config.json` déclare deux sources `TLP:CLEAR`.
- `local_inventory_agent.py` est limité à la correction de l’en-tête EXG et de l’ancrage SSOT `parent.parent.parent`.
- Les deux specs passent en **révision 4**. Pour MI_2, `critere`, `test` et `recette` sont alignés sur la preuve automatique, avec `recette: auto`. L’ancien artefact `` `JSON[cite: 6]` `` est retiré du critère MI_2. Les tables `GENERATED:TABLE_EXG` sont régénérées par `build_all.py`, jamais éditées manuellement.

#### Recette pytest dans le venv

```bash
cd /data/SyncData/Projets/T2C_1/Workspace
python -m pytest 03-Application/Test/test_phase7_residential.py -q
python -m pytest 03-Application/Test -q
```

Première recette fournie par l’opérateur dans `mlops_314` : **4 passed in 0.21s**, puis **172 passed in 14.62s**. Après publication v2.38, le rejeu final produit **4 passed in 0.17s**, puis **172 passed in 11.11s**. Les tentatives avec `/usr/bin/python` et `/usr/bin/python3` hors venv échouaient sur `No module named pytest` avant toute collecte ; elles ne constituaient pas des échecs fonctionnels.

#### Dry-run et vues générées

Le dry-run initial à chemins absolus a produit **134 EXG, 0 nouvelle / 0 disparue / 3 champs modifiés** sur MI_2 (`critere`, `recette`, `test`), avec compteurs **33 → 34** et **9 → 10**. Sortie temporaire `/tmp/registry_dryrun.json` en v2.38, sans modification du dépôt.

La consolidation a ensuite corrigé une métadonnée documentaire dans la nouvelle entrée MI_2 d’`arbitrages.json` : `valeur_spec` vaut **inspection**, ancienne valeur de la spec, tandis que `valeur_registre` vaut **auto**, cible appliquée par le builder. Après remplacement du JSON complet, le dry-run rejoué a confirmé le même résultat : **134 EXG, 0/0/3 champs, compteurs 34/10**.

Après autorisation explicite de l’opérateur, le builder a publié **localement** le registre v2.38. Sauvegarde préalable : `/tmp/registry_exigences.before-p7-v2.38.json`. Le contrôle JSON confirme **134 EXG uniques**, **34 entrées déclarées**, **10 opérations appliquées** et MI_2 en `auto`. Le dry-run post-écriture contre v2.38 produit **0 nouvelle / 0 disparue / 0 champ modifié**, aucune ligne de métadonnée et le compteur stable **10/34**.

Après publication, `python 04-Scripts/build_all.py` a régénéré **28 specs, 0 ignorée**, puis produit **172 tests, 175 ancres, 77/134 EXG ancrées**, avec **0 ancre fantôme, 0 non conforme et 0 test nu**. `registry_tests.json` est bien régénéré contre v2.38. Le registre des modules est inchangé par idempotence et `git diff --check` ne signale rien. Les **42 EXG `auto` sans test** restent inchangés, MI_2 n’en faisant pas partie avant ni après ce geste.

**Limites conservées à cette étape.** HTTP est simulé : aucun appel live n’est recetté. L’arbitrage pré-installation est prouvé par son API Python, pas par une route REST. Le mapping 5S2 n’est alors pas appliqué. La publication v2.38 est locale et recettée, mais **aucun commit ou push n’est consigné**. La brique 5S2 reste active.

### 10.8 Geste DEV borné : fossiles du conftest nettoyés et recettés le 28/12/2026

**Autorisation et périmètre.** L’opérateur a choisi **« Clean conftest fossils first »**. Seul `03-Application/conftest.py` a été corrigé : suppression d’une seconde occurrence strictement identique de `test_phase10_exploitability.py: TEC` et remplacement de l’en-tête obsolète `EXG-OR-*` par `EXG-FWK-P1-GOU_5` (SSOT), `EXG-FWK-P1-GOU_8` (domaines) et `EXG-FWK-P11-REF_1` (D-6). Aucun test, fixture, hook pytest ou destination de domaine n’a été déplacé, renommé, supprimé, fusionné ou modifié. À cette étape, le mapping arbitré reste non appliqué.

**Preuve statique.** Le fichier complet livré compte **92 lignes** et **27 clés uniques** dans `FILE_DOMAIN_MAPPING`. Les deux occurrences initiales avaient la même valeur `TEC` et une seule a été supprimée : le dictionnaire résultant est donc inchangé. Une comparaison AST avant/après confirme que le seul retrait exécutable est ce doublon. `test_phase10_exploitability.py` apparaît exactement une fois, les fixtures et le hook sont inchangés et aucun `EXG-OR` ne reste dans ce fichier. SHA-256 du fichier recetté : `918e8541428dbc33fec6cc715e48d0eee14163dd5dad5abe5affcfae06f506ab`.

**Recette exécutée par l’opérateur dans `mlops_314` :**

```bash
cd /data/SyncData/Projets/T2C_1/Workspace
python - <<'PY'
import ast
from pathlib import Path

source = Path("03-Application/conftest.py").read_text(encoding="utf-8")
tree = ast.parse(source)
assignment = next(
    node for node in ast.walk(tree)
    if isinstance(node, ast.Assign)
    and any(
        isinstance(target, ast.Name) and target.id == "FILE_DOMAIN_MAPPING"
        for target in node.targets
    )
)
keys = [ast.literal_eval(key) for key in assignment.value.keys]
assert len(keys) == 27
assert len(keys) == len(set(keys))
assert keys.count("test_phase10_exploitability.py") == 1
assert "EXG-OR" not in source
assert "EXG-FWK-P1-GOU_5" in source
assert "EXG-FWK-P1-GOU_8" in source
assert "EXG-FWK-P11-REF_1" in source
print("conftest OK : AST valide, 27 clés uniques, en-tête ancré")
PY

python -m pytest 03-Application/Test/test_phase7_residential.py -q
python -m pytest 03-Application/Test -q
python 04-Scripts/build_all.py
git diff --check
git status --short
```

Résultats fournis : contrôle AST conforme, **4 passed in 0.17s**, puis **172 passed in 10.96s**. `build_all.py` régénère **28 specs, 0 ignorée**, puis confirme **172 tests collectés, 175 ancres et 77/134 EXG ancrées**, avec **0 test nu, 0 ancre fantôme et 0 ancre non conforme**. Les vues sont à jour, le registre des modules est inchangé par idempotence, `git diff --check` ne produit aucune erreur et les **42 EXG `auto` sans test** sont inchangés.

**Limites conservées à cette étape.** Ce geste n’applique alors ni le mapping ni une ventilation et ne modifie aucune spec. Aucune commande d’écriture ou de dry-run du registre des exigences n’a été exécutée : la **v2.38 reste la version locale publiée**, sans nouveau dry-run revendiqué pour ce geste. Les ancres portées par l’en-tête du conftest ne sont pas des ancres de test : en particulier, `EXG-FWK-P11-REF_1` demeure dans les 42 dettes `auto`. Les autres occurrences `EXG-OR` dans les scripts, documents et archives restent hors périmètre. Aucun commit ni push.

### 10.9 Geste DEV borné : mapping 5S2 appliqué à 26 fichiers et recetté le 28/12/2026

**Autorisation et spec source.** L’opérateur a choisi **« Apply the arbitrated test mapping »**. Le geste applique les sections 10.3 et 10.5, sans extension aux destinations non arbitrées. Il couvre `EXG-FWK-P1-GOU_5` (SSOT), `EXG-FWK-P1-GOU_8` (domaines), `EXG-FWK-P1-GOU_35` (giron unique) et `EXG-FWK-P11-REF_1` (D-6). Ces références ne clôturent pas les dettes de recette correspondantes : GOU_35 et REF_1 restent notamment dans les 42 EXG `auto` sans test.

**Livrables complets.** Trois fichiers ont été fournis : `apply_5s2_mapping.py`, SHA-256 `9d59af7041d5703cdd51ced732439757567bea9f8541e21c2bdc227842d9dbf3` ; `build_tests_registry.py`, SHA-256 `7d2e2f2139823f8d64d2e3dcfa3a0da438abd2d547350122b9c7518003f5e4a3` ; `test_phase3_shacl_conformance.py`, SHA-256 `94ee574a82a7c1235062a5e6db1791fff457fe728864fdda5eb35e6c99c533c3`. Le script de migration est un outil temporaire exécuté depuis `/tmp`, pas un nouveau support de capitalisation. Seules les 26 destinations fixes de la section 10.5 sont appliquées. **P7 reste à la racine de `Test/`.**

**Préservation du contenu.** Le dry-run valide les 27 sources, les 26 destinations, le caractère suivi des fichiers et le mapping de 27 domaines avant toute écriture. Chaque `git mv` est accompagné d’un contrôle SHA-256 avant/après. Les 26 hashes sont préservés. Aucun basename, test, fixture ou docstring d’ancre n’est renommé, supprimé ou fusionné pendant les déplacements.

**Deux corrections de consommateurs strictement nécessaires.**

1. `test_phase3_shacl_conformance.py` remplace `from config import ...` par `from core.config import ...` et aligne le nom dans son docstring de module. Une comparaison AST confirme que les fonctions de test et leurs docstrings sont strictement inchangées.
2. `build_tests_registry.py` affecte `CONFTEST = ROOT / "03-Application" / "conftest.py"` au lieu de `TESTS_DIR / "conftest.py"`. Ses fonctions sont inchangées. Avant correction, la distribution de référence du registre était **TEC = 172**, car le mauvais chemin produisait un mapping vide. Après régénération, la distribution officielle est **AR 4, CT 4, HW 12, IN 4, MET 25, QU 29, SE 33, SH 12, TEC 49**. Cette évolution de `registry_tests.json` est intentionnelle et générée, jamais éditée manuellement.

**Recette exécutée par l’opérateur dans `mlops_314` :**

```bash
cd /data/SyncData/Projets/T2C_1/Workspace
python /tmp/apply_5s2_mapping.py
python /tmp/apply_5s2_mapping.py --apply

python -m pytest 03-Application/Test/Socle_Transverse/shacl_conformance/test_phase3_shacl_conformance.py -q
python -m pytest 03-Application/Test/test_phase7_residential.py -q
python -m pytest 03-Application/Test -q

python 04-Scripts/build_all.py
python /tmp/apply_5s2_mapping.py --verify

git diff --check
git diff --summary -- 03-Application/Test
git status --short
```

**Résultats fournis.** Le dry-run annonce **26 déplacements validés, 168 tests et 171 ancres concernés**, sans écriture. L’application termine les 26 déplacements avec **SHA-256 préservé pour chaque fichier**. Les recettes produisent **2 passed in 0.19s**, **4 passed in 0.17s**, puis **172 passed in 11.57s**. `build_all.py` régénère **28 specs, 0 ignorée**, puis confirme **172 tests, 175 ancres, 77/134 EXG ancrées**, avec **0 test nu, 0 ancre fantôme et 0 ancre non conforme**. Les 42 dettes `auto` sont inchangées et le registre des modules reste idempotent.

La vérification finale affiche `VERIFY OK` : **26 destinations, P7 sur place, 27 basenames uniques et AST valides**, registre toujours lié à **v2.38**, compteurs **172/175/77/134/42** et distribution de domaines exactement conforme. `git diff --check` ne produit aucune erreur. Git présente 26 entrées `R` ou `RM` : `R` désigne un déplacement pur, `RM` un déplacement portant des modifications déjà présentes ou les deux corrections bornées ci-dessus, pas une réécriture implicitement ajoutée par le script.

**Limites conservées à cette étape.** La destination `Moteurs_Modules_Fonctions/residential/` restait à arbitrer lors de ce geste ; elle est arbitrée puis appliquée et recettée ultérieurement en section 10.11, sans modifier les preuves ci-dessus. Les commentaires de chemins dans les fichiers déplacés et les références historiques de prose ne sont pas réécrits dans ce geste. Aucune commande `build_registry.py`, publication ou dry-run de `registry_exigences.json` n’est exécutée : la **v2.38 reste inchangée**. Seul `registry_tests.json` est régénéré par `build_all.py`. Archives, non-suivis, specs et modules P7 ne sont pas modifiés par le script. Aucun commit ni push. La brique 5S2 reste active.

### 10.10 Points ouverts et hors périmètre au 28/12/2026

| Point | État et disposition |
|---|---|
| Modules P7 | Correctif sur place recetté. La déduplication des deux pipelines et la relocation éventuelle des artefacts restent à arbitrer en 5S3 |
| `conftest.py` | **Fossiles clos le 28/12/2026** : localisation résolue, clé dupliquée supprimée et en-tête `EXG-OR-*` remplacé, avec recette en section 10.8. Le mapping des 26 destinations fixes est recetté en section 10.9 |
| Mapping P7 | **Clos le 28/12/2026 en section 10.11** : déplacement réel vers `Moteurs_Modules_Fonctions/residential/`, SHA-256 préservé, **4 passed**, **172 passed**, vues régénérées et `VERIFY OK` sur 27 destinations. La racine `Test/` ne contient plus de `test_*.py` |
| `EXG-TEC-P07-MI_3` | **Clos fonctionnellement le 28/12/2026 en section 10.12** : exigence déjà spécifiée en révision 4, ancrage réel sur `test_exg_dem2_audit_foyer_bilan_nl`, tests 1/14/172 verts et compteurs **172/176/78/134/41**. MI_3 est absente des dettes. Limite de preuve : hash du fichier destination non fourni |
| Commentaires `EXG-OR-05` | **Clos** : les deux commentaires ont déjà été retirés de `test_dette_gouvernance.py` et `test_phase2_abox.py` lors du ré-ancrage SSOT. Le geste de nettoyage du conftest n’a pas modifié ces fichiers |
| Commentaires de chemins et prose | **Inventaire réel reçu et geste outillé en 10.14** : 17 en-têtes, 7 puces de specs et 1 métrique courante dans le périmètre apply, sous réserve du dry-run et des hashes du clone. Les 4 références de specs non résolues et les 73 autres occurrences chiffrées restent à revue séparée. Historiques, archives et vues générées exclus |
| `config.py` et imports | L’import legacy de `test_phase3_shacl_conformance.py` est corrigé en section 10.9. Inventaire réel 10.14 : **1 insertion datée dans `config.py`** et **1 import legacy dans `models/fetch_models.py`** outillés avec contrôle AST des exports. Les **7 variantes** `from core import config` sont préservées. Dry-run du clone requis sous GOU_5 |
| Working tree | Au 28/12 après mapping, P7 et MI_3, Git présente **27 entrées `R`/`RM`**, les modifications bornées antérieures et la régénération de `registry_tests.json`. Le `RM` de `test_routes_phase8.py` porte le déplacement déjà recetté puis l’ancrage MI_3. Le `RM` de P7 reflète ses modifications antérieures à HEAD, pas une édition pendant le déplacement. Le `M` de `registry_exigences.json` correspond à la publication locale v2.38 antérieure, pas à une réécriture pendant MI_3. Restent quatre modifications dans `06-Archives/` et les non-suivis `0`, `=` et ancien carnet, hors périmètre |
| Pack de démarrage | TSV des EXG P11, journal de reprise et vue LLM compacte de ROADMAP restent à compléter pour la prochaine session de geste |
| Dettes courantes | **41 `auto` sans test** après la recette MI_3. `candidate_99`, compléments FOND_1 et report EOL_4 en P11B restent ouverts |

### 10.11 Geste DEV borné : exception P7 levée, déplacement appliqué et recetté le 28/12/2026

**Constat et arbitrage.** L’exception de P7 à la racine de `Test/` était **procédurale, non architecturale** : la section 10.7 autorisait seulement une correction sur place, puis la section 10.9 appliquait uniquement les 26 destinations déjà arbitrées. Sur validation explicite de l’opérateur, la destination `Moteurs_Modules_Fonctions/residential/` a été actée puis appliquée :

```text
03-Application/Test/test_phase7_residential.py
-> 03-Application/Test/Moteurs_Modules_Fonctions/residential/test_phase7_residential.py
```

Ce classement correspond à la famille **tests moteurs, modules et fonctions** : les quatre tests visent les modèles et micro-agents résidentiels avec des fixtures locales `tmp_path` / `monkeypatch`. Les imports absolus `core.config` et `phases.Phase7...`, les chemins SSOT et l’amorçage de `sys.path` par le conftest racine ont été confirmés par la recette réelle à cette nouvelle profondeur. Le basename conserve le mapping de domaine `HW` et le contenu inchangé conserve les quatre tests et les quatre ancres. La relocation et la déduplication des modules P7 restent en **5S3**.

**Autorisation et périmètre réel.** Un seul `git mv`, sans renommage, fusion, suppression ni édition de contenu. Le SHA-256 avant/après est identique : `2a132d6f7652e50f289e9cde06ab9d783a770aeb1968a4e2c4f79c89d07ed278`. Le déplacement ne modifie ni `conftest.py`, ni les modules P7, ni `registry_exigences.json`. `build_all.py` régénère les specs et vues pendant la recette, sans édition manuelle. Le commentaire de chemin dans la docstring P7 reste volontairement inchangé pour préserver le hash ; son nettoyage appartient au geste documentaire séparé. Aucun commit ni push.

**Outil utilisé.** `apply_5s2_p7_residential.py`, fichier complet de **306 lignes**, SHA-256 `2ef6ed3ba012e228cdc71d1c6ee76bcbbbe39c0b7be8ae0b5cfbc2434702ccd1`. La validation synthétique préalable avec stub Git contrôlé est historique. Les preuves ci-dessous sont les **résultats réels fournis par l’opérateur dans `mlops_314`**. L’ancien `apply_5s2_mapping.py` n’a pas été rejoué.

**Recette exécutée par l’opérateur :**

```bash
cd /data/SyncData/Projets/T2C_1/Workspace
python /tmp/apply_5s2_p7_residential.py
python /tmp/apply_5s2_p7_residential.py --apply

python -m pytest 03-Application/Test/Moteurs_Modules_Fonctions/residential/test_phase7_residential.py -q
python -m pytest 03-Application/Test -q
python 04-Scripts/build_all.py
python /tmp/apply_5s2_p7_residential.py --verify

git diff --check
git status --short
```

**Résultats fournis.**

- Le dry-run valide **1 déplacement P7, 4 tests et 4 ancres**, contrôle les 26 destinations précédentes, les 27 fichiers suivis, les domaines et le registre v2.38, sans écriture.
- L’application termine le déplacement avec le **SHA-256 attendu préservé**.
- Pytest produit **4 passed in 0.19s** sur le fichier déplacé, puis **172 passed in 10.93s** sur toute la suite.
- `build_all.py` régénère **28 specs, 0 ignorée**. La vue d’ancrages confirme **77 EXG ancrées, 175 ancres, 0 fantôme, 0 non conforme et 0 test nu**.
- `registry_tests.json` est régénéré avec **172 tests, 77/134 EXG ancrées, 175 ancres et 42 dettes `auto` inchangées**. Le registre des modules scanne 22 modules `core/`, sans avertissement, et indique que le registre est **inchangé et non reposé** par idempotence. Toutes les vues générées sont à jour.
- La vérification finale affiche `VERIFY OK` : **27 destinations dont P7, racine `Test/` sans `test_*.py`, 27 basenames uniques et AST valides**. Les compteurs restent **172/175/77/134/42** et les domaines **AR 4, CT 4, HW 12, IN 4, MET 25, QU 29, SE 33, SH 12, TEC 49**.
- `git diff --check` ne produit aucune sortie. Git présente désormais **27 entrées `R`/`RM`** pour les déplacements.

**Lecture du statut Git.** Le `RM` de P7 ne signale pas une édition ajoutée par le script : le fichier corrigé était déjà modifié par rapport à HEAD avant le `git mv`, et son hash est strictement identique avant/après. Les modifications de contenu déjà présentes, notamment les specs P7, `arbitrages.json`, `registry_exigences.json`, le conftest et les modules P7, sont antérieures à ce geste ; les specs et vues ont seulement été régénérées par `build_all.py`. En particulier, **`registry_exigences.json` v2.38 n’a pas été réécrit** : aucune commande `build_registry.py`, aucun dry-run et aucune publication de ce registre n’ont été exécutés.

**Limites conservées et état courant.** Le point **Mapping P7 est clos**. Restent les commentaires de chemins dans les docstrings, certaines références de prose, l’en-tête figé de `config.py` et les autres imports à inventorier dans un geste borné séparé. À l’issue de ce geste, `EXG-TEC-P07-MI_3` demeurait une dette de recette distincte parmi les 42 EXG `auto` ; sa préparation puis sa recette fonctionnelle sont consignées en section 10.12. Tant que les compteurs restent **172/175/77/134/42**, seul **`python /tmp/apply_5s2_p7_residential.py --verify`** est approprié : le dry-run et `--apply` attendent l’état initial avant déplacement et ne doivent pas être rejoués. Ce vérificateur fige ces anciens compteurs ; depuis la recette MI_3 qui les a fait évoluer, il ne doit plus être utilisé sans adaptation arbitrée. La brique 5S2 reste active. Aucun commit ni push.

### 10.12 Geste DEV borné : MI_3 vérifiée, ancrée sur l’existant puis recettée le 28/12/2026

**Statut courant : RECETTE FONCTIONNELLE VERTE, obtenue chez l’opérateur le 28/12/2026.** La préparation ci-dessous était initialement non recettée. Les résultats réels sont consignés en fin de section. Aucun pytest réel n’a été exécuté dans le sandbox.

**Correction de terminologie.** `EXG-TEC-P07-MI_3` existe déjà dans `01-Principes_Spécifications/USECASE_TECHNIQUE/SPC-TEC-P07-micro_agents_residential_01.md`, révision 4, et dans le registre local v2.38 : titre « Contrat d'API Agnostique », critère « Exposition des services par routes JSON pour découplage d'IHM », `test: Tests de contrat API`, `recette: auto`. Le raccourci précédent « spécifier ou cadrer MI_3 » était donc incorrect. Le besoin est de **vérifier la preuve existante, puis de la rendre traçable par une ancre de fonction**. La spec MI_3 n’est pas modifiée.

**Vérification de l’existant et choix borné.** Le docstring module de `test_routes_phase8.py` cite déjà MI_3, mais `04-Scripts/build_tests_registry.py` ne lit que les docstrings des fonctions de test : cette mention module est invisible pour le registre et MI_3 restait parmi les 42 dettes `auto` à cette étape. Sur choix explicite de l’opérateur **« Vérifier puis ancrer l’existant »**, le test retenu est `test_exg_dem2_audit_foyer_bilan_nl`. Il appelle déjà `POST /api/phase8/audit` avec `json={"mode":"foyer","enabled_network_sources":[]}`, vérifie HTTP 200, un `nl_bilan` non vide et `network_requests_made == 0`.

**Portée de la preuve retenue.** L’ancrage MI_3 porte sur le contrat HTTP JSON de l’audit foyer consommé par `TestClient` sans IHM : payload JSON, réponse JSON et clés du contrat. Il ne crée **pas** une route REST pour `AdvisorAgent.evaluate_preinstallation`, qui reste une API Python. Aucun module de production, aucune spec, `conftest.py`, builder ou script de migration n’est modifié. Aucun test doublon n’est créé.

**Modification préparée.** Le fichier complet `03-Application/Test/Integration_Interfaces/interfaces/test_routes_phase8.py` compte **275 lignes**, SHA-256 `fd84db0b7a67a41f0ad0fcc7a462692a2d622c599a5a261ddd08425deca9b38f`. Son commentaire de chemin est aligné sur sa destination réelle et son en-tête `# Exécute EXG-…` cite exactement les **11 EXG** couvertes par les fonctions. Dans la seule fonction cible, la docstring ajoute MI_3 et trois assertions explicitent le `content-type` JSON de la requête, celui de la réponse et les clés minimales `tbox_ttl`, `abox_ttl`, `cti_clear_ttl`, `nl_bilan`, `network_requests_made`. Les assertions DEM_2 existantes sont conservées.

**Contrôles locaux réellement exécutés.** Compilation AST réussie ; mêmes **14 noms de tests** ; docstring module inchangée ; seule `test_exg_dem2_audit_foyer_bilan_nl` diffère ; tous les autres corps de fonctions sont AST-identiques ; hors docstring et trois assertions ajoutées, le corps cible est inchangé. La regex `ID_RE` extraite du builder détecte `EXG-MET-P8-DEM_2` et `EXG-TEC-P07-MI_3` dans la docstring de fonction. L’en-tête `# Exécute` correspond exactement à l’union des ancres de fonctions. FastAPI est absent du sandbox : le contrôle HTTP synthétique a été ignoré et aucune exécution TestClient locale n’est revendiquée.

**Impact simulé avant recette.** Une seule paire `(test, EXG)` et une EXG distincte sont ajoutées : **172 tests / 176 ancres / 78 EXG ancrées / 134 EXG au registre / 41 dettes `auto`**, au lieu de 172/175/77/134/42. MI_3 sort de la liste des dettes. Les domaines restent **AR=4, CT=4, HW=12, IN=4, MET=25, QU=29, SE=33, SH=12, TEC=49**.

**Recette opérateur prescrite.**

```bash
cd /data/SyncData/Projets/T2C_1/Workspace
cp /tmp/test_routes_phase8.py 03-Application/Test/Integration_Interfaces/interfaces/test_routes_phase8.py

python -m pytest 03-Application/Test/Integration_Interfaces/interfaces/test_routes_phase8.py::test_exg_dem2_audit_foyer_bilan_nl -q
python -m pytest 03-Application/Test/Integration_Interfaces/interfaces/test_routes_phase8.py -q
python -m pytest 03-Application/Test -q

python3 04-Scripts/build_registry.py \
  --version 2.38 \
  --specs-dir "$PWD/01-Principes_Spécifications" \
  --arbitrations "$PWD/01-Principes_Spécifications/arbitrages.json" \
  --compare "$PWD/01-Principes_Spécifications/registry_exigences.json"

python 04-Scripts/build_all.py
git diff --check
git status --short
```

**Résultats attendus et critère d’arrêt.** Le test cible doit produire **1 passed**, le fichier **14 passed**, puis la suite **172 passed**. Comme aucune spec ne change, le dry-run du registre doit afficher **134 EXG, 0 nouvelle / 0 disparue / 0 champ modifié**, compteurs **34/10** inchangés et sortie temporaire `/tmp/registry_dryrun.json`, sans modifier le dépôt. Tout écart de spec ou de métadonnée impose l’arrêt. `build_all.py` doit régénérer **28 specs**, confirmer **172/176/78/134/41**, zéro test nu, zéro ancre fantôme ou non conforme, retirer MI_3 des dettes et conserver les domaines. `git diff --check` doit être silencieux.

**Vérificateur P7 volontairement exclu.** `apply_5s2_p7_residential.py --verify` fige **175 ancres / 77 EXG / 42 dettes** : il serait faux après le changement attendu. Son dry-run, `--apply` et `--verify` n’ont pas été rejoués dans cette recette. Le geste ne déplace aucun fichier. Aucune publication de `registry_exigences.json`, aucun commit et aucun push n’ont été effectués.


**Résultats réels fournis par l’opérateur le 28/12/2026.**

- Pytest produit **1 passed in 0.43s** sur le test cible, **14 passed in 0.66s** sur le fichier puis **172 passed in 11.43s** sur toute la suite.
- Le dry-run du registre confirme **134 EXG**, **0 nouvelle / 0 disparue / 0 champ modifié**, **10 opérations appliquées / 34 entrées déclarées**, avec sortie `/tmp/registry_dryrun.json` et la mention explicite qu’aucun fichier du dépôt n’est modifié par ce dry-run.
- `build_all.py` régénère **28 specs, 0 ignorée**. La vue d’ancrages confirme **78 EXG ancrées, 0 fantôme, 0 non conforme et 0 test nu**. Le registre des tests confirme **172 tests, 176 ancres, 78/134 EXG et 41 dettes `auto`**. `EXG-TEC-P07-MI_3` est absente de la liste des 41 dettes. `vue_domaines.md` est régénérée.
- Le registre des modules scanne **22 modules `core/`**, sans avertissement, reste **inchangé et non reposé** par idempotence. Toutes les vues générées sont à jour.
- `git diff --check` ne produit aucune sortie. Le statut Git présente le `RM` attendu de `test_routes_phase8.py` vers `Integration_Interfaces/interfaces/`, avec ses modifications de contenu, et les autres modifications antérieures. Le `M` de `registry_exigences.json` correspond à la publication locale v2.38 antérieure, pas à une réécriture pendant ce dry-run ou ce `build_all.py`. Aucun commit ni push n’est consigné.

**Limites de preuve conservées.** L’extrait fourni ne montre ni la commande initiale `cp`, ni un `sha256sum` du fichier destination, ni le décompte détaillé des domaines après régénération. Le SHA-256 `fd84db0b7a67a41f0ad0fcc7a462692a2d622c599a5a261ddd08425deca9b38f` est donc celui du **livrable préparé**, pas une valeur re-mesurée dans le clone. Ces absences ne remettent pas en cause les résultats fonctionnels et compteurs ci-dessus, mais ne sont pas comblées par déduction.

### 10.13 Inventaire préparatoire du nettoyage borné, confirmation du clone requise le 28/12/2026

**Statut : PRÉ-INVENTAIRE RÉALISÉ SUR COPIES FOURNIES, AUCUNE CORRECTION APPLIQUÉE.** L’opérateur a arbitré le principe : « go pour la prochaine étape, l’inventaire puis le nettoyage borné des autres commentaires de chemins, de la prose et de `config.py` / imports ». La liste définitive sera figée après lecture du rapport produit dans le clone réel.

**Outil livré.** Le canvas de code **« Inventaire 5S2 du nettoyage borné »** contient un script Python complet de **383 lignes**, SHA-256 `de7d9285d6fd0348490571b45d637aa21e5bab2255c86656e26344804920c646`, avec en-tête `# Exécute EXG-FWK-P1-GOU_5, EXG-FWK-P1-GOU_35 et EXG-FWK-P11-REF_1`. Il analyse les commentaires, docstrings, imports et prose, compare les chemins déclarés aux chemins réels et écrit seulement `/tmp/inventory_5s2_cleanup.md` par défaut. Il refuse toute sortie dans le dépôt. Il ne contient pas de mode d’application.

**Validations locales réelles.** Compilation réussie. Un fixture synthétique de **10 fichiers** couvre ancien chemin, mauvais basename, pluriel `Tests/`, import legacy, variante valide, spec, historique, génération et chaîne runtime. Toutes les détections attendues sont obtenues, la chaîne runtime est ignorée et les empreintes avant/après sont identiques. Une reconstruction de **47 fichiers**, dont **37 Python et 27 tests** aux destinations 5S2, produit le pré-inventaire ci-dessous avec **47 empreintes inchangées**. Les copies disponibles mélangent des versions antérieures et des correctifs déjà livrés : ce résultat n’est pas présenté comme l’état autoritaire du clone. Les registres ne sont pas inclus dans la reconstruction.

**Résultats du pré-inventaire.**

| Famille | Résultat préliminaire | Disposition proposée |
|---|---|---|
| Chemins complets d’en-têtes de tests | **16 chemins différents du chemin réel**, dont trois anciens basenames et un pluriel `Tests/` | Corriger seulement la ligne de chemin après confirmation du hash source |
| Basename seul | **1** : `test_phase2_abox.py` déclare `test_phase2_quality.py` | Aligner sur `test_phase2_abox.py` |
| Référence déjà correcte | `test_routes_phase8.py` porte déjà son chemin actuel | Exclure des corrections ; ses 17 occurrences de chemin ne doivent pas être comptées comme dette |
| Spec normative | **1** : `SPC-TEC-P07-micro_agents_residential_01.md`, ligne 118, ancien chemin P7 | Correction de prose hors table générée, puis dry-run registre |
| `config.py` | **2 lignes** mêlant clôture P9 historique, 146 passed et v2.30 | Conserver les repères historiques explicites et ajouter une référence datée au 28/12/2026 |
| Imports | **0 legacy top-level** dans les sources examinées ; 20 `from core.config import`, 8 `import core.config`, 1 `from core import config` | Ne rien normaliser sans occurrence legacy confirmée ; préserver la variante valide |
| Prose courante | **4 références de chemin + 1 ligne de métriques** à revoir manuellement | Ne corriger que les références courantes certaines, pas les règles GOU_33/GOU_35 ni l’historique |
| Exclusions comptées | **32 occurrences de carnet historique**, **1 vue générée**, **1 métrique historique explicite** | Préserver sans réécriture automatique |

**Tests candidats aux corrections de chemins, sous réserve du rapport du clone.**

| Fichier réel | Anomalie préliminaire |
|---|---|
| `03-Application/Test/Fonctionnel_Assistances/test_phase8_confrontation.py` | Ancien chemin et basename `test_confrontation.py` |
| `03-Application/Test/Fonctionnel_Assistances/test_phase8_demonstrateur.py` | Ancien chemin racine |
| `03-Application/Test/Integration_Interfaces/parcours_de_bout_en_bout/test_dkg_pipeline.py` | Ancien chemin racine |
| `03-Application/Test/Moteurs_Modules_Fonctions/eol_engine/test_phase9_eol_engine.py` | Ancien basename `test_eol_engine.py` |
| `03-Application/Test/Moteurs_Modules_Fonctions/formalisation/test_phase10_formalisation.py` | Ancien chemin racine |
| `03-Application/Test/Moteurs_Modules_Fonctions/formalisation/test_phase10_linkage.py` | Ancien chemin racine |
| `03-Application/Test/Moteurs_Modules_Fonctions/formalisation/test_phase10_moulage.py` | Ancien chemin racine |
| `03-Application/Test/Moteurs_Modules_Fonctions/gateway/test_phase6_gateway.py` | Ancien chemin racine |
| `03-Application/Test/Moteurs_Modules_Fonctions/hitm_gateway/test_phase9_hitm_gateway.py` | Ancien basename `test_hitm_gateway.py` |
| `03-Application/Test/Moteurs_Modules_Fonctions/local_volumes/test_phase8_local_volumes.py` | Ancien basename `test_local_volumes.py` |
| `03-Application/Test/Moteurs_Modules_Fonctions/mitm_engine/test_phase5_mitm.py` | Ancien chemin racine |
| `03-Application/Test/Moteurs_Modules_Fonctions/reasoning_engine/test_phase5_inference.py` | Pluriel `03-Application/Tests/` et ancien chemin racine |
| `03-Application/Test/Moteurs_Modules_Fonctions/residential/test_phase7_residential.py` | Ancien chemin racine |
| `03-Application/Test/Moteurs_Modules_Fonctions/scan_engine/test_agent_local_host_abox.py` | Ancien chemin racine |
| `03-Application/Test/Socle_Transverse/test_architecture_separation.py` | Ancien chemin racine |
| `03-Application/Test/Socle_Transverse/test_mcp_server.py` | Ancien chemin racine |
| `03-Application/Test/Socle_Transverse/shacl_conformance/test_phase2_abox.py` | Basename `test_phase2_quality.py` au lieu de `test_phase2_abox.py` |

**Prose à revoir sans correction automatique.** `ARCHITECTURE.md` conserve un témoin daté du 26/12 et une ligne « Au canon » à **77 EXG / 135 / 175 ancres** : distinguer l’historique de l’état courant **78/134/176** avant tout ajout daté. `CARTE_DOCUMENTS.md` et le titre de `README_METHODE.md` portent le giron racine `03-Application/Test/`, toujours exact avec ses sous-répertoires. La règle de nommage de `README_METHODE.md` ligne 168 relève de GOU_33 et ne sera pas réécrite dans ce geste documentaire. Les commandes anciennes du présent carnet sont des preuves historiques et restent inchangées.

**Inventaire opérateur requis avant le nettoyage.** Après export du canvas vers `/tmp/inventory_5s2_cleanup.py` :

```bash
cd /data/SyncData/Projets/T2C_1/Workspace
python /tmp/inventory_5s2_cleanup.py
```

Résultat attendu : rapport `/tmp/inventory_5s2_cleanup.md`, lecture des registres réels **v2.38** et **172/176/78/134/41**, liste des occurrences du clone et mention « Aucun fichier du dépôt modifié ». Retourner ce rapport permet de figer les fichiers, anciennes chaînes, nouvelles chaînes et SHA-256 avant/après. **Aucun nettoyage n’est appliqué à cette étape.** Aucun registre, commit ou push.

### 10.14 Spécification du geste 5S2-CLEAN-1 après inventaire réel du clone, 28/12/2026

**Statut : SPÉCIFICATION AVANT CODE, PUIS OUTIL LIVRÉ ET VALIDÉ SUR FIXTURE. Inventaire réel reçu, aucune correction appliquée dans le clone.** Le rapport `/tmp/inventory_5s2_cleanup.md` analyse **90 fichiers Python dont 27 tests**, confirme le registre **v2.38** et les compteurs **172 tests / 176 ancres / 78 EXG ancrées / 134 EXG au registre / 41 dettes `auto`**. Il diffère du pré-inventaire sur copies : le clone contient notamment **1 import legacy**, **13 occurrences de specs** et davantage de prose. Seules les occurrences ci-dessous dont la cible réelle est établie entrent dans le geste.

**Preuve historique de la première livraison, remplacée par la section 10.14.1.** Le Canvas **« Nettoyage borné 5S2 : dry-run, apply, verify »** contient le script complet de **688 lignes**, SHA-256 `2835694c6171275a2c28aeb4f13af4f03e73efd9efcabf50014a89ee2acbff69`, avec en-tête `# Exécute EXG-FWK-P1-GOU_5, EXG-FWK-P1-GOU_35 et EXG-FWK-P11-REF_1`. Compilation réussie et corps du Canvas strictement identique au fichier testé. Cinq scénarios sur fixture synthétique des 27 fichiers sont verts : dry-run sans modification du dépôt, apply puis verify avec 27 hashes conformes et sauvegarde de 27 originaux plus le plan, refus avant écriture sur hash divergent, refus sur plan altéré, refus sur export `DIR_MODELS` absent, et restauration complète après échec simulé au deuxième fichier. Les fins de ligne CRLF de `config.py` sont préservées dans le fixture. **Ces preuves locales ne sont ni un pytest ni un apply réel dans le clone. Version initiale historique : ne pas utiliser ce hash après l’addendum 10.14.1.**

#### Contrat fonctionnel

Le geste 5S2-CLEAN-1 réalise **27 remplacements localisés dans 27 fichiers** :

| Famille | Nombre | Disposition |
|---|---:|---|
| En-têtes de tests | **17** | Remplacer uniquement la ligne déclarée par le chemin réel, sans déplacer ni renommer de fichier |
| Prose normative de specs | **7** | Corriger sept puces hors tables `GENERATED`, puis imposer un dry-run du registre |
| Métrique courante | **1** | Actualiser `ARCHITECTURE.md` ligne 364 au 28/12/2026, sans toucher au témoin daté ligne 363 |
| En-tête de `config.py` | **1 insertion** | Préserver les lignes 8 et 9 historiques et ajouter la référence courante datée après la ligne 9 |
| Import legacy | **1** | Remplacer le module top-level par `core.config` et aliaser `DIR_MODELS` en `MODELS_DIR`, après contrôle des exports |

Les **17 corrections d’en-têtes** sont les suivantes. Les numéros de ligne et le texte intégral ancien sont des préconditions d’arrêt, pas de simples indices.

| Fichier et ligne | Ancien texte | Nouveau texte |
|---|---|---|
| `03-Application/Test/Fonctionnel_Assistances/test_phase8_confrontation.py:1` | `# 03-Application/Test/test_confrontation.py` | `# 03-Application/Test/Fonctionnel_Assistances/test_phase8_confrontation.py` |
| `03-Application/Test/Fonctionnel_Assistances/test_phase8_demonstrateur.py:1` | `# 03-Application/Test/test_phase8_demonstrateur.py` | `# 03-Application/Test/Fonctionnel_Assistances/test_phase8_demonstrateur.py` |
| `03-Application/Test/Integration_Interfaces/parcours_de_bout_en_bout/test_dkg_pipeline.py:2` | `03-Application/Test/test_dkg_pipeline.py` | `03-Application/Test/Integration_Interfaces/parcours_de_bout_en_bout/test_dkg_pipeline.py` |
| `03-Application/Test/Moteurs_Modules_Fonctions/eol_engine/test_phase9_eol_engine.py:1` | `# 03-Application/Test/test_eol_engine.py` | `# 03-Application/Test/Moteurs_Modules_Fonctions/eol_engine/test_phase9_eol_engine.py` |
| `03-Application/Test/Moteurs_Modules_Fonctions/formalisation/test_phase10_formalisation.py:1` | `# 03-Application/Test/test_phase10_formalisation.py` | `# 03-Application/Test/Moteurs_Modules_Fonctions/formalisation/test_phase10_formalisation.py` |
| `03-Application/Test/Moteurs_Modules_Fonctions/formalisation/test_phase10_linkage.py:1` | `# 03-Application/Test/test_phase10_linkage.py` | `# 03-Application/Test/Moteurs_Modules_Fonctions/formalisation/test_phase10_linkage.py` |
| `03-Application/Test/Moteurs_Modules_Fonctions/formalisation/test_phase10_moulage.py:1` | `# 03-Application/Test/test_phase10_moulage.py` | `# 03-Application/Test/Moteurs_Modules_Fonctions/formalisation/test_phase10_moulage.py` |
| `03-Application/Test/Moteurs_Modules_Fonctions/gateway/test_phase6_gateway.py:2` | `03-Application/Test/test_phase6_gateway.py` | `03-Application/Test/Moteurs_Modules_Fonctions/gateway/test_phase6_gateway.py` |
| `03-Application/Test/Moteurs_Modules_Fonctions/hitm_gateway/test_phase9_hitm_gateway.py:1` | `# 03-Application/Test/test_hitm_gateway.py` | `# 03-Application/Test/Moteurs_Modules_Fonctions/hitm_gateway/test_phase9_hitm_gateway.py` |
| `03-Application/Test/Moteurs_Modules_Fonctions/local_volumes/test_phase8_local_volumes.py:1` | `# 03-Application/Test/test_local_volumes.py` | `# 03-Application/Test/Moteurs_Modules_Fonctions/local_volumes/test_phase8_local_volumes.py` |
| `03-Application/Test/Moteurs_Modules_Fonctions/mitm_engine/test_phase5_mitm.py:2` | `03-Application/Test/test_phase5_mitm.py` | `03-Application/Test/Moteurs_Modules_Fonctions/mitm_engine/test_phase5_mitm.py` |
| `03-Application/Test/Moteurs_Modules_Fonctions/reasoning_engine/test_phase5_inference.py:2` | `03-Application/Tests/test_phase5_inference.py` | `03-Application/Test/Moteurs_Modules_Fonctions/reasoning_engine/test_phase5_inference.py` |
| `03-Application/Test/Moteurs_Modules_Fonctions/residential/test_phase7_residential.py:3` | `03-Application/Test/test_phase7_residential.py` | `03-Application/Test/Moteurs_Modules_Fonctions/residential/test_phase7_residential.py` |
| `03-Application/Test/Moteurs_Modules_Fonctions/scan_engine/test_agent_local_host_abox.py:1` | `# 03-Application/Test/test_agent_local_host_abox.py` | `# 03-Application/Test/Moteurs_Modules_Fonctions/scan_engine/test_agent_local_host_abox.py` |
| `03-Application/Test/Socle_Transverse/shacl_conformance/test_phase2_abox.py:3` | `test_phase2_quality.py` | `test_phase2_abox.py` |
| `03-Application/Test/Socle_Transverse/test_architecture_separation.py:1` | `# 03-Application/Test/test_architecture_separation.py` | `# 03-Application/Test/Socle_Transverse/test_architecture_separation.py` |
| `03-Application/Test/Socle_Transverse/test_mcp_server.py:2` | `03-Application/Test/test_mcp_server.py` | `03-Application/Test/Socle_Transverse/test_mcp_server.py` |

Les **7 corrections de specs**, toutes sur des puces et non dans une table générée, sont :

| Fichier et ligne | Chemin ancien | Chemin nouveau |
|---|---|---|
| `01-Principes_Spécifications/TRANSVERSAL/SPC-FWK-P5-RULES_01__Reasoning_Rules_RBox_Inference.md:169` | `03-Application/Tests/test_phase5_inference.py` | `03-Application/Test/Moteurs_Modules_Fonctions/reasoning_engine/test_phase5_inference.py` |
| `01-Principes_Spécifications/TRANSVERSAL/SPC-FWK-P6_Matrice_Habilitations_TLP.md:96` | `03-Application/Test/test_phase6_gateway.py` | `03-Application/Test/Moteurs_Modules_Fonctions/gateway/test_phase6_gateway.py` |
| `01-Principes_Spécifications/USECASE_METIER/SPC-MET-P8-demonstrateur_phase8_01.md:281` | `03-Application/Test/test_phase8_demonstrator.py` | `03-Application/Test/Fonctionnel_Assistances/test_phase8_demonstrateur.py` |
| `01-Principes_Spécifications/USECASE_TECHNIQUE/SPC-TEC-P07-micro_agents_residential_01.md:118` | `03-Application/Test/test_phase7_residential.py` | `03-Application/Test/Moteurs_Modules_Fonctions/residential/test_phase7_residential.py` |
| `01-Principes_Spécifications/USECASE_TECHNIQUE/SPC-TEC-P5-CONSO_01__AgentMITM_Consolidation_SKOS-RéconciliationSémantique.md:177` | `03-Application/Tests/test_phase5_mitm.py` | `03-Application/Test/Moteurs_Modules_Fonctions/mitm_engine/test_phase5_mitm.py` |
| `01-Principes_Spécifications/USECASE_TECHNIQUE/SPC-TEC-P5-DATA_01_Raisonnement_Propagation_Silent_Cascade.md:132` | `03-Application/Tests/test_phase5_inference.py` | `03-Application/Test/Moteurs_Modules_Fonctions/reasoning_engine/test_phase5_inference.py` |
| `01-Principes_Spécifications/USECASE_TECHNIQUE/SPC-TEC-P6_API_Gateway_TLP_01.md:130` | `03-Application/Test/test_phase6_gateway.py` | `03-Application/Test/Moteurs_Modules_Fonctions/gateway/test_phase6_gateway.py` |

Les trois autres remplacements sont :

1. `01-Principes_Spécifications/ARCHITECTURE.md:364` : remplacer uniquement la phrase « Au canon » par **« Au 28/12/2026 »** et les compteurs par **78 EXG ancrées / 134 EXG au registre et 176 ancres**. La ligne 363, témoin daté explicite, reste inchangée.
2. `03-Application/core/config.py:9` : conserver `passed ; registre exigences : v2.30.` puis insérer `Référence courante au 2026-12-28 : 172 passed ; registre exigences v2.38 ;` et `172 tests, 176 ancres, 78 EXG ancrées, 134 EXG au registre, 41 dettes auto.`
3. `03-Application/models/fetch_models.py:9` : remplacer `from config import MODELS_DIR, NER_MODEL_NAME, EMBEDDING_MODEL_NAME` par un import parenthésé depuis `core.config`, avec `DIR_MODELS as MODELS_DIR`, `NER_MODEL_NAME` et `EMBEDDING_MODEL_NAME`. Le dry-run doit vérifier par AST que ces trois exports existent dans le `config.py` réel, sinon arrêt.

#### Exclusions et arrêt sur ambiguïté

- `03-Application/Test/Integration_Interfaces/interfaces/test_routes_phase8.py:1` est déjà exact : **aucune correction**.
- Les **7 variantes** `from core import config` sont valides et préservées, ainsi que les autres styles `import core.config` et `from core.config import`.
- Les deux occurrences de `SPC-FWK-P1-GOUVERNANCE_01.md` décrivent le bon giron racine ; GOU_33 et GOU_35 ne sont pas réécrites.
- Les références à `test_phase8_compliance.py` (**2**), `test_phase5_ner_validation.py` (**1**) et `test_simulator.py` (**1**) n’ont pas de destination réelle établie dans le rapport : **exclues, aucun chemin deviné**.
- Les chemins racine dans `CARTE_DOCUMENTS.md`, `README_METHODE.md`, `ATELIER.md`, les doctrines et le code Dataview sont des girons ou du code valide : **exclus**.
- Les **74 occurrences chiffrées** ne sont pas toutes des dettes. Seule `ARCHITECTURE.md:364` est corrigée ; les **73 autres** restent hors apply automatique et à revue séparée. Les **14 historiques explicites**, **61 occurrences du carnet**, **2 vues générées**, archives et non-suivis sont préservés.
- Aucune vue, table `GENERATED`, registry JSON, règle de nommage GOU_33 ou preuve historique n’est éditée manuellement.

#### Contrat de sécurité et recette

L’outil livre trois commandes distinctes :

1. `dry-run` : valider toutes les lignes anciennes, les chemins réels, l’absence de cible `GENERATED` et les exports de config ; calculer les SHA-256 avant et après simulé ; écrire un plan JSON hors du dépôt, sans aucune écriture dans le clone.
2. `apply --plan …` : exiger le plan du dry-run, recalculer chaque SHA-256 courant et **arrêter avant toute écriture si une copie diffère**. Sauvegarder chaque original dans `/tmp`, appliquer atomiquement, restaurer les originaux en cas d’échec, puis contrôler les SHA-256 après.
3. `verify --plan …` : exiger les nouvelles lignes et les SHA-256 après du plan, sans écrire.

Recette opérateur attendue après apply : tests ciblés des 17 fichiers, suite complète **172 passed**, dry-run `build_registry.py --version 2.38 --compare …` à **0/0/0**, `build_all.py` à **28 specs** et compteurs **172/176/78/134/41**, `git diff --check` silencieux et `git status --short` relu. **Aucun commit, push ou publication de `registry_exigences.json` sans autorisation séparée.**

### 10.14.1 Addendum de spécification après refus du dry-run initial, 29/12/2026

**Statut : DRY-RUN INITIAL REFUSÉ AVANT TOUTE ÉCRITURE, PUIS CORRECTIF SPÉCIFIÉ, LIVRÉ ET VALIDÉ SUR FIXTURE.** Le hash de l’outil exporté est conforme à `2835694c6171275a2c28aeb4f13af4f03e73efd9efcabf50014a89ee2acbff69`, mais deux lignes réelles diffèrent des chaînes déduites du rapport nettoyé. Le refus est une preuve de fonctionnement des gardes, pas un échec fonctionnel du clone. Aucun plan applicable n’a été produit et aucun fichier du dépôt n’a été modifié.

Les deux chaînes exactes à préserver sont arbitrées ainsi :

1. `01-Principes_Spécifications/USECASE_METIER/SPC-MET-P8-demonstrateur_phase8_01.md:281` commence par **deux tabulations réelles**, suivies de `- 03-Application/Test/test_phase8_demonstrator.py`. La nouvelle ligne conserve ces deux tabulations et remplace seulement le chemin par `03-Application/Test/Fonctionnel_Assistances/test_phase8_demonstrateur.py`.
2. `03-Application/models/fetch_models.py:9` commence par **quatre espaces**. Le nouvel import parenthésé conserve quatre espaces sur `from core.config import (`, huit espaces sur les trois lignes de noms et quatre espaces sur la parenthèse fermante. L’alias `DIR_MODELS as MODELS_DIR` et le contrôle AST des exports restent inchangés.

Le périmètre demeure **27 remplacements dans 27 fichiers**. Toute autre divergence d’indentation ou de contenu doit continuer à arrêter le dry-run. Le script initial au hash `2835694c…cff69` est **historique, ne pas utiliser**.

**Livraison corrigée le 29/12/2026.** Le même Canvas contient désormais la version complète canonique de **688 lignes**, SHA-256 `ed4a03149d5a6d080c2663b4c9f153230f72d279f920f15aa9cf30a7a17022b7`, strictement identique au script compilé et testé. Les **5 scénarios du fixture sont de nouveau verts**, avec assertions explicites sur les deux tabulations de la spec et les quatre/huit espaces de l’import, en plus des gardes hash, plan, exports, CRLF et rollback. **Un nouveau dry-run dans le clone reste requis ; aucun ancien plan ne pourra être réutilisé et aucune correction réelle n’est revendiquée.**

### 10.14.2 Dry-run corrigé réel validé et revue avant apply, 29/12/2026

**Statut : DRY-RUN RÉEL OK, REVUE TERMINÉE, APPLY ET VERIFY AUTORISÉS SUR LE PLAN EXACT. Aucune correction encore appliquée.** L’opérateur a réexporté l’outil avec le SHA-256 conforme `ed4a03149d5a6d080c2663b4c9f153230f72d279f920f15aa9cf30a7a17022b7`. Le clone produit `DRY-RUN OK : 27 remplacements dans 27 fichiers`, le plan `/tmp/cleanup_5s2_plan.json` et le rapport `/tmp/cleanup_5s2_dryrun.md`, avec la mention explicite **« Aucun fichier du dépôt modifié »**.

La revue du rapport complet confirme :

- **17 en-têtes, 7 puces de specs, 1 métrique, 1 insertion de config et 1 import**, soit 27 fichiers et 27 couples de SHA-256 avant/après simulé ;
- les deux tabulations réelles de la spec P8 et les quatre/huit espaces de l’import sont préservés ;
- les chemins nouveaux correspondent aux fichiers réels, sans cible `GENERATED`, sans référence non résolue et sans variante d’import valide normalisée ;
- le hash avant de `test_phase7_residential.py` est bien `2a132d6f7652e50f289e9cde06ab9d783a770aeb1968a4e2c4f79c89d07ed278`, déjà connu comme hash du déplacement P7 recetté ;
- les registres réels cités par l’outil restent **v2.38** et **172/176/78/134/41**. Les dates du 28/12 inscrites dans `config.py` et `ARCHITECTURE.md` désignent cet état constaté, pas une exécution prétendument réalisée le 29/12.

**Décision :** apply puis verify sont autorisés uniquement avec ce plan et ce hash d’outil, avec sauvegardes dans `/tmp/cleanup_5s2_backup_20261229`. Toute divergence doit arrêter le geste. Résultats attendus : `APPLY OK : 27 remplacements` puis `VERIFY OK : 27 remplacements`. Les preuves de sortie doivent être retournées avant les tests ciblés, la suite 172, le dry-run du registre, `build_all.py` et les contrôles Git. Aucun commit, push ou publication de registre n’est autorisé par cette revue.

### 10.14.3 Apply et verify réels du nettoyage borné, 29/12/2026

**Statut : APPLY ET VERIFY RÉELS RÉUSSIS. Recette complète requise avant clôture.** Sur le plan relu en section 10.14.2, l’opérateur exécute apply avec l’outil SHA-256 `ed4a03149d5a6d080c2663b4c9f153230f72d279f920f15aa9cf30a7a17022b7` et les sauvegardes `/tmp/cleanup_5s2_backup_20261229`.

Preuves retournées :

```text
APPLY OK : 27 remplacements
Sauvegardes : /tmp/cleanup_5s2_backup_20261229
Rapport : /tmp/cleanup_5s2_apply.md
VERIFY OK : 27 remplacements, hashes et nouveaux blocs conformes
Aucun fichier modifié par verify.
```

Les **27 remplacements dans 27 fichiers** sont donc appliqués, avec hashes après et nouveaux blocs conformes. Les originaux et le plan sont sauvegardés hors du dépôt. Verify n’a effectué aucune écriture. Cette preuve ne couvre ni les tests fonctionnels, ni le dry-run du registre, ni la régénération des vues, ni Git.

**Recette autorisée et attendue :** tests ciblés des 17 fichiers de tests, suite complète **172 passed**, dry-run `build_registry.py --version 2.38 --compare …` à **0/0/0**, `build_all.py` à **28 specs** et **172/176/78/134/41**, nouveau verify après régénération, `git diff --check` silencieux et `git status --short` relu. Le hash de `registry_exigences.json` doit rester identique avant/après `build_all.py`. Toute sortie divergente doit être retournée avant poursuite. Aucun commit, push ou publication de `registry_exigences.json`.

### 10.14.4 Recette fonctionnelle verte et revue Git avant clôture, 29/12/2026

**Statut : RECETTE FONCTIONNELLE ET DOCUMENTAIRE VERTE. Clôture suspendue à la qualification du working tree.** Les preuves réelles retournées par l’opérateur sont :

- tests ciblés des 17 fichiers : **113 passed in 11.35s** ;
- suite complète : **172 passed in 12.07s** ;
- dry-run du registre : **134 EXG**, **0 nouvelle / 0 disparue / 0 champ modifié**, **10 opérations appliquées / 34 entrées déclarées**, sortie `/tmp/registry_dryrun.json`, aucun fichier du dépôt modifié ;
- `build_all.py` : **28 specs régénérées, 0 ignorée**, **172 tests**, **176 ancres**, **78 EXG ancrées / 134**, **0 ancre fantôme**, **0 non conforme**, **0 test nu**, **41 dettes `auto`** inchangées, registre des modules et docstrings cohérents, toutes les vues générées à jour ;
- SHA-256 de `registry_exigences.json` identique avant et après `build_all.py` : `00f65192faf6590fc3293227f7275d37e829c32de154cb09276df2f42ba7934e` ;
- nouveau verify après régénération : **27 remplacements, hashes et nouveaux blocs conformes**, aucune écriture ;
- `git diff --check` : aucune sortie d’erreur.

**Trois qualifications Git restent requises avant clôture :**

1. `03-Application/models/fetch_models.py` est bien modifié et vérifié par le plan, avec original sauvegardé, mais **n’apparaît pas dans `git status --short`**. Il faut établir par `git ls-files`, `git check-ignore` et le diff contre la sauvegarde s’il est suivi, ignoré, non suivi ou masqué par un flag Git. Aucune conclusion déduite du seul status.
2. `registry_modules.json`, `registry_tests.json`, `vue_ancrages_tests.md` et `vue_domaines.md` apparaissent modifiés. Leurs diffs doivent être relus pour distinguer régénération attendue et état préexistant. Le hash inchangé de `registry_exigences.json` exclut en revanche une réécriture de ce registre pendant `build_all.py`.
3. `00-Projet/phases/Phase11/inventory_5s2_cleanup.md` apparaît **non suivi** dans le répertoire du carnet. Le carnet unique reste la seule capitalisation : ce rapport doit rester hors commit et son déplacement vers `/tmp` ou sa conservation non suivie requiert un arbitrage explicite. Les non-suivis `0`, `=` et l’ancien carnet, ainsi que les modifications d’archives, restent hors périmètre et préservés.

**Aucun commit, push, suppression, publication de registre ou statut CLOSE n’est acté à cette étape.**

### 10.14.5 Revue du diff généré et arbitrage Git de `fetch_models.py`, 29/12/2026

**Statut : DIFF GÉNÉRÉ ACCEPTÉ ET RAPPORT SATELLITE DÉPLACÉ. Arbitrage de principe acté pour suivre le source Python, spécification du correctif `.gitignore` encore requise. 5S2 reste ACTIVE.**

**Revue bornée des quatre fichiers générés.** Le diff `/tmp/cleanup_5s2_generated.diff`, long de **1 208 lignes**, a fait l’objet d’un inventaire exhaustif de toutes ses lignes ajoutées et supprimées. Il ne contient que les changements attendus :

- `registry_modules.json` : horodatage `2026-12-29T11:14:32+00:00` et `loc` de `core/config.py` de **257 à 259**, conséquence directe des deux lignes ajoutées par 5S2-CLEAN-1 ;
- `registry_tests.json` : référence **2.37 → 2.38**, compteurs **175/77/42 → 176/78/41**, ajout de l’ancrage MI_3 sur `test_routes_phase8.py::test_exg_dem2_audit_foyer_bilan_nl`, retrait de MI_3 des dettes et mise à jour correspondante de ses `recettes` et de sa docstring ;
- **123 couples de lignes `domaine`**, tous des transitions `TEC` vers `AR` (**4**), `CT` (**4**), `HW` (**12**), `IN` (**4**), `MET` (**25**), `QU` (**29**), `SE` (**33**) ou `SH` (**12**), correspondant au mapping déjà recetté ;
- `vue_ancrages_tests.md` : ajout de la seule ligne MI_3 ;
- `vue_domaines.md` : Sobriété & Local-First passe de **16 à 17 EXG ancrées** et de **6 à 5 dettes**, avec retrait de l’arête MI_3.

Aucun autre type de changement n’a été détecté dans ce diff. Cette acceptation couvre ces quatre fichiers seulement, pas l’intégralité du working tree. Elle ne vaut ni commit, ni staging, ni publication.

**Qualification de `fetch_models.py` et arbitrage opérateur.** Le fichier est local et ignoré : `.gitignore:33` porte `03-Application/models/`, et `git status --short --ignored` le classe `!!`. Le diff contre `/tmp/cleanup_5s2_backup_20261229/03-Application/models/fetch_models.py` confirme que seul l’import a changé. L’opérateur arbitre que **le source Python doit être pris en compte par Git**, que seules les données volumineuses des modèles doivent rester exclues et que **la correction d’import vers `core.config` doit être conservée**. Aucune restauration de l’ancien import n’est donc autorisée.

**Spécification à valider avant code.** La piste bornée recommandée est de conserver `03-Application/models/fetch_models.py` à sa place, de resserrer `.gitignore` sur `03-Application/models/cache/` et les autres données volumineuses effectivement inventoriées, puis de contrôler que le source apparaît non ignoré. Un déplacement vers `core/` ou `scripts/` n’est pas acté : il exigerait d’abord un inventaire des consommateurs et une recette d’import séparée. Le `.gitignore` complet et la liste des fichiers du répertoire `models/` sont requis avant toute livraison complète. Tout `git add`, commit ou push reste soumis à une autorisation explicite séparée.

**Rapport satellite.** L’opérateur confirme avoir déplacé `00-Projet/phases/Phase11/inventory_5s2_cleanup.md` vers `/tmp/inventory_5s2_cleanup_clone.md`. La capitalisation reste donc uniquement dans le présent carnet. Les autres non-suivis et les modifications d’archives hors périmètre sont préservés. **La clôture de 5S2-CLEAN-1 reste suspendue au correctif Git spécifié, appliqué et recetté, puis à une revue finale du status.**

### 10.14.6 Spécification du correctif Git 5S2-CLEAN-1-GIT-1, 29/12/2026

**Statut : SPÉCIFICATION VALIDÉE AVANT CODE, OUTIL LIVRÉ ET VALIDÉ SUR FIXTURE. Dry-run réel requis, aucun apply autorisé à cette étape. 5S2 reste ACTIVE.**

**Inventaire réel figé.** Le `.gitignore` complet a été fourni, avec SHA-256 `25fb96a6822320d841eaed9782bab3c4e9c9ec4eb42d338df0c4c3dba5d830f6`. `03-Application/models/fetch_models.py` a SHA-256 `26cf02be4b45a9c4fef96eb15bec17ae92a001d4926bc87e9318e646690fb86c` et une taille de **3 430 octets**. Aucun fichier de `03-Application/models/` n’est suivi par Git. L’inventaire trouve **15 fichiers** : les **14 fichiers du cache** et ce seul source hors cache. Le cache occupe **1,8 G**, avec `model.safetensors` de **90 864 192 octets** et `pytorch_model.bin` de **1 782 000 995 octets**. `git check-ignore -v` attribue actuellement les trois chemins contrôlés à `.gitignore:33:03-Application/models/`.

**Contrat fonctionnel borné.** Supprimer **uniquement la ligne 33 `03-Application/models/`**. Conserver byte pour byte toutes les autres lignes, notamment `03-Application/models/cache/` et `03-Application/models/cache/*`, ainsi que les fins de ligne et les espaces finaux. Ne modifier ni déplacer `fetch_models.py`, dont le hash doit rester `26cf02be…b86c`. Ne toucher à aucun autre fichier, à l’index Git, aux registres ou aux vues générées. Aucun `git add`, commit ou push n’est inclus.

**Contrat de l’outil.** Le dry-run doit valider la racine, les deux hashes et l’inventaire exact des 15 chemins/tailles ; exiger une occurrence unique de la ligne globale ; produire hors du dépôt un candidat complet, un plan JSON et un diff unified limité à cette suppression. Dans un dépôt Git temporaire sous `/tmp`, il doit prouver par `git check-ignore --no-index` que `fetch_models.py` n’est plus ignoré et que les 14 fichiers de cache le restent. Apply devra exiger ce plan et le hash de l’outil, revérifier toutes les préconditions, sauvegarder l’original sous `/tmp`, écrire atomiquement et restaurer en cas d’échec. Verify sera strictement read-only : hash candidat, hash du source inchangé, cache toujours ignoré et `git ls-files --others --exclude-standard -- 03-Application/models` limité au seul `fetch_models.py`.

**Livraison et validation locale.** Le Canvas **« Correctif Git 5S2 : suivre fetch_models.py, ignorer le cache »** contient le script complet de **568 lignes**, SHA-256 `1cc2d6eadec3e9f06fb922f1aa8233068c418e3d4e2f66558afb718e932322e4`, avec en-tête `# Exécute EXG-FWK-P1-GOU_5, EXG-FWK-P1-GOU_35 et EXG-FWK-P11-REF_1`. Son corps est strictement identique au fichier compilé et testé. Le script de test, SHA-256 `4ecc66bbf47c18a98c794b82accdddb224e28aa7dc4f693c4c664a5fd48484d1`, produit **9 scénarios verts** : dry-run/apply/verify et préservation de l’index, refus sur hash `.gitignore`, inventaire inattendu, plan altéré et source modifié, rollback après échec simulé, verify read-only, préservation CRLF et refus d’une exclusion globale conservée. **L’exécutable Git est absent du sandbox : ces scénarios utilisent un double Git contrôlé. Ils ne constituent ni un dry-run réel, ni une preuve avec le vrai Git, ni un pytest dans le clone.**

**Rectificatif sur le rapport satellite.** La confirmation antérieure de déplacement reste un témoignage historique, mais le contrôle du 29/12 indique que `/tmp/inventory_5s2_cleanup_clone.md` est **introuvable**, tandis que le rapport est bien absent du dépôt. Il ne faut ni conclure à une suppression volontaire ni recréer un satellite dans le dépôt. Sa localisation ou sa régénération read-only hors du dépôt reste un point de clôture séparé.

### 10.14.7 Dry-run réel de 5S2-CLEAN-1-GIT-1 validé et revue avant apply, 29/12/2026

**Statut : DRY-RUN RÉEL OK, REVUE TERMINÉE, APPLY ET VERIFY AUTORISÉS SUR LE PLAN EXACT. Aucun apply encore revendiqué. 5S2 reste ACTIVE.**

L’opérateur a exporté l’outil avec SHA-256 conforme `1cc2d6eadec3e9f06fb922f1aa8233068c418e3d4e2f66558afb718e932322e4`. Le dry-run réel produit `DRY-RUN OK : 1 ligne supprimée, source visible, 14 fichiers de cache ignorés` et la mention explicite **« Aucun fichier du dépôt modifié »**. Les preuves relues sont :

- `.gitignore` avant : `25fb96a6822320d841eaed9782bab3c4e9c9ec4eb42d338df0c4c3dba5d830f6` ;
- candidat complet : `/tmp/cleanup_5s2_gitignore_20261229_candidate`, SHA-256 `cab9a08e78a2e26f70c21e4cc3e07aed987a99d0f1117a887b512ec9faa7acd8` ;
- `fetch_models.py` inchangé : `26cf02be4b45a9c4fef96eb15bec17ae92a001d4926bc87e9318e646690fb86c` ;
- index Git figé : `fce6201f85aacab50c6ca9d237ac1d27ac39ccff802ac285a4099a8758903568` ;
- plan : `/tmp/cleanup_5s2_gitignore_20261229_plan.json` et rapport : `/tmp/cleanup_5s2_gitignore_20261229_dryrun.md` ;
- preuve avec le vrai Git dans le dépôt temporaire : source non ignoré, **14/14 fichiers de cache ignorés**, seul `03-Application/models/fetch_models.py` visible ;
- diff unified limité à la suppression de la ligne 33 `03-Application/models/`, avec conservation de `03-Application/models/cache/` et `03-Application/models/cache/*`.

**Rapport satellite retrouvé.** La recherche retourne `/tmp/inventory_5s2_cleanup.md`, sous son nom initial et non sous le suffixe `_clone`. Le rapport est donc bien hors du dépôt et localisé. Aucune suppression n’est déduite de l’ancienne absence du chemin `_clone`, et aucun nouveau déplacement n’est nécessaire.

**Décision :** apply puis verify sont autorisés avec l’outil et le plan ci-dessus, sauvegarde `/tmp/cleanup_5s2_gitignore_backup_20261229` et rapport `/tmp/cleanup_5s2_gitignore_20261229_apply.md`. Résultats attendus : `APPLY OK : 1 ligne supprimée dans .gitignore`, puis `VERIFY OK : suppression unique, source visible, cache 14/14 ignoré, index inchangé`. Les preuves et les contrôles Git doivent être retournés avant la recette pytest. Aucun `git add`, commit, push ou publication de registre n’est autorisé par cette revue.

### 10.14.8 Apply et verify réels de 5S2-CLEAN-1-GIT-1, contrôles Git conformes, 29/12/2026

**Statut : APPLY ET VERIFY RÉELS RÉUSSIS, CONTRÔLES GIT CONFORMES. Recette pytest et verify final requis avant clôture. 5S2 reste ACTIVE.**

Sur le plan relu en section 10.14.7, l’opérateur obtient :

```text
APPLY OK : 1 ligne supprimée dans .gitignore
Sauvegarde : /tmp/cleanup_5s2_gitignore_backup_20261229
Rapport : /tmp/cleanup_5s2_gitignore_20261229_apply.md
VERIFY OK : suppression unique, source visible, cache 14/14 ignoré, index inchangé
Aucun fichier modifié par verify.
```

Les contrôles réels confirment :

- `git diff -- .gitignore` limité à la suppression de `03-Application/models/`, avec conservation des deux règles de cache ;
- status `.gitignore` modifié **non indexé**, `?? 03-Application/models/fetch_models.py`, et les **14 fichiers de cache** en `!!` ;
- SHA-256 de `.gitignore` : `cab9a08e78a2e26f70c21e4cc3e07aed987a99d0f1117a887b512ec9faa7acd8` ;
- SHA-256 de `fetch_models.py` inchangé : `26cf02be4b45a9c4fef96eb15bec17ae92a001d4926bc87e9318e646690fb86c` ;
- index Git inchangé par verify et `git diff --check` sans sortie.

**Recette autorisée.** Contrôler par AST que `fetch_models.py` contient bien un `ImportFrom` depuis `core.config`, exécuter la suite complète avec résultat attendu **172 passed**, puis rejouer verify avec le même plan et `git diff --check`. Les preuves doivent être retournées avant toute proposition de clôture. Aucun `git add`, commit, push, `build_all.py` ou publication de registre n’est inclus dans ce geste Git seul.

### 10.14.9 Recette fonctionnelle finale de 5S2-CLEAN-1-GIT-1, 29/12/2026

**Statut : RECETTE CORRECTIVE VERTE. Revue Git globale après tests requise avant de décider la clôture de 5S2-CLEAN-1. La brique 5S2 reste ACTIVE.**

Les preuves réelles retournées par l’opérateur sont :

- contrôle AST : `AST OK : import core.config présent` ;
- suite complète : **172 passed in 11.90s** ;
- verify rejoué après pytest : `VERIFY OK : suppression unique, source visible, cache 14/14 ignoré, index inchangé`, sans écriture ;
- `git diff --check` : aucune sortie ;
- status ciblé inchangé : `.gitignore` modifié non indexé, `fetch_models.py` en `??`, les **14 fichiers de cache** en `!!`.

Le correctif Git est donc fonctionnellement recetté et ne modifie ni le source, ni l’index, ni les registres. Les preuves antérieures de 5S2-CLEAN-1 restent valides : **113 tests ciblés**, **172 tests**, dry-run registre **134 EXG, 0/0/0**, **28 specs**, compteurs **172/176/78/134/41**, diff généré accepté et rapport satellite localisé hors du dépôt. Aucun `build_all.py` supplémentaire n’est requis pour une modification limitée à `.gitignore`.

**Dernière revue requise.** Relever le status global et les stats des diffs indexé/non indexé après pytest, confirmer l’absence de sous-produits inattendus et distinguer les archives et non-suivis préexistants. La clôture documentaire de 5S2-CLEAN-1 et de son correctif ne vaut ni `git add`, ni commit, ni push. Les **41 dettes `auto`** et les autres chantiers maintiennent la brique 5S2 ACTIVE même si ce geste borné est clos.

### 10.14.10 Clôture documentaire de 5S2-CLEAN-1 et de 5S2-CLEAN-1-GIT-1, 29/12/2026

**Statut : 5S2-CLEAN-1 CLOSE et 5S2-CLEAN-1-GIT-1 CLOSE sur preuves. Clôture documentaire sans intégration Git. La brique 5S2 reste ACTIVE avec 41 dettes `auto`.**

**Revue Git globale acceptée avant recopie du carnet.** Le status après pytest ne contient aucun sous-produit inattendu. Par rapport à la revue précédente, les seuls ajouts sont le ` M .gitignore` et le `?? 03-Application/models/fetch_models.py` attendus. Les non-suivis préexistants `0`, `=` et `00-Projet/phases/Phase11/phase11_content-md-briques-5s1-5s2-et-5s3.md` sont préservés, ainsi que les modifications d’archives hors périmètre. Le diff indexé contient **27 fichiers renommés, 0 insertion et 0 suppression**, avec SHA-256 inchangé `fce6201f85aacab50c6ca9d237ac1d27ac39ccff802ac285a4099a8758903568`. Les hashes finaux sont `.gitignore` `cab9a08e78a2e26f70c21e4cc3e07aed987a99d0f1117a887b512ec9faa7acd8` et `fetch_models.py` `26cf02be4b45a9c4fef96eb15bec17ae92a001d4926bc87e9318e646690fb86c`. `git diff --check` est silencieux.

**Critères de clôture réunis.** Les 27 remplacements initiaux sont appliqués et vérifiés ; les recettes ciblée et complète sont vertes ; le dry-run du registre est à 0/0/0 ; les 28 specs et les compteurs 172/176/78/134/41 sont conformes ; le diff généré est relu et accepté ; le rapport satellite est localisé hors du dépôt sous `/tmp/inventory_5s2_cleanup.md` ; le correctif `.gitignore` a ses propres preuves dry-run/apply/verify, AST, **172 passed in 11.90s**, verify après tests et revue Git globale.

**Limites explicites de la clôture.** Le working tree n’est pas propre et les changements ne sont pas intégrés dans un commit. `.gitignore` reste modifié non indexé et `fetch_models.py` reste non suivi `??`. Les 27 renommages déjà indexés et toutes les modifications préexistantes sont préservés. Aucun `git add` supplémentaire, commit, push ou nouvelle publication de `registry_exigences.json` n’est acté. Les 41 dettes `auto`, `candidate_99`, les archives et les autres chantiers restent hors de ce geste clos.

**Recopie du carnet.** La revue ci-dessus est faite avant recopie de `Phase11_content.md` dans le clone. La présente version publiée devient la version canonique à recopier ; son SHA-256 est communiqué avec la livraison pour contrôle après recopie. Ne pas reconstruire le carnet depuis les sections historiques.

### 10.15 Spécification validée du tri des 41 dettes `auto` et de la revue documentaire, 29/12/2026

**Statut : CADRAGE VALIDÉ PAR L’OPÉRATEUR. Capitalisation dans ce carnet uniquement. Aucun code, test, registre, spec source, staging, commit ou push autorisé par cette validation. La brique 5S2 reste ACTIVE.**

**Périmètre arbitré.** Le point 1, addendum post-commit, est explicitement écarté pour le moment. Les points 2 et 3 sont ouverts : tri des **41 EXG `recette=auto` sans ancre** et revue des références documentaires résiduelles. Les fiches détaillées utilisées pour préparer le tri sont en v2.37 ; leurs 41 identifiants ont été recoupés avec la liste v2.38 du hook. Chaque disposition devra être confirmée sur la spec v2.38 réelle du clone avant implémentation.

#### Lot A : compléter ou ancrer une preuve existante, 12 EXG

| EXG | Disposition spécifiée |
|---|---|
| `EXG-FWK-P1-GOU_7` | Vérifier la couverture Pydantic stricte, compléter les cas manquants puis ancrer. |
| `EXG-FWK-P1-GOU_9` | Ajouter le contrôle structurel regex et unicité. La conformité des domaines reste distincte, sous GOU_8. |
| `EXG-FWK-P1-T-R_5` | Étendre le contrôle SKOS : `prefLabel` FR et EN, `definition`, classes et propriétés. |
| `EXG-FWK-P5-RUL_1` | Comportement HighRiskAsset déjà prouvé. Arbitrer double ancrage avec DAT_1 ou absorption, sans doublon. |
| `EXG-FWK-P5-RUL_2` | Comportement Cascade déjà prouvé. Arbitrer double ancrage avec DAT_2 ou absorption. |
| `EXG-MET-P3-SIL_1` | Preuve de détection de cascade existante. Arbitrer son rattachement explicite. |
| `EXG-MET-P3-SIL_2` | Preuve d’étanchéité existante. Arbitrer son rattachement explicite. |
| `EXG-MET-P5-CTI_2` | Compléter le test d’ingestion : le `target_tlp` de configuration ne prouve pas le marquage du graphe. |
| `EXG-MET-P8-DEM_4C` | Compléter les assertions sur les écritures `.private`, `.gitignore` et l’exclusion des métriques. |
| `EXG-MET-P8-DEM_6` | Compléter le contrat CLI + API, les adaptateurs purs et le 422 uniforme avant ancrage. |
| `EXG-TEC-P5-NER_3` | Réancrer le test SHACL NER actuellement rattaché à NER_4, après arbitrage. NER_4 garde sa preuve réseau/local distincte. |
| `EXG-TEC-P8-SIM_2` | Compléter le benchmark pour automatiser la journalisation des temps et volumes. |

#### Lot B : faire évoluer les builders et leurs tests de gouvernance, 8 EXG

| EXG | Disposition spécifiée |
|---|---|
| `EXG-FWK-P1-GOU_27` | Ajouter le contrôle des promotions FWK/TEC et de leur arbitrage explicite. |
| `EXG-FWK-P1-GOU_28` | Implémenter le contrôle `test_niveau` et la cohérence marqueur/déclaration. |
| `EXG-FWK-P1-GOU_30` | Ajouter le refus des EXG déclarées hors specs. |
| `EXG-FWK-P1-GOU_31` | Tester la centralisation et l’application des arbitrages. |
| `EXG-FWK-P1-GOU_32` | Rendre le builder fail-fast sur YAML invalide et spec à zéro EXG, avec tests négatifs. |
| `EXG-FWK-P1-GOU_34` | Ajouter un test négatif prouvant le rejet des ancres fantômes. |
| `EXG-FWK-P1-GOU_35` | Étendre le scan à tout `03-Application` et tester la détection d’un test hors giron. |
| `EXG-FWK-P1-GOU_36` | Contrôler le frontmatter unique et la protection des tables `GENERATED`. |

#### Lot C : spécifier un nouveau test, 6 EXG

| EXG | Preuve à spécifier |
|---|---|
| `EXG-FWK-P1-GOU_20` | Validation SHACL CWA transverse : datatypes, plages et formats. |
| `EXG-MET-P8-INC_2` | Fusion d’un delta avec validation SHACL, distincte du contrôle SHACL générique. |
| `EXG-TEC-P08-GR_2` | Modification mineure sans réindexation ni revectorisation globale. |
| `EXG-TEC-P2-ABO_2` | URIs déterministes pour Actifs, CVE, CWE et CAPEC. Ne pas confondre avec les EXG FWK. |
| `EXG-TEC-P5-DAT_3` | Validation SHACL du graphe **Base + Inferred** après inférence. |
| `EXG-TEC-P5-NER_1` | Résolution par `skos:altLabel` sur un jeu de référence, avec dénominateur explicite pour le « 100 % ». |

#### Lot D : recette non unitaire, 3 EXG

| EXG | Disposition spécifiée |
|---|---|
| `EXG-FWK-P1-GOU_6` | Recette du script Snapshot → Master, avec témoin anti-`SameFileError`. |
| `EXG-MET-P8-DEM_4A` | Recette IHM des messages didactiques après chaque action. Pas une simple ancre unittest. |
| `EXG-TEC-P08-GR_1` | Benchmark sur poste 16 Go, sans GPU dédié et Air-Gapped. Ne pas l’absorber dans AGE_2. |

#### Lot E : arbitrage de spec préalable, 2 EXG

| EXG | Arbitrage nécessaire |
|---|---|
| `EXG-FWK-P1-GOU_33` | Trancher entre le mapping acté et la règle `test_phase<N>_<suite>.py`. Six noms sont concernés. **Aucun renommage automatique.** |
| `EXG-TEC-P2-ABO_5` | Trancher entre doublon de `EXG-FWK-P2-ABO_2` et preuve TEC distincte à conserver. |

#### Lot F : report assumé vers P11/P12, 10 EXG

| EXG | Disposition spécifiée |
|---|---|
| `EXG-FWK-P11-AMO_1` | Report P11 : clone vierge, CI et amorçage `tmp_path`. |
| `EXG-FWK-P11-GAR_1` | Report P11 : détecteur v0 et journalisation approbation/rejet. |
| `EXG-FWK-P11-GAR_2` | Report P11 : formalisation au sas. Capitaliser LKG_2 comme preuve partielle. |
| `EXG-FWK-P11-GAR_3` | Report P11 : modèle local propose-only et mode dégradé. |
| `EXG-FWK-P11-REF_1` | Report P11, après découpe éventuelle de ce critère D-6 très composite. |
| `EXG-TEC-P11-ABA_1` | Report P11 : abaque quatre couches et exposition API. |
| `EXG-TEC-P11-ABA_2` | Report P11 : RSS réel. Le harnais actuel reste partiel. |
| `EXG-TEC-P11-BEN_1` | Report P11 : protocole reproductible rdflib/Oxigraph. |
| `EXG-TEC-P11-SIM_2` | Report P11 : personas ETI et isolation des écritures. |
| `EXG-MET-P12-COM_1` | Report P12, cohérent avec son arbitrage `conservee` du 26/11/2026. |

**Ordonnancement de cadrage.** Traiter d’abord le lot E, puis le lot B, puis les lots A, C et D par sous-lots bornés. Le lot F reste visible comme report, sans création de tests de complaisance. Chaque sous-lot exige sa propre confirmation sur les specs v2.38, un dry-run avant écriture lorsque l’outil le prévoit, une recette fonctionnelle et une revue Git. Les vues et registres `GENERATED` ne sont jamais édités manuellement.

#### Point 3 : protocole guidé de la revue documentaire

Quatre références restent sans destination établie : `test_phase8_compliance.py` (**2**), `test_phase5_ner_validation.py` (**1**) et `test_simulator.py` (**1**). Après correction d’`ARCHITECTURE.md:364`, **73 occurrences** restent à classer. Aucun chemin ne doit être deviné.

La première commande opérateur est un inventaire read-only sur le dépôt, avec rapport hors dépôt :

```bash
cd /data/SyncData/Projets/T2C_1/Workspace
git status --short
python /tmp/inventory_5s2_cleanup.py \
  --root "$PWD" \
  --output /tmp/inventory_5s2_cleanup_revue.md
git status --short
sha256sum /tmp/inventory_5s2_cleanup.py /tmp/inventory_5s2_cleanup_revue.md
```

Si `/tmp/inventory_5s2_cleanup.py` est absent, arrêter et réexporter l’outil canonique depuis le Canvas « Inventaire 5S2 du nettoyage borné ». Ne pas le reconstruire de mémoire. Comparer les deux status : ils doivent être identiques. Transmettre ensuite le rapport complet et les deux hashes. Le classement attendu est **conserver**, **corriger**, **historique/archive** ou **vue générée**. Les variantes d’import valides, girons racine, règles GOU_33/GOU_35, historiques, archives, non-suivis et tables `GENERATED` restent exclus de toute correction automatique.

#### Inventaire réel du 29/12/2026 et classement proposé

**Preuves opérateur.** Outil SHA-256 `de7d9285d6fd0348490571b45d637aa21e5bab2255c86656e26344804920c646`, rapport `/tmp/inventory_5s2_cleanup_revue.md` SHA-256 `deadc859cd4120242c44afe86ca2249bafdd685d746819ba35ed79ef70cf6355`. L’inventaire confirme **90 fichiers Python / 27 tests**, registre **v2.38** et compteurs **172/176/78/134/41**. Les status avant et après sont strictement identiques : quatre archives modifiées et les non-suivis `0`, `=` et l’ancien carnet, tous préservés. **Aucun fichier du dépôt modifié, aucune correction appliquée.**

Le rapport réel compte **129 lignes détaillées** et **104 occurrences déjà exclues** par l’outil : 14 historiques explicites, 2 vues générées et **88 occurrences du carnet**. Ce chiffre réel de 88 remplace l’estimation antérieure de 61. Les catégories du rapport ne doivent pas être additionnées pour retrouver artificiellement les 73 occurrences initiales.

| Population du rapport | Classement proposé |
|---|---|
| 17 chemins Python | **17 conserver** : chaque chemin déclaré est identique au chemin du fichier porteur. |
| 7 imports | **7 conserver** : variantes `from core import config` valides. |
| 13 prose de specs | **8 conserver**, **1 exclure** car table générée, **4 destinations à établir**. |
| 4 lignes d’en-tête `config.py` | **4 conserver** : lignes 8-9 historiques, lignes 10-11 référence datée courante. |
| 14 prose manuelle | **13 conserver** : giron racine, règles ou code Dataview valides ; **1 arbitrage éditorial** pour le gabarit de spec. |
| 74 prose chiffrée | **70 hors dette de chemins ou témoins à préserver** ; **4 revues de source séparées** pour des versions/planchers potentiellement courants. |

Les **4 références sans destination** restent exactement :

1. `01-Principes_Spécifications/TRANSVERSAL/SPC-FWK-P8_Agent_Gardien_RefExt_01.md:116` : `test_phase8_compliance.py` ;
2. `01-Principes_Spécifications/USECASE_METIER/SPC-MET-P8-demonstrateur_phase8_01.md:282` : `test_phase8_compliance.py` ;
3. `01-Principes_Spécifications/USECASE_TECHNIQUE/SPC-TEC-P5-NER_01__Ingestion_CTI_NER_Normalisation.md:127` : `test_phase5_ner_validation.py` ;
4. `01-Principes_Spécifications/USECASE_TECHNIQUE/SPC-TEC-P8-simulator_and_abaques_01.md:93` : `test_simulator.py`.

**Périmètre arbitré par l’opérateur le 29/12/2026 : le prochain lot documentaire inclut les 4 références sans destination et les 5 retouches éditoriales.** Ces dernières sont `00-Projet/Templates/SPEC_Template_.md:133` pour le gabarit `test_[module].py`, `PROMPT_STEP_DEV_DATA.md:47` et `:93` pour v2.5 et le plancher 130, `TUTO_GENERIQUE-Pense_Bete_Commandes.md:72` et `:155` pour les exemples 146 passed et v2.31. Leur source complète est requise avant de spécifier toute correction. **Aucun apply n’est encore autorisé.**

**Commandes read-only proposées pour établir les destinations et lire les contextes :**

```bash
cd /data/SyncData/Projets/T2C_1/Workspace

find 03-Application/Test -type f -name 'test_*.py' -print | sort
grep -RIn --include='test_*.py' \
  -E 'ner_shacl_conformance|dkg_simulator_benchmark|compliance|simulator' \
  03-Application/Test
grep -RIn --exclude-dir=.git \
  -E 'test_phase8_compliance\.py|test_phase5_ner_validation\.py|test_simulator\.py' \
  01-Principes_Spécifications 00-Projet 03-Application 04-Scripts

sed -n '104,124p' 01-Principes_Spécifications/TRANSVERSAL/SPC-FWK-P8_Agent_Gardien_RefExt_01.md
sed -n '270,290p' 01-Principes_Spécifications/USECASE_METIER/SPC-MET-P8-demonstrateur_phase8_01.md
sed -n '115,135p' 01-Principes_Spécifications/USECASE_TECHNIQUE/SPC-TEC-P5-NER_01__Ingestion_CTI_NER_Normalisation.md
sed -n '82,102p' 01-Principes_Spécifications/USECASE_TECHNIQUE/SPC-TEC-P8-simulator_and_abaques_01.md

sed -n '124,140p' 00-Projet/Templates/SPEC_Template_.md
sed -n '40,52p;86,99p' 00-Projet/AssistanceLLM/Prompts/PROMPT_STEP_DEV_DATA.md
sed -n '64,78p;148,162p' 00-Projet/Tutos/TUTO_GENERIQUE-Pense_Bete_Commandes.md
```

Toute destination devra être confirmée par le contenu du test et la spec compétente, pas par similarité de nom. Les cinq retouches éditoriales devront être distinguées entre référence courante à corriger et exemple historique à dater ou préserver. La spec du lot devra énumérer les chaînes exactes avant tout outil d’apply.

#### 10.15.2 Spec proposée du lot DOC-5S2-1, 29/12/2026

**Statut : ARBITRAGES DE PRINCIPE ACQUIS, SPEC SOUMISE À VALIDATION. Aucun apply réel, aucune publication 2.39, aucun commit ou push à cette étape.** L’opérateur a choisi le remplacement MET par `test_routes_phase8.py`, l’inclusion du frontmatter SIM et du chemin `config.py` du prompt, et le principe d’une publication **2.39** après dry-run. La présente spec doit encore être validée avant la préparation de l’outil sur fixture.

**Contrat borné.** Dix opérations manuelles dans **7 fichiers sources**, puis régénération par les builders. Aucun test, aucun module Python, aucune ancre et aucun fichier d’archive ne sont modifiés. Les blocs ci-dessous définissent les chaînes attendues pour le dry-run ; ils ne constituent pas une livraison de fichiers partiels. L’outil devra lire les fichiers complets, produire des candidats complets et arrêter sur toute divergence de hash ou de contenu.

##### Opérations manuelles spécifiées

1. **FWK AGE, `01-Principes_Spécifications/TRANSVERSAL/SPC-FWK-P8_Agent_Gardien_RefExt_01.md:116`.** Remplacer la ligne unique `- **Suites de Tests Associées** : \`03-Application/Test/test_phase8_compliance.py\`` par le bloc suivant, sans toucher à la table `GENERATED` voisine :

```markdown
- **Suites de Tests Associées** :
  - `03-Application/Test/Integration_Interfaces/parcours_de_bout_en_bout/test_dkg_pipeline.py`
  - `03-Application/Test/Fonctionnel_Assistances/test_phase8_demonstrateur.py`
  - `03-Application/Test/Integration_Interfaces/interfaces/test_routes_phase8.py`
  - `03-Application/Test/Moteurs_Modules_Fonctions/local_volumes/test_phase8_local_volumes.py`
```

2. **MET démonstrateur, `01-Principes_Spécifications/USECASE_METIER/SPC-MET-P8-demonstrateur_phase8_01.md:282`.** Remplacer uniquement `03-Application/Test/test_phase8_compliance.py` par `03-Application/Test/Integration_Interfaces/interfaces/test_routes_phase8.py`, en préservant les **deux tabulations** et le reste de la ligne.

3. **NER, `01-Principes_Spécifications/USECASE_TECHNIQUE/SPC-TEC-P5-NER_01__Ingestion_CTI_NER_Normalisation.md:127`.** Remplacer uniquement `03-Application/Tests/test_phase5_ner_validation.py` par `03-Application/Test/Socle_Transverse/shacl_conformance/test_phase4_ner_validation.py`. Cette correction documentaire ne modifie pas l’ancrage NER_3/NER_4, traité dans le lot EXG.

4. **Simulateur, prose de `01-Principes_Spécifications/USECASE_TECHNIQUE/SPC-TEC-P8-simulator_and_abaques_01.md:93`.** Remplacer uniquement `03-Application/Test/test_simulator.py` par `03-Application/Test/Integration_Interfaces/parcours_de_bout_en_bout/test_dkg_pipeline.py`.

5. **Simulateur, frontmatter de la même spec, ligne 24.** Remplacer uniquement la valeur `pytest tests/test_simulator.py` par `pytest 03-Application/Test/Integration_Interfaces/parcours_de_bout_en_bout/test_dkg_pipeline.py::test_dkg_simulator_benchmark`, en préservant la clé `test:` et ses quatre espaces. C’est la seule opération qui modifie une donnée du registre des exigences.

6. **Gabarit, `00-Projet/Templates/SPEC_Template_.md:133`.** Remplacer uniquement `03-Application/Test/test_[module].py` par `03-Application/Test/.../test_phase<N>_<suite>.py`.

7. **Prompt DEV, `00-Projet/AssistanceLLM/Prompts/PROMPT_STEP_DEV_DATA.md`, consigne opérationnelle ligne 93.** Remplacer uniquement `le plancher **130 passed** doit rester vert` par `le plancher NonReg courant déclaré dans le carnet de phase doit rester vert`. La note de révision datée 2026-11-25 portant v2.5 et 130 reste **strictement inchangée** comme témoin historique.

8. **Prompt DEV, même fichier, liste des fichiers à joindre.** Remplacer la ligne exacte ``1. `03-Application/config.py` `` par ``1. `03-Application/core/config.py` ``. Le dry-run doit exiger l’unicité de cette ligne cible.

9. **Tutoriel, `00-Projet/Tutos/TUTO_GENERIQUE-Pense_Bete_Commandes.md:72`.** Remplacer uniquement `plancher : 146 passed` par `plancher : <N> passed`.

10. **Tutoriel, même fichier, ligne 155.** Remplacer uniquement `--version v2.31` par `--version <version_cible>`.

##### Garde-fous et exclusions

- Confirmer dans le `registry_tests.json` **v2.38** du clone la présence de `test_dkg_pipeline.py::test_dkg_simulator_benchmark` pour SIM_1, de `test_phase4_ner_validation.py` pour NER, et des quatre suites AGE listées. Toute absence arrête le lot.
- Ne jamais éditer manuellement la table `GENERATED` du simulateur ligne 85, `registry_exigences.json:1502`, `registry_tests.json`, les vues ou toute autre sortie générée.
- Préserver les occurrences historiques du carnet, les archives, les non-suivis `0`, `=` et l’ancien carnet, ainsi que les quatre modifications d’archives préexistantes.
- Ne corriger ni le mauvais ancrage NER_3/NER_4, ni les dettes SIM_2, AGE_1/AGE_2 ou NER_1/NER_4 dans ce lot documentaire.

##### Registre 2.39 et recette attendue

1. **Dry-run documentaire** : exiger les 10 chaînes anciennes uniques, calculer les SHA-256 avant/après et produire un plan hors dépôt sans écriture. Arrêt sur toute divergence.
2. **Dry-run registre avant publication** : avec `--version 2.39 --compare 01-Principes_Spécifications/registry_exigences.json`, résultat attendu **0 nouvelle / 0 disparue / 1 modifiée**, uniquement `EXG-TEC-P8-SIM_1.test`. Tout autre écart arrête le lot.
3. **Apply documentaire** : uniquement après revue du plan et autorisation explicite, avec sauvegardes `/tmp` et restauration sur échec.
4. **Publication 2.39** : principe acté, mais exécution soumise à la revue du dry-run et à une autorisation d’apply séparée. Le registre doit contenir 134 EXG et seuls `SIM_1.test` et les métadonnées de version peuvent changer.
5. **Régénération** : `build_all.py` met à jour la table SIM et les sorties dépendantes. Compteurs attendus inchangés : **172 tests / 176 ancres / 78 EXG ancrées / 134 EXG / 41 dettes auto**.
6. **Recette fonctionnelle** : suite complète **172 passed**, aucun test ajouté ou supprimé. Revue ligne à ligne des diffs sources et générés, `git diff --check` ciblé silencieux et status global comparé aux préexistants.
7. **Contrôle final des références** : les anciens basenames ne doivent plus apparaître dans les specs actives ou le registre courant. Leurs occurrences dans ce carnet restent des témoins historiques. **Aucun commit ni push n’est inclus.**

#### 10.15.3 Livraison de l’outil DOC-5S2-1 validé sur fixture, 29/12/2026

**Statut : OUTIL COMPLET LIVRÉ ET VALIDÉ SUR FIXTURE. Dry-run réel requis. Aucun apply réel, aucune publication 2.39, aucun build_all, pytest, commit ou push revendiqué.** Le Canvas **« DOC-5S2-1 : corrections documentaires bornées »** contient le script canonique de **649 lignes**, SHA-256 `0f2c3cec9332f03139ded714924b8eba6d97fb91d06e752670d2b6ca1e0f7769`. Son corps est strictement identique au fichier compilé et testé.

Le script de test de **302 lignes**, SHA-256 `87c22dd3dc91586f98f617ee953de9e8a322567e3fdf4c470f16fa399308d4c8`, produit **12 scénarios verts** : dry-run sans écriture et candidats complets ; apply/verify avec sauvegardes ; verify en 2.38 puis 2.39 cohérent ; refus des versions de registre incohérentes ; refus sur ligne divergente ; refus sur plan altéré ; refus sur fichier courant modifié ; rollback après échec simulé ; préservation CRLF ; refus d’une cible `GENERATED` ; refus sur ancre absente ; refus d’une sortie dans le dépôt ; refus sur modification de la note historique du prompt.

**Gardes livrées.** Le dry-run exige les registres 2.38 cohérents, les compteurs 172/176/78/134/41, les ancres SIM/NER/MET/AGE et les chemins réels. Il fige **10 opérations dans 7 fichiers**, calcule les hashes avant/après et écrit plan, rapport et candidats uniquement hors dépôt. Apply recharge le plan, revérifie l’outil, la racine, les opérations et tous les hashes courants, sauvegarde les 7 originaux puis écrit chaque fichier une seule fois atomiquement. Verify est read-only et accepte seulement un couple de registres 2.38 ou 2.39 cohérent, avec compteurs inchangés. Le script ne publie pas le registre et ne lance aucun builder, test ou Git.

**Commande réelle attendue après export du corps du Canvas sous `/tmp/doc_5s2_1.py` :**

```bash
cd /data/SyncData/Projets/T2C_1/Workspace
sha256sum /tmp/doc_5s2_1.py
git status --short
python /tmp/doc_5s2_1.py dry-run \
  --root "$PWD" \
  --plan /tmp/doc_5s2_1_plan.json \
  --report /tmp/doc_5s2_1_dryrun.md \
  --candidate-dir /tmp/doc_5s2_1_candidates
git status --short
```

Le hash de l’outil doit être `0f2c3cec…7769`, le résultat attendu est `DRY-RUN OK : 10 opérations dans 7 fichiers`, et les deux status doivent être identiques. Transmettre le plan, le rapport et les hashes pour revue avant toute décision d’apply.

#### 10.15.4 Dry-run réel et revue avant apply de DOC-5S2-1, 29/12/2026

**Statut : DRY-RUN RÉEL OK, REVUE CONFORME, APPLY RÉEL OK SUR RAPPORT. Verify, status et diff restent à fournir avant toute étape registre.** L’opérateur confirme le hash de l’outil `0f2c3cec9332f03139ded714924b8eba6d97fb91d06e752670d2b6ca1e0f7769` et obtient `DRY-RUN OK : 10 opérations dans 7 fichiers`. Les status avant/après sont strictement identiques. La modification de `00-Projet/phases/Phase11/Phase11_content.md` était déjà présente avant le dry-run ; elle est hors des 7 cibles et reste préservée, comme les quatre archives et les trois non-suivis.

**Empreintes des preuves relues.** Plan `/tmp/doc_5s2_1_plan.json`, SHA-256 `5a3c3394c7e64ea1453895360d9288f92c2f913420aa6528eeff1fb517008ad6`. Rapport `/tmp/doc_5s2_1_dryrun.md`, SHA-256 `34a85b14a3d3f126bc90a794abf65e684c33b29d1de522ffbaeff024e60758ed`. Candidats `/tmp/doc_5s2_1_candidates`.

**Revue effectuée.** Le plan et le rapport ont été comparés automatiquement aux 10 opérations figées dans le script et à la spec 10.15.2 : racine, hash de l’outil, versions 2.38/2.39, 7 chemins, ordre des opérations, anciens et nouveaux blocs, hashes avant/après et absence de cible `GENERATED` sont conformes. Les **deux tabulations** de MET ligne 282 et les **quatre espaces** du frontmatter SIM ligne 24 sont préservés. Le bloc AGE comporte les quatre suites réelles. Les opérations SIM et prompt sont appliquées en ordre décroissant de lignes dans le plan, évitant tout décalage. Aucun écart n’a été détecté.

**Décision actée par l’opérateur.** Apply puis verify sont autorisés uniquement sur `/tmp/doc_5s2_1_plan.json`, avec le même outil, sauvegardes dans un nouveau répertoire `/tmp/doc_5s2_1_backup` et rapport `/tmp/doc_5s2_1_apply.md`. Les hashes de l’outil et du plan doivent être revérifiés avant apply. Toute divergence arrête le geste. Cette autorisation ne couvre toujours pas la publication 2.39, `build_all`, pytest, commit ou push, qui exigeront leurs preuves et revues séparées.

#### 10.15.5 Apply réel de DOC-5S2-1, preuve partielle reçue, 29/12/2026

**Statut : APPLY OK SUR RAPPORT, VERIFY ET REVUE GIT ENCORE REQUIS. Aucun dry-run registre 2.39 à ce stade.** Le rapport `/tmp/doc_5s2_1_apply.md`, SHA-256 `0f5d94c0211050668a334af34c447e8d86dba417bc8f7a18c124cdd2999b2e28`, déclare `APPLY OK : 10 opérations dans 7 fichiers`, avec sauvegardes `/tmp/doc_5s2_1_backup` et plan `/tmp/doc_5s2_1_plan.json`.

Cette preuve couvre le résultat déclaré par l’outil apply, pas le résultat de verify, les hashes courants, le status Git ou le contenu du diff. Ces éléments n’ont pas été joints. **Aucun succès de verify, aucune revue Git et aucune recette fonctionnelle ne sont déduits.** La prochaine preuve attendue est la sortie read-only de `python /tmp/doc_5s2_1.py verify --root "$PWD" --plan /tmp/doc_5s2_1_plan.json`, puis `git status --short`, `git diff --stat` et le `git diff --check` ciblé sur les 7 fichiers. Publication 2.39, `build_all`, pytest, commit et push restent suspendus.

#### 10.15.6 Verify réel et revue Git de DOC-5S2-1, 29/12/2026

**Statut : APPLY ET VERIFY RÉELS OK, DIFF CIBLÉ PROPRE. Prochain geste proposé : dry-run du registre 2.39 uniquement. Publication, `build_all`, pytest, commit et push restent soumis à des autorisations séparées.**

La sortie opérateur confirme `VERIFY OK : 10 opérations dans 7 fichiers`, le registre courant **2.38**, les compteurs inchangés et `Aucun fichier modifié par verify.` Le `git diff --check` ciblé sur les 7 fichiers n’a produit aucune sortie : il est donc propre.

Le `git status --short` montre les **7 cibles documentaires**, le carnet `00-Projet/phases/Phase11/Phase11_content.md` et les **quatre archives préexistantes**. Les non-suivis `0`, `=` et `00-Projet/phases/Phase11/phase11_content-md-briques-5s1-5s2-et-5s3.md` sont toujours présents et préservés. Aucun fichier supplémentaire inattendu n’apparaît dans la sortie fournie ; les lignes ` M` indiquent des modifications non indexées.

Le `git diff --stat` global compte **12 fichiers, 296 insertions et 59 suppressions**, car il inclut le carnet et les archives préexistantes en plus des 7 cibles. Ce total global n’est pas attribué au seul lot DOC-5S2-1.

**Preuve suivante attendue :** `python 04-Scripts/build_registry.py --version 2.39 --compare 01-Principes_Spécifications/registry_exigences.json`, avec **0 nouvelle / 0 disparue / 1 modifiée**, uniquement `EXG-TEC-P8-SIM_1.test`. Tout autre écart arrête le lot. La revue de ce dry-run ne vaudra pas autorisation de publication.

#### 10.15.7 Dry-run réel du registre 2.39 conforme, 29/12/2026

**Statut : DRY-RUN REGISTRE 2.39 CONFORME ET PUBLICATION LOCALE AUTORISÉE. Syntaxe d’écriture et sauvegarde préalable requises avant exécution. Aucun `build_all`, pytest, commit ou push autorisé.**

La commande `python 04-Scripts/build_registry.py --version 2.39 --compare 01-Principes_Spécifications/registry_exigences.json` collecte **134 EXG déclarées en spec**. Le rapport contre le registre courant **v2.38, 134 EXG** donne exactement **0 nouvelle / 0 disparue / 1 champ modifié**, uniquement `EXG-TEC-P8-SIM_1.test`.

Les nombreuses lignes `OVERRIDE` du journal correspondent au rejeu des arbitrages déjà déclarés ; le comparateur au registre courant ne retient que le champ SIM_1.test attendu. La sortie temporaire est `/tmp/registry_dryrun.json`, avec **134 EXG, version 2.39**, et le builder confirme `Mode dry-run : aucun fichier du repo modifie.` Aucun écart par rapport au critère d’arrêt n’est observé.

**Décision actée par l’opérateur :** la publication locale du registre **2.39** est autorisée, avec sauvegarde préalable dans `/tmp` et confirmation de la syntaxe exacte d’écriture avant exécution. Cette autorisation exclut explicitement `build_all`, pytest, commit et push. Après publication, un dry-run post-écriture **0/0/0**, puis `build_all` et la suite **172 passed**, feront l’objet d’autorisations et de preuves séparées.

#### 10.15.8 Syntaxe de publication 2.39 confirmée et sauvegarde vérifiée, 29/12/2026

**Statut : PUBLICATION LOCALE AUTORISÉE ET PRÊTE, NON EXÉCUTÉE À CETTE ÉTAPE. La commande doit préserver le hash courant et comparer contre la sauvegarde immuable.**

Le registre courant `01-Principes_Spécifications/registry_exigences.json` et sa sauvegarde `/tmp/registry_exigences_v2.38_before_doc_5s2_1.json` portent tous deux le SHA-256 `00f65192faf6590fc3293227f7275d37e829c32de154cb09276df2f42ba7934e`. L’aide réelle de `04-Scripts/build_registry.py` confirme `--version`, `--compare` et `--output`, avec `fichier de sortie (defaut : dry-run, aucun fichier modifie)`.

La publication utilisera donc `--version 2.39 --compare /tmp/registry_exigences_v2.38_before_doc_5s2_1.json --output 01-Principes_Spécifications/registry_exigences.json`, précédée d’une garde exigeant que les hashes du registre courant et de la sauvegarde restent tous deux égaux à `00f65192…934e`. La comparaison contre la sauvegarde évite de lire et d’écrire simultanément le même chemin. Résultat attendu : **134 EXG, 0 nouvelle / 0 disparue / 1 modifiée**, uniquement `EXG-TEC-P8-SIM_1.test`. Aucun `build_all`, pytest, commit ou push n’est inclus.

## 11. Priorités et backlog consolidé

### 11.1 Ordre des briques 5S confirmé

| Priorité | Brique et périmètre | Statut |
|---:|---|---|
| **1** | **5S1 `./02-Donnees/`, section 8.2** | **CLOSE** : D-6, Lot A et Lot B intégrés dans `a3c7a477dacf59fa07cad51157e2b3c239098a26`, présent sur `main` et `origin/main` |
| **2** | **5S2 `./03-Application/Test/`**, capitalisation et ventilation des tests | **ACTIVE** : **5S2-CLEAN-1 et 5S2-CLEAN-1-GIT-1 CLOSE documentairement en 10.14.10**, recettes et revue Git globale conformes, mais changements non commités ; **41 dettes `auto`** et autres chantiers 5S2 ouverts |
| **3** | **5S3 `./03-Application/phases/`**, remise en sens des modules et scripts | Planifiée après clôture de 5S2 |

Pour la brique 5S3, la cible historique reste une réduction des scripts de `phases/` vers `core/`, `api/`, `models/` et `scripts/`, avec fusions plutôt que copies pour les doublons. Cette brique ne doit pas être mélangée à la ventilation des tests de 5S2.

### 11.2 Autres suivis, sans modifier l’ordre ci-dessus

| Item | Statut |
|---|---|
| Briques techniques P11 et leurs recettes | P11 active, pilotage distinct des briques 5S, aucun statut technique inventé par la consolidation |
| Dette globale de 41 exigences `auto` après MI_3 et contenu `candidate_99` | Dettes hors lots A/B de 5S1, section 8.3, arbitrages dédiés. Solde antérieur : 42 avant la recette MI_3 |
| Cadrage détaillé P11B | Après clôture P11 et consommation des mesures |
| Évolution du registre des sources externes fiables et choix entre énumération SSOT et scan déterministe des zones TLP | Points hérités de l’ancien pack, à ouvrir seulement par arbitrage dédié |

## 12. Critère de sortie du Lot B de 5S1

**Statut au 26/12/2026 : tous les critères fonctionnels sont satisfaits localement.**

- [x] le décalage `16 / 26` est expliqué et la distinction `declared / applied` est tracée ;
- [x] les quatre valeurs `recette` hors contrat ont chacune reçu un arbitrage dans leur spec source ;
- [x] les deux cohérences `prevue` ont été tranchées ;
- [x] le registre v2.37 a été régénéré par le builder, sans édition manuelle ;
- [x] les dry-runs séparés et les **32 tests ciblés réussis** sont consignés ici avec leur date et leur portée ;
- [x] les décisions et les preuves sont dans **ce carnet**, sans nouveau fichier satellite dans le dépôt.

**Rectificatif au 28/12/2026 :** cette conclusion décrivait l’état au 26/12, avant le commit de clôture. Le commit de clôture 5S1 `a3c7a477dacf59fa07cad51157e2b3c239098a26` est désormais présent sur `main` et `origin/main`. Dans 5S2, le ré-ancrage SSOT, le correctif P7 sur place, le nettoyage borné des fossiles du conftest et le mapping de 26 fichiers sont recettés. Le déplacement P7 vers `Moteurs_Modules_Fonctions/residential/` est appliqué et recetté en section 10.11, avec hash préservé, 4 tests ciblés réussis, suite 172 passed et `VERIFY OK` sur 27 destinations. Le registre v2.38 est publié localement avec rejeu 0/0/0. Toute ventilation supplémentaire reste soumise à un acte explicite séparé. Les dettes hors périmètre restent ouvertes.

## 13. Journal de travail consolidé

- **2026-12-22** : cadrage P11, split P11/P11B, benchmark Oxigraph acté, Neo4j documentaire, spec P11 et registre v2.36 préparés avec 10 EXG.
- **2026-12-23** : D-6 réalisé et capitalisé dans la brique 5S1, témoin `47e95dc`. Convention `auto` / `prevue` tracée. Premiers points documentaires de 5S1 posés.
- **2026-12-24** : le canon `686dfb2` ajoute le bilan de la brique 5S1 v2 et supprime le fichier swap `.config.py.bkpswp`.
- **2026-12-25** : cadrage des lots de clôture de 5S1, appelé « 5S-2 » dans les documents historiques. Documentation et statuts, aucune nouvelle EXG, rattachement à `EXG-FWK-P11-REF_1`.
- **2026-12-26** : Lot A de 5S1 implémenté par l’opérateur. Dry-run 0/0/0, NonReg 136 passed / 36 deselected et suite 172 passed fournis. Suppression du bilan canonique détectée puis restaurée. Les exports de travail sont préservés hors commit.
- **2026-12-26, consolidation** : les quatorze fichiers fournis sont synthétisés dans ce carnet. Les doublons sont fusionnés et les scripts D-6 ainsi que les anciennes propositions sont classés comme historique.
- **2026-12-26, correction de priorité** : l’opérateur précise que les contrôles de fin de Lot A ont tourné en rond et masqué l’avancement. **Le Lot B de clôture de 5S1 n’a pas été traité et passe avant les briques Tests et phases.** Les dettes `42 auto` et `candidate_99` restent distinguées des lots A/B, car elles étaient hors de leur périmètre.
- **2026-12-26, nomenclature arbitrée** : une phase se décompose en briques techniques puis en briques 5S. La nomenclature courante est **5S1 `./02-Donnees/`, 5S2 `./03-Application/Test/`, 5S3 `./03-Application/phases/`**. Les **lots A et B sont internes à la clôture de 5S1**. Les appellations historiques « 5S-2 documentation » et « 5S-4 Tests » sont abrogées pour le pilotage.
- **2026-12-26, diagnostic du Lot B** : cause du `16 / 26` établie dans le builder et preuves des six EXG relues. Arbitrages retenus : deux compteurs d’arbitrages avec contrôle au dry-run ; `prevue` avec report P11B pour EOL_4 ; `auto` cible pour FOND_1 avec compléments de tests en 5S2. MET_1 et REQ_1 passent en `auto` avec leur nom de test dans le champ `test`. **LLM_1 est fait, sans report P11/P11B** : ses preuves P9 et P10-LLM_1M seront référencées dans son champ `test`.
- **2026-12-26, rectificatif sur les absorptions** : l’opérateur écarte tout statut `absorbee` dans les specs pour ne pas complexifier la couverture. **ABL_1 sera supprimée de sa spec et du registre.** La décision `absorbee` reste uniquement dans `arbitrages.json` et le builder, avec renvoi vers TBX_1/TBX_2 et le reliquat LKG. Le dry-run attendu passe donc à **0 nouvelle / 1 disparue / 134 EXG**.
- **2026-12-26, premier dry-run opérateur** : JSON valide, ABL_1 absente des specs et du registre temporaire, 134 EXG, 0 nouvelle / 1 disparue / seul `LKG_2.test` modifié. Le builder est encore ancien (`arbitrations_declared: None`, `arbitrations_applied: 27`), l’absorption n’est pas reconnue et les cinq autres corrections de specs restent à appliquer. **Régénération v2.37 alors suspendue.**
- **2026-12-26, recette du Lot B** : compteur corrigé et stable, double dry-run temporaire concluant, registre v2.37 régénéré avec 134 EXG et compteurs 33/9, **32 tests ciblés réussis**, puis dry-run post-écriture **0/0/0** sans métadonnée modifiée. Autorisation de régénération et de tests donnée explicitement par l’opérateur.
- **2026-12-26, clôture Git de 5S1** : Lot A et Lot B intégrés dans `a3c7a477dacf59fa07cad51157e2b3c239098a26`. Le hook conserve **172 passed**. Le commit est présent sur `main` et `origin/main`.
- **2026-12-27, cadrage 5S2** : inventaire de **27 fichiers / 172 tests**, détection de quatre coquilles P7, mapping arbitré sans renommage ni fusion. **Aucun déplacement et aucune écriture de registre.** Autorisation d’un geste DEV borné au seul ré-ancrage SSOT.
- **2026-12-28, recette du ré-ancrage SSOT** : implantation réelle du conftest corrigée à `03-Application/conftest.py`, **172 passed** depuis la racine, sonde **8 passed** en sous-répertoire, puis dry-run à chemins absolus **0/0/0**, **134 EXG**, compteur **9/33**. À cette étape, v2.38 n’était pas publiée. Anomalie des chemins relatifs conservée sans cause établie.
- **2026-12-28, correctif P7 sur place** : modules identifiés, quatre coquilles remplacées par des preuves hors ligne, specs passées en révision 4 et arbitrage MI_2 ajouté. Les deux pipelines sont conservés pour 5S3. Dry-run initial : **134 EXG, 0/0/3 champs**, compteurs **34/10**, sans écriture du registre.
- **2026-12-28, recette P7 et vues** : dans `mlops_314`, **4 passed in 0.21s** puis **172 passed in 14.62s**. `build_all.py` régénère 28 specs et confirme **172 tests / 175 ancres / 77 EXG**, avec **0 test nu, 0 fantôme, 0 non conforme**. Les 42 dettes `auto` restent inchangées.
- **2026-12-28, correction documentaire et dry-run corrigé** : `valeur_spec` de l’arbitrage MI_2 est corrigée à **inspection**. Le JSON complet corrigé est posé et le dry-run rejoué confirme **134 EXG, 0/0/3 champs**, compteurs **34/10**.
- **2026-12-28, publication locale v2.38 et recette finale** : après autorisation explicite, le builder écrit v2.38 avec **134 EXG uniques et 34/10**. Sauvegarde dans `/tmp`, dry-run post-écriture **0/0/0** sans métadonnée modifiée. `build_all.py` régénère les vues contre v2.38. Recette finale : **4 passed in 0.17s**, puis **172 passed in 11.11s**. `git diff --check` est propre. Aucun commit ni push.
- **2026-12-28, nettoyage borné du conftest** : sur choix explicite « Clean conftest fossils first », suppression du doublon identique `test_phase10_exploitability.py: TEC` et ré-ancrage de l’en-tête sur GOU_5, GOU_8 et REF_1. Contrôle AST à **27 clés uniques**, puis **4 passed in 0.17s** et **172 passed in 10.96s**. `build_all.py` confirme **28 specs / 172 tests / 175 ancres / 77 EXG**, zéro défaut d’ancrage et 42 dettes `auto` inchangées. À cette étape, aucun test n’est déplacé et le mapping n’est pas appliqué. Aucune écriture de registre, aucun commit ni push.
- **2026-12-28, application bornée du mapping 5S2** : sur choix explicite « Apply the arbitrated test mapping », dry-run puis **26 git mv** avec SHA-256 préservé, P7 conservé sur place. Corrections bornées de l’import `core.config` dans `test_phase3_shacl_conformance.py` et du chemin du conftest dans `build_tests_registry.py`. Recette : **2 passed in 0.19s**, **4 passed in 0.17s**, **172 passed in 11.57s**, puis `VERIFY OK`. `build_all.py` confirme **28 specs / 172 tests / 175 ancres / 77 EXG / 42 dettes**. Domaines régénérés : **AR 4, CT 4, HW 12, IN 4, MET 25, QU 29, SE 33, SH 12, TEC 49**. `registry_exigences.json` v2.38 n’est pas réécrit. À cette étape, commentaires de chemins et destination P7 restent ouverts. Aucun commit ni push.

- **2026-12-28, arbitrage P7 et préparation bornée** : sur validation explicite de l’opérateur, l’exception P7 est identifiée comme procédurale et la destination `Moteurs_Modules_Fonctions/residential/` est actée. Le script dédié `apply_5s2_p7_residential.py` est validé par compilation et scénario synthétique avec stub Git contrôlé : dry-run sans écriture, un déplacement à hash préservé, `VERIFY OK` sur 27 destinations. **À cette étape préparatoire**, aucun déplacement réel, Git réel, pytest ou `build_all.py` n’est revendiqué ; P7 reste alors sur place dans le clone en attente de recette. Aucune écriture de registre des exigences, aucun commit ni push.

- **2026-12-28, application et recette du déplacement P7** : dry-run puis un seul `git mv` vers `Moteurs_Modules_Fonctions/residential/`, SHA-256 `2a132d6f7652e50f289e9cde06ab9d783a770aeb1968a4e2c4f79c89d07ed278` préservé. Recette réelle opérateur : **4 passed in 0.19s**, **172 passed in 10.93s**, **28 specs régénérées**, **172 tests / 175 ancres / 77 EXG / 134 EXG / 42 dettes**, zéro défaut d’ancrage, registre des modules non reposé par idempotence puis `VERIFY OK` sur **27 destinations**. Racine `Test/` sans `test_*.py`, domaines inchangés et `git diff --check` propre. `registry_exigences.json` v2.38 n’est pas réécrit. Le point Mapping P7 est clos ; commentaires de chemins et MI_3 restent ouverts. Aucun commit ni push.
- **2026-12-28, vérification puis préparation de l’ancrage MI_3 sur l’existant** : sur choix explicite « Vérifier puis ancrer l’existant », la spec MI_3 déjà présente en révision 4 est confirmée et le raccourci « spécifier MI_3 » est corrigé. Le test existant `test_exg_dem2_audit_foyer_bilan_nl` est retenu pour son contrat `POST /api/phase8/audit` JSON sans IHM. Fichier complet de **275 lignes**, SHA-256 `fd84db0b7a67a41f0ad0fcc7a462692a2d622c599a5a261ddd08425deca9b38f`, en-tête `# Exécute` de **11 EXG**, mêmes **14 tests**, seule la fonction cible modifiée. Contrôles AST et regex du builder verts ; simulation **172/176/78/134/41**. **Préparé, non recetté à cette étape** : FastAPI absent du sandbox, aucun pytest réel ou `build_all.py` revendiqué à ce moment. Recette opérateur et exclusion du vérificateur P7 figé documentées en section 10.12. Aucune spec, aucun registre des exigences, aucun commit ni push.

- **2026-12-28, recette fonctionnelle de l’ancrage MI_3** : dans `mlops_314`, **1 passed in 0.43s**, **14 passed in 0.66s** et **172 passed in 11.43s**. Dry-run registre **134 EXG, 0/0/0**, compteurs **34/10**, sans modification du dépôt par ce dry-run. `build_all.py` régénère **28 specs** et confirme **172 tests / 176 ancres / 78 EXG / 134 EXG / 41 dettes**, zéro défaut d’ancrage. MI_3 est absente des 41 dettes. Registre des modules inchangé par idempotence, vues à jour et `git diff --check` silencieux. Le vérificateur P7 figé sur les anciens compteurs n’est pas rejoué. Hash destination et décompte détaillé des domaines non fournis. Aucun registre des exigences réécrit, aucun commit ni push.

- **2026-12-28, pré-inventaire du nettoyage documentaire 5S2** : sur arbitrage explicite de l’opérateur, outil de **383 lignes** validé par compilation, fixture de **10 fichiers** et reconstruction de **47 fichiers dont 27 tests**, toutes empreintes avant/après inchangées. Pré-inventaire : **16 chemins complets + 1 basename**, **1 spec**, **2 lignes config.py**, **4 prose + 1 métrique à revoir**, **0 import legacy top-level** dans les sources examinées. Outil en lecture seule livré dans le canvas « Inventaire 5S2 du nettoyage borné », SHA-256 `de7d9285d6fd0348490571b45d637aa21e5bab2255c86656e26344804920c646`. **Confirmation du clone requise, aucune correction appliquée**, aucun pytest ou registre réel revendiqué pour ce geste.

- **2026-12-28, inventaire réel et spécification de 5S2-CLEAN-1** : le rapport du clone confirme **90 fichiers Python / 27 tests**, registre **v2.38** et compteurs **172/176/78/134/41**. Après exclusion des faux positifs et des cibles non résolues, le geste est spécifié à **27 remplacements dans 27 fichiers** : 17 en-têtes, 7 puces de specs, 1 métrique courante, 1 insertion datée dans `config.py` et 1 import legacy avec alias. Contrats dry-run/apply/verify, SHA-256, sauvegardes `/tmp` et arrêt sur divergence définis **avant le code**. Aucune correction appliquée, aucun pytest ou Git réel revendiqué pour cette version, aucun commit ni push.

- **2026-12-28, livraison de l’outil 5S2-CLEAN-1 après spécification** : script complet de **688 lignes**, SHA-256 `2835694c6171275a2c28aeb4f13af4f03e73efd9efcabf50014a89ee2acbff69`, publié dans le Canvas « Nettoyage borné 5S2 : dry-run, apply, verify ». Compilation et **5 scénarios sur fixture** réussis, y compris CRLF, arrêt sur hash ou plan divergent et rollback après échec simulé. Le dry-run produit les chaînes exactes et les SHA-256 avant/après ; apply exige ce plan et sauvegarde dans `/tmp`. **Aucun apply, pytest, dry-run de registre, build_all ou Git réel dans le clone n’est revendiqué pour cette livraison.** Aucun commit ni push.

- **2026-12-29, refus du dry-run initial et correction canonique de 5S2-CLEAN-1** : hash initial conforme, mais dry-run refusé sans écriture sur deux indentations absentes du rapport nettoyé. La spec fournie confirme deux tabulations réelles à la ligne 281 ; `fetch_models.py:9` porte quatre espaces. Addendum spécifié avant code, puis version complète corrigée de **688 lignes**, SHA-256 `ed4a03149d5a6d080c2663b4c9f153230f72d279f920f15aa9cf30a7a17022b7`. Cinq scénarios de fixture rejoués avec assertions d’indentation explicites. **Nouveau dry-run opérateur requis, aucun apply réel, aucun commit ni push.**

- **2026-12-29, dry-run corrigé réel et revue avant apply** : hash `ed4a0314…22b7` confirmé par l’opérateur, **27 remplacements dans 27 fichiers** validés sans écriture du dépôt. Rapport complet relu : chaînes, indentations, chemins réels, exclusions et 27 couples de hashes conformes ; hash avant P7 retrouvé à `2a132d6f…d278`. **Apply puis verify autorisés sur `/tmp/cleanup_5s2_plan.json` avec sauvegardes `/tmp/cleanup_5s2_backup_20261229`**, sous réserve de retour des preuves avant recette. Aucun apply réel encore revendiqué, aucun commit ni push.

- **2026-12-29, apply et verify réels de 5S2-CLEAN-1** : sur le plan relu, **27 remplacements appliqués dans 27 fichiers**, sauvegardes et plan conservés dans `/tmp/cleanup_5s2_backup_20261229`, rapport `/tmp/cleanup_5s2_apply.md`. Verify confirme les **27 hashes après et nouveaux blocs**, sans écrire. Recette fonctionnelle, registre, vues et Git maintenant requise ; aucun commit ni push.

- **2026-12-29, recette 5S2-CLEAN-1 verte, revue Git ouverte** : **113 passed in 11.35s** sur les 17 fichiers puis **172 passed in 12.07s**. Dry-run registre **134 EXG, 0/0/0**, 34/10, sans écriture. `build_all.py` : **28 specs**, **172/176/78/134/41**, zéro fantôme, non-conformité ou test nu, vues à jour. Hash `registry_exigences.json` inchangé à `00f65192…934e`, verify post-génération OK sur 27 fichiers et `git diff --check` sans erreur. Clôture suspendue : absence de `fetch_models.py` dans le status à expliquer, diffs générés à relire et rapport d’inventaire non suivi à arbitrer. Aucun commit ni push.

- **2026-12-29, revue Git et arbitrage `fetch_models.py`** : audit exhaustif du diff généré de **1 208 lignes**, limité aux quatre fichiers demandés, sans changement inattendu. `registry_modules.json` reflète le passage de `config.py` de **257 à 259 LOC** ; `registry_tests.json` et les deux vues reflètent v2.38, MI_3, les compteurs **176/78/41** et les **123 transitions de domaine** déjà recettées. Diff accepté. L’opérateur confirme le déplacement du rapport d’inventaire vers `/tmp/inventory_5s2_cleanup_clone.md`. Il arbitre que le source `fetch_models.py` doit être suivi par Git, que seules les données volumineuses restent exclues et que l’import corrigé vers `core.config` est conservé. **Correctif `.gitignore` à spécifier avant code, aucun déplacement vers `core/` acté, 5S2 toujours ACTIVE, aucun staging, commit ou push.**

- **2026-12-29, inventaire models et livraison de 5S2-CLEAN-1-GIT-1** : `.gitignore` figé à `25fb96a6…30f6`, `fetch_models.py` à `26cf02be…b86c`, aucun source models déjà suivi, **15 fichiers dont 14 dans le cache de 1,8 G** et seul `fetch_models.py` hors cache. L’opérateur valide le correctif sur place. Spécification puis outil complet de **568 lignes**, SHA-256 `1cc2d6ea…322e4`, publiés dans le Canvas « Correctif Git 5S2 : suivre fetch_models.py, ignorer le cache ». Compilation et **9 scénarios verts avec double Git contrôlé**, aucun vrai Git disponible dans le sandbox. **Dry-run réel requis avant toute revue apply, aucun apply, staging, commit ou push.** Contrôle séparé : le rapport est absent du dépôt mais `/tmp/inventory_5s2_cleanup_clone.md` est introuvable, sans conclusion de suppression déduite.

- **2026-12-29, dry-run réel de 5S2-CLEAN-1-GIT-1 accepté** : hash outil `1cc2d6ea…322e4` conforme, `.gitignore` avant `25fb96a6…30f6`, candidat `cab9a08e…acd8`, source inchangé `26cf02be…b86c`, index figé `fce6201f…3568`. Le vrai Git temporaire confirme source visible et **14/14 caches ignorés** ; le diff supprime seulement la ligne globale. **Apply puis verify autorisés sur `/tmp/cleanup_5s2_gitignore_20261229_plan.json`**, sans staging, commit ou push. Le rapport satellite est retrouvé sous `/tmp/inventory_5s2_cleanup.md`, hors du dépôt.

- **2026-12-29, apply et verify réels de 5S2-CLEAN-1-GIT-1 conformes** : une ligne supprimée, sauvegarde `/tmp/cleanup_5s2_gitignore_backup_20261229`, verify OK sur source visible, **14/14 caches ignorés** et index inchangé. `.gitignore` atteint `cab9a08e…acd8`, `fetch_models.py` reste à `26cf02be…b86c`, status conforme avec source `??` non indexé et cache `!!`, `git diff --check` silencieux. **Recette AST puis 172 passed et verify final requis, aucun staging, commit, push ou build_all.**

- **2026-12-29, recette finale de 5S2-CLEAN-1-GIT-1 verte** : AST de l’import `core.config` OK, **172 passed in 11.90s**, verify après tests OK sur suppression unique, source visible, **14/14 caches ignorés** et index inchangé, `git diff --check` silencieux. **Revue du status global et des stats de diffs après tests requise avant clôture documentaire du geste borné**, sans staging, commit ou push. Les 41 dettes `auto` maintiennent 5S2 ACTIVE.

- **2026-12-29, clôture documentaire de 5S2-CLEAN-1 et 5S2-CLEAN-1-GIT-1** : revue globale sans sous-produit inattendu, index inchangé à `fce6201f…3568` avec **27 renommages purs 0/0**, `.gitignore` `cab9a08e…acd8`, source `26cf02be…b86c`, `git diff --check` silencieux et rapport satellite localisé sous `/tmp/inventory_5s2_cleanup.md`. **Les deux gestes bornés sont CLOSE sur preuves, sans intégration Git** : `.gitignore` reste non indexé, `fetch_models.py` reste `??`, aucun staging supplémentaire, commit ou push. La brique 5S2 reste **ACTIVE** avec 41 dettes `auto`. Version canonique du carnet publiée pour recopie et contrôle de hash.

**Frontière de cette version :** les commandes et preuves ont été exécutées par l’opérateur dans son clone local. Le ré-ancrage SSOT, le correctif P7 sur place, le nettoyage borné du conftest, le mapping de **26 fichiers** puis le déplacement borné de P7 sont recettés. **`test_phase7_residential.py` est désormais dans `Moteurs_Modules_Fonctions/residential/`**, avec SHA-256 préservé, **4 passed in 0.19s**, **172 passed in 10.93s** et `VERIFY OK` sur **27 destinations** ; la racine `Test/` ne contient plus de `test_*.py`. Le registre des exigences **v2.38 reste publié localement**, avec dry-run post-publication historique 0/0/0 puis dry-run MI_3 **0/0/0**. Il n’est réécrit ni pendant le mapping, ni pendant le geste P7, ni pendant le geste MI_3. `registry_tests.json` et les vues sont régénérés par `build_all.py`, le registre des modules est inchangé par idempotence. Le dernier état réel est **172 tests / 176 ancres / 78 EXG / 134 EXG / 41 dettes `auto`**. Le point Mapping P7 est clos et **MI_3, déjà spécifiée, est recettée fonctionnellement sur le test existant en section 10.12**. Le nettoyage documentaire a un **pré-inventaire en section 10.13**, puis un **inventaire réel, une spécification et un outil 5S2-CLEAN-1 validé sur fixture en section 10.14**, avec **dry-run initial refusé sans écriture, version corrigée `ed4a0314…22b7` en section 10.14.1 puis dry-run réel relu en section 10.14.2 et apply/verify réels réussis en section 10.14.3** ; **les 27 corrections sont appliquées et vérifiées, la recette fonctionnelle est verte en section 10.14.4, le diff généré est accepté en section 10.14.5, le correctif 5S2-CLEAN-1-GIT-1 est validé sur fixture en section 10.14.6, son dry-run réel est accepté en section 10.14.7 et apply/verify ainsi que les contrôles Git sont conformes en section 10.14.8, la recette corrective est verte en section 10.14.9 et la revue Git globale est acceptée en section 10.14.10 : **5S2-CLEAN-1 et 5S2-CLEAN-1-GIT-1 sont CLOSE documentairement, sans intégration Git**. Le rapport satellite est retrouvé hors du dépôt sous `/tmp/inventory_5s2_cleanup.md`. Restent les archives modifiées et les non-suivis hors périmètre. Le hash du fichier MI_3 destination n’est pas fourni et n’est pas déduit ; le décompte des transitions de domaine du diff généré est documenté en section 10.14.5. La brique 5S2 reste active. **DOC-5S2-1 a ses 10 corrections appliquées et vérifiées dans 7 fichiers en section 10.15.6, puis son dry-run registre 2.39 est conforme en section 10.15.7 : 134 EXG, 0 nouvelle, 0 disparue et seul `EXG-TEC-P8-SIM_1.test` modifié**. La publication locale 2.39 est autorisée, sauvegardée et prête avec garde de hash en section 10.15.8, mais pas encore exécutée ; `build_all`, pytest et intégration Git ne sont pas autorisés. Aucun nouveau commit ou push n’est consigné.
