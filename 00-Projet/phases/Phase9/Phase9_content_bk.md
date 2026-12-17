	2reg# Phase_Content.md — Phase 9 : Briques Cœur SOC_1 (hitm_gateway · EOL · llm_bridge)

> ⚠️ **Zone temporaire de travail** (doctrine du 2026-12-16) : ce fichier est la zone vivante de la phase 9. Le SCENARIO n'en porte que le niveau haut (assistances visées, scénario illustrateur) ; les specs portent les contrats. À la clôture P9 : le récit se condense dans SCENARIO (§ Vague en cours), le design migre en ARCHITECTURE, les EXG restent dans la spec — puis ce fichier devient historique.

**Scope (Roadmap)** : briques cœur développées seules — 1 brique = 1 étape bornée avec spec `SPC-*` + recette. **Aucune intégration applicative dans ce palier.**
Spec : `SPC-FWK-P9-Briques_Coeur_01` (rév. 3, 10 EXG). Statut : 🟡 ACTIVE.
Scénario illustrateur : **so2** (PC individuel, serveur SMBv1 — composant EOL).

## 1. État des trois briques

| Brique                   | Contenu                                                                                                                                                             | Statut                                                                                               |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| **BQ1 — hitm_gateway**    | Refactor du contrôle HITL vers `core/hitm_gateway.py` (validation rdflib, audit trail, fusion idempotente), exposition API démo + MCP, re-validation du Golden Path | ✔ ancré — M1 journalisé, `merge`/`reject` rejoués verts sur les routes réelles                       |
| **BQ2 — intégration EOL** | Moteur `core/eol_engine.py` + greffon `audit_engine` + route `/api/phase8/eol/ingest`, recette `test_eol_engine.py`                                                 | ✔ **PASSED (2026-11-25, 11 tests)** — contrat findings figé, consommé par la vague EOL P10           |
| **BQ3 — llm_bridge**      | Propositionneur moulé (TTL/SPARQL, jamais d'écriture graphe), autodétection ollama/llama.cpp, mode dégradé templates figés                                          | ◻ **NON implémenté** — LLM_1..3 sans test ; arbitrage requis (réaliser en P9 ou reporter avec motif) |

## 2. L'acquis (à date du 2026-12-16, à revendiquer tel quel)

- **L'intégration EOL est livrée et recettée** : la date d'obsolescence sourcée étoffe la vulnérabilité (CVE + KEV + EOL). La destination de l'ingestion dans l'ABox Externe (zone Master CLEAR) **est le contrat** (`EXG-FWK-P9-EOL_2`, arbitrage 23/11) : le rejeu l'a confirmée en écriture réelle, l'effet a ensuite été restauré depuis git.
- **Le sas hitm_gateway est en service** : la recette backend complète (19 routes curl, vue `vue_recette_backend.md`) est passée **19/19** — l'audit rend son bilan en 0,17 s (borne < 30 s, `EXG-TEC-P8-SOC_1`), la sélection CTI reste air-gapped (0 requête réseau). 
- **Le chantier 5 (structure des données) est clos** et correspond au **Lot A de l'étape 2 du §7 de la spec P9** : registre des sources au SSOT (`02-Donnees/Registres/`), route `/sources` sur le canon §18.4, config nettoyée de ses fossiles (30 constantes + 10 propriétés abrogées, résurrection Snapshots démontée).
- **Plancher NonReg tenu : 141 tests verts.**

## 3. Le carnet de reprise — reste à régulariser

1. **Recetter le sas M2 côté moteur** : l'ingestion EOL passe au Master par délégation pure ; recetter `EXG-FWK-P9-GTW_2` (régime M2 traversé), `EXG-FWK-P9-EOL_1` (source
   tracée dans le graphe), `EXG-FWK-P9-EOL_3` (sourceNote lisible).
2. **FRG_1** : checkpoint de reprise frugale, à recetter sur lot (cf. découpage en tâches séquentielles bornées, ARCHITECTURE § Frugalité).
3. **Recette sur fonds, pas sur le vivant** : rejouer l'ingestion sur `eol_fonds_recette.ttl` (volume dédié) plutôt que sur le volume Master en exploitation.
4. **Arbitrage BQ3 (llm_bridge)** : arbitrage tranché OPT-2, moulage LLM_1 renvoyé à P10.
5. **Frontière P9/P10 à écrire noir sur blanc** : la vague EOL de P10 (`SPC-FWK-P10-EOL_01`, registre v2.5 : FOND_1 record SMBv1, ABL_1 imbrication composant/actif hôte, EOL_4
   adaptateur front) **ne rejoue pas le déjà-livré BQ2** — P10 consomme le findings EOL de P9, P9 ne ré-ouvre pas son périmètre.

## 4. Critères de sortie P9 (à l'acte de clôture)

- [ ] Les 10 EXG de `SPC-FWK-P9-Briques_Coeur_01` rév. 3 recettées (1 brique = 1 étape bornée).
- [ ] Sas M2 recetté (GTW_2, EOL_1, EOL_3) — point 3.1 du carnet.
- [ ] FRG_1 recetté sur lot — point 3.2.
- [ ] Recette BQ2 rejouée sur fonds `eol_fonds_recette.ttl` — point 3.3.
- [ ] Arbitrage BQ3 documenté (réalisation ou report avec motif) — point 3.4.
- [ ] Plancher NonReg maintenu (141+ verts), Golden Path re-validé.
- [ ] Registre des sources sans doublon au SSOT.
- [ ] Fil directeur étape 1 lisible dans le SCENARIO (niveau haut).

## 5. Pré-requis de modélisation (questions ouvertes, à clore au cadrage P10)

- Règles de filtrage (zone, service, port, direction) dans l'ABox Interne — saisie M1 structurée.
- Posture de durcissement (profil, services actifs, contrôles benchmark retenus) dans l'ABox Interne.
- Granularité frugale des contrôles benchmark (sous-ensemble, pas le check complet).

*(Ces questions appartiennent à P10 par leurs réponses, mais leur existence conditionne l'arbitrage BQ3 : tant qu'elles sont ouvertes, le mode dégradé templates figés est le régime de croisière de la recommandation.)*

## 6. la séquence
| Séquence                     | Contenu                                                                             | Verdict proposé           |
| ---------------------------- | ----------------------------------------------------------------------------------- | ------------------------- |
| Pré-M2                       | git status, fonds, plancher                                                         | ✔ (141 passed)            |
| Seq2 — GTW_2                 | ingestion régime M2, air-gapped, idempotence, restore                               | PASSED                    |
| Seq3 — EOL_1                 | moteur, stand-by, delta SPARQL, trace M2 au journal du sas                          | PASSED                    |
| Seq4 — EOL_3                 | preuve NonReg + bornage P10 (parc sans composant EOL ; raccord SMBv1 = ABL_1/EOL_4) | PASSED (frontière tracée) |
| Seq5 — contrôle d'erreur     | 422 + refus tracé (sha256)                                                          | PASSED                    |
| Seq6 — (seed so2 v0, livré)  | > Input_Phases/Phase9_Briques_Coeur/seed/so2_terrain_v0.ttl                         |                           |
| Seq7 — (câblage, à arbitrer) |                                                                                     | OPEN                      |

## 7. Journal de travail

- **2026-11-17** : cadrage P9 (10 EXG, rév. 3) — loi 1 brique = 1 étape bornée.
- **2026-11-25** : BQ2 PASSED (11 tests), contrat findings figé ; ouverture vague EOL P10 (spec `SPC-FWK-P10-EOL_01` posée, commit a8b877d).
- **2026-12-09 → 16** : chantier 5 clos (G1/G1-bis/G1-ter : e4b37bf, 5b907b7, e89a438) — registre sources SSOT, purge fossiles, Snapshots démontés ; recette backend rejouée 19/19 ; écart 1 requalifié après lecture de la spec P9 (destination Master = contrat).
- **2026-12-16** : reprise P9 acceptée — revendication du Lot A (chantier 5) actée ; ce fichier créé comme zone de travail vivante (doctrine relogement docs).  spec rév. 4 posée (alignement routes, statuts réels, critères de sortie) + registre v2.29.
  arbitrage Architecture foralisé.
- *(compléter à chaque session — c'est la matière du résumé de clôture)*