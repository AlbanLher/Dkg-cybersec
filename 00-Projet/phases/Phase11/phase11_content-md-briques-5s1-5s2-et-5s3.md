# Phase 11 : carnet unique de pilotage et de capitalisation

| Champ | Valeur |
|---|---|
| Projet | DKG_CyberSec |
| Phase | **P11 active**, briques techniques et arbitrage |
| Phase suivante | **P11B planifiée**, intégration SOC_1 |
| Canon de référence au cadrage | GitHub `686dfb23f69535461dc9b63f4bd35587a67fc967` |
| Registre local après Lot B | **v2.37, 134 EXG, 33 arbitrages déclarés, 9 appliqués** |
| Nomenclature 5S | **5S1 `./02-Donnees/`**, **5S2 `./03-Application/Test/`**, **5S3 `./03-Application/phases/`** |
| Brique 5S1, données | **CLOSE localement** par le commit `a3c7a477dacf59fa07cad51157e2b3c239098a26`, Lot A et Lot B inclus |
| Commit de clôture 5S1 | **`a3c7a47`**, branche `main`, **15 fichiers, 914 insertions, 340 suppressions**, index vide après commit. **Aucun push.** |
| Prochaine étape | **5S2 ouverte en CADRAGE le 27/12/2026** : inventaire et mapping arbitrés, consignés en section 10. **Aucun déplacement de test, aucune écriture de registre.** Les gestes techniques restent soumis à autorisation explicite ; le sort des fichiers hors commit reste à arbitrer séparément. |
| Briques suivantes | **5S2 Tests**, puis **5S3 phases/scripts** |
| Nature de cette version | **Statut post-commit consigné dans le canvas.** Le commit `a3c7a47` fige la version de recette antérieure du carnet ; cette mise à jour de statut n’a pas été recopiée dans le dépôt et ne modifie pas le commit. Cette version ajoute le **cadrage 5S2 du 27/12/2026** (section 10 et journal) ; elle n’est ni committée ni poussée et ne modifie pas `a3c7a47`. |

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
- **Brique 5S1 `./02-Donnees/` : CLOSE localement.** D-6, le Lot A et le Lot B sont intégrés au commit `a3c7a477dacf59fa07cad51157e2b3c239098a26`. Aucun push n’a été effectué.
- **Lot A de 5S1 : terminé et commité.** Les échanges sur sa clôture ont masqué l’avancement réel du Lot B.
- **Lot B de 5S1 : terminé et commité le 26/12/2026.** Registre v2.37 régénéré, **32 tests ciblés réussis**, dry-run final **0/0/0**, compteurs stables **9/33**, puis **172 tests réussis** dans le hook du commit. C’est une subdivision de clôture de 5S1, pas la brique 5S2.
- **Brique 5S2 `./03-Application/Test/` : CADRAGE ouvert le 27/12/2026.** Inventaire des 27 fichiers / 172 tests réalisé sur pièces fournies, mapping arbitré avec l’opérateur (section 10). **Aucun déplacement, aucune suppression, aucune écriture de registre.** Les gestes techniques attendent une autorisation explicite.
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
| Commit de clôture 5S1, 26/12/2026 | **`a3c7a477dacf59fa07cad51157e2b3c239098a26`**, 15 fichiers, **172 passed in 10.89s** au hook d’amend, dry-run **0/0/0**, vues régénérées et idempotentes | Commit local sur `main`, aucun push. Les 3 vues générées après le premier commit ont été intégrées par amend |
| Fichier swap `.config.py.bkpswp` | Supprimé au canon `686dfb2` | Point historique clos |
| Dry-run d’ouverture 5S2, 27/12/2026 | Candidat v2.38 comparé à v2.37 : **0 nouvelle / 0 disparue / 0 champ modifié**, 134 EXG, compteur **9/33**, sortie `/tmp/registry_dryrun.json` | Fourni par l’opérateur ; mode dry-run, aucun fichier modifié, **v2.38 non publiée** |
| Inventaire 5S2, 27/12/2026 | **27 fichiers, 172 tests**, comptages conformes au registre ; 0 test nu, 0 ancre fantôme ; **4 coquilles P7 détectées** (GOU_34) | Vue datée sur pièces fournies en session, pas une exécution pytest rejouée |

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

**Le Lot B a été recetté puis commité avec le Lot A le 26/12/2026 dans `a3c7a477dacf59fa07cad51157e2b3c239098a26`.** Les contrôles de fin de Lot A avaient masqué son avancement réel. Le diagnostic initial ci-dessous est une **lecture historique au canon `686dfb2`**. Les dry-runs successifs sont conservés pour la chronologie en section E ; la recette finale et sa portée sont consignées en section F. La clôture Git de 5S1 est désormais effective localement, sans push.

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
- **Simplification finale sans changement fonctionnel** : `arbitrages.json` conserve le texte des 26 entrées anciennes et ajoute seulement les sept décisions, avec **57 insertions et 1 suppression** au lieu du reformatage initial. Le JSON reste strictement équivalent à 33 entrées. Le dry-run final `/tmp/dkg-lotb-final-check.txt` confirme **0/0/0**, aucune métadonnée modifiée et le compteur **9/33**, avec 134 EXG en v2.37.
- **Portée** : preuves obtenues dans l’arbre de travail local de l’opérateur. Les six fichiers de tests constituent une recette ciblée, complétée par **172 tests réussis** dans le hook du commit. Aucun push n’a été effectué.

**Conclusion post-commit : le Lot B est terminé et intégré au commit 5S1 `a3c7a477dacf59fa07cad51157e2b3c239098a26`, avec le Lot A.** Le commit contient 15 fichiers et les vues générées par le hook. Les suppressions de documents, modifications d’archives et fichiers `0` / `=` sont restés hors commit et à arbitrer. Les dettes `42 auto`, `candidate_99`, les compléments de FOND_1 en 5S2 et le report d’EOL_4 en P11B restent ouverts.

### 8.3 Dettes explicitement hors des lots A/B de 5S1

| Dette | Périmètre | Disposition |
|---|---|---|
| Dette globale de 42 exigences `auto` sans test | Hors lots A/B de 5S1, sauf les cas explicitement listés en section 8.2 | Backlog de gouvernance dédié, sans masquer le solde |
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

**Statut : prochaine brique, après revue Git de 5S1 et arbitrage explicite de l’opérateur.** Le Lot B est recetté localement, mais aucun déplacement ou renommage de test n’a été effectué. La brique 5S2 porte exclusivement sur la capitalisation et la ventilation des tests. La brique 5S3 portera ensuite sur `./03-Application/phases/`.

### 10.1 Objectif

Introduire trois familles complémentaires et les consolider à la fin de chaque vague :

| Famille | Ce qu’elle prouve | Données et fixtures |
|---|---|---|
| **Tests fonctionnels** | Une assistance ou un comportement métier du SCENARIO, de bout en bout du point de vue utilisateur | Terrains canoniques `fonc_XX` et contrats communs. Le test rejoue le scénario, il n’invente pas ses données |
| **Tests moteurs, modules et fonctions** | Un contrat unitaire, de module ou de fonction, avec des résultats déterministes | Fixtures locales restreintes et explicites, jamais des terrains communs par commodité |
| **Tests d’intégration** | Interfaces et enchaînements entre modules, puis parcours consolidés de fin de vague | Jeux spécifiques à l’interface. Si un terrain canonique est nécessaire, famille `int_XX` à cadrer, réservée à P11B |

Les tests structurels de governance et d’architecture restent dans un espace **Socle transverse**. Cet espace n’est pas une quatrième famille métier.

### 10.2 Arborescence validée, à appliquer après la clôture de 5S1

Les noms de répertoires sont validés. L’inventaire et le mapping fichier par fichier resteront à faire après le Lot B de 5S1, avant tout déplacement.

```text
03-Application/Test/
├── conftest.py
├── Fonctionnel_Assistances/
│   ├── AA1_Gouvernance/
│   └── AB*_Assistance/
├── Moteurs_Modules_Fonctions/
│   ├── frugal_engine/
│   ├── mitm_engine/
│   ├── eol_engine/
│   ├── llm_bridge/
│   ├── hitm_gateway/
│   └── scan_engine/
├── Integration_Interfaces/
│   ├── interfaces/
│   └── parcours_de_bout_en_bout/
└── Socle_Transverse/
    ├── architecture_separation.py
    ├── dette_gouvernance.py
    └── mcp_server.py
```

Les fixtures restent **colocalisées avec leur famille ou leur moteur**. Il n’est pas proposé de recréer un magasin commun de fixtures d’intégration.

### 10.3 Mapping initial à confirmer fichier par fichier

L’ancien inventaire mentionnait 21 fichiers de tests. **Actualisé le 27/12/2026 : 27 fichiers, 172 tests.** Le mapping actif est désormais le tableau arbitré du §10.5 ; le tableau ci-dessous conserve sa valeur historique de proposition initiale.

| Tests actuels ou familles historiques | Destination proposée |
|---|---|
| `test_phase8_demonstrateur.py`, `test_phase8_confrontation.py`, `test_routes_phase8.py` | `Fonctionnel_Assistances`, selon DEM/RES et l’assistance réellement prouvée |
| `test_phase5_mitm.py` | `Moteurs_Modules_Fonctions/mitm_engine` |
| Tests EOL, `llm_bridge`, `hitm_gateway` de P9 | `Moteurs_Modules_Fonctions/<moteur>` |
| Suites `test_phase10_*.py` | Classement EXG par EXG : fonctionnel pour une chaîne d’assistance, moteur ou intégration pour une interface |
| `test_architecture_separation.py`, `test_dette_gouvernance.py`, `test_mcp_server.py` | `Socle_Transverse` |
| `test_dkg_pipeline.py` | `Integration_Interfaces/parcours_de_bout_en_bout`, proposition à valider |
| `test_phase8_local_volumes.py` | Moteur/SSOT volumes ou Socle, selon le contrat dominant |
| `test_agent_local_host_abox.py`, `test_phase4_ner_validation.py` | À classer après lecture de l’assistance ou du moteur réellement prouvé |
| Tests des phases 1 à 7 | Tri Seiri préalable. Aucun archivage ou suppression automatique |

### 10.4 Règles de geste et gate de fin de vague

1. **Inventaire d’abord** : liste des fichiers, EXG ancrées, marqueurs, fixtures et consommateurs dans le présent carnet.
2. **Mapping avant déplacement** : chaque fichier reçoit une destination et une justification. Les cas ambigus restent explicitement « À arbitrer ».
3. **Traçabilité conservée** : l’ancre EXG et la docstring portent la phase. Le préfixe `test_phaseX_` n’est plus le principe de rangement cible.
4. **`conftest.py` unique à la racine** : ancres EXG, marqueurs et génération des registres sont préservés. Les domaines du conftest suivent les déplacements.
5. **Même mécanisme de configuration** pour la production et les fixtures, conformément à D-6.
6. **Aucune suppression ou fusion silencieuse** : diff de contenu et témoins pytest requis.
7. **Attendus recalibrés par arbitrage** : 172 tests, 175 ancres et 77/135 EXG sont des références datées, pas des quotas à forcer après ventilation.
8. **Consolidation de fin de vague** : toutes les interfaces ont une famille, les parcours d’intégration sont rejoués, les registres sont régénérés, pytest est vert et le carnet consigne les écarts arbitrés.
9. **Capitalisation dans `PhaseX_content.md` uniquement** : mapping, décisions, preuves et dette restante y sont consignés. Pas de nouveau fichier d’index parallèle.

### 10.5 Inventaire du démarrage et mapping arbitré (27/12/2026)

**Vue datée.** Source : `registry_tests.json` et `registry_exigences.json` v2.37, `conftest.py` et les 27 fichiers de tests fournis en session · Angle : ouverture de 5S2 · Zoom : fichiers, tests, fixtures, consommateurs, destination. Les IDs complets d’EXG ne sont **pas recopiés** ici : ils vivent dans `registry_tests.json` et `vue_ancrages_tests.md`.

- **27 fichiers, 172 tests**, comptages par fichier identiques au registre ; **0 test nu, 0 ancre fantôme** au registre. Constat sur pièces fournies, pas une exécution pytest rejouée en session.
- **Fixtures** : 3 fixtures de session dans le `conftest.py` racine (`master_dir`, `tbox_graph`, `shacl_graph`, adossées aux constantes SSOT du Coffre AMBER) ; fixtures locales `tmp_path` / `monkeypatch` colocalisées (`sandbox`, `workset`, `eol_env`, graphes locaux). Aucun magasin commun de fixtures à créer.
- **Consommateurs** : modules `core/` (config, eol_engine, hitm_gateway, llm_bridge, exploitability, reachability, linkage_formaliser, audit_engine, local_volumes, agent_local_host_abox, local_host_scanner, confrontation, frugal_engine, mitm_engine, simulator, soc_engine, agent_tbox_guardian), `api/routes_phase8.py`, `mcp_server.py`, et `phases/Phase5` / `phases/Phase6` (dépendance à séquencer avec 5S3).
- **Marquage** : `FILE_DOMAIN_MAPPING` du conftest est clé par **basename**. Un déplacement sans renommage préserve les marqueurs `domain` sans modifier le conftest.

| Fichier (tests, ancres EXG) | Consommateurs / fixtures principaux | Destination arbitrée | Base |
|---|---|---|---|
| `test_architecture_separation.py` (4, 1) | Structurel : `APP_DIR`, `CORE_DIR`, `API_DIR`, `PHASES_DIR` calculés par `parents[1]` | `Socle_Transverse/architecture_separation.py` | Validé §10.2 ; prérequis §10.6 |
| `test_dette_gouvernance.py` (11, 6) | `core.config`, pyshacl, FastAPI ; fixtures `full_graph`, `shacl_graph` ; `APP_DIR` / `REPO_ROOT` relatifs | `Socle_Transverse/dette_gouvernance.py` | Validé §10.2 ; porte FOND_1 et ses compléments 5S2 ; prérequis §10.6 |
| `test_mcp_server.py` (4, 1) | `mcp_server.py` (core), `sys.path` sur `parent.parent / "core"` | `Socle_Transverse/mcp_server.py` | Validé §10.2 ; prérequis §10.6 |
| `test_phase5_mitm.py` (5, 5) | `phases.Phase5.mitm_agent`, `skos_consolidator`, `core.config` | `Moteurs_Modules_Fonctions/mitm_engine/` | Validé §10.3 ; dépendance 5S3 |
| `test_phase9_eol_engine.py` (11, 6) | `core.eol_engine`, `core.audit_engine` ; fixture `eol_env` | `Moteurs_Modules_Fonctions/eol_engine/` | Validé §10.3 |
| `test_phase9_hitm_gateway.py` (14, 7) | `core.hitm_gateway` ; fixture `sandbox` | `Moteurs_Modules_Fonctions/hitm_gateway/` | Validé §10.3 |
| `test_phase9_llm_bridge.py` (5, 3) | `core.llm_bridge`, lecture de source via `llm_bridge.__file__` | `Moteurs_Modules_Fonctions/llm_bridge/` | Validé §10.3 |
| `test_agent_local_host_abox.py` (8, 4) | `core.agent_local_host_abox` ; fixture `sandbox` | `Moteurs_Modules_Fonctions/scan_engine/` | Arbitré 27/12, lecture des consommateurs |
| `test_phase8_local_volumes.py` (6, 2) | `core.local_volumes` ; fixture `sandbox` | `Moteurs_Modules_Fonctions/local_volumes/` (nouveau) | Arbitré 27/12 |
| `test_phase10_exploitability.py` (4, 1) | `core.exploitability` ; fixture `shacl_graph` | `Moteurs_Modules_Fonctions/exposition/` | Arbitré 27/12, boîte à outils exposition |
| `test_phase10_reachability.py` (4, 1) | `core.reachability` | `Moteurs_Modules_Fonctions/exposition/` | Arbitré 27/12, boîte à outils exposition |
| `test_phase10_exposition.py` (4, 2) | Artefacts TBox / SHACL d’exposition, `core.config` | `Moteurs_Modules_Fonctions/exposition/` | Arbitré 27/12, boîte à outils exposition |
| `test_phase10_linkage.py` (5, 1) | `core.audit_engine`, `core.local_volumes`, `api.routes_phase8` | `Moteurs_Modules_Fonctions/formalisation/` | Arbitré 27/12, boîte à outils formalisation |
| `test_phase10_formalisation.py` (5, 1) | `core.linkage_formaliser`, `hitm_gateway`, `audit_engine`, `local_volumes` | `Moteurs_Modules_Fonctions/formalisation/` | Arbitré 27/12, boîte à outils formalisation |
| `test_phase10_moulage.py` (4, 1) | `core.linkage_formaliser`, `llm_bridge`, `audit_engine`, `local_volumes` | `Moteurs_Modules_Fonctions/formalisation/` | Arbitré 27/12 ; `llm_bridge/` reste le moteur socle P9 |
| `test_phase8_demonstrateur.py` (18, 8) | `api.routes_phase8`, `core.hitm_gateway` ; fixture `workset` | `Fonctionnel_Assistances/` | Validé §10.3 |
| `test_phase8_confrontation.py` (7, 4) | `core.confrontation` ; fixtures `inventory`, `funds` | `Fonctionnel_Assistances/` | Validé §10.3 |
| `test_routes_phase8.py` (14, 10) | `api.routes_phase8`, `agent_local_host_abox`, `local_host_scanner` ; fixtures `sandbox`, `client` | `Integration_Interfaces/interfaces/` | Arbitré 27/12 (TestClient = interface) |
| `test_dkg_pipeline.py` (5, 4) | `frugal_engine`, `mitm_engine`, `simulator`, `soc_engine`, `agent_tbox_guardian` | `Integration_Interfaces/parcours_de_bout_en_bout/` | §10.3, proposition validée |
| `test_phase1_quality.py` (8, 8) | Fixtures `master_dir`, `tbox_graph`, `shacl_graph` | `Socle_Transverse/shacl_conformance/` | Arbitré 27/12, socle commun ; tri Seiri préalable |
| `test_phase2_abox.py` (6, 6) | pyshacl, `core.config` ; fixtures `full_graph`, `shacl_graph` | `Socle_Transverse/shacl_conformance/` | Arbitré 27/12 ; tri Seiri préalable |
| `test_phase3_shacl_conformance.py` (2, 1) | pyshacl ; import `from config import` (double style à vérifier, GOU_5) ; `shacl_graph` | `Socle_Transverse/shacl_conformance/` | Arbitré 27/12 ; tri Seiri préalable |
| `test_phase3_cti_validation.py` (4, 3) | pyshacl, `core.config` ; fixture `combined_graph` | `Socle_Transverse/shacl_conformance/` | Arbitré 27/12 ; tri Seiri préalable |
| `test_phase4_ner_validation.py` (3, 2) | pyshacl, `core.config` ; fixtures `cti_u_graph`, `shacl_graph` | `Socle_Transverse/shacl_conformance/` | Arbitré 27/12 ; tri Seiri préalable |
| `test_phase5_inference.py` (4, 4) | `phases.Phase5.reasoning_engine` ; fixtures `setup_mock_graphs`, `execution_context` | `Moteurs_Modules_Fonctions/reasoning_engine/` (nouveau) | Arbitré 27/12, moteur dédié ; tri Seiri ; dépendance 5S3 |
| `test_phase6_gateway.py` (3, 3) | `phases.Phase6.api_gateway`, `p6_schemas` ; fixture `mock_rdf_environment` | `Moteurs_Modules_Fonctions/gateway/` (nouveau) | Arbitré 27/12, moteur dédié ; tri Seiri ; dépendance 5S3 |
| `test_phase7_residential.py` (4, 4) | **Aucun** : 4 coquilles `assert True` | **Réécriture des preuves d’abord (§10.7)**, puis moteur dédié `residential/` à cadrer avec les modules P7 | Arbitré 27/12, GOU_34 |

**Compléments d’arborescence actés le 27/12/2026.** Ils s’ajoutent à l’arborescence validée du §10.2, conservée comme référence historique :

```text
03-Application/Test/
├── Fonctionnel_Assistances/            # test_phase8_demonstrateur, test_phase8_confrontation
├── Moteurs_Modules_Fonctions/
│   ├── mitm_engine/ eol_engine/ hitm_gateway/ llm_bridge/ scan_engine/   (§10.2)
│   ├── local_volumes/ reasoning_engine/ gateway/                          (nouveaux, arbitrés)
│   ├── exposition/       # exploitability + reachability + exposition : 12 tests, 4 EXG
│   └── formalisation/    # linkage + formalisation + moulage : 14 tests, 3 EXG
├── Integration_Interfaces/
│   ├── interfaces/               # test_routes_phase8 (arbitré 27/12)
│   └── parcours_de_bout_en_bout/ # test_dkg_pipeline
└── Socle_Transverse/
    ├── architecture_separation.py  dette_gouvernance.py  mcp_server.py   (§10.2)
    └── shacl_conformance/  # phase1_quality, phase2_abox, phase3_shacl, phase3_cti, phase4_ner
```

Principe d’arbitrage retenu pour P10 : un répertoire est une **boîte à outils cohérente fonctionnellement pour les agents**, et le découpage suit la **volumétrie** (nombre de moteurs et de modules supports), pas le nommage historique `test_phase<N>_`. Aucune fusion de fichiers : le regroupement se fait par répertoire, chaque suite conserve son nom et ses ancres.

### 10.6 Prérequis technique : ré-ancrage SSOT avant tout déplacement

Neuf fichiers supposent une position à plat dans `03-Application/Test/` :

- `APP_DIR = Path(__file__).resolve().parent.parent`, avec insertion dans `sys.path`, dans `test_dette_gouvernance.py`, `test_phase1_quality.py`, `test_phase2_abox.py`, `test_phase3_cti_validation.py` (`BASE_DIR`), `test_phase5_inference.py`, `test_phase5_mitm.py`, `test_phase6_gateway.py` ;
- `parents[1]` dans `test_architecture_separation.py` et `parent.parent / "core"` dans `test_mcp_server.py` ;
- `test_dette_gouvernance.py` **assert** `cfg.dir_app == Path(__file__).resolve().parent.parent` et en déduit `REPO_ROOT` pour atteindre `ATELIER.md` et le registre.

**Un déplacement en sous-répertoire casse ces ancrages** (ImportError ou chemins faux), y compris vers les destinations déjà validées. Convention actée le 27/12/2026 : tout déplacement est précédé d’un geste de **ré-ancrage par les constantes SSOT** (`DIR_APP` de `core.config`), conforme à D-6 (production et fixtures résolues par le même mécanisme), avec **témoins pytest avant et après**. Ce geste est du code de tests : il sera spécifié et autorisé séparément, aucun code n’est produit au présent cadrage. **Déplacement sans renommage** : GOU_33 et `FILE_DOMAIN_MAPPING` restent inchangés ; tout renommage ultérieur exigerait une spec et un arbitrage dédiés.

### 10.7 Arbitrages actés le 27/12/2026 (session CADRAGE-SPEC)

1. **Preuves P7 réécrites en 5S2 (GOU_34)** : `EXG-MET-P7-01` (ingestion et validation Pydantic V2 des 5 actifs du foyer), `EXG-MET-P7-02` (validation SPARQL des services exposés couplés aux flux TLP:CLEAR), `EXG-MET-P7-03` (rapport de risque Markdown / test API et arbitrage de pré-installation), `EXG-TEC-P07-MI_2` (vrai test auto d’isolation TLP et de lecture dynamique des sources JSON).
2. **MI_2 change de canal de recette** : `inspection → auto` **par spec source et arbitrage écrit**, couplé à sa preuve dans la **même étape bornée**. Dry-run de pose attendu : **1 champ modifié** (`recette`), avec montée de version (`--version v2.38`, acte de publication). Hors MI_2, une réécriture sur place conservant IDs et docstrings laisse les compteurs inchangés (172 tests, 175 ancres, 77 EXG) et le dry-run à **0/0/0**.
3. **Mapping arbitré** : tableau du §10.5, déplacement sans renommage, aucune fusion de fichiers, aucune suppression sans diff et témoins pytest.
4. **P10 en deux boîtes à outils** : `exposition/` (12 tests, 4 EXG) et `formalisation/` (14 tests, 3 EXG), selon la volumétrie et la cohérence fonctionnelle.
5. **`test_routes_phase8.py` → `Integration_Interfaces/interfaces/`**.
6. **P1-P7 : Socle SHACL commun + moteurs dédiés**, avec **tri Seiri préalable** et aucun archivage ou suppression automatique.
7. **Ré-ancrage SSOT préalable obligatoire** (§10.6) avant le premier déplacement.
8. **Dette de couverture rendue visible** : les 77 EXG ancrées incluent 4 ancres non probantes (P7) jusqu’à réécriture ; les 42 exigences `auto` sans test restent une dette séparée. Les témoins sont recalculés après les preuves, **sans édition manuelle des registres**.
9. **Artefact documentaire** : le critère de MI_2 contient « `JSON[cite: 6]` », à corriger dans la **spec source** lors de l’étape MI_2.

### 10.8 Points ouverts et hors périmètre (au 27/12/2026)

| Point | État | Disposition |
|---|---|---|
| Contradiction HEAD Git | `git status` indique « branche à jour avec `origin/main` », alors que le point de départ est `a3c7a47` non pushé | Attendre `git rev-parse HEAD` et `git log --oneline -3` avant tout geste Git |
| Fichiers hors commit | **6 suppressions** de documents Phase11 constatées (au lieu de 5) : `Phase11_content.md`, `bilan-5s-1-doctrine-des-données-v2.md`, `brique_5s.md`, `d-6-script-de-migration-complet…md`, `d-6-seq0-préparation…md`, `doctrine-des-répertoires…md` ; 4 modifications dans `06-Archives/` ; non suivis `0`, `=` et le présent carnet | **Hors périmètre 5S2**, arbitrage séparé de l’opérateur |
| `conftest.py` | Clé dupliquée `test_phase10_exploitability.py` dans `FILE_DOMAIN_MAPPING` ; en-tête « EXG-OR-* » (domaine OR abrogé) ; localisation racine à confirmer | Corrections par la source, à planifier ; `find . -name conftest.py` attendu |
| Commentaires `EXG-OR-05` | Présents dans `test_dette_gouvernance.py` et `test_phase2_abox.py` | Fossiles à réaligner lors du ré-ancrage §10.6 |
| `config.py` (SSOT) | En-tête figé à v2.30 / 146 passed ; double style d’import `from config import` vs `from core.config import` | Vérification GOU_5 (unicité du SSOT) et realignement documentaire à cadrer |
| Modules P7 | Non fournis en session | Nécessaires pour écrire les 4 preuves du §10.7 |
| Pack de démarrage | TSV des EXG P11, journal de reprise et vue LLM compacte de ROADMAP non fournis ; `CARTE_DOCUMENTS.md` et `VUE_EXIGENCES_LLM.md` lus et appliqués | À compléter à la prochaine session de geste |
| Dettes inchangées | 42 `auto` sans test, `candidate_99`, compléments FOND_1, report EOL_4 en P11B | Restent ouvertes, arbitrages dédiés |

## 11. Priorités et backlog consolidé

### 11.1 Ordre des briques 5S confirmé

| Priorité | Brique et périmètre | Statut |
|---:|---|---|
| **1** | **5S1 `./02-Donnees/`, clôture, section 8.2** | **CLOSE localement par `a3c7a477dacf59fa07cad51157e2b3c239098a26` ; Lot A, Lot B et vues générées commités, aucun push** |
| **2** | **5S2 `./03-Application/Test/`**, capitalisation et ventilation des tests | **CADRAGE ouvert le 27/12/2026** : inventaire et mapping arbitrés (section 10), preuves P7 à réécrire, prérequis de ré-ancrage SSOT ; **aucun déplacement effectué**, geste technique sur autorisation |
| **3** | **5S3 `./03-Application/phases/`**, remise en sens des modules et scripts | Planifiée après clôture de 5S2 |

Pour la brique 5S3, la cible historique reste une réduction des scripts de `phases/` vers `core/`, `api/`, `models/` et `scripts/`, avec fusions plutôt que copies pour les doublons. Cette brique ne doit pas être mélangée à la ventilation des tests de 5S2.

### 11.2 Autres suivis, sans modifier l’ordre ci-dessus

| Item | Statut |
|---|---|
| Briques techniques P11 et leurs recettes | P11 active, pilotage distinct des briques 5S, aucun statut technique inventé par la consolidation |
| Dette globale de 42 exigences `auto` et contenu `candidate_99` | Dettes hors lots A/B de 5S1, section 8.3, arbitrages dédiés |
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

**Statut post-commit : la brique 5S1 est close localement par `a3c7a477dacf59fa07cad51157e2b3c239098a26`.** Le commit contient **15 fichiers, 914 insertions et 340 suppressions**, avec le Lot A, le Lot B et les vues générées. Le hook confirme **172 tests réussis**, le dry-run **0/0/0** et l’idempotence des vues. L’index est vide après le commit et **aucun push n’a été effectué**. Les suppressions de documents, les modifications d’archives et les fichiers `0` / `=` restent hors commit et à arbitrer séparément. **5S2 n’est pas commencée.** Les dettes hors périmètre restent ouvertes.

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
- **2026-12-26, clôture locale du Lot B** : carnet canonique réaligné avec sauvegarde de l’ancienne copie, diff des arbitrages réduit à **57 insertions / 1 suppression** sans changement JSON, puis contrôle final **0/0/0**, compteurs **9/33** et 134 EXG en v2.37. **Aucun geste technique restant pour le Lot B.**
- **2026-12-26, commit de clôture de 5S1** : Lot A et Lot B commités sur `main`, puis les 3 vues modifiées par le hook intégrées par `amend` autorisé. Commit final **`a3c7a477dacf59fa07cad51157e2b3c239098a26`**, **15 fichiers, 914 insertions, 340 suppressions**. Hook final : **172 passed in 10.89s**, dry-run **0/0/0**, vues idempotentes. Index vide après vérification. **Aucun push et 5S2 non commencée.**

- **2026-12-27, cadrage 5S2 (CADRAGE-SPEC)** : pack chargé (`CARTE_DOCUMENTS.md`, `VUE_EXIGENCES_LLM.md`, `config.py`, `ROADMAP.md`, `SCENARIO.md`, `ARCHITECTURE.md`, registres v2.37, `conftest.py` et les 27 fichiers de tests). Dry-run opérateur v2.38 contre v2.37 : 0/0/0, 134 EXG, compteur 9/33, registre canonique inchangé. Inventaire : 27 fichiers / 172 tests, 0 test nu, 0 ancre fantôme. **Découverte GOU_34** : 4 coquilles `assert True` dans `test_phase7_residential.py` (`EXG-MET-P7-01/02/03`, `EXG-TEC-P07-MI_2`). Arbitrages actés : preuves P7 réécrites en 5S2 ; MI_2 passant à `auto` par spec et arbitrage écrit, couplé à sa preuve ; mapping en boîtes à outils `exposition/` et `formalisation/` ; `test_routes_phase8.py` en `Integration_Interfaces/interfaces/` ; socle SHACL commun + moteurs dédiés pour P1-P7 ; déplacement sans renommage ; ré-ancrage SSOT préalable. **Aucune nouvelle EXG, aucun déplacement, aucune écriture de registre.**
- **2026-12-27, points ouverts consignés au §10.8** : contradiction HEAD Git, six suppressions Phase11 et fichiers hors commit, fossiles du conftest et commentaires `EXG-OR-05`, en-tête de `config.py`, double style d’import `config` / `core.config`, artefact `[cite: 6]` dans le critère MI_2, modules P7 à fournir pour écrire les preuves.

**Frontière post-commit :** cette version du canvas consigne le hash et le statut après commit ; elle n’a pas été recopiée dans le dépôt et ne modifie pas le commit figé. Les cinq suppressions de documents Phase11, les quatre modifications d’archives et les fichiers non suivis `0` et `=` restent hors commit et à arbitrer séparément. Aucun déplacement de test ni démarrage de 5S2 n’a été effectué.

**Frontière au 27/12/2026 :** le cadrage 5S2 est ouvert et documenté en section 10 (inventaire, mapping arbitré, prérequis de ré-ancrage SSOT, preuves P7 à réécrire). **Aucun déplacement de test, aucune suppression, aucune écriture de registre, aucune nouvelle EXG.** Le `git status` fourni montre **six** suppressions de documents Phase11 (et non cinq), quatre modifications dans `06-Archives/` et les fichiers non suivis `0`, `=` et le présent carnet : ils restent hors périmètre et à arbitrer séparément. La mention « branche à jour avec `origin/main` » contredit le point de départ `a3c7a47` non pushé : `git rev-parse HEAD` et `git log --oneline -3` sont attendus pour lever ce point.