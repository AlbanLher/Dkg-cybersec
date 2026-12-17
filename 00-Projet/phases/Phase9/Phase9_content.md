# Phase_Content.md — Phase 9 : Briques Cœur SOC_1 (hitm_gateway · EOL · llm_bridge)

> **HISTORIQUE depuis le 2026-12-17 (clôture RETRO_5S)** : ce fichier était la zone vivante de la phase 9 (doctrine du 2026-12-16). Le récit s'est condensé dans SCENARIO (§ Vague en cours), le design a migré en ARCHITECTURE, les EXG restent dans la spec — il n'est plus amendé ; la Synthèse de Clôture (§ 7) fait foi.

**Scope (Roadmap)** : briques cœur développées seules — 1 brique = 1 étape bornée avec spec `SPC-*` + recette. **Aucune intégration applicative dans ce palier.**
Spec : `SPC-FWK-P9-Briques_Coeur_01` (rév. 5, 10 EXG). Statut : 🟢 **PASSED (2026-12-17)** — clôture de scope par arbitrage documenté (§ 7).
Scénario illustrateur : **so2** (PC individuel, serveur SMBv1 — composant EOL).

## 1. État des trois briques

| Brique                   | Contenu                                                                                                                                                             | Statut                                                                                               |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| **BQ1 — hitm_gateway**    | Refactor du contrôle HITL vers `core/hitm_gateway.py` (validation rdflib, audit trail, fusion idempotente), exposition API démo + MCP, re-validation du Golden Path | ✔ ancré — M1 journalisé, `merge`/`reject` rejoués verts sur les routes réelles                       |
| **BQ2 — intégration EOL** | Moteur `core/eol_engine.py` + greffon `audit_engine` + route `/api/phase8/eol/ingest`, recette `test_eol_engine.py` (12 tests)                                      | ✔ **PASSED (2026-11-25)** ; **sas M2 régularisé le 17/12 — Seq2..Seq7 PASSED actés, étape RECETTE_BACKEND close** |
| **BQ3 — llm_bridge**      | Propositionneur moulé (TTL/SPARQL, jamais d'écriture graphe), autodétection ollama/llama.cpp, mode dégradé templates figés                                          | ✔ **socle livré et recetté (17/12, OPT-2)** : LLM_2/LLM_3 PASSED, LLM_1 `prevue` (amendement rév. 5, registre v2.30) — moulage et runtime en P10 |

## 2. L'acquis (à date du 2026-12-17, à revendiquer tel quel)

- **L'intégration EOL est livrée et recettée** : la date d'obsolescence sourcée étoffe la vulnérabilité (CVE + KEV + EOL). La destination de l'ingestion dans l'ABox Externe (zone Master CLEAR) **est le contrat** (`EXG-FWK-P9-EOL_2`, arbitrage 23/11) : le rejeu l'a confirmée en écriture réelle, l'effet a ensuite été restauré depuis git.
- **Le sas hitm_gateway est en service** : la recette backend complète (19 routes curl, vue `vue_recette_backend.md`) est passée **19/19** — l'audit rend son bilan en 0,17 s (borne < 30 s), la sélection CTI reste air-gapped (0 requête réseau).
- **Le câblage du greffon EOL est livré et recetté (Seq6+Seq7, 17/12)** : la route `/audit` lit le volume EOL au SSOT (`ABOX_EXTERNE_EOL_PATH`, absent → chaîne vide, jamais de crash) et le passe au greffon ; terrain `so2` câblé dans `_load_abox_by_mode` (seed SSOT `SEED_ABOX_SO2_PATH`, doctrine TO_seeds). Recette d'acceptation jouée : finding « Windows 7 » étoffé (`eol_date` 2020-01-14, version installée 6.1, successeur Windows 10, sourceNote Microsoft Lifecycle, CVE-2017-0144 confirmée CTI locale) ; témoin foyer conforme (2 findings, aucun champ `eol_*` — greffon inerte hors terrain EOL). **Critère de sortie 7 de la spec jouable en mode réel.** Commit `35da931` (24 fichiers, hooks verts : dry-run registre 0/0/0, plancher 141, vues régénérées).
- **Le chantier 5 (structure des données) est clos** = **Lot A de l'étape 2 du §7 de la spec** : registre des sources au SSOT, route `/sources`, config nettoyée (e4b37bf, 5b907b7, e89a438).
- **Plancher NonReg tenu : 141 tests verts** (rejoué le 17/12 à Seq6 et au commit).
- **Spéc rév. 4 posée + registre v2.29** (118 EXG, zéro doublon) ; grammaire de positionnement `V-P-BQ-Seq` ancrée à ARCHITECTURE § 3.
- **Fenêtre BQ3 close (17/12, commit `b6d0d7e`)** : socle `core/llm_bridge.py` (OPT-2 : autodétection LLM_2 boucle locale, templates figés LLM_3 `tpl_durcissement`/`tpl_filtrage`, `recommend()` → degrade/run null/régime HITL, propose-only), 5 tests `test_phase9_llm_bridge.py`, route `GET /api/phase8/recommend`, spec **rév. 5** (LLM_1 `auto→prevue`), ARCHITECTURE retouché (§ 6/§ 7/§ 8, diagramme, roadmap). **Plancher 146 passed** ; registre **v2.30** (dry-run 0/0/1 au bump, 0/0/0 au commit — preuve formelle critère de sortie).
- **Acte INTEGRATION rejoué et PASS acté (17/12 soir)** : le fil directeur étape 1 de bout en bout en un run — `POST /audit` mode `so2` → finding « Windows 7 — SMBv1 RCE (EternalBlue, MS17-010) (Local-CVE-2017-0144) » étoffé (`eol_date` 2020-01-14) + finding SMB témoin nu ; `GET /recommend?finding=Windows%207` → `mode degrade`, `tpl_durcissement`, `run null`, `regime HITL`. Les trois briques enchaînées : le graphe dit (BQ2), la passerelle garantit (BQ1), le propositionneur propose (BQ3 socle), l'humain décide.

## 3. Le carnet de reprise — reste à régulariser

1. **Sas M2 (GTW_2, EOL_1, EOL_3, contrôle d'erreur) : RECETTE JOUÉE et ACTÉE le 17/12** — verdicts Seq2..Seq7 **PASSED actés** (voir § 3.bis) ; étape RECETTE_BACKEND (étape 4 du V) **close**, témoin foyer conforme validé par l'utilisateur.
2. **FRG_1 : SOLDÉ (arbitré 17/12)** — le témoignage NonReg `test_frg1_cumul_idempotent_double_ingestion` suffit (pas de rejeu interrompu/repris) ; confirmé in vivo au rejeu témoin de clôture (delta idempotent : +1 SMBv1 au premier appel, +0 ensuite, 54 triplets stables — comportement Seq2 rejoué à l'identique).
3. **Recette sur fonds, pas sur le vivant** : ✅ fait le 17/12 (Seq2 : ingestion depuis `eol_fonds_recette.ttl`, volume Master restauré par git, fonds intact RES_1). *Écart domiciliation tracé* : le fonds reste en `02-Donnees/Input_Phases/Phase8_Compliance/` (option A actée 17/12 — SSOT `EOL_FONDS_RECETTE_PATH` déjà aligné, actif partagé P8/P9/P10).
4. **Arbitrage BQ3 : TRANCHÉ OPT-2 le 16/12, EXÉCUTÉ le 17/12** (arbitrages.json, revue `REVUE_ARCHI-P9-BQ3`) — socle en P9, moulage LLM_1 en P10, fenêtre unique : spec rév. 5 + registre v2.30 (LLM_1 modifiée, `auto→prevue`). **Fenêtre close (commit `b6d0d7e`).**
5. **Seed terrain so2 v0** : arbitré option a (17/12) — livré, **câblé et recetté** (Seq6 PASSED) : `02-Donnees/Input_Phases/Phase9_Briques_Coeur/seed/so2_terrain_v0.ttl` : OS explicité en `SoftwareComponent` (Windows 7 / 6.1 = match fonds), SMBv1 reste Service (raccord = P10 ABL_1/EOL_4).
6. **Câblage du greffon EOL dans la route audit** : écart repéré le 17/12, arbitré « trancher maintenant » — **livré et recetté** (Seq7 PASSED, commit `35da931`) : `/audit` passe `eol=eol_content` au greffon, lecture SSOT pure.
7. **Frontière P9/P10 : ÉCRITE — voir § 3.7 ci-après.**
8. **Dette tracée** : résidus lexique « Brique C2 » (docstring `eol_engine.py`, en-tête `test_eol_engine.py`, commentaire `config.py` l.255 → BQ2) ; namespace `dkg-eol` bindé dans le moteur, pas au SSOT (recommandation : laisser, trace, consolidation Lot D) ; 5 fichiers de test non mappés `FILE_DOMAIN_MAPPING` (conftest) ; **`EXG-CONF_1` citée dans `local_volumes.py` mais absente du registre** (anomalie du hook modules_registry, préexistante à Seq6 — à arbitrer : porter au registre ou retirer la citation) ; sort du fichier `tutos-par-étape…` à la racine du coffre à arbitrer.

## 3.bis Recette du sas M2 — journal des séquences (`V4-P9-BQ2`, RECETTE_BACKEND, 2026-12-17)

> Rappel d'articulation : la recette du sas M2 est un travail de l'**étape 4 du V de la phase** (RECETTE_BACKEND), objet = régularisation de la **brique BQ2** livrée PASSED le 25/11. « M2 » = régime d'écriture des sources externes (M1 opérateur / **M2 sources** / HITL), pas une étape. Le régime se dit en prose, le positionnement en `V4-P9-BQ2-SeqN`.

| Séquence | Contenu | Preuve | Verdict acté |
|---|---|---|---|
| **Pré-M2** (a/b/c) | git status ; présence du fonds de recette ; plancher NonReg | fonds présent + SSOT `EOL_FONDS_RECETTE_PATH` ; `python -m pytest -q` → **141 passed** | ✔ |
| **Seq2** — GTW_2, régime M2 traversé | ingestion EOL par l'unique voie `POST /api/phase8/eol/ingest` | air-gapped (remote 0 / téléchargé 0, stand-by sur fonds) ; ratios distant/local/RAM ; delta idempotent (1er appel +1 = SMBv1 manquant, 2e/3e +0, 54 triplets stables) ; destination ABox Externe TLP:CLEAR ; trace `EOL_INGEST regime='M2'` au journal du sas ; `git restore` retour à l'état | **PASSED** (acté 17/12) |
| **Seq3** — EOL_1, moteur source | lecture du module livré | docstring `MOTEUR` EXG tracées ; stand-by lu au registre, repli offline-first ; ingestion par delta **SPARQL** (jamais regex sur les données) ; source tracée `providedBy dkg-eol:eol_source` ; NonReg 12 tests (dont fonds intact, corrompu sans crash) ; loi de séparation (fastapi/api/phases bannis) | **PASSED** (acté 17/12) |
| **Seq4** — EOL_3, finding étoffé | triptyque CVE+KEV+EOL | **Preuve NonReg** (sandbox : `eol_date` 2021-04-01 + `eol_source_note` qui voyage + finding enrichi + témoin non-EOL inchangé) + SPARQL Seq2 (`sourceNote` sur les 6 records). **Rejeu live borné** : le parc foyer ne porte aucun `SoftwareComponent` EOL (OS = chaîne) ; SMBv1 = Service — le raccord SMBv1→EOL est exactement P10 (ABL_1/EOL_4), trace au § 3.7 | **PASSED** (acté 17/12, bornage P10 tracé) |
| **Seq5** — contrôle d'erreur, écriture hors régime | refus sonore + traçabilité | delta invalide au sas → **422** (×2) ; refus tracé au journal du sas (`REJECT(unparsable)`, sha256 du delta) | **PASSED** (acté 17/12) |
| **Seq6 (DEV_DATA)** — seed terrain so2 v0 + câblage du mode | seed option a posé ; `config.py` (`dir_inputs_p9`, `seed_abox_so2_path`, export `SEED_ABOX_SO2_PATH`) ; `local_volumes.py` (mode `so2`, traitement CTI hérité) | NonReg 141 avant/après ; `POST /audit mode so2` → finding « Windows 7 — SMBv1 RCE (EternalBlue, MS17-010) (Local-CVE-2017-0144) » étoffé : `eol_date` 2020-01-14, version installée 6.1, successeur Windows 10, sourceNote « Support étendu terminé — Microsoft Lifecycle (fait public) », CVSS 8.1 confirmé CTI ; 2e finding SMBv1 enrichi par le fonds **sans** raccord ABL_1/EOL_4 (borne P10 respectée) | **PASSED** (acté 17/12) |
| **Seq7 (DEV_DATA)** — câblage du greffon EOL dans `/audit` | arbitré « trancher maintenant » ; patch minimal `routes_phase8.py` : lecture `ABOX_EXTERNE_EOL_PATH` (absent → chaîne vide) puis `_generate_risk_analysis(..., eol=eol_content)` ; docstrings lexique BQ2 | NonReg 141 avant/après ; témoin foyer **rejoué et conforme** (2 findings, aucun champ `eol_*`) ; commit `35da931` hooks verts (dry-run 0/0/0, plancher 141, vues régénérées) | **PASSED** (acté 17/12) |

**Clôture d'étape** : séquences 2..7 PASSED + témoin foyer validé par l'utilisateur → étape RECETTE_BACKEND (étape 4 du V) **close** pour V4-P9-BQ2. Prochaines étapes du V : INTEGRATION (acte de phase uniquement), puis RETRO_5S pour clore la phase.

## 3.7 Frontière P9 / P10 — pourquoi l'intégration EOL s'arrête là où elle s'arrête

> Positionnement : frontière de phase tracée à V4-P9-BQ2 (RECETTE_BACKEND) le 17/12, après validation du terrain so2 et vérification au corpus (grep 17/12 : spec P8 l. 374/393/414, TBox Master l. 156, SCENARIO AA2/AB3/AB7/CTXT1-3). Elle engage P10 (`SPC-FWK-P10-EOL`) et la fenêtre BQ3 (moulage LLM_1, amendement rév. 5).

### D'où vient la notion de service (vérifié au corpus, pas décrété)

**Dans le modèle, il n'existe pas d'objet Service** : `dkg:exposesService` est une `owl:DatatypeProperty` (TBox Master l. 156) — un littéral textuel porté par l'Asset (« SMB (Port 445, SMBv1) »), posé via Delta HITL (`EXG-MET-P8-DEM_3`, spec P8 l. 393/414).

**La notion de service, elle, vient du SCENARIO, par l'angle exposition/exploitabilité** :
- **AB7 (assistance firewall)** : « un CVE critique sur un service isolé par un firewall strict n'appelle pas la même urgence que le même CVE exposé sur le WAN » — le contrat **présence ≠ exploitabilité** ; les règles de filtrage s'appliquent au service ;
- **AB3 (what-if)** : « si j'expose ce service sur cette zone, quels findings/expositions en résultent ? » ;
- **CTXT1/CTXT2/CTXT3** : les contextes d'exposition (exposé / filtré / legacy non maintenu) se définissent sur un service.

**Et le SCENARIO qualifie déjà ces littéraux d'« implicites »** (AA2, Gardien ABox) : « un littéral textuel qui désigne un service, un composant mentionné sans être rattaché » — leur formalisation (delta avec preuve et confiance, boucle HITL, vocabulaire TBox uniquement) est un rôle **déjà mandaté**.

### Ce que l'EOL exige — et ce qu'il n'exige pas

La fin de vie vit sur le **composant logiciel** (TBox de référence : `SoftwareComponent` — componentId, version, releaseDate, eolDate, supportStatus, eolSource). La propagation EOL est un chemin de graphe :

**record EOL (fonds, ABox Externe) ──▶ SoftwareComponent (label + version) ──▶ Actif**

**Aucun maillon Service n'y est requis** — preuve à l'appui : le finding « Windows 7 » du terrain so2 est étoffé complet sans traverser aucun service. Le greffon P9 répond donc au triptyque CVE/KEV/EOL :

1. **Cas nominal** : le logiciel est modélisé en composant (so2 : « Windows 7 / 6.1 » matche le record du fonds) → jointure par chemin de graphe, finding étoffé complet ;
2. **Cas fragile** : le **littéral** `exposesService` contient un nom qui coïncide avec le productName d'un record (SMBv1) → enrichissement par **match de chaîne de caractères**, pas un raisonnement. Le cas manquant du parc réel — un service exposé sans composant modélisé derrière — ne peut être couvert que par ce match littéral.

### La modélisation d'exposition : le chaînon de l'exploitabilité (affecté à P10)

**Ce que le SCENARIO exige et que P9 ne porte pas** : l'exploitabilité (AB7). Dire « ce service tourne sur un logiciel en fin de vie ET il est atteignable depuis le WAN » exige de sortir de l'implicite : formaliser le littéral (AA2) — l'entité exposée et le composant qui la fournit — pour que la même jointure serve l'EOL, le CTI (le composant porte les CVE par `skos:exactMatch`) et les règles de filtrage (questions ouvertes du § 5).

**Pourquoi c'est une fenêtre P10 entière, pas un patch P9** :
1. **Décision de modèle** (formaliser un AA2 implicite = nouvel axiome TBox, pas du code) ;
2. **Instanciation parc** : les composants fournisseurs doivent exister dans les ABox (saisie M1, questions du § 5 : filtrage, durcissement, granularité benchmark) ;
3. **Le moulage LLM_1 en dépend** : le mécanisme de recommandation existe déjà (flux d'enrichissement TBox — agent gardien ; socle llm_bridge — LLM_2 autodétection, LLM_3 templates figés), mais il ne peut consommer une modélisation qui n'existe pas encore. D'où l'arbitrage OPT-2 : socle en P9, moulage en P10 (amendement rév. 5, recette `auto`→`prevue`).

### Le contrat d'interface P9 → P10

| P9 livre (acquis, ne pas rejouer) | P10 ajoute (attendu) |
|---|---|
| Les findings EOL au format `eol_*` (champs figés par la spec rév. 4) | La formalisation des implicites d'exposition (rôle AA2 : littéral service → entité reliée au composant fournisseur) — ABL_1 / EOL_4 |
| Le fonds EOL dans l'ABox Externe (6 records, SSOT, enrichi par ingestion M2) | La jointure exploitabilité (findings × exposition × filtrage, AB7/CTXT1-3) |
| Le moteur de matching + le greffon câblé dans `/audit` (Seq7) | Le moulage LLM_1 (recommandation générée, rév. 5, recette `prevue`) |

P10 **consomme** les findings EOL de P9 ; il ne rejoue pas BQ2.

### Garde-fous (pourquoi écrire cette frontière est critique)

- **Pas de réparation à chaud** : les parcs foyer et so2 sont conformes à l'état P9 du modèle ; instancier un composant SMBv1 « pour faire matcher » dans le corpus vivant de P9 abrogerait OPT-2, désynchroniserait spec rév. 5 / registre v2.30, et masquerait un problème de modèle derrière une fausse réussite de recette.
- Le seed so2 reste **figé** (TLP:RED, doctrine TO_seeds) : aucune retouche pour « faire matcher » davantage.
- Un parc P9 qui gagnerait un `SoftwareComponent` EOL hors passage formel en P10 : **écart à tracer, pas à corriger**.

### Témoins observables de la frontière (à rejouer tels quels)

- `POST /audit` mode `so2` → 2 findings : « Windows 7 » étoffé (chemin de graphe composant) + « SMBv1 » enrichi par match de littéral, **sans** chemin de graphe.
- `POST /audit` mode `foyer` → 2 findings, aucun champ `eol_*` (aucun composant EOL, aucune correspondance de littéral).

## 4. Critères de sortie P9 (actés à la clôture, 2026-12-17)

- [x] Les 10 EXG de `SPC-FWK-P9-Briques_Coeur_01` **rév. 5** recettées (1 brique = 1 étape bornée) — LLM_1 `prevue` par amendement, les 9 autres `auto`/recettées.
- [x] Sas M2 recetté (GTW_2, EOL_1, EOL_3, contrôle d'erreur, Seq2..Seq5) — **verdicts PASSED actés 17/12**.
- [x] **Seq6 (terrain so2) et Seq7 (câblage /audit) recettés — PASSED actés 17/12, commit `35da931`.**
- [x] FRG_1 recetté — témoignage NonReg suffisant (arbitré 17/12), confirmé in vivo au rejeu témoin de clôture.
- [x] Recette BQ2 rejouée sur fonds `eol_fonds_recette.ttl` — fait le 17/12 (Seq2).
- [x] Arbitrage BQ3 documenté — tranché OPT-2 le 16/12, **exécuté et close le 17/12** (commit `b6d0d7e`).
- [x] **Plancher NonReg maintenu : 146 passed** (rejeté au commit `b6d0d7e`), route audit revalidée en live (rejeus so2 + foyer du 17/12).
- [x] Registre des sources sans doublon au SSOT — **v2.30 confirmée formellement** (dry-run 0/0/0 au commit `b6d0d7e`, 118 EXG, zéro doublon).
- [x] Fil directeur étape 1 lisible dans le SCENARIO (niveau haut) **et jouable en mode réel** : seed so2 (Seq6) + câblage (Seq7) livrés et recettés ; **acte INTEGRATION rejoué et PASS acté 17/12**.
- [x] **Frontière P9/P10 écrite noir sur blanc** (§ 3.7).

## 5. Pré-requis de modélisation (questions ouvertes, à clore au cadrage P10)

- Règles de filtrage (zone, service, port, direction) dans l'ABox Interne — saisie M1 structurée.
- Posture de durcissement (profil, services actifs, contrôles benchmark retenus) dans l'ABox Interne.
- Granularité frugale des contrôles benchmark (sous-ensemble, pas le check complet).
- **Statut des liens implicites et vigilance du moteur** (ouvert 17/12, suite au cas SMBv1 — § 3.7) : les enrichissements reposant sur une correspondance de littéral (lien implicite par propriété, ex. `exposesService` « SMBv1 » vs record du fonds) doivent-ils porter un statut visible dans le finding, et déclencher une recommandation d'évolution du graphe (TBox/parc) par l'assistant — généralisation du rôle AA2 (le gardien détecte aujourd'hui les implicites des saisies ; il s'agit d'étendre la vigilance aux implicites **du raisonnement du moteur lui-même**) ? Greps de preuve à jouer au cadrage : où les liens implicites sont-ils typés dans les superpositions d'analyse actuelles, sous quel vocabulaire.
- **Le modèle comme source de connaissance métier cyber** (ouvert 17/12) : le moulage LLM_1 n'est pas qu'un formateur de phrases (NLP) — sur une TBox riche, l'assistant recommande l'évolution du modèle (nouveaux nœuds/propriétés, formalisation des implicites), l'humain restant garant de la TBox (HITL, audit trail nourrissant le détecteur v1). Frontière à préciser au cadrage P10 : ce qui relève du savoir métier porté par le modèle vs de la décision opérateur.

*(Ces questions appartiennent à P10 par leurs réponses, mais leur existence conditionne le moulage LLM_1 (arbitrage OPT-2) : tant qu'elles sont ouvertes, le mode dégradé templates figés est le régime de croisière de la recommandation.)*

## 6. Journal de travail

- **2026-11-17** : cadrage P9 (10 EXG, rév. 3) — loi 1 brique = 1 étape bornée.
- **2026-11-25** : BQ2 PASSED (11 tests), contrat findings figé ; ouverture vague EOL P10 (spec `SPC-FWK-P10-EOL_01` posée, commit a8b877d).
- **2026-12-09 → 16** : chantier 5 clos (G1/G1-bis/G1-ter : e4b37bf, 5b907b7, e89a438) — registre sources SSOT, purge fossiles, Snapshots démontés ; recette backend rejouée 19/19 ; écart 1 requalifié après lecture de la spec P9 (destination Master = contrat).
- **2026-12-16** : reprise P9 acceptée — revendication du Lot A actée ; zone de travail vivante (doctrine relogement). Spec rév. 4 posée (alignement routes, statuts réels, critères de sortie) + registre v2.29. Revue d'architecture BQ3 → **arbitrage OPT-2** « socle P9, moulage P10 » (arbitrages.json).
- **2026-12-17 (matin)** : grammaire `V-P-BQ-Seq` + les 6 étapes du V ancrées (ARCHITECTURE § 3, protocole). Pré-M2 vert (141 passed). Recette du sas M2 jouée (Seq2..Seq5, verdicts PASSED proposés) ; diagnostic Seq4 = frontière P10 (ABL_1/EOL_4), pas un échec ; seed so2 v0 livré (option a) ; écart câblage greffon EOL dans la route audit repéré (Seq7 à arbitrer). Registre v2.30 réservé à la fenêtre BQ3.
- **2026-12-17 (soir)** : Seq7 arbitré « trancher maintenant » → patch `routes_phase8.py` livré et posé ; Seq6 livré (config.py `@property` + `local_volumes.py` mode so2). **Recettes Seq6 et Seq7 jouées puis PASSED actés par l'utilisateur** ; témoin foyer rejeté et validé. Frontière P9/P10 écrite (§ 3.7, réécrite en narratif fonctionnel : modélisation d'exposition, homonymie vs chemin de graphe). Commit **`35da931`** poussé (hooks verts : dry-run 0/0/0, plancher 141, vues régénérées). **Étape RECETTE_BACKEND (étape 4 du V) close pour V4-P9-BQ2.** Restent à la clôture P9 : FRG_1 (arbitrage), fenêtre BQ3 (socle llm_bridge + spec rév. 5 + registre v2.30), INTEGRATION puis RETRO_5S. Dette nouvelle tracée : `EXG-CONF_1` absente du registre (hook modules_registry). Cohérence du lexique « modélisation d'exposition » à vérifier dans spec P10 / REVUE_ARCHI / TRACE à la fenêtre BQ3.
- **2026-12-17 (clôture — RETRO_5S)** : fenêtre BQ3 close (commit `b6d0d7e`, plancher 146, registre v2.30, dry-run 0/0/0) ; acte INTEGRATION rejoué et **PASS acté** (audit so2 → Windows 7 étoffé 2020-01-14 + témoin SMB nu → recommend degrade/tpl_durcissement/run null/HITL) ; FRG_1 soldé par témoignage NonReg. **Rejeu témoin zone Master** (`TLP_CLEAR_CTI_External/DKG_EOL_Source.ttl`, porte M1) : delta **accepté par arbitrage** — +record SMBv1 (fonds 6 records vs vivant 5, comportement Seq2 rejoué à l'identique), volume commité à 6 records/54 triplets, réconciliant le vivant avec le témoin observable § 3.7 (« SMBv1 enrichi par match de littéral ») et la recette Seq6. Grep de sûreté : zéro re-ID de BNodes, zéro bruit — pas de pollution manuelle. Condensation SCENARIO (§ Vague en cours, couvre l'acte d'intégration — arbitré), ROADMAP P9 → 🟢 PASSED, config.py synchronisé, ce fichier devient **historique** ; Synthèse de Clôture au § 7. Un geste unique de clôture.
- *(compléter à chaque session — c'est la matière du résumé de clôture)*

## 7. Synthèse de Clôture — P9 Briques Cœur SOC_1 (2026-12-17, RETRO_5S)

> Positionnement : `V4-P9-BQ1/BQ2/BQ3-Seq8` (étape RETRO_5S, clôture de phase). Ce résumé fait foi ; le fichier est historique, le design vit en ARCHITECTURE, les contrats dans la spec rév. 5.

### Ce que la phase a livré

Trois briques cœur, chacune à son étape bornée, aucune intégration applicative dans le palier :

- **BQ1 — hitm_gateway** : sas HITL et régimes d'écriture (M1 opérateur / M2 sources externes / HITL), validation rdflib, audit trail, fusion idempotente ; exposition API démo + MCP ; Golden Path revalidé.
- **BQ2 — intégration EOL** : moteur `eol_engine.py` (ingestion SPARQL par delta idempotent, offline-first, source tracée), greffon `audit_engine` (triptyque CVE+KEV+EOL, findings `eol_*` figés), route `/api/phase8/eol/ingest`, terrain de recette `so2` (seed figé TLP:RED, doctrine TO_seeds). Sas M2 régularisé : Seq2..Seq7 PASSED actés.
- **BQ3 — llm_bridge (socle OPT-2)** : propositionneur moulé lecture seule, autodétection LLM_2 (boucle locale), templates figés LLM_3, route `/api/phase8/recommend` (propose-only, mode degrade, régime HITL). Moulage LLM_1 et runtime : P10.

### Les preuves de clôture

| Critère | Preuve |
|---|---|
| NonReg au plancher | **146 passed** (rejeté au commit `b6d0d7e`) |
| Registre exigences | **v2.30**, 118 EXG, zéro doublon ; dry-run 0/0/1 au bump (LLM_1) → 0/0/0 au commit |
| Acte INTEGRATION | **PASS acté 17/12** : audit so2 (Windows 7 étoffé 2020-01-14, témoin SMB nu) → recommend (degrade, tpl_durcissement, run null, HITL) — les trois briques enchaînées |
| Rejeu témoin zone Master | Delta **accepté** : +record SMBv1 (5→6 records, 54 triplets stables), idempotence FRG_1 confirmée in vivo ; grep de sûreté : zéro pollution, zéro bruit BNode |
| Vitrines | ROADMAP P9 → 🟢 PASSED (arbitrage documenté = ce § 7) ; README propagé par inclusion ; config.py synchronisé |

### Dettes re-portées (fenêtres assignées, aucune fermée à ce geste)

| Dette | Fenêtre |
|---|---|
| Lot rouge B2 (8-9 tests) | Fenêtre B2 (phase dédiée) |
| `conftest` FILE_DOMAIN_MAPPING : 6 fichiers de test non mappés | Consolidation conftest |
| `EXG-CONF_1` citée dans `local_volumes.py`, absente du registre (anomalie hook modules_registry) | À arbitrer : porter au registre ou retirer la citation |
| Résidus lexique « Brique C2 » (`eol_engine.py`, en-tête test, `config.py` l.255) | Fenêtre BQ2 |
| Renommage `routes_phase8.py` + préfixe `/api/phase8` | **Candidat P11** (arbitrage main.py vs mcp_server non tranché) |
| Fichier tutos-par-étape à la racine ; domiciliation du pense-bête générique | Sort non arbitré |
| Bind `dkg-eol` au SSOT (moteur, pas config) | Consolidation Lot D |
| `mcp_server` port 8000 en dur + stubs | P11 |

### Ce que P10 hérite

La frontière § 3.7 (commitée) : findings `eol_*` figés, fonds EOL 6 records au SSOT, moteur de matching + greffon câblé. P10 ajoute : formalisation des implicites d'exposition (rôle AA2 — `exposesService` littéral sur Asset, EOL sur SoftwareComponent, SMBv1 = match de littéral), raccord Service/SoftwareComponent (ABL_1/EOL_4), TBox exposition (filtrage, postures, granularité benchmark), jointure exploitabilité (AB7/CTXT1-3), moulage LLM_1 (rév. 5, `prevue`), branchement runtime avec mesure RAM à l'abaque couche 3. Les deux questions ouvertes du § 5 (statut des liens implicites ; le modèle comme source de connaissance métier cyber) se closent au cadrage P10. Cohérence du lexique « modélisation d'exposition » (spec P10 / REVUE_ARCHI / TRACE) à vérifier au cadrage P10.
