---
type: trace_arbitrage
reference: TRACE-ARBITRAGE-P9-BQ3
objet: "Arbitrage BQ3 — llm_bridge : OPT-2 « socle P9, moulage P10 »"
date_decision: 2026-12-16
decideur: utilisateur (arbitrage humain, revue REVUE_ARCHI-P9-BQ3)
livrables: [arbitrages.json (entrée à poser maintenant), Phase9_content (3 lignes à poser maintenant), fenêtre étape 5 (spec rév. 5 + ARCHITECTURE + registre v2.30, à poser d'un seul geste)]
---

# Traçage de l'arbitrage BQ3 — OPT-2 « socle P9, moulage P10 » (décision du 2026-12-16)

## 1. Entrée `arbitrages.json` — à poser maintenant

```json
{
  "date": "2026-12-16",
  "objet": "BQ3 llm_bridge — calendrier d'incarnation en P9",
  "decision": "OPT-2 — socle P9, moulage P10 : llm_bridge livré en P9 comme socle (autodétection runtime local, mode dégradé templates figés, route recommend en dégradé, propose-only via hitm_gateway) ; le moulage LLM_1 (candidats TTL/SPARQL pré-contraints) est renvoyé au cadrage P10 avec sa TBox exposition",
  "motif": "Le critère de sortie 7 (spec rév. 4 § 8) exige une recommandation dégradée produite en mode réel sur l'étape 1 du fil directeur ; le moulage LLM_1 dépend de la TBox exposition (règles de filtrage, postures, granularité benchmark — questions ouvertes, Phase9_content § 5) modélisée en P10 ; l'empreinte RAM du runtime local sera mesurée et inscrite à l'abaque frugalité couche 3 avant tout branchement ; le mode dégradé templates figés est le régime de croisière documenté tant que ces questions sont ouvertes",
  "options_ecartees": {
    "OPT-1": "réalisation complète en P9 — moulage figé sur une TBox P10 non modélisée, risque de reprise",
    "OPT-3": "report complet en P11 — ampute le critère de sortie 7 (recommandation en mode réel)"
  },
  "specs_impactees": ["SPC-FWK-P9-Briques_Coeur_01 (rév. 5 à l'étape 5 : LLM_1 recette auto→prevue avec motif daté ; § 7 étape 5 reformulée ; § 8 critère 5 reformulé)"],
  "registre": "v2.30 à l'étape 5, même fenêtre que la pose du socle (dry-run attendu : 0 nouvelles, 0 disparues, 1 modifiée — EXG-FWK-P9-LLM_1) ; GOU_4 intact (aucune EXG créée ni supprimée)",
  "revue": "REVUE_ARCHI-P9-BQ3 (16/12) — table critères × options, recommandation OPT-2"
}
```

## 2. `Phase9_content.md` — retouches à poser maintenant

**§ 3.4** (remplacer le point 4 du carnet) :

> 4. **Arbitrage BQ3 (llm_bridge) — TRANCHÉ le 16/12 : OPT-2 « socle P9, moulage P10 »** (arbitrages.json, revue REVUE_ARCHI-P9-BQ3). À l'étape 5 : livrer le socle `llm_bridge.py` (docstring `MOTEUR`, autodétection LLM_2, mode dégradé templates figés LLM_3, route recommend en dégradé) ; le moulage LLM_1 attend la TBox exposition P10 (recette `auto→prevue`, amendement spec rév. 5 + registre v2.30 dans la même fenêtre). En attendant, mode dégradé assumé : **templates figés** (« resserrer la règle de filtrage / durcir l'OS »).

**§ 4** (critères de sortie) — remplacer la ligne :

> - [ ] Arbitrage BQ3 **tranché le 16/12 (OPT-2, socle P9 / moulage P10)** ; socle recetté à l'étape 5 (LLM_2, LLM_3) ; LLM_1 reportée avec motif à la spec rév. 5.

**§ 6** (journal) — ajouter :

> - **2026-12-16 (suite)** : revue d'architecture BQ3 + arbitrage OPT-2 « socle P9, moulage P10 » — trace dans arbitrages.json ; spec rév. 5 + registre v2.30 différés à l'étape 5 (une seule fenêtre).

## 3. Fenêtre étape 5 (à poser d'un seul geste, quand le carnet y arrivera)

**Spéc `SPC-FWK-P9-Briques_Coeur_01` rév. 5** :
- `revision: 5` + entrée `mise_a_niveau` : « 2026-12-XX — rév. 5 : arbitrage BQ3 OPT-2 (16/12). LLM_1 recette auto→prevue : le moulage dépend de la TBox exposition P10 (motif : arbitrages.json 16/12) ; § 7 étape 5 = socle (llm_bridge.py : autodétection + templates figés + propose-only) ; § 8 critère 5 reformulé : "Arbitrage BQ3 exécuté — socle recetté (LLM_2, LLM_3), moulage LLM_1 renvoyé à P10 avec motif daté". »
- Bloc EXG `LLM_1` : `recette: prevue` + le motif dans le champ ou en note ; matrice générée régénérée en conséquence.

**ARCHITECTURE.md** (uniquement à la pose du code, pas avant) :
- § 6 cœur : `- ◻ llm_bridge.py` → `- ✔ llm_bridge.py (brique BQ3 — **socle P9**, arbitrage OPT-2 du 16/12) : propositionneur moulé (lecture seule, propose via hitm_gateway), autodétection ollama/llama.cpp (LLM_2), mode dégradé templates figés (LLM_3) ; moulage LLM_1 renvoyé au cadrage P10 (TBox exposition) ; runtime LLM ◻ maintenu (empreinte RAM à inscrire à l'abaque couche 3 avant branchement).`
- § 7 registre agents, ligne `llm_bridge` : « Absent — aucun runtime LLM | Propositionneur moulé + templates figés en dégradé (P9) » → « ✔ Socle P9 (autodétection + dégradé, propose-only ; arbitrage OPT-2) | Moulage LLM_1 + branchement runtime (P10) ».
- § 8 corpus : `llm_bridge (planned)` → `llm_bridge (socle livré P9 — moulage P10)`.

**Registre** : `--version v2.30` + dry-run relu **dans la même fenêtre** que la pose du socle — attendu : 0 nouvelles, 0 disparues, 1 modifiée (EXG-FWK-P9-LLM_1). Si le dry-run montre autre chose, s'arrêter.

**Tests** : NonReg + recettes LLM_2 (démarrage sans runtime, bascule silencieuse) et LLM_3 (deux exécutions bit-à-bit identiques) ; `registry_modules.md` régénéré (`build_modules_registry.py`) ; docstring d'en-tête `"""MOTEUR — propositionneur moulé lecture seule — recettes LLM_2/LLM_3"""`.

## 4. Frontière P9/P10 (carnet § 3.5) — impact

Le renvoi LLM_1 → P10 s'ajoute à la frontière à écrire noir sur blanc : P10 hérite (1) de la consommation du findings EOL (FOND_1/ABL_1/EOL_4, sans rejeu de BQ2), (2) de la TBox exposition (règles de filtrage, postures, granularité benchmark), (3) du moulage LLM_1 sur cette TBox. La frontière reste à rédiger au moment du carnet § 3.5 ; cet arbitrage en fournit une ligne.
