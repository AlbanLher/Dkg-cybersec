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
- [ ] ARCHITECTURE.md — vocabulaire canonique, conventions de calcul, frugalité structurelle

## Périmètre d'action
- Répertoires : `00-Projet/phases/PhaseX/`, `01-Principes_Spécifications/`, `03-Application/config.py`.
- Objectif : réaligner le terrain, valider les pré-requis, définir le périmètre fonctionnel, formaliser les SPEC et le schéma des données d'entrée.

## 📋 Check-list Cadrage

### Étape 0 — Réalignement (AVANT toute spécification du neuf)
- [ ] **Gatekeeper Phase N-1 :** phase N-1 clôturée (100% PASSED ; si la clôture de scope impose un arbitrage, vérifier qu'il est **documenté**), OU phase N reprise avec acquis documenté dans `Phase_Content.md` (revendication explicite, ex. Lot A ≠ Lot B) ; le **plancher NonReg courant** (voir ATELIER) est vert avant d'ouvrir.
- [ ] **Récit métier** → SCENARIO §4 (scénario sur le patron 5 temps) pour le terrain, §6 (niveau haut de la vague en cours) pour la ligne d'étape ; le **détail vivant de phase** vit dans `Phase_Content.md` (§5 = vagues passées figées, ne pas y écrire) ;
- [ ] **Questions ouvertes et EXG**    → les spec de la phase ; 
- [ ] **Design/conventions** → ARCHITECTURE
- [ ] **Purge du registre :** aucun doublon d'EXG (une exigence = une déclaration canonique) ; les EXG déclarées entrent en `recette: prevue`   et ne passent PASSED qu'avec preuve de commits.
- [ ] **Clore les questions ouvertes** du backlog (chacune reçoit sa décision écrite ; une question non tranchée devient un arbitrage traçable).
- [ ] **Vérification GOU_4 :** inventorier les EXG candidates vs le budget (~10 EXG nouvelles / 3 sessions) ; **split au cadrage si dépassement**.

### Étape 1 — Fonctionnel → Design
- [ ] **Inventaire SSOT :** constantes existantes à réutiliser dans `config.py` et nouvelles à déclarer (chemins, namespaces, seuils). Jamais de duplicata.
- [ ] **Scénario métier & données d'entrée :** histoire métier consistante et schémas d'entrée figés, données synthétiques si nécessaire.
- [ ] **Modélisation sémantique :** structure TBox/ABox cible (domaines, ranges, cardinalités, marquage TLP). Vocabulaire canonique : se reporter à ARCHITECTURE, § « 3. Vocabulaire canonique et Qui Fait Quoi » (fourni dans le pack) — ABox Interne (TLP:RED) / ABox Externe (TLP:CLEAR) ; zones Master dans `config.py` (SSOT des chemins).
- [ ] **Design données de sortie :** mise à jour proposée de `config.py`.
- [ ] **Alignement fil directeur :** chaque brique cadrée fait avancer une étape identifiable du fil (SCENARIO §6) ; la ligne de la brique est reportée dans la table « assistances visées / scénario illustrateur » de la vague en cours.


### Étape 2 — Artefacts de cadrage obligatoires
- [ ] `Phase_Content.md` — **zone de travail vivante de la phase active** (objectifs, étapes, livrables, carnet de reprise).
    À la clôture : récit condensé → SCENARIO §6, design → ARCHITECTURE, contrats → les spec ; le fichier devient alors historique. _(Memo_UseCase abrogés — ne pas en créer.)_
- [ ] SCENARIO §4 (scénario sur le patron 5 temps ; le flux Mermaid éventuel vit avec le récit qui le porte)
- [ ] Spécifications dans les trois sous-répertoires stricts, chaque EXG avec son champ `recette: auto | visuelle | inspection | prevue`
- [ ] **Registre versionné :** montée de version (`--version vN`, acte de publication) en même temps que la pose de la spec ; dry-run relu avant pose (rapport : nouvelles, disparues, modifiées).
- [ ] **Backlog rebaseliné** : chaque item reçoit son EXG, son lot, son étape bornée — le backlog devient le carnet de session.

*(Interdiction de produire du code applicatif dans ce step — loi de séparation brique/application ; l'étape REVUE_ARCHI vient après la pose de la spec.)*