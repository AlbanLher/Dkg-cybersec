---
cssclasses: doc-projet
TLP: CLEAR
---

**Cadrage & Spécifications — Phase X (`[CONTEXT: CADRAGE-SPEC]`)**

Contrat : `VUE_EXIGENCES_LLM` — fraction applicable `[CONTEXT: CADRAGE-SPEC]`.
Jumeau humain : `00-Projet/Tutos/TUTO_CADRAGE-SPEC.md`.
Fichiers à joindre : ci-dessous ; à défaut, demander. État des lieux avant tout geste.

## 📌 Fichiers à joindre obligatoirement (demander si absents) :
- [ ] `03-Application/config.py` — état courant du SSOT
- [ ] `ROADMAP.md` — vagues, phases, statut de la phase active
- [ ] `SCENARIO.md` — le fil directeur qui ordonne les briques de la vague
- [ ] Backlog consolidé de la phase active (le carnet de session)
- [ ] Journal de reprise courant (mémoire projet — décisions actées non encore reflétées dans les specs)

## Périmètre d'action
- Répertoires : `00-Projet/phases/PhaseX/`, `01-Principes_Spécifications/`, `03-Application/config.py`.
- Objectif : réaligner le terrain, valider les pré-requis, définir le périmètre fonctionnel, formaliser les SPEC et le schéma des données d'entrée.

## 📋 Check-list Cadrage

### Étape 0 — Réalignement (AVANT toute spécification du neuf)
- [ ] **Gatekeeper Phase N-1 :** clôture 100% PASSED de la phase précédente ;
      si clôture de scope impose un arbitrage, vérifier qu'il est **documenté** ;
      le **plancher NonReg courant** (voir ATELIER) est vert avant d'ouvrir.
- [ ] **Dossier de phase :** `00-Projet/phases/PhaseX/` avec au minimum
      `Phase_Content.md` et `Memo_UseCase_PhaseX.md`.
- [ ] **Purge du registre :** aucun doublon d'EXG (une exigence = une
      déclaration canonique) ; les EXG déclarées entrent en `recette: prevue`
      et ne passent PASSED qu'avec preuve de commits.
- [ ] **Clore les questions ouvertes** du backlog (chacune reçoit sa décision
      écrite ; une question non tranchée devient un arbitrage traçable).
- [ ] **Vérification GOU_4 :** inventorier les EXG candidates vs le budget
      (~10 EXG nouvelles / 3 sessions) ; **split au cadrage si dépassement**.

### Étape 1 — Fonctionnel → Design
- [ ] **Inventaire SSOT :** constantes existantes à réutiliser dans `config.py` et nouvelles à déclarer (chemins, namespaces, seuils). Jamais de duplicata.
- [ ] **Scénario métier & données d'entrée :** histoire métier consistante et schémas d'entrée figés, données synthétiques si nécessaire.
- [ ] **Modélisation sémantique :** structure TBox/ABox cible (domaines, ranges, cardinalités, marquage TLP). Vocabulaire canonique :
      ![[ARCHITECTURE##3. Vocabulaire canonique et Qui Fait Quoi]] —
      ABox Interne (TLP:RED) / ABox Externe (TLP:CLEAR) ; zones Master dans `config.py` (SSOT des chemins).
- [ ] **Design données de sortie :** mise à jour proposée de `config.py`.
- [ ] **Alignement fil directeur :** chaque brique cadrée fait avancer SCENARIO d'une étape identifiable.

### Étape 2 — Artefacts de cadrage obligatoires
- [ ] `Phase_Content.md` (objectifs, étapes, livrables)
- [ ] `Memo_UseCase_PhaseX.md` (scénario métier + flux Mermaid — vérifier l'équilibre `subgraph`/`end` après édition)
- [ ] Spécifications dans les trois sous-répertoires stricts, chaque EXG avec son champ `recette: auto | visuelle | inspection | prevue`
- [ ] **Registre versionné :** montée de version (`--version vN`, acte de publication) en même temps que la pose de la spec ; dry-run relu avant pose (rapport : nouvelles, disparues, modifiées).
- [ ] **Backlog rebaseliné** : chaque item reçoit son EXG, son lot, son étape bornée — le backlog devient le carnet de session.

*(Interdiction de produire du code applicatif dans ce step — loi de séparation brique/application ; l'étape REVUE_ARCHI vient après la pose de la spec.)*