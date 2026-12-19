---
type: spec
reference: SPC-FWK-P9-Briques_Coeur_01
revision: 6
titre: Briques Cœur SOC_1 (hitm_gateway, EOL, llm_bridge)
titre_court: briques_coeur
description: "Cadrage P9 rév. 5 — fenêtre étape 5 (17/12) : amendement BQ3 OPT-2 « socle P9, moulage P10 » (16/12) — LLM_1 recette auto→prevue (moulage renvoyé au cadrage P10 avec sa TBox exposition), § 7 étape 5 reformulée (socle), § 8 critère 5 reformulé. Le reste de la rév. 4 est inchangé (routes réelles, statuts, critères de sortie)."
phase_code: P9
phase_nom: SOC_1 — Briques Cœur (vague V4)
statut: 🟡 ACTIVE
portee: TRANSVERSAL
public_vise: Développeur du projet DKG-CyberSec — didactique, poste unique, air-gapped, sans GPU dédié
fichier_source: "ARCHITECTURE.md (§ 1.bis.1, 1.bis.2, 1.quater) ; SCENARIO.md (§ 4, 6) ; Cadrage_P9_Backlog.md (rébaseliné 23/11) — renvois relogés depuis 01.2/01.3 (doctrine de domiciliation du 16/12)"
mise_a_niveau:
  - "2026-11-23 — rév. 3 : cadrage complet. Étape 0 exécutée (purge S5, questions ouvertes closes). 10 EXG-P9 nouvelles tracées, budget GOU_4 respecté, aucune intégration applicative (loi de séparation brique/application, Roadmap § 4.bis)."
  - "2026-12-16 — rév. 4 : reprise. Lot A (étape 2) clos et revendiqué (chantier 5 : e4b37bf, 5b907b7, e89a438) ; BQ1 ancré, BQ2 PASSED (25/11) ; § 7 statuts réels, § 8 recadré sur le registre v2.28 et les critères de régularisation ; renvois 01.2/01.3 relogés vers ARCHITECTURE/SCENARIO (doctrine de domiciliation 16/12) ; codes briques BQx, contextes CTXTx ; recettes § 4 alignées sur les routes réelles livrées et recettées (arbitrage utilisateur du 16/12 : le PASSED est le contrat incarné)."
  - "2026-12-17 — rév. 5 : fenêtre étape 5, arbitrage BQ3 OPT-2 (16/12, arbitrages.json / REVUE_ARCHI-P9-BQ3) exécuté. LLM_1 recette auto→prevue : le moulage (candidats TTL/SPARQL pré-contraints) dépend de la TBox exposition modélisée en P10 (règles de filtrage, postures, granularité benchmark — questions ouvertes, Phase9_content § 5 ; frontière § 3.7). § 7 étape 5 reformulée : socle llm_bridge.py (autodétection LLM_2 + dégradé templates figés LLM_3, propose-only via hitm_gateway). § 8 critère 5 reformulé en conséquence. Registre v2.30 posé dans la même fenêtre (dry-run attendu : 0 nouvelles, 0 disparues, 1 modifiée — EXG-FWK-P9-LLM_1) ; GOU_4 intact."
  - "2026-12-18 — rév. 6 : fenêtre P10 (cadrage 18/12). Amendement du contrat findings figé (rév. 4/5) : le champ linkage (mode de jointure, vocabulaire fermé) est ajouté aux findings enrichis par EXG-FWK-P10-LKG_1 (SPC-FWK-P10-Exposition_01) — extension rétro-compatible, aucun champ existant modifié, motif daté arbitrages.json 18/12. LLM_1 (recette prevue, rév. 5) est exécutée par EXG-FWK-P10-LLM_1M dans la spec P10. Aucune EXG de la présente spec n'est modifiée."
exigences:
  - id: EXG-FWK-P9-GTW_1
    domaine: SE
    domaine_nom: Sécurité & Isolation
    core: true
    phase: P9
    titre: Passerelle HITL Unifiée (option A2)
    critere: Le contrôle HITL des routes migré dans le module core/hitm_gateway.py, exposé à la fois en API REST et en outils MCP ; le Golden Path P8 rejoué à l'identique (NonReg 61).
    test: "Rejeu du Golden Path P8 via exposition API puis MCP (curl documenté)"
    recette: auto
  
  - id: EXG-FWK-P9-GTW_2
    domaine: SE
    domaine_nom: Sécurité & Isolation
    core: true
    phase: P9
    titre: Régimes d'Écriture par la Passerelle
    critere: "Toute écriture passe par la passerelle avec son régime explicite — M1 écriture directe opérateur validée SHACL (déclarations parc : règles de filtrage, postures), M2 sources externes, HITL boucle pour liens implicites ; aucune autre voie d'écriture."
    test: "Recette des 3 régimes via curl + contrôle d'erreur sur écriture hors régime"
    recette: auto

  - id: EXG-FWK-P9-EOL_1
    domaine: DAT
    domaine_nom: Cyber Threat Intelligence
    core: true
    phase: P9
    titre: Intégration EOL (moteur)
    critere: "Un moteur core (suffixe _engine) ingère la source EOL selon la mécanique des sources CTI : templates de stand-by réactivés, ingestion par delta, tests NonReg dédiés, source tracée."
    test: "Ingestion d'un delta EOL de recette + NonReg EOL"
    recette: auto
  - id: EXG-FWK-P9-EOL_2
    domaine: DAT
    domaine_nom: Cyber Threat Intelligence
    core: true
    phase: P9
    titre: Namespace Dédié dkg-eol
    critere: "Les instances issues de la source EOL vivent dans un namespace dédié dkg-eol (arbitrage 23/11), marquage TLP:CLEAR, hébergées dans l'ABox Externe — séparation des sources par origine."
    test: "Sélection SPARQL du namespace dkg-eol (jamais regex .ttl)"
    recette: auto
  - id: EXG-FWK-P9-EOL_3
    domaine: DAT
    domaine_nom: Cyber Threat Intelligence
    core: true
    phase: P9
    titre: Date EOL Sourcée Propagée
    critere: "La date d'obsolescence porte sa source et son commentaire (convention dkg:sourceNote) ; la vulnérabilité d'un finding s'étoffe CVE + KEV + EOL dès ingestion."
    test: "Requête SPARQL : composant EOL → finding enrichi, triple source présent"
    recette: auto
  - id: EXG-FWK-P9-LLM_1
    domaine: SE
    domaine_nom: Sécurité & Isolation
    core: true
    phase: P9
    titre: Propositionneur Moulé Lecture Seule
    critere: "llm_bridge est un propositionneur moulé sur l'ontologie (candidats TTL/SPARQL pré-contraints) ; il ne produit jamais une écriture directe — toute proposition transite par la passerelle et son régime."
    test: "Recette : toute sortie LLM est une proposition, aucune route d'écriture directe n'existe dans llm_bridge (grep d'imports = preuve de vie). Recette prevue (rév. 5, OPT-2 16/12) : le moulage des candidats pré-contraints dépend de la TBox exposition modélisée en P10 — motif daté : arbitrages.json 16/12 ; en P9, la preuve de vie propose-only est recettée au socle (grep d'imports + régime HITL)."
    recette: prevue
  - id: EXG-FWK-P9-LLM_2
    domaine: HW
    domaine_nom: Hardware & Infrastructures
    core: true
    phase: P9
    titre: Autodétection Runtime Local
    critere: "Détection automatique d'un runtime local (ollama / llama.cpp) au démarrage ; sans runtime, bascule silencieuse en mode dégradé — jamais d'appel API externe (air-gapped strict)."
    test: "Sans runtime : démarrage en mode dégradé sans erreur ; test SIDEBAR présence runtime simulé"
    recette: auto
  - id: EXG-FWK-P9-LLM_3
    domaine: SE
    domaine_nom: Sécurité & Isolation
    core: true
    phase: P9
    titre: Mode Dégradé Templates Figés
    critere: "Le mode dégradé produit des recommandations determinedistes depuis des templates figés (resserrer le filtrage / durcir l'OS) — reproductible, zéro coût d'inférence."
    test: "Recommandation identique bit-à-bit sur deux exécutions en mode dégradé"
    recette: auto
  - id: EXG-FWK-P9-FRG_1
    domaine: IN
    domaine_nom: Inférence & Graph Analytics
    core: true
    phase: P9
    titre: Pipeline Frugal (non fonctionnelle transversale)
    critere: "L'ingestion et les traitements s'exécutent en tâches séquentielles bornées : RAM bornée par tâche, taille de lot fixée, reprise sur checkpoint — capture sélective, jamais de requête ciblée source (ARCHITECTURE, § Frugalité face aux volumes externes)."
    test: "Recette : ingestion d'un delta avec checkpoint interrompu puis repris (aucune perte, mémoire mesurée sous seuil)"
    recette: auto
  - id: EXG-FWK-P9-RAP_1
    domaine: MET
    domaine_nom: Métier (usage SOC)
    core: true
    phase: P9
    titre: Rapport Évolutionné Vulnérabilité × Exploitabilité
    critere: "Le rapport affiche deux colonnes par finding (vulnérabilité, exploitabilité par contexte) avec hiérarchisation différenciée CTXT1 > CTXT2 > CTXT3 — exigence déclarée ici (canonique, candidat acté 18/11), réalisée en P11 avec la métrique P10 ; P11 y renvoie."
    test: "Rappel : la recette complète (table CTXT1/CTXT2/CTXT3, priorités P1-P4) se recette en P11 avec le fil directeur (SCENARIO §6, recette de bout en bout — RAP_1)"
    recette: inspection
---



# SPC-FWK-P9 — Briques Cœur SOC_1 — spécification rév. 5

> Phase P9 (vague V4/SOC_1). Statut : 🟡 ACTIVE.
> Dépend des specs rév. 2+ corrigées (chirurgie du 23/11, dossier `specs/`, exigences
> canoniques + renvois ; registre v2.28 = 118 EXG, zéro doublon). Interdiction de
> produire du code applicatif dans ce cadrage : une brique se spécifie avant de
> s'écrire (loi de séparation, Roadmap § 4.bis).
> **Rév. 4 (16/12)** : reprise documentée — statuts réels (§ 7), recettes alignées sur
> les routes livrées (§ 4), critères de sortie recadrés (§ 8).
> **Rév. 5 (17/12)** : fenêtre étape 5 — amendement BQ3 OPT-2 : LLM_1 `auto→prevue`
> (moulage renvoyé au cadrage P10, TBox exposition) ; § 7 étape 5 et § 8 critère 5
> reformulés. FRG_1 recetté par témoignage (arbitrage 17/12). Registre v2.30 même fenêtre.

## 0. Étape 0 — Réalignement (exécuté avant spécification du neuf)

### 0.1 État du terrain documentaire (au 23/11/2026)

- **Chirurgie S1-S4 exécutée** : 25 SPC corrigés dans `specs/`. 93 → 82 EXG (S1 : 6 re-déclarations malformées du P8-démonstrateur ; S2 : GOU_14-17 & GOU_23 en renvois vers T-R_*). Champ `recette: auto|visuelle|inspection` sur chaque bloc (69/11/2). RGPD renuméroté SPC-MET-P12 (vague V5/SOC_2).
- **Purge S5 exécutée (cadrage)** : règle arbitrée = *la spec la plus spécifique du domaine garde la déclaration, les autres deviennent des renvois* :
  GOU_10 → renvoi vers **RUL_4** (EXG-FWK-P5-RUL_4, raisonnement local économe) ;
  GOU_19 → renvoi vers **T-R_6** (EXG-TEC-P5-NER_3, couplage SHACL) ;
  GOU_21 → renvoi vers **ABO_2** (EXG-TEC-P5-DAT_3, sanity check zéro violation) ;
  RUL_2 → renvoi vers **DAT_2** (EXG-TEC-P5-DAT_2, inférence cascade, recette pytest prouvée) ;
  TEC-P8-soc_2 → renvoi vers **NER_4** (SE-03, NLP air-gapped).
  **Faux positifs maintenus** : SIL_1 (EXG-TEC-P5-DAT_1 — corrélation < 1s, distincte de la matérialisation), FWK-P8-soc_2 (étanchéité TLP), NER_2 (seuil de confiance 0.85). 
   Total registre à l'époque : **77 EXG canoniques** (v2.28 au 16/12 : **118 EXG**, zéro doublon).
- **Gatekeeper P8** : clôture PASSED de la phase P8 acquise (démonstrateur & NonReg 61) ; les travaux correctifs P9 (PATCH mcp_server, lot rouge B2) sont tracés § 6, pas en travaux fantômes.

### 0.2 Questions ouvertes du backlog — clôtures actées (23/11)

| # | Question | Décision |
|---|---|---|
| 1 | Namespace instances EOL | **Namespace dédié `dkg-eol`** (arbitrage 23/11), marquage TLP:CLEAR, dans l'ABox Externe — séparation des sources par origine |
| 2 | `scan_terrain.py` : que charge l'importlib ? | **Différé à la session terrain propre** (étape 2), lecture préalable obligatoire avant toute suppression A1 |
| 3 | `DELTA_BUFFER_PATH` | **Maintien documenté à P9** (legacy vivant, consommé par soc_engine) ; suppression au Lot D en une seule fenêtre de maintenance `config.py` (replay + NonReg 61) |
| 4 | Budget GOU_4 | **10 EXG nouvelles / ordonnancement en 5 sessions bornées** (§ 7) — dans le budget, pas de split |
| 5 | Vue traçabilité P8 (`CANVAS_SECTIONS` §34.x/§36.x) | Recalage **rév. 3 concédé comme travaux d'atelier** tracé § 6 (inspection) — DEM_11/12/13 |
| 6 | SSOT `pytest.ini` / `05-Bin/config.py` | **`pytest.ini` à la racine fait foi** ; `05-Bin/config.py` et `pytest.ini` de `03-Application` direction `06-Archives` à la session terrain propre (étape 2) |
| 7 | Stand-by technique EOL | **Confirmé inchangé** : templates en stand-by, tests NonReg EOL, nettoyage `03-Application`, voix-off |

### 0.3 Vocabulaire canonique (ARCHITECTURE) — rappels opposables
[[ARCHITECTURE#Vocabulaire]]
Source / Moteur (`_engine`) / Agent (`agent_*`) / Orchestrateur ; **ABox Interne
(TLP:RED)** / **ABox Externe (TLP:CLEAR)** ; « intégration EOL » (jamais « agent EOL ») ;
docstring d'en-tête obligatoire `"""MOTEUR|AGENT|VUE|GATEWAY — rôle — recette/EXG"""`.

## 1. Périmètre P9 — les briques BQ1-BQ3

| Brique                   | Nature              | Contenu borné                                                                                                                                                         | EXG                        |
| ------------------------ | ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- |
| **BQ1. hitm_gateway**    | Gateway (option A2) | Refactor : la logique HITL des routes migre dans `core/hitm_gateway.py` ; exposition API+MCP ; régime d'écriture explicite par flux (M1/M2/HITL) ; Golden Path rejoué | GTW_1, GTW_2               |
| **BQ2. Intégration EOL** | Moteur (source)     | Réactivation du stand-by : ingestion source EOL par delta, namespace `dkg-eol`, TLP:CLEAR, source tracée, NonReg EOL                                                  | EOL_1, EOL_2, EOL_3, FRG_1 |
| **BQ3. llm_bridge**      | Propositionneur     | **Socle P9 (OPT-2)** : propositionneur moulé lecture seule, propose-only ; autodétection runtime local (LLM_2) ; mode dégradé templates figés (LLM_3). **Moulage LLM_1 : cadrage P10** (TBox exposition) | LLM_1 (prevue, rév. 5), LLM_2, LLM_3        |

**Exclusions explicites** (hors P9, gel de périmètre) :
- TBox exposition (règles de filtrage, posture de durcissement) & métrique d'exploitabilité → **P10** ; l'opérateur réclamera ces données via la passerelle en M1 mais la TBox qui les structure se modélise en P10.
- Moulage LLM_1 (candidats TTL/SPARQL pré-contraints sur la TBox exposition) → **P10** (amendement rév. 5, OPT-2 16/12) ; branchement du runtime local et inscription de l'empreinte RAM à l'abaque couche 3 → **P10, avant tout branchement**.
- Rapport évolutionné, boucle de remédiation, what-if applicatif → **P11**  (l'exigence RAP_1 est *déclarée* ici, *réalisée* là-bas).
- Arbitrage des deux apps FastAPI (`main.py` vs `mcp_server.py`), registre MCP maison vs `@mcp.tool()` → **P11**.
- Toute intégration applicative dans les routes de démo : interdite en phase brique.

## 2. Modélisation & inventaire SSOT (design données)

### 2.1 Répartition des données

| Zone             | Contenu P9                                                                                                                                                     | Marquage  |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------- |
| **ABox Externe** | Instances EOL (namespace `dkg-eol`), catalogues CTI existants                                                                                                  | TLP:CLEAR |
| **ABox Interne** | Déclarations opérateur attendues en P9 (règles/postures : structure figée en P10) — la passerelle les accepte en M1 SHACL-validé, la TBox dédiée arrive en P10 | TLP:RED   |
| **TBox Master**  | Aucune évolution structurelle en P9 ; ajout du namespace `dkg-eol` à la déclaration des préfixes                                                               | —         |

### 2.2 Inventaire SSOT `config.py` (inventaire, pas d'écriture dans ce step)

À réutiliser sans duplicata : `DIR_*` existants, chemins TBox/ABox, seuils du frugal_engine. À déclarer à l'étape design de chaque brique (une écriture SSOT) :

- `EOL_SOURCE_URI` / constante de source EOL (M2) ;
- préfixe `dkg-eol` dans la table des namespaces ;
- constantes du bornage frugal (RAM max/tâche, taille de lot, chemin checkpoint) si absentes de frugal_engine — sinon réutilisation pure.

**Trace DELTA_BUFFER_PATH** (décision 0.2 n°3) : reste en l'état, documenté
« legacy vivant — suppression Lot D avec replay + NonReg 61 ». Les miroirs `.md`/`.json` tombent aussi au Lot D (joint A2).

## 3. Articulation avec le fil directeur (SCENARIO)

P9 livre l'étape 1 du fil directeur, incarnée par **so2 — PC individuel, serveur SMBv1** (SCENARIO §4) : 
- intégration EOL ingère la date d'obsolescence ; 
- hitm_gateway reçoit les déclarations opérateur M1 ; 
- llm_bridge produit la recommandation en mode dégradé (templates figés). 
Les étapes 2-4 (rapport, what-if, régression) consomment P10/P11 — l'étape se joue en assistance v0 documentée si une brique manque, jamais suspendue (règle de dépendance § 3.2.4).

## 4. Recettes (curl + résultat attendu) — routes réelles livrées et recettées

> **Alignement rév. 4 (arbitrage utilisateur 16/12)** : les préfigurations initiales (`POST …/sources/eol/ingest`, `POST …/gateway/propositions/<id>/decision`) sont
> remplacées par les **routes réelles livrées et recettées** — le PASSED est le contrat incarné ; le rejeu des routes réelles est la preuve de l'amendement. Les corps d'appel et sorties attendues de référence sont ceux du rejeu documenté dans `vue_recette_backend.md`. Chaque brique reçoit sa recette complète à son étape bornée ; forme canonique :

- **BQ1** :
  `curl -X POST /api/phase8/tbox/merge -d '{…merge/reject…}'`
  → décision opérateur appliquée, triple(s) écrit(s) sous le régime M1, SHACL
  valide — Golden Path rejoué via exposition API **et** MCP, sortie identique.
- **BQ2** :
  `curl -X POST /api/phase8/eol/ingest -d '{…delta…}'`
  → ingestion EOL confirmée, namespace `dkg-eol`, TLP:CLEAR + sélection SPARQL
  `PREFIX dkg-eol: ...` qui liste les composants EOL avec leur date sourcée.
- **BQ3 (socle, rév. 5)** :
  `curl .../recommend?finding=<id>` sans runtime local →
  `{"mode":"degrade","template":"tpl_durcissement","run":null}` ; deux exécutions
  identiques (déterminisme LLM_3). Le moulage LLM_1 (candidats pré-contraints)
  se recette au cadrage P10 avec la TBox exposition (`prevue`).

Le checkpoint (FRG_1) est recetté par témoignage NonReg (double ingestion idempotente, arbitrage 17/12 : le témoignage suffit — `test_frg1_cumul_idempotent_double_ingestion`).

**Pré-requis de rejeu (régularisation P9)** : 
- l'ingestion BQ2 se rejoue sur le fonds de recette dédié `eol_fonds_recette.ttl`, jamais sur le volume Master en exploitation (FOND_1, spec P10) ; 
- le sas M2 (GTW_2 ingestion, EOL_1 source tracée, EOL_3 finding étoffé) précède toute nouvelle écriture.

## 5. Dette tracée (corrections = EXG ou travaux tracés, pas de travaux fantômes)

| Travaux                                                                                   | Nature                                 | Portée EXG                                             | Recette          |
| ----------------------------------------------------------------------------------------- | -------------------------------------- | ------------------------------------------------------ | ---------------- |
| PATCH mcp_server (3 imports cassés : json, config, AuditRequest)                          | Correction, étape 2                    | Ports les endpoints `source="scan"` existants          | curl + NonReg 61 |
| Lot rouge B2 (8-9 tests : ABO_3, HAB_3, GAT_2, GOU_7, GOU_12, mi_1, GOU_9, inc_1, GOU_11) | Complétion de recette d'EXG existantes | Complètent les EXG concernées (recette de ABO_3, etc.) | auto             |
| Mapping conftest `test_phase8_confrontation.py`                                           | Correction atelier                     | —                                                      | auto             |
| Vue traçabilité `CANVAS_SECTIONS` §34.x/§36.x                                             | Travaux atelier (inspection)           | —                                                      | inspection       |
| Recalage registre 77 EXG + renvois (S1-S5)                                                | Fait 23/11                             | —                                                      | inspection       |

## 6. Notes de migration vocabulaire (à propager au Lot D et aux P10+)

- « ABox Externe » reste absent des SPC-* publiés avant le 23/11 : propagation au Lot D (renommages physiques) et prioritairement dans les specs P10/P11 lors de leur rédaction.
- `AgentMITM` (TEC-P5-CONSO) : nom historique antérieur au vocabulaire canonique ; le rôle tenu est *moteur de confrontation/consolidation* — note de migration en tête de la spec à sa prochaine révision, renommage du concept seulement s'il remonte dans le code (sinon note morte).
- « intégration EOL » partout ; le préfixe `agent_` est réservé aux agents, un moteur ne s'appelle jamais agent.

## 7. Ordonnancement P9 (backlog rebaseliné — carnet de session)

| Étape bornée                | Contenu                                                                                               | EXG mises en jeu                      |
| --------------------------- | ----------------------------------------------------------------------------------------------------- | ------------------------------------- |
| 1. Cadrage                  | Spec rév. 3 (23/11), questions closes, purge S5 faite ; **rév. 4 reprise (16/12)**                    | déclaration des 10                    |
| 2. Terrain propre + recette | Lot A (morts, miroirs .md/.json, PATCH mcp_server, archives SSOT, importlib scan_terrain) + NonReg 61 | GTW_1 (préalable A2), corrections § 5 |
| 3. Brique BQ1               | hitm_gateway A2 + Golden Path                                                                         | GTW_1, GTW_2                          |
| 4. Brique BQ2 + D           | Intégration EOL + renommages ABox Externe + replay + suppression DELTA_BUFFER_PATH                    | EOL_1, EOL_2, EOL_3, FRG_1            |
| 5. Brique BQ3 (rév. 5)      | **Socle llm_bridge.py + autodétection (LLM_2) + dégradé templates figés (LLM_3), propose-only ; moulage LLM_1 au cadrage P10** (OPT-2 16/12) | LLM_2, LLM_3 recettées ; LLM_1 prevue |
| 6. Dette test B2            | Lot rouge 8-9 tests + étiquetage inspection/visuelle                                                  | complétions § 5                       |

**État au 17/12 (fenêtre étape 5)** : étape 2 ✔ clos (Lot A, chantier 5 : e4b37bf, 5b907b7, e89a438) 
- étape 3 ✔ BQ1 ancré (M1 journalisé, merge/reject verts) 
- étape 4 ✔ BQ2 PASSED (25/11) + **sas M2 régularisé le 17/12 (Seq2..Seq7 PASSED actés, étape RECETTE_BACKEND du V close, commit 35da931)** ·
- étape 5 ◻ BQ3 **en fenêtre (17/12)** : socle livré (autodétection + dégradé, propose-only) ; LLM_2/LLM_3 en recette ; LLM_1 `prevue` (amendement rév. 5) · étape 6 ◻ dette test B2.

**Budget GOU_4** : 10 EXG nouvelles / 5 sessions bornées hors cadrage — conforme (≤ ~10 EXG / 3 sessions au rythme de la vague). RAP_1 déclarée P9, réalisation P11, renvoi depuis la spec P11 à sa rédaction.

## 8. Critères de sortie de phase P9 (rév. 5)

1. Les 10 EXG-P9 recettées (curl + résultat attendu, preuve archivée) — dont GTW_2,    EOL_1, EOL_3 (sas M2) ✔ actés 17/12 ; FRG_1 ✔ recettée par témoignage NonReg (arbitrage 17/12) ; LLM_2, LLM_3 ✔ socle fenêtre étape 5 ;
2. NonReg vert au terme de chaque étape (plancher courant : **141+ tests** ; jamais de    suppression/renommage à chaud) ;
3. Golden Path P8 rejoué via hitm_gateway (API et MCP) ;
4. Rejeu de l'ingestion EOL sur fonds de recette dédié (`eol_fonds_recette.ttl`),    jamais sur le volume Master en exploitation ;
5. **Arbitrage BQ3 exécuté — socle recetté (LLM_2, LLM_3), moulage LLM_1 renvoyé à P10 avec motif daté** (OPT-2 16/12, rév. 5) ; le mode dégradé templates figés reste le régime de croisière documenté ;
6. Registre : v2.30 à jour à la fenêtre étape 5, **118 EXG canoniques, zéro doublon** (grep du registre = preuve), les 10 EXG-P9 présentes ; dry-run attendu : 0 nouvelles, 0 disparues, 1 modifiée (LLM_1 recette auto→prevue) ;
7. Fil directeur : étape 1 (SCENARIO §6) jouée de bout en bout en mode réel — EOL ingéré, déclaration M1 acceptée, recommandation dégradée produite.

## 📊 Matrice des Exigences & Critères d'Acceptation (EXG-) — vue générée
<!-- GENERATED:TABLE_EXG ne pas éditer -->
| EXG | Domaine | Core | Titre | Critère | Test | Recette |
| :--- | :--: | :--: | :--- | :--- | :--- | :--: |
| `EXG-FWK-P9-GTW_1` | SE | ✅ | Passerelle HITL Unifiée (option A2) | Le contrôle HITL des routes migré dans le module core/hitm_gateway.py, exposé à la fois en API REST et en outils MCP ; le Golden Path P8 rejoué à l'identique (NonReg 61). | Rejeu du Golden Path P8 via exposition API puis MCP (curl documenté) | auto |
| `EXG-FWK-P9-GTW_2` | SE | ✅ | Régimes d'Écriture par la Passerelle | Toute écriture passe par la passerelle avec son régime explicite — M1 écriture directe opérateur validée SHACL (déclarations parc : règles de filtrage, postures), M2 sources externes, HITL boucle pour liens implicites ; aucune autre voie d'écriture. | Recette des 3 régimes via curl + contrôle d'erreur sur écriture hors régime | auto |
| `EXG-FWK-P9-EOL_1` | DAT | ✅ | Intégration EOL (moteur) | Un moteur core (suffixe _engine) ingère la source EOL selon la mécanique des sources CTI : templates de stand-by réactivés, ingestion par delta, tests NonReg dédiés, source tracée. | Ingestion d'un delta EOL de recette + NonReg EOL | auto |
| `EXG-FWK-P9-EOL_2` | DAT | ✅ | Namespace Dédié dkg-eol | Les instances issues de la source EOL vivent dans un namespace dédié dkg-eol (arbitrage 23/11), marquage TLP:CLEAR, hébergées dans l'ABox Externe — séparation des sources par origine. | Sélection SPARQL du namespace dkg-eol (jamais regex .ttl) | auto |
| `EXG-FWK-P9-EOL_3` | DAT | ✅ | Date EOL Sourcée Propagée | La date d'obsolescence porte sa source et son commentaire (convention dkg:sourceNote) ; la vulnérabilité d'un finding s'étoffe CVE + KEV + EOL dès ingestion. | Requête SPARQL : composant EOL → finding enrichi, triple source présent | auto |
| `EXG-FWK-P9-LLM_1` | SE | ✅ | Propositionneur Moulé Lecture Seule | llm_bridge est un propositionneur moulé sur l'ontologie (candidats TTL/SPARQL pré-contraints) ; il ne produit jamais une écriture directe — toute proposition transite par la passerelle et son régime. | Recette : toute sortie LLM est une proposition, aucune route d'écriture directe n'existe dans llm_bridge (grep d'imports = preuve de vie). Recette prevue (rév. 5, OPT-2 16/12) : le moulage des candidats pré-contraints dépend de la TBox exposition modélisée en P10 — motif daté : arbitrages.json 16/12 ; en P9, la preuve de vie propose-only est recettée au socle (grep d'imports + régime HITL). | prevue |
| `EXG-FWK-P9-LLM_2` | HW | ✅ | Autodétection Runtime Local | Détection automatique d'un runtime local (ollama / llama.cpp) au démarrage ; sans runtime, bascule silencieuse en mode dégradé — jamais d'appel API externe (air-gapped strict). | Sans runtime : démarrage en mode dégradé sans erreur ; test SIDEBAR présence runtime simulé | auto |
| `EXG-FWK-P9-LLM_3` | SE | ✅ | Mode Dégradé Templates Figés | Le mode dégradé produit des recommandations determinedistes depuis des templates figés (resserrer le filtrage / durcir l'OS) — reproductible, zéro coût d'inférence. | Recommandation identique bit-à-bit sur deux exécutions en mode dégradé | auto |
| `EXG-FWK-P9-FRG_1` | IN | ✅ | Pipeline Frugal (non fonctionnelle transversale) | L'ingestion et les traitements s'exécutent en tâches séquentielles bornées : RAM bornée par tâche, taille de lot fixée, reprise sur checkpoint — capture sélective, jamais de requête ciblée source (ARCHITECTURE, § Frugalité face aux volumes externes). | Recette : ingestion d'un delta avec checkpoint interrompu puis repris (aucune perte, mémoire mesurée sous seuil) | auto |
| `EXG-FWK-P9-RAP_1` | MET | ✅ | Rapport Évolutionné Vulnérabilité × Exploitabilité | Le rapport affiche deux colonnes par finding (vulnérabilité, exploitabilité par contexte) avec hiérarchisation différenciée CTXT1 > CTXT2 > CTXT3 — exigence déclarée ici (canonique, candidat acté 18/11), réalisée en P11 avec la métrique P10 ; P11 y renvoie. | Rappel : la recette complète (table CTXT1/CTXT2/CTXT3, priorités P1-P4) se recette en P11 avec le fil directeur (SCENARIO §6, recette de bout en bout — RAP_1) | inspection |
<!-- /GENERATED:TABLE_EXG -->
