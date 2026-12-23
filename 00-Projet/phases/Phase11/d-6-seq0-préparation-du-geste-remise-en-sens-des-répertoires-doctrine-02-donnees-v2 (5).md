# D-6 (Seq0) — préparation du geste

**Statut : préparation, aucun geste fait.** Base d'inventaire : `main` (arborescence `02-Donnees/` et `config.py` relevées le 23/12 via connecteur, exhaustive). Doctrine de référence : vision opérateur v2 actée le 22/12 (cadrage P11 §5). Tout ce qui suit est **proposition à arbitrer** (§0) avant le geste — l'opérateur exécute, rien ne se pose sans son GO.

## 0. Points d'arbitrage avant le geste (bloquants)

| # | Question | Recommandation |
|---|---|---|
| A-1 | **Fossile `TLP_RED_Infered_Graph`** (`DKG_ABox_Infered.ttl/.md`) : il est énuméré dans `TLP_RED_READ_GRAPH` (`ABOX_INFERED_PATH`) → le retirer **change la composition du graphe de lecture RED au runtime**. Destination ? | **Verdict audit 23/12 : ce n'est pas un fossile mort, c'est une persistance vivante** — `reasoning_engine.py` (P5) écrit le delta déduit dans `ABOX_INFERED_PATH` à chaque rejeu (`l.160-165`), `pipeline_Phase5.py` le loggue, `test_phase5_inference.py` le mock. Seq0 doit donc **coder l'abrogation** : raisonnement en mémoire au runtime (plus de `serialize` vers le fichier), retrait de `ABOX_INFERED_PATH` de `TLP_RED_READ_GRAPH`, fichiers archivés `06-Archives/` avec bannière, test adapté. **Si le `.ttl` est vide aujourd'hui (vérif : `wc -c`), le delta du rejeu témoin est nul** — le README documente déjà le « 0 fait déduit » comme résultat vrai |
| A-2 | **Sorties passerelle GREEN** (`api_gateway_audit.log`, `execution_results.json`) : produits runtime, pas du Coffre | **Acté 23/12 (opérateur)** : la structure `Graph/` garde un 4ᵉ répertoire `TLP_GREEN_Com_Interne/` (nom portant le sens « communications internes de la passerelle ») — produits runtime, jamais des références épinglées ; gitignorage des fichiers à trancher au geste |
| A-3 | **Seed `DemoRef` P8** (`DKG_TBox_DemoRef.ttl`, `DKG_Rules_DemoRef.ttl`, `DKG_SHACL_DemoRef.ttl`) : sous le pinning, la duplication TO_seeds est abrogée — mais la seed est une photographie **divergente** de la TBox Master (calibrée démo). La promotion GO du 22/12 a-t-elle resynchronisé l'exposition seulement, ou DemoRef entier ? | **Verdict diff 23/12 : DemoRef diverge substantiellement du Master AMBER** (ontologie propre `dkg:TBox_DemoRef`, classes `Asset/SoftwareComponent/Vulnerability/Weakness/TLPMarking/NetworkZone`, propriétés `assetId/componentId/cveId/cweId/cvssScore/hostname/ipAddress` ; le Master a divergé côté `dkg-eol` + altLabel). Fusion = travail d'ontologie hors scope P11. **Recommandation : option (b)** — DemoRef devient un fichier de référence du Coffre **en tant que tel** : `DKG_TBox_Ref_Demo_v1.ttl` (+ `DKG_Rules_Ref_Demo_v1.ttl`, `DKG_SHACL_Ref_Demo_v1.ttl`), les configs de terrain épinglent dessus (zéro changement sémantique, pinning sur l'existant) ; la resynchronisation DemoRef↔Socle devient une **promotion arbitrée à part** (candidat P11B), jamais une copie silencieuse |
| A-4 | **`DKG_MITM_Test_Alignment.ttl`** (zone vivante AMBER, nom trompeur) | **Verdict grep 23/12 (révise la lecture initiale)** : le fichier est un **artefact intermédiaire du pipeline P5** — écrit par `mitm_agent.py` (l.226, `save_and_document` des alignements calculés), relu par `skos_consolidator.py` (l.156-165) ; **aucun test ne le référence**. C'est un produit calculé persisté entre deux étapes : régénéré à chaque rejeu, donc **pas épinglable, pas une référence du Coffre**. Destination : `Workset/TLP_AMBER_TBox/DKG_SKOS_MITM_Alignment.ttl` (+ .md) ; `MITM_ALIGNMENT_DEMO_PATH` recâblé sur le workset. Si un besoin d'étalonnage des tests émerge, ce sera une **fixture de test à part**, pas ce fichier |
| A-5 | **Aiguillage mode → fichiers** : if/elif dans `_load_abox_by_mode` vs **manifeste déclaratif** (pack §3.0.septies) | **GO opérateur 23/12** : manifeste JSON validé Pydantic dans `Configuration_init_terrains/` — un terrain = une liste ordonnée de fichiers épinglés, ajout d'un terrain = données sans code. C'est le cœur du pinning |
| A-6 | **`synthetic_qualification.ttl`** (zone AMBER) et **`eol_fonds_recette.ttl`** (racine Phase8) : fonds de recette, pas de l'ontologie de référence | **Verdict final 23/12 (lecture du test sur pièces)** : `synthetic_qualification.ttl` = échafaudage de construction P1, rôle qualifiant mort — son unique usage restant est l'assertion existence+parsabilité dans le test `GOU_2` ; les qualifications sémantiques tournent sur la TBox/SHACL Master réelles, les TBox postérieures sont qualifiées par leur propre SHACL et les terrains réels. **Recommandation : abrogation** (retrait de la liste du test `GOU_2`, suppression du fichier, trace `arbitrages.json`). `eol_fonds_recette.ttl` = jeu EOL de recette TLP:CLEAR, faits publics, consommé par `eol_engine` + tests EOL, jamais le runtime ni le Master → `DKG_ABox-Ext_EOL_Recette_v1.ttl` (Coffre/Graph/TLP_CLEAR_ABox_Ext, épinglé pour la recette) |

## 1. Structure cible (doctrine v2, 4 zones)

```
02-Donnees/
  Source_Gene_Graph/          matière première des générateurs TTL (ex Input_Phases Phase2/3/4/6/7)
  Coffre/
    Graph/
      TLP_AMBER_TBox/         ontologie de référence (pseudo-terrain Ref) : TBox, RBox/Rules, SHACL, SKOS
      TLP_RED_ABox_Int/       ABox internes : terrains fonc_01/02/03 + Master ABox
      TLP_CLEAR_ABox_Ext/     ABox externes : CTI, CTI-U, EOL, compliance
      TLP_GREEN_Com_Interne/  communications internes de la passerelle (produits runtime, A-2)
    Non_Graph/                catalogues et registres (ex Registres/)
  Configuration_init_terrains/  configs de terrain épinglant fichier + version (JSON Pydantic)
  Workset/                    dynamique, gitignoré, initialisé sur une config, 3 mêmes sous-rép. TLP
```

Inchangés : `.private/` (racine, TLP:RED, non versionné) ; registres de `01-Principes_Spécifications/` (pas concernés) ; `06-Archives/` pour les fossiles.

## 2. Mapping fichiers (proposition, canon `DKG_<Structure>_[<Terrain>]_<Complément>[_vN].ttl`)

### Coffre/Graph/TLP_AMBER_TBox (pseudo-terrain Ref)
| Actuel | Cible proposée |
|---|---|
| `Master_Transversal/TLP_AMBER_Socle_TBox/DKG_TBox_Master.ttl` (+ .json/.md) | `DKG_TBox_Ref_Socle.ttl` (+ .json/.md) |
| `.../DKG_SHACL_Master.ttl` | `DKG_SHACL_Ref_Socle.ttl` |
| `.../DKG_SKOS_Master.ttl` (+ .md) | `DKG_SKOS_Ref_Socle.ttl` (+ .md) |
| `.../DKG_MITM_Test_Alignment.ttl` (+ .md) | `Workset/TLP_AMBER_TBox/DKG_SKOS_MITM_Alignment.ttl` (+ .md) — A-4 : artefact intermédiaire P5, produit runtime |
| `.../synthetic_qualification.ttl` | **abrogation recommandée (vérifié sur pièces 23/12)** : retiré de la liste d'artefacts du test `EXG-FWK-P1-GOU_2`, fichier supprimé (trace = historique Git + `arbitrages.json`) — son seul usage restant est existence+parsabilité, aucune qualification sémantique ne l'utilise, les TBox postérieures (exposition P10) sont qualifiées par leur propre SHACL et les terrains réels |
| `Input_Phases/Phase10/seed/TLP_AMBER_Socle_TBox/DKG_TBox_Exposition.ttl` | `DKG_TBox_Ref_Exposition_v1.ttl` (promotion GO du 22/12) |
| `.../DKG_SHACL_Exposition.ttl` | `DKG_SHACL_Ref_Exposition_v1.ttl` |
| `Input_Phases/Phase8_Compliance/seed/TLP_AMBER_Socle_TBox/DKG_{TBox,Rules,SHACL}_DemoRef.ttl` | `DKG_{TBox,Rules,SHACL}_Ref_Demo_v1.ttl` (A-3 option b : divergents du Socle, deviennent référence à part entière, épinglés par les configs) |

### Coffre/Graph/TLP_RED_ABox_Int (terrains ABox)
| Actuel | Cible proposée |
|---|---|
| `.../TLP_RED_Instances_ABox/DKG_ABox_Residential.ttl` (+ .md) | `DKG_ABox-Int_fonc_01_Foyer_v1.ttl` (+ .md) |
| `.../DKG_ABox_Master.ttl` (+ .md) | `DKG_ABox-Int_fonc_02_Hote_v1.ttl` (+ .md) |
| `Input_Phases/Phase9_Briques_Coeur/seed/so2_terrain_v0.ttl` | `DKG_ABox-Int_fonc_03_v0.ttl` (INTACT, versionnement additif) |
| `Input_Phases/Phase10/seed/TLP_RED_Instances_ABox/so2_exposition_v1.ttl` | `DKG_ABox-Int_fonc_03_Exposition_v1.ttl` |
| `Input_Phases/Phase8_Compliance/seed/TLP_RED_Instances_ABox/DKG_ABox_{Master,Residential}.ttl` | **suppression** (duplicata des fichiers Master — recouvrement photographie v2 abrogé) |

### Coffre/Graph/TLP_CLEAR_ABox_Ext
| Actuel | Cible proposée |
|---|---|
| `.../TLP_CLEAR_Instances_ABox/DKG_ABox_CTI_External.ttl` (+ .md) | `DKG_ABox-Ext_CTI_v1.ttl` (+ .md) |
| `.../DKG_ABox_CTI_U_External.ttl` (+ .md) | `DKG_ABox-Ext_CTI_U_v1.ttl` (+ .md) |
| `.../DKG_EOL_Source.ttl` | `DKG_ABox-Ext_EOL_v1.ttl` |
| `.../abox_compliance_standards_clear.ttl` | `DKG_ABox-Ext_Compliance_v1.ttl` |
| `Input_Phases/Phase8_Compliance/seed/TLP_CLEAR_Instances_ABox/DKG_ABox_CTI_External.ttl` | **suppression** (duplicata) |

### Fossile et runtime (hors Coffre)
| Actuel | Destination |
|---|---|
| `TLP_RED_Infered_Graph/DKG_ABox_Infered.ttl` (+ .md) | audit A-1 → `06-Archives/` bannière |
| `TLP_GREEN_API_Gateway/{api_gateway_audit.log, execution_results.json}` | A-2 : Workset ou suppression |
| `Input_Phases/Phase8_Compliance/eol_fonds_recette.ttl` | `Coffre/Graph/TLP_CLEAR_ABox_Ext/DKG_ABox-Ext_EOL_Recette_v1.ttl` (A-6) |
| `Registres/external_sources_compliance_registry.json` | `Coffre/Non_Graph/` |

### Source_Gene_Graph (générateurs)
| Actuel | Cible proposée |
|---|---|
| `Input_Phases/Phase3_CTI/{CERT-FR_2024_APT29.txt, external_nvd_capec_feed.json}` | `Source_Gene_Graph/CTI_structuree/` |
| `Input_Phases/Phase4_CTI/bulletin_apt29.txt` | `Source_Gene_Graph/CTI_textuelle/` |
| `Input_Phases/Phase2_ABox/inventory.json` | `Source_Gene_Graph/Scan_poste/` |
| `Input_Phases/Phase6_API_Gateway/sample_query_payloads.json` | `Source_Gene_Graph/Gateway_payloads/` |
| `Input_Phases/Phase7_Residential_Box/{external_sources_catalog.json, external_sources_config.json, input_residential_family_env.json, sample_query_payloads.json}` | `Source_Gene_Graph/Residentiel/` |

⚠️ `sample_query_payloads.json` de Phase6 est **supprimé en local non committé** (vu au status du 23/12) : à arbitrer avec les suppressions Phase10 en attente avant le geste D-6 — jamais de suppression silencieuse.

## 3. Constantes config.py (ancien → nouveau)

| Ancien | Nouveau |
|---|---|
| `dir_data` (`02-Donnees`) | inchangé |
| `dir_master_tbox` / `DIR_MASTER_TBOX` | `dir_coffre_graph / "TLP_AMBER_TBox"` → `DIR_COFFRE_TBOX_AMBER` |
| `dir_master_abox` / `DIR_MASTER_ABOX` | `dir_coffre_graph / "TLP_RED_ABox_Int"` → `DIR_COFFRE_ABOX_INT` |
| `dir_abox_externe` / `DIR_ABOX_EXTERNE` | `dir_coffre_graph / "TLP_CLEAR_ABox_Ext"` → `DIR_COFFRE_ABOX_EXT` |
| `dir_infered_red` / `DIR_INFERED_RED` / `ABOX_INFERED_PATH` | **abrogés** après audit A-1 (retrait de `TLP_RED_READ_GRAPH` — delta de composition attendu au rejeu témoin) |
| `dir_inputs_p3/p4/p6/p7` / `DIR_INPUTS_P*` | `DIR_SOURCE_GENE_GRAPH` (+ sous-rép. par générateur) |
| `dir_inputs_p8/p9/p10`, `dir_seed_p8/p10`, `dir_seed_*`, `SEED_*_PATH` | **abrogés** au profit de `DIR_CONFIGURATION_INIT_TERRAINS` (configs épinglées, A-5) |
| `dir_registres` / `DIR_REGISTRES` | `dir_coffre / "Non_Graph"` → `DIR_COFFRE_NON_GRAPH` |
| `dir_workset_p8` / `DIR_WORKSET_P8` | `DIR_WORKSET` (sous-rép. TLP renommés : `TLP_AMBER_TBox`, `TLP_RED_ABox_Int`, `TLP_CLEAR_ABox_Ext`) |
| `WORKSET_TBOX_PATH`, `WORKSET_RULES_PATH`, `WORKSET_CTI_BUFFER_PATH`, `WORKSET_HITL_AUDIT_LOG_PATH`, `SIMULATION_OUTPUT_DIR` | conservés, recalculés sur `DIR_WORKSET` |
| `EOL_FONDS_RECETTE_PATH`, `ABOX_EXTERNE_EOL_PATH` | recalculés sur nouvelles cibles |
| `TLP_*_READ_GRAPH` | énumérations SSOT mises à jour (nouvelles constantes ; retrait infered selon A-1) |
| `MITM_ALIGNMENT_DEMO_PATH` | `DIR_WORKSET / "TLP_AMBER_TBox" / "DKG_SKOS_MITM_Alignment.ttl"` (A-4 : intermédiaire P5, produit runtime) |

P11 hors D-6 (à poser dans leur seq propre) : `DIR_BENCH_OUTPUT`, `ABAQUE_*_PATH`, `dir_models / gardien_abox`.

## 4. Configurations de terrain épinglées (pinning, A-5)

`Configuration_init_terrains/fonc_01.json`, `fonc_02.json`, `fonc_03.json` — manifeste JSON validé Pydantic, référençant des **symboles SSOT** (jamais de chemins en dur). Schéma proposé :

```json
{
  "terrain": "fonc_03",
  "nature": "fonctionnel",
  "tbox": [{"fichier": "DKG_TBox_Ref_Socle.ttl", "version": "v1"},
           {"fichier": "DKG_TBox_Ref_Exposition_v1.ttl", "version": "v1"}],
  "rules": [{"fichier": "DKG_Rules_Ref_Socle.ttl", "version": "v1"}],
  "shacl": [{"fichier": "DKG_SHACL_Ref_Socle.ttl", "version": "v1"},
            {"fichier": "DKG_SHACL_Ref_Exposition_v1.ttl", "version": "v1"}],
  "abox":  [{"fichier": "DKG_ABox-Int_fonc_03_v0.ttl", "version": "v0"},
            {"fichier": "DKG_ABox-Int_fonc_03_Exposition_v1.ttl", "version": "v1"}],
  "contrat": "conformite_shacl_selection"
}
```

`fonc_01` : TBox/SHACL Socle + ABox `fonc_01_Foyer_v1`. `fonc_02` : Socle + `fonc_02_Hote_v1`. `fonc_03` : Socle + Exposition + les deux ABox v0/v1 (union en mémoire, ordre préservé). **Contrat de terrain** : conformité SHACL de la sélection validée au montage du workset, fail-fast (`EXG-FWK-P11-REF_1`). Terrain scanné = pseudo-terrain `Ref` (`.private`, hors manifeste). Famille `Int` : réservée, aucune config en D-6.

## 5. Le geste (séquence opérateur)

**Correspondance séquence ↔ briques (actée 23/12)** : Seq0 de P11 = la **brique technique « D-6 »** (ID de dette conservé pour la traçabilité ; étape bornée avec spec `SPC-FWK-P11-GardABox` + recette `EXG-FWK-P11-REF_1` `auto`, règle P9 « 1 brique = 1 étape bornée »), **embarquant `BRIQUE_5S_2`** (volet documentaire, livrable du même commit). `BRIQUE_5S_1` a été posée hors Seq0 (commit `24a2112`) car indépendante des chemins. Les Seq suivantes (Gardien ABox v0, simulateur+abaque, benchmark+GO/NO-GO, Gardien v1, amorçage CI) sont chacune une brique de la même grille.

1. **Arbitrages §0 tranchés un par un** (tracer dans `arbitrages.json`) ;
2. Audit A-1 (consommateurs du fossile) et diff A-3 (DemoRef vs Master) — commandes §6 ;
3. Script de migration ou gestes `git mv` un à un (mapping §2) — un seul commit D-6 ;
4. `config.py` réécrit (mapping §3) + consommateurs mis à jour + manifestes posés (§4) ;
5. Rejeu témoin : `pytest -q` (plancher 172 attendu), dry-run registre idempotent (v2.36, 0/0/0), rejeu `/audit` mode fonc_01/02/03 + delta constaté sur la composition RED (A-1) ;
6. **BRIQUE_5S_2 dans le même commit** : README racine quickstart (l.~104/114 : `02-Donnees/Input_Phases/` → nouvelle structure), README 02-Donnees réécrit doctrine v2 (abroge Master/Seed/Workset + TO_seeds rév. 2), ARCHITECTURE §3 (Les données) + TSV §7 (ligne `DATA PYRAMID` réécrite : Source_Gene_Graph → Coffre épinglé → Workset), stamp « canonique » incrémenté — règle n°4 des Règles transverses : le TSV enseigne la doctrine du commit ;
7. Greps de sûreté (§6) puis commit : `D-6 — remise en sens des répertoires 02-Donnees (doctrine v2, pinning) + BRIQUE_5S_2`.

## 6. Commandes d'audit et de sûreté (à jouer sur ton poste)

```bash
# Consommateurs du fossile A-1 (attendu : TLP_RED_READ_GRAPH + lecteurs éventuels)
grep -rn "ABOX_INFERED_PATH\|DIR_INFERED_RED\|ABox_Infered\|Infered_Graph" --include="*.py" 03-Application/ 04-Scripts/

# Diff A-3 : DemoRef vs Master AMBER
diff <(grep -v '^#' 02-Donnees/Input_Phases/Phase8_Compliance/seed/TLP_AMBER_Socle_TBox/DKG_TBox_DemoRef.ttl) \
     <(grep -v '^#' 02-Donnees/Master_Transversal/TLP_AMBER_Socle_TBox/DKG_TBox_Master.ttl) | head -50

# Consommateurs des constantes abrogées (à zero au commit)
grep -rn "DIR_SEED_\|SEED_.*_PATH\|DIR_INPUTS_P[2-9]\|DIR_INPUTS_P10\|Workset_P8\|DIR_MASTER_\|DIR_ABOX_EXTERNE\|DIR_REGISTRES" --include="*.py" 03-Application/ 04-Scripts/

# Anciens chemins (à zéro au commit, documentation comprise sauf 06-Archives)
grep -rn "Master_Transversal\|Input_Phases\|Workset_P8\|TLP_RED_Infered_Graph" --include="*.py" --include="*.md" . | grep -v 06-Archives | grep -v brique_5s.md
```

## 7. Journal de préparation

- **2026-12-23** : inventaire exhaustif relevé (30 fichiers + 8 répertoires Input_Phases, 5 zones Master_Transversal, config.py 17643 octets, 35 propriétés de chemins). Incohérence du cadrage §5 corrigée (constantes D-6 alignées doctrine v2). 6 points d'arbitrage posés (A-1 à A-6). Mapping et manifestes proposés, en attente des arbitrages opérateur.
- **2026-12-23 (audits A-1/A-3 joués par l'opérateur)** : A-1 = persistance vivante, pas fossile mort (`reasoning_engine.py` écrit le delta à chaque rejeu) → Seq0 code l'abrogation (in-memory, retrait de `TLP_RED_READ_GRAPH`, `test_phase5_inference.py` adapté) ; vérif `wc -c` du `.ttl` pour prédire le delta du rejeu témoin. A-3 = DemoRef divergent (ontologie propre, classes et propriétés absentes du Master) → option (b) actée en recommandation : `Ref_Demo_v1` épinglé, resynchronisation = promotion à part. **Compléments consommateurs relevés dans les greps** (au-delà de la liste initiale) : `core/confrontation.py` (`DIR_SEED_CTI_CLEAR`, `SEED_ABOX_{FOYER,HOTE}_PATH`, `SEED_CTI_CLEAR_PATH`), `core/cti_intake.py` (`SEED_CTI_CLEAR_PATH`), `core/hitm_gateway.py` (copie `SEED_TBOX_DEMO_PATH` → `WORKSET_TBOX_PATH` à recâbler sur le manifeste), `core/frugality_metrics.py` (attributs dynamiques), `conftest.py`, `Test/test_dette_gouvernance.py` (chemin `eol_fonds_recette` en dur l.324), `phases/Phase2/3/4` (générateurs et exporteurs). **Tolérance grep élargie** : les docs de phases closes (`00-Projet/phases/Phase1..10/`), REX, TradeOff et specs historiques décrivent l'état de leur époque — on ne réécrit pas l'histoire, on corrige seulement les documents vivants (README racine, README 02-Donnees, ARCHITECTURE, TUTO pense-bête, Index_fichiers, Templates, vue_recette_backend). À trancher avec l'opérateur.
- **2026-12-23 (arbitrages A-2/A-4/A-5/A-6 actés par l'opérateur ; A-1 vérifié)** : `DKG_ABox_Infered.ttl` = 1 octet (vide) → delta du rejeu témoin nul, A-1 purement mécanique. A-2 : 4ᵉ zone `TLP_GREEN_Com_Interne/` dans Graph (produits runtime, nom portant le sens com interne). A-4 : distinction clarifiée corpus d'étalonnage (persisté, renommé `DKG_SKOS_Ref_MITM_Alignment.ttl`) vs alignements calculés (runtime, non persistés). A-5 : GO manifeste déclaratif. A-6 : `synthetic_qualification.ttl` → `DKG_TBox_Ref_Qualification_v1.ttl` (Coffre AMBER, consommateur unique `test_phase1_quality.py`) ; `eol_fonds_recette.ttl` → `DKG_ABox-Ext_EOL_Recette_v1.ttl` (Coffre CLEAR, épinglé recette EOL). Restent en suspens : tolérance grep docs closes (recommandation : ne pas réécrire l'histoire, corriger les vivants uniquement) et gitignorage du GREEN.
- **2026-12-23 (A-4 re-verdict sur grep opérateur)** : `DKG_MITM_Test_Alignment.ttl` = artefact intermédiaire du pipeline P5 (écrit par `mitm_agent.py` l.226, relu par `skos_consolidator.py` l.156-165, aucun test ne le référence — la lecture initiale « corpus d'étalonnage consommé par les tests » était fausse). Destination révisée : Workset AMBER, renommé `DKG_SKOS_MITM_Alignment.ttl`, constante recâblée. Le paramètre du moteur (`mitm_similarity_threshold`) reste en conf, inchangé. En suspens : `synthetic_qualification.ttl` (Coffre AMBER + note « fixture des tests » vs déménagement direct `Test/` — recommandation : Coffre AMBER en D-6, geste `Test/` à part).
- **2026-12-23 (A-6 synthetic_qualification : verdict final)** : lecture de `test_phase1_quality.py` sur pièces — l'échantillon synthétique n'est utilisé par aucune qualification sémantique (fixtures = TBox/SHACL Master réelles) ; seul usage : existence+parsabilité dans le test `EXG-FWK-P1-GOU_2`. Recommandation passée de « Coffre AMBER renommé » à **abrogation** (retrait de la liste du test, suppression, trace arbitrages.json). En attente du GO opérateur.