---
cssclasses: doc-projet
TLP: CLEAR
---
**Rétrospective 5S, Rejeu & Clôture (`[CONTEXT: RETRO-5S]`)**

Contrat : `VUE_EXIGENCES_LLM` — fraction applicable `[CONTEXT: RETRO-5S]`.
Jumeau humain : `00-Projet/Tutos/TUTO_RETRO-5S.md`.
Fichiers à joindre : ci-dessous ; à défaut, demander. État des lieux avant tout geste.

## 📌 Fichiers à joindre obligatoirement :
1. Résultat complet du `pytest` (NonReg au plancher courant, inclus)
2. `03-Application/config.py`
3. `ROADMAP.md` (vagues, statuts) + `README.md` (vitrine — statuts conformes à sa forme allégée : renvoi vers ROADMAP, pas de doublon de table)
4. Les diffs générés par le rejeu des zones Master concernées
5. Le backlog de la phase (carnet de session)

## Périmètre d'action
- Répertoires : `02-Donnees/Master_Transversal/`, `00-Projet/`, `01-Principes_Spécifications/`, `03-Application/`.
- Objectif : **rejeu témoin** sur les zones Master, deltas, nettoyage 5S, avancement à jour, clôture par arbitrage documenté.

## 📋 Check-list 5S
- [ ] **Rejeu témoin (AVANT tout commit de zone Master) :** régénérer les artefacts `.ttl` depuis `03-Application/phases/PhaseX/`, comparer au
      Master courant, n'accepter que le delta attendu (doctrine delta Master direct — Snapshots_Phases abrogé).
- [ ] **Grep de sûreté sur le diff :** distinguer le bruit attendu (re-ID de
      BNodes déterministes, score MiniLM flottant) d'un vrai rajeunissement générationnel. Un Master jamais rejouable à l'identique = suspect de
      pollution manuelle — à auditer, pas à commiter. **Troisième cas (leçon P9, 17/12) : le rattrapage cumulatif attendu** — un delta non nul peut être le comportement documenté du générateur (ex. ingestion par delta idempotente : +1 record manquant au 1er appel, +0 ensuite, volume stable). Il se prouve par deux témoins : le comportement déjà consigné en recette, et le croisement avec le témoin observable documenté (frontière de phase / § témoins du Phase_Content) — un vivant en retard sur son témoin se révèle au rejeu. Accepter ou restaurer tranche chez l'humain, avec la preuve jointe.
- [ ] **Delta Master :** fusion ABROGÉE ; un delta = un delta. Zones Master :
      voir `config.py` (SSOT des chemins).
- [ ] **Vue générée à la demande :** `core/mermaid_views.py` (marquée
      « générée, ne pas éditer ») — jamais manuscrite ; miroirs `.md`/`.json` des `.ttl` interdits ; équilibre `subgraph`/`end` après édition Mermaid.
- [ ] **Nettoyage 5S** (règles consolidées de l'atelier) :
  - *Seiton :* synchronisation de `config.py` ; un fichier = un seul groupe cohérent ; nommage canonique et docstring d'en-tête conformes.
  - *Seiso :* purge des `__pycache__` et fichiers errants selon backlog.
  - *Seiketsu :* section « Synthèse de Clôture » de `Phase_Content.md` ; registre purgé et versionné (une exigence = une déclaration ; champ `recette` renseigné ; les EXG `prevue` passent PASSED avec preuve de commits) ; dashboard de couverture relu sur le critère « recetté ».
  - *Sustain :* le **grep d'imports réel** confirme qu'aucun module mort ne survit au tree (`core` n'importe jamais `phases`) ; les items de backlog ne quittent le carnet qu'au NonReg vert (**plancher courant**).
- [ ] **Fichiers vitrines :** (1) statut de la phase dans `ROADMAP.md`
  (🟢 PASSED — clôture de scope : **arbitrage documenté** joint) ; (2) vitrine `README.md` synchronée à sa forme allégée ; (3) `ARCHITECTURE.md` §8 (TSV) actualisé dans le même geste que le canon si le vocabulaire a bougé.
- [ ] **Passe specs :** vérifier que les specs citant des chemins abrogés sont alignées ou tracées au backlog.
- [ ] **Mémoire projet :** consigner au journal les décisions, arbitrages, questions ouvertes et la prochaine étape du fil directeur (SCENARIO) —
  c'est l'amorce de la phase suivante.

## 📤 Livrables attendus
1. Zones Master consolidées en delta (rejeu témoin + grep de sûreté joints)
2. `ROADMAP.md`, `README.md`, `config.py` synchronisés
3. Registre purgé/versionné + `Phase_Content.md` clôturé
4. Backlog soldé (items fermés à NonReg vert, reste re-porté)
5. Journal mémoire projet mis à jour



