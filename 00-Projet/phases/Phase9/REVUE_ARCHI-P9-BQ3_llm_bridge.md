---
type: revue_archi
reference: REVUE_ARCHI-P9-BQ3
phase_code: P9
objet: Arbitrage BQ3 — llm_bridge : réaliser / socle minimal / reporter
date: 2026-12-16
statut: ⚠️ EN ATTENTE D'ARBITRAGE HUMAIN (aucune décision posée)
corpus_reference:
  - "ARCHITECTURE.md § 3 — Vocabulaire canonique et Qui Fait Quoi (natures, principes non négociables)"
  - "ARCHITECTURE.md § 8 — Vue condensée pour l'assistant de développement (TSV corpus, canonique 2026-12-16)"
  - "ARCHITECTURE.md § 2 Frugalité face aux volumes externes ; § 6 models/ (runtime LLM, abaque couche 3) ; § 7 registre agents"
  - "SPC-FWK-P9-Briques_Coeur_01 rév. 4 (LLM_1, LLM_2, LLM_3, § 7 étape 5, § 8 critère 5)"
  - "registry_exigences.json v2.29 (118 EXG, zéro doublon) ; Phase9_content.md § 3.4, § 5"
---

# Revue d'architecture P9 — BQ3 « llm_bridge » : trois options, un arbitrage

> Aucun des trois pans n'est une écriture directe du graphe : `llm_bridge` est un
> **propositionneur moulé** (canon § 3 : moteur `*_engine`/module, jamais `agent_*`),
> toute proposition transite par `hitm_gateway` (principe non négociable 1).
> Les trois options respectent donc le canon des natures ; la revue porte sur
> **le calendrier et le périmètre d'incarnation**, pas sur la nature de l'objet.

## 0. Constat de départ (état des lieux)

- BQ3 est la seule brique P9 non incarnée : aucun module `llm_bridge.py`, aucune
  recette LLM_1..3 (`Phase9_content` § 1, registre § 7 : « llm_bridge : Absent —
  aucun runtime LLM »).
- Le critère de sortie § 8.7 de la spec rév. 4 exige pourtant une **recommandation
  dégradée produite** en mode réel sur l'étape 1 du fil directeur : sans aucun
  incarnat BQ3, ce critère ne peut pas être joué.
- `Phase9_content` § 5 (pré-requis de modélisation P10) : règles de filtrage,
  postures de durcissement, granularité benchmark — **questions ouvertes** qui
  conditionnent ce que le propositionneur moulé doit proposer (les candidats
  TTL/SPARQL pré-contraints de LLM_1 se moulent sur la TBox exposition… modélisée
  en P10).
- Budget GOU_4 : LLM_1..3 sont **déjà déclarées** dans les 10 EXG-P9 — aucune
  option ne crée d'EXG nouvelle, toutes respectent le budget.

## 1. Table critères × options

| Critère | OPT-1 — Réalisation complète en P9 | OPT-2 — Socle P9, moulage P10 | OPT-3 — Report complet en P11 |
|---|---|---|---|
| **Impact graphe/TBox** | Aucun (lecture seule, propositions via hitm_gateway). Exige de mouler LLM_1 sur une TBox P10 **non encore modélisée** : moulage précaire, à refaire après P10 | Aucun. LLM_2 (autodétection) et LLM_3 (templates figés) ne touchent ni TBox ni ABox ; LLM_1 (moulage) attend la TBox P10 | Aucun |
| **Régimes d'écriture** | Conforme : propose-only, sas hitm_gateway, aucun régime nouveau | Conforme, identique | Conforme, mais **aucune recommandation produite** : critère de sortie 7 de la spec rév. 4 ne peut être joué tel quel |
| **Frugalité (RAM, lots)** | Runtime LLM local chargé (ollama/llama.cpp) : empreinte RAM **non inscrite** dans l'abaque couche 3 (ARCHITECTURE § 6 models/ ◻) — à mesurer avant intégration (« mesurée avant d'être subie ») | Zéro token en régime de croisière ; la mesure RAM du runtime est reportée avec le branchement — l'autodétection se recette sans runtime (LLM_2 : « sans runtime, bascule silencieuse ») | Zéro token, rien à mesurer |
| **Charge de dev P9** | Forte : 3 recettes EXG + branchement runtime + mesure RAM + NonReg dédiés | Moyenne : module `llm_bridge.py` + autodétection + route dégradée + 2 recettes (LLM_2, LLM_3) ; LLM_1 amendée | Nulle en P9, mais le report déplace la charge vers une P11 déjà dense (rapport, what-if, arbitrage FastAPI) |
| **Réversibilité** | Faible : un moulage figé sur des concepts P10 à venir devra être repris | **Maximale** : module additif, moulage différé sans reprise, la dégradation gracieuse (principe 5) reste le régime documenté | Maximale mais au prix d'un critère de sortie : dette ouverte |
| **Conformité canon § 3** | Conforme (docstring `MOTEUR — llm_bridge — recette/EXG`, propose-only, registre modules généré) | Conforme, identique | Conforme, rien à enregistrer |
| **Fil directeur (SCENARIO § 6)** | Étape 1 jouée en mode réel complet | Étape 1 jouée **en mode dégradé assumé** — exactement le régime de croisière documenté (`Phase9_content` § 5) | Étape 1 non jouable en mode réel sans artifice |

## 2. Répercussions en cascade

**OPT-1 — Réalisation complète**
- Specs : LLM_1..3 recettées, aucune amendement ; **mais** LLM_1 moulée sur
  des concepts P10 non figés → risque de ré-écriture au cadrage P10.
- ARCHITECTURE § 6 (llm_bridge ◻→✔, abaque couche 3 : empreinte RAM mesurée),
  § 7 (registre agents : « Absent » → livré), § 8 (corpus : « planned » → livré).
- `registry_modules.md` régénéré ; NonReg +~3 recettes ; `Phase9_content` § 1/§ 3/§ 6 ;
  SCENARIO § 6 ligne assistance ; registre v2.30 (recettes PASSED, dry-run : 0/0/0).

**OPT-2 — Socle P9, moulage P10**
- Specs : amendement **rév. 5** — LLM_1 passe `recette: auto` → `recette: prevue`
  avec motif daté (TBox exposition P10 requise pour les candidats pré-contraints) ;
  LLM_2, LLM_3 recettées ; § 7 étape 5 reformulée (« socle + autodétection +
  dégradé ; moulage au cadrage P10 ») ; § 8 critère 5 reformulé en conséquence.
- ARCHITECTURE § 6 : ligne `llm_bridge.py` ◻→✔ (socle : autodétection, templates
  figés, propose-only) ; runtime LLM ◻ maintenu avec renvoi « moulage LLM_1 : P10 » ;
  § 7 et § 8 idem.
- Registre v2.30 : dry-run attendu **0 nouvelles, 0 disparues, 1 modifiée (LLM_1)** ;
  GOU_4 intact (aucune EXG créée/supprimée).
- NonReg +2 recettes (LLM_2, LLM_3) ; `registry_modules.md` régénéré ;
  `Phase9_content` § 1/§ 3.4/§ 4/§ 6 ; SCENARIO § 6 : assistance dégradée v0 documentée.
- P10 : la spec EOL_01 / le cadrage P10 héritent du renvoi LLM_1 (moulage sur
  TBox exposition) — frontière P9/P10 à écrire en tient compte (carnet § 3.5).

**OPT-3 — Report complet**
- Specs : amendement rév. 5 — LLM_1..3 restent `recette: prevue`, motif daté ;
  § 8 critère 7 (recommandation dégradée en mode réel) **amputé ou dégradé en
  « assistance v0 documentée »** (règle de dépendance fil § 3.2.4) — affaiblissement
  du critère de sortie, à assumer explicitement.
- ARCHITECTURE : inchangée (llm_bridge ◻, mention « P9 » → « P11 » dans § 7/§ 8).
- Registre v2.30 : dry-run 0/0/3 modifiées (LLM_1..3) ; P11 : charge de report.

## 3. Recommandation motivée (sans décision posée)

**Recommandation : OPT-2 — socle P9, moulage P10.**

Motifs :
1. **Le critère de sortie 7 l'exige** : le fil étape 1 doit produire une
   recommandation en mode réel ; OPT-2 l'incarne au coût minimal, OPT-3 l'ampute.
2. **LLM_1 dépend structurellement de la TBox P10** : mouler des candidats
   pré-contraints sur des concepts (règles de filtrage, postures) non modélisés
   revient à figer du précaire — OPT-1 paie aujourd'hui un moulage à refaire demain.
3. **La frugalité est une loi, pas une préférence** : l'empreinte RAM du runtime
   doit être mesurée et inscrite à l'abaque couche 3 *avant* intégration
   (ARCHITECTURE § 6) ; OPT-2 diffère cette mesure au moment où elle a un sens,
   OPT-1 l'exige en fin de vague avec un budget session déjà chargé (sas M2,
   FRG_1, rejeu sur fonds, dette B2).
4. **Doctrine déjà actée** : « tant que les questions P10 sont ouvertes, le mode
   dégradé templates figés est le régime de croisière » (`Phase9_content` § 5).
   OPT-2 en est la traduction littérale : recetter ce qui est régime de croisière,
   différer ce qui dépend du P10.

L'arbitrage vous revient : OPT-1 si vous jugez le moulage v0 utile malgré le
risque de reprise ; OPT-3 si vous préférez une P9 strictement minimale et assumez
le critère 7 en « assistance v0 documentée ».

## 4. Projet de texte de traçage (prêt à l'arbitrage humain)

**`arbitrages.json`** (entrée à dater à la décision) :

```json
{
  "date": "AAAA-MM-JJ",
  "objet": "BQ3 llm_bridge — calendrier d'incarnation en P9",
  "decision": "OPT-<1|2|3> — <libellé exact de l'option retenue>",
  "motif": "<votre motif, ou pour OPT-2 : 'le critère de sortie 7 exige une recommandation dégradée en mode réel ; le moulage LLM_1 dépend de la TBox exposition modélisée en P10 ; l'empreinte RAM du runtime local sera mesurée et inscrite à l'abaque couche 3 avant branchement ; le mode dégradé templates figés est le régime de croisière documenté'>",
  "specs_impactees": ["SPC-FWK-P9-Briques_Coeur_01 (rév. 5 si OPT-2/OPT-3)"],
  "registre": "v2.30 (dry-run relu avant pose)"
}
```

**Section ARCHITECTURE à mettre à jour après décision** :

| Option retenue | ARCHITECTURE — retouches exactes |
|---|---|
| OPT-1 | § 6 cœur : `llm_bridge.py` ◻→✔ (propositionneur moulé, runtime branché) ; § 6 models/ : runtime ◻→✔ + empreinte RAM inscrite abaque couche 3 ; § 7 : « Absent » → « livré P9 » ; § 8 : « llm_bridge (planned) » → « livré » |
| OPT-2 | § 6 cœur : `llm_bridge.py` ◻→✔ **socle** (autodétection, templates figés, propose-only ; moulage LLM_1 renvoyé au cadrage P10) ; § 7 : « Absent » → « socle livré P9, moulage P10 » ; § 8 : « llm_bridge (planned) » → « socle livré ; moulage P10 » ; runtime ◻ inchangé |
| OPT-3 | § 7 et § 8 : « (P9) » → « (P11) » sur les lignes llm_bridge ; le reste inchangé |

**`Phase9_content.md` § 3.4 / § 4** : cocher l'arbitrage avec la décision et le
motif ; § 6 journal : une ligne datée.
**`SPC-FWK-P9-Briques_Coeur_01`** : rév. 5 uniquement si OPT-2/OPT-3 (amendement
LLM_1 ou LLM_1..3, motif daté), jamais à chaud sans dry-run (v2.30).
