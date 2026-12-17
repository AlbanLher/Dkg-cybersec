# Phase_Content.md — Phase 9 : Briques Cœur SOC_1 (hitm_gateway · EOL · llm_bridge)

> ⚠️ **Zone temporaire de travail** (doctrine du 2026-12-16) : ce fichier est la zone vivante de la phase 9. Le SCENARIO n'en porte que le niveau haut (assistances visées, scénario illustrateur) ; les specs portent les contrats. À la clôture P9 : le récit se condense dans SCENARIO (§ Vague en cours), le design migre en ARCHITECTURE, les EXG restent dans la spec — puis ce fichier devient historique.

**Scope (Roadmap)** : briques cœur développées seules — 1 brique = 1 étape bornée avec spec `SPC-*` + recette. **Aucune intégration applicative dans ce palier.**
Spec : `SPC-FWK-P9-Briques_Coeur_01` (rév. 4, 10 EXG ; rév. 5 réservée à la fenêtre BQ3). Statut : 🟡 ACTIVE.
Scénario illustrateur : **so2** (PC individuel, serveur SMBv1 — composant EOL).

## 1. État des trois briques

| Brique                   | Contenu                                                                                                                                                             | Statut                                                                                               |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| **BQ1 — hitm_gateway**    | Refactor du contrôle HITL vers `core/hitm_gateway.py` (validation rdflib, audit trail, fusion idempotente), exposition API démo + MCP, re-validation du Golden Path | ✔ ancré — M1 journalisé, `merge`/`reject` rejoués verts sur les routes réelles                       |
| **BQ2 — intégration EOL** | Moteur `core/eol_engine.py` + greffon `audit_engine` + route `/api/phase8/eol/ingest`, recette `test_eol_engine.py` (12 tests)                                      | ✔ **PASSED (2026-11-25)** ; **régularisation sas M2 jouée le 17/12 — verdicts proposés, à trancher** |
| **BQ3 — llm_bridge**      | Propositionneur moulé (TTL/SPARQL, jamais d'écriture graphe), autodétection ollama/llama.cpp, mode dégradé templates figés                                          | ◻ **arbitré OPT-2 (16/12)** : socle en P9, moulage en P10 — fenêtre unique spec rév. 5 + registre v2.30 |

## 2. L'acquis (à date du 2026-12-17, à revendiquer tel quel)

- **L'intégration EOL est livrée et recettée** : la date d'obsolescence sourcée étoffe la vulnérabilité (CVE + KEV + EOL). La destination de l'ingestion dans l'ABox Externe (zone Master CLEAR) **est le contrat** (`EXG-FWK-P9-EOL_2`, arbitrage 23/11) : le rejeu l'a confirmée en écriture réelle, l'effet a ensuite été restauré depuis git.
- **Le sas hitm_gateway est en service** : la recette backend complète (19 routes curl, vue `vue_recette_backend.md`) est passée **19/19** — l'audit rend son bilan en 0,17 s (borne < 30 s), la sélection CTI reste air-gapped (0 requête réseau).
- **Le chantier 5 (structure des données) est clos** = **Lot A de l'étape 2 du §7 de la spec** : registre des sources au SSOT, route `/sources`, config nettoyée (e4b37bf, 5b907b7, e89a438).
- **Plancher NonReg tenu : 141 tests verts** (rejoué le 17/12, 9,75 s).
- **Spéc rév. 4 posée + registre v2.29** (118 EXG, zéro doublon) ; grammaire de positionnement `V-P-BQ-Seq` ancrée à ARCHITECTURE § 3.

## 3. Le carnet de reprise — reste à régulariser

1. **Sas M2 (GTW_2, EOL_1, EOL_3, contrôle d'erreur) : RECETTE JOUÉE le 17/12** — voir § 3.bis, verdicts à trancher.
2. **FRG_1** : checkpoint de reprise frugale — déjà recetté en NonReg (`test_frg1_cumul_idempotent_double_ingestion` : double ingestion = 0 ajout, volume stable) ; à arbitrer : ce témoignage suffit-il, ou rejeu interrompu/repris sur lot.
3. **Recette sur fonds, pas sur le vivant** : ✅ fait le 17/12 (Seq2 : ingestion depuis `eol_fonds_recette.ttl`, volume Master restauré par git, fonds intact RES_1). *Écart domiciliation tracé* : le fonds reste en `02-Donnees/Input_Phases/Phase8_Compliance/` (option A actée 17/12 — SSOT `EOL_FONDS_RECETTE_PATH` déjà aligné, actif partagé P8/P9/P10).
4. **Arbitrage BQ3 : TRANCHÉ OPT-2 le 16/12** (arbitrages.json, revue `REVUE_ARCHI-P9-BQ3`) — socle en P9, moulage LLM_1 en P10, fenêtre unique : spec rév. 5 + registre v2.30 (attendu : 1 modifiée, LLM_1).
5. **Seed terrain so2 v0** : arbitré option a (17/12) — livré `02-Donnees/Input_Phases/Phase9_Briques_Coeur/seed/so2_terrain_v0.ttl` : OS explicité en `SoftwareComponent` (Windows 7 / 6.1 = match fonds), SMBv1 reste Service (raccord = P10 ABL_1/EOL_4). En attente : câblage du mode + recette d'acceptation.
6. **Câblage du greffon EOL dans la route audit** : écart repéré le 17/12 — `routes_phase8.py` appelle `_generate_risk_analysis(abox, cti)` **sans `eol=`** : l'enrichissement n'est câblé qu'en NonReg. Correction à la source à arbitrer (geste DEV_DATA borné).
7. **Frontière P9/P10 à écrire noir sur blanc** : P10 (FOND_1/ABL_1/EOL_4) consomme le findings EOL de P9 et ne rejoue pas BQ2 ; le raccord SMBv1→record EOL est P10 ; le moulage LLM_1 (TBox exposition) est P10.
8. **Dette tracée** : résidus lexique « Brique C2 » (docstring `eol_engine.py`, en-tête `test_eol_engine.py`, commentaire `config.py` l.255 → BQ2) ; namespace `dkg-eol` bindé dans le moteur, pas au SSOT (recommandation : laisser, trace, consolidation Lot D) ; 5 fichiers de test non mappés `FILE_DOMAIN_MAPPING` (conftest) ; fix ligne 1 de ce fichier (collage déformé — corrigé dans cette version).

## 3.bis Recette du sas M2 — journal des séquences (`V4-P9-BQ2`, RECETTE_BACKEND, 2026-12-17)

> Rappel d'articulation : la recette du sas M2 est un travail de l'**étape 4 du V de la phase** (RECETTE_BACKEND), objet = régularisation de la **brique BQ2** livrée PASSED le 25/11. « M2 » = régime d'écriture des sources externes (M1 opérateur / **M2 sources** / HITL), pas une étape. Le régime se dit en prose, le positionnement en `V4-P9-BQ2-SeqN`.

| Séquence | Contenu | Preuve | Verdict proposé |
|---|---|---|---|
| **Pré-M2** (a/b/c) | git status ; présence du fonds de recette ; plancher NonReg | fonds présent + SSOT `EOL_FONDS_RECETTE_PATH` ; `python -m pytest -q` → **141 passed** | ✔ |
| **Seq2** — GTW_2, régime M2 traversé | ingestion EOL par l'unique voie `POST /api/phase8/eol/ingest` | air-gapped (remote 0 / téléchargé 0, stand-by sur fonds) ; ratios distant/local/RAM ; delta idempotent (1er appel +1 = SMBv1 manquant, 2e/3e +0, 54 triplets stables) ; destination ABox Externe TLP:CLEAR ; trace `EOL_INGEST regime='M2'` au journal du sas ; `git restore` retour à l'état | **PASSED** |
| **Seq3** — EOL_1, moteur source | lecture du module livré | docstring `MOTEUR` EXG tracées ; stand-by lu au registre, repli offline-first ; ingestion par delta **SPARQL** (jamais regex sur les données) ; source tracée `providedBy dkg-eol:eol_source` ; NonReg 12 tests (dont fonds intact, corrompu sans crash) ; loi de séparation (fastapi/api/phases bannis) | **PASSED** |
| **Seq4** — EOL_3, finding étoffé | triptyche CVE+KEV+EOL | **Preuve NonReg** (sandbox : `eol_date` 2021-04-01 + `eol_source_note` qui voyage + finding enrichi + témoin non-EOL inchangé) + SPARQL Seq2 (`sourceNote` sur les 6 records). **Rejeu live borné** : le parc foyer ne porte aucun `SoftwareComponent` EOL (OS = chaîne) ; SMBv1 = Service — le raccord SMBv1→EOL est exactement P10 (ABL_1/EOL_4), trace au § 3.7 | **PASSED** (bornage P10 tracé) |
| **Seq5** — contrôle d'erreur, écriture hors régime | refus sonore + traçabilité | delta invalide au sas → **422** (×2) ; refus tracé au journal du sas (`REJECT(unparsable)`, sha256 du delta) | **PASSED** |

**Séquences suivantes (ouvertes)** :
- **Seq6 (DEV_DATA) — seed terrain so2 v0** : livré (`so2_terrain_v0.ttl`), arbitrage a acté ; recette d'acceptation : audit sur terrain so2 → finding étoffé (composant « Windows 7 », `eol_date` 2020-01-14, sourceNote, CVE-2017-0144) + recommandation dégradée (critère de sortie 7 de la spec).
- **Seq7 (DEV_DATA) — câblage du greffon EOL dans la route audit** : à arbitrer (§ 3.6) ; dépend de `core/local_volumes.py` (dispatch des modes `_load_abox_by_mode`).

## 4. Critères de sortie P9 (à l'acte de clôture)

- [ ] Les 10 EXG de `SPC-FWK-P9-Briques_Coeur_01` rév. 4 recettées (1 brique = 1 étape bornée).
- [x] Sas M2 recetté (GTW_2, EOL_1, EOL_3, contrôle d'erreur) — joué le 17/12, **verdicts Seq2..Seq5 à trancher**.
- [ ] FRG_1 recetté sur lot — point 3.2 (NonReg existant, arbitrage témoignage vs rejeu).
- [x] Recette BQ2 rejouée sur fonds `eol_fonds_recette.ttl` — fait le 17/12 (Seq2).
- [x] Arbitrage BQ3 documenté — tranché OPT-2 le 16/12 (arbitrages.json).
- [ ] Plancher NonReg maintenu (141+ verts), Golden Path re-validé.
- [ ] Registre des sources sans doublon au SSOT.
- [ ] Fil directeur étape 1 lisible dans le SCENARIO (niveau haut) **et jouable en mode réel** : seed so2 (Seq6) + câblage (Seq7) en attente.

## 5. Pré-requis de modélisation (questions ouvertes, à clore au cadrage P10)

- Règles de filtrage (zone, service, port, direction) dans l'ABox Interne — saisie M1 structurée.
- Posture de durcissement (profil, services actifs, contrôles benchmark retenus) dans l'ABox Interne.
- Granularité frugale des contrôles benchmark (sous-ensemble, pas le check complet).

*(Ces questions appartiennent à P10 par leurs réponses, mais leur existence conditionne le moulage LLM_1 (arbitrage OPT-2) : tant qu'elles sont ouvertes, le mode dégradé templates figés est le régime de croisière de la recommandation.)*

## 6. Journal de travail

- **2026-11-17** : cadrage P9 (10 EXG, rév. 3) — loi 1 brique = 1 étape bornée.
- **2026-11-25** : BQ2 PASSED (11 tests), contrat findings figé ; ouverture vague EOL P10 (spec `SPC-FWK-P10-EOL_01` posée, commit a8b877d).
- **2026-12-09 → 16** : chantier 5 clos (G1/G1-bis/G1-ter : e4b37bf, 5b907b7, e89a438) — registre sources SSOT, purge fossiles, Snapshots démontés ; recette backend rejouée 19/19 ; écart 1 requalifié après lecture de la spec P9 (destination Master = contrat).
- **2026-12-16** : reprise P9 acceptée — revendication du Lot A actée ; zone de travail vivante (doctrine relogement). Spec rév. 4 posée (alignement routes, statuts réels, critères de sortie) + registre v2.29. Revue d'architecture BQ3 → **arbitrage OPT-2** « socle P9, moulage P10 » (arbitrages.json).
- **2026-12-17** : grammaire `V-P-BQ-Seq` + les 6 étapes du V ancrées (ARCHITECTURE § 3, protocole). Pré-M2 vert (141 passed). **Recette du sas M2 jouée** (Seq2..Seq5, verdicts PASSED proposés) ; diagnostic Seq4 = frontière P10 (ABL_1/EOL_4), pas un échec ; seed so2 v0 livré (option a) ; écart câblage greffon EOL dans la route audit repéré (Seq7 à arbitrer). Registre v2.30 réservé à la fenêtre BQ3.
- *(compléter à chaque session — c'est la matière du résumé de clôture)*
