---
cssclasses: doc-cartedoc
TLP: CLEAR
---

![[NAV_DOCUMENTS]]
***Carte de pilotage documentaire***

**Rôle de cette page.** Antisèche du projet (quick-start / cheat sheet) : **une sélection déclarée**, pas une source. Deux contenus — les principes essentiels (vue des EXG de gouvernance, §1) et l'index des documents (§2-§3). Critère de sélection : ce qu'un contributeur doit avoir en tête avant sa première contribution. Toute création, abrogation ou déplacement de document s'y répercute (jamais de suppression silencieuse). **L'état du projet** (registres, couverture, dette) vit dans l'ATELIER ; le mode d'emploi complet vit dans `README_METHODE` — cette page n'est ni l'un ni l'autre. Dernière mise à jour : 2026-12-23 (BRIQUE_5S_1 — cadrage P11 : `Phase11_content.md` créé, spec `SPC-FWK-P11-GardABox` posée ; renvois corpus LLM corrigés vers ARCHITECTURE §7).

## 1. Principes essentiels (vue : titres → domiciles)

> **Loi mère : on ne recopie jamais une information de référence.** On la déclare (domicile unique), on la projette (vue), ou on y renvoie. Les quinze règles ci-dessous en sont les instances.
> **Vue déclarée.** Source : registre des exigences (`GOU_*`) · Angle : sélection pour première contribution · Zoom : nom + formule. Toute règle a pour domicile une EXG — jamais un document de pilotage. Rapatriement complété le 2026-12-09 (commit 5914c5a, GOU_23..36) ; le principe 11 est scindé : la casse vit dans `GOU_9`, le fail-fast dans `GOU_32`.

|  #  | Règle : formule                                                                                                                      | Domicile (EXG)                |
| :-: | :----------------------------------------------------------------------------------------------------------------------------------- | :---------------------------- |
|  1  | **Domicile unique** : une information de référence vit dans un seul fichier ; toute autre occurrence est vue ou renvoi               | `EXG-FWK-P1-GOU_23`           |
|  2  | **Une vue ne recopie jamais** : elle projette sa Référence, déclarée en tête (Source · Angle · Zoom)                                 | `EXG-FWK-P1-GOU_24`           |
|  3  | **Zéro état recopié** : versions, compteurs, statuts renvoient à leur source                                                         | `EXG-FWK-P1-GOU_25`           |
|  4  | **Un README par répertoire** : le local renvoie au global                                                                            | `EXG-FWK-P1-GOU_26`           |
|  5  | **Capitalisation** : FWK déclare principes et contrats, TEC instancie ; promotion par arbitrage explicite seulement                  | `EXG-FWK-P1-GOU_27`           |
|  6  | **Niveaux de test** : déclarés (`test_niveau`), vérifiés avant commit                                                                | `EXG-FWK-P1-GOU_28`           |
|  7  | **Noms sans numéros** : casse signal (MAJUSCULES = document de référence)                                                            | `EXG-FWK-P1-GOU_29`           |
|  8  | **La saga précède** : le scénario ne déclare rien ; les specs font foi                                                               | `EXG-FWK-P1-GOU_30`           |
|  9  | **Ancre EXG** : toute fonction `test_*` cite un ID complet du registre dans son docstring                                            | `EXG-FWK-P1-GOU_9`            |
| 10  | **Arbitrages centralisés** : la règle est une EXG, le contenu vit dans `arbitrages.json`                                             | `EXG-FWK-P1-GOU_31`           |
| 11  | **Casse et fail-fast** : IDs en MAJUSCULES ; un build invalide s'interrompt, jamais de perte silencieuse                             | `GOU_9` + `EXG-FWK-P1-GOU_32` |
| 12  | **Localisabilité des tests** : basename unique `test_*.py`, famille fonctionnelle ou architecturale, phase portée par les ancres EXG | `EXG-FWK-P1-GOU_33`           |
| 13  | **La preuve rejoint la déclaration** : pas d'ancrage par complaisance                                                                | `EXG-FWK-P1-GOU_34`           |
| 14  | **Localisation unique des scripts de tests** sous `03-Application/Test/`                                                             | `EXG-FWK-P1-GOU_35`           |
| 15  | **Le frontmatter des SPEC est l'unique déclaration valide** : tables et vues sont générées                                           | `EXG-FWK-P1-GOU_36`           |

## 2. Parcours de lecture

### Brève introduction par les principaux documents de référence:


1. [[README]] — **Vitrine** : vision, triptyque, badges, quickstart.
2. [[CARTE_DOCUMENTS]] — **ou suis-je**: fournit les premiers repères, contribue au Quick Start.
3. [[SCENARIO]] — **Saga** : l'histoire humaine qui motive tout. Un chapitre par vague. Amont narratif, ne déclare rien.
4. [[ROADMAP]] — **Trajectoire** : la saga découpée en vagues, statuts, table des vagues unique.
5. [[ATELIER]] — **Le quoi** : Les Spécification et exigences ainsi que leur couverture.
6. [[ARCHITECTURE]] — **Le comment produit** : Au sens de comment l'application répond.
7. [[README_METHODE]] — **Le comment méthodologique**
8. Les specs `SPC-*.md` + [[registry_exigences.json|registre des exigences]] — **Les exigences** : déclaration humaine / index machine généré.


## 3. Inventaire des documents de pilotage

Colonne **Référence** : `Référence (lui-même)` = le document est une référence (domicile de ses affirmations) ; `→ X` = le document est une vue, sa source est X.

|  #  | Localisation & nom                               | Rôle étanche                                                                                                                                    | Référence                                                                       | Statut                                                                                                |
| :-: | :----------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------ | :---------------------------------------------------------------------------------------------------- |
|  1  | `/README.md`                                     | Vision, triptyque, badges, quickstart, renvois                                                                                                  | → ROADMAP + README_METHODE                                                      | 🟢 Actif                                                                                              |
|  2  | `/00-…/SCENARIO.md`                              | Cas d'usage de bout en bout servant à comprendre et illustrer les exigences                                                                     | → Specs + Architecture                                                          | 🔴 Actif — à alléger (titre dupliqué, §6 candidats EXG → renvoi registre)                             |
|  3  | `/00-…/ROADMAP.md`                               | Trajectoire par vagues/phases + statuts ; table des vagues unique                                                                               | → Specs                                                                         | 🔴 Actif — à remettre à son rôle (§4 → renvois, vue corpus LLM → abrogée au profit d'ARCHITECTURE §7) |
|  4  | `/01-…/Architecture.md`                          | Architecture canonique : missions, assistances, vocabulaire, règles de nommage, vue corpus LLM (§7)                                             | Référence (lui-même)                                                            | 🟢 Actif — prochain passage au régime EXG (phase P0)                                                  |
|  5  | `/01-…/ATELIER.md`                               | Pilotage opérationnel : dashboard, couverture, arbitrages, règles corpus                                                                        | → Registres + arbitrages.json                                                   | 🟢 Actif — les règles corpus y seront rapatriées en EXG (5S)                                          |
|  6  | `/01-…/<type>/SPC-*.md`                          | Déclaration humaine des exigences (frontmatter = déclaration ; table §4 = vue générée)                                                          | Référence (elle-même)                                                           | 🟢 Actif — fm canon (principe 15)                                                                     |
|  7  | `…/registry_exigences.json`                      | Index machine **généré**. Jamais édité à la main ; versionné à la main (`--version vN`, acte de publication)                                    | → Specs                                                                         | 🟢 Généré — versions et comptes : voir le registre                                                    |
|  8  | `…/registry_tests.json`                          | Index machine **généré** des tests ; miroir du registre des exigences côté preuve ; garde-fous (ancres fantômes, giron, dette de couverture)    | → Suites pytest                                                                 | 🟢 Généré — dette de couverture : voir la vue ancrages                                                |
|  9  | `…/arbitrages.json`                              | Historisation unique des décisions humaines (abrogations, conservations, overrides, promotions TEC→FWK)                                         | Référence (lui-même)                                                            | 🟢 Actif                                                                                              |
| 10  | `/00-…/README_METHODE.md`                        | Méthodologie de développement : cycle en V, pipeline artefacts, dictionnaire « qui remplit quoi », mécanismes de consolidation, niveaux de test | Référence (lui-même)                                                            | 🟢 Actif                                                                                              |
| 11  | `/00-…/GRAPHE_METHODE.md`                        | Note méthodologique : le cycle en V et ses deux V emboîtés, schéma, lexique                                                                     | → README_METHODE                                                                | 🟡 À créer                                                                                            |
| 12  | `/CARTE_DOCUMENTS.md` (cette page)               | Antisèche : sélection de principes (§1, vue) + index des documents                                                                              | Référence (lui-même, pour l'index)                                              | 🟡 En 5S (2026-12)                                                                                    |
| 13  | `01-…/VUE_EXIGENCES_LLM.md`                      | Vue des exigences dont le public visé contient un assistant LLM                                                                                 | → Registre des exigences (`GOU_*`)                                              | 🟢 Actif  manuel<br>en attente<br>`public_vise`                                                       |
| 14  | `/vue_ancrages_tests.md`                         | Vue générée : ancrages test↔EXG, ancres fantômes, tests nus                                                                                     | → Registres                                                                     | 🟢 Générée                                                                                            |
| 15  | `/vue_domaines.md`                               | Vue générée didactique : table par domaine (EXG, ancrées, dette)                                                                                | → Registres                                                                     | 🟢 Générée                                                                                            |
| 16  | `/04-Scripts/build_all.py` <br>(hook pre-commit) | Point d'entrée unique : régénère toutes les vues à chaque commit (idempotent) ; one-shots exécutés puis supprimés                               | Référence (lui-même, point d'entrée des scripts)                                | 🟢 Actif                                                                                              |
| 17  | `/00-…/Templates/`                               | Gabarit normatif des specs (frontmatter `type: spec`)                                                                                           | Référence (lui-même)                                                            | 🟢 Actif                                                                                              |
| 18  | README_Gestion (v3) *(supprimé)*                 | —                                                                                                                                               | Doublon de #10 — suppression sèche (2026-12-13), le contenu vivant est dans #10 | ⚪ Supprimé                                                                                            |
| 19  | `/06-Archives/`                                  | Historique des documents clos, bannières d'abrogation explicite                                                                                 | —                                                                               | 🟢 Actif                                                                                              |
| 20  | /NAV_DOCUMENTS.md                                |                                                                                                                                                 |                                                                                 | 🟢 Actif                                                                                              |
| 21  | registry_modules.json                            | Vue générée : registre des modules core/ (nature, rôle, EXG tracées)                                                                            | `→ Docstrings core/`                                                            | `🟢 Générée — ne jamais éditer`                                                                       |
| 22  | /00-…/Tuto/TUTO_CADRAGE-SPEC                     | Tutoriel                                                                                                                                        |                                                                                 | 🟢 Actif                                                                                              |
| 23  | /00-…/Tuto/TUTO_REVUE_ARCHI                      | Tutoriel                                                                                                                                        |                                                                                 | 🟢 Actif                                                                                              |
| 24  | /00-…/Tuto/TUTO_DEV_BRIQUE                       | Tutoriel                                                                                                                                        |                                                                                 | 🟢 Actif                                                                                              |
| 25  | /00-…/Tuto/TUTO_RECETTE-BACKEND                  | Tutoriel                                                                                                                                        |                                                                                 | 🟢 Actif                                                                                              |
| 26  | /00-…/Tuto/TUTO_INTEGRATION                      | Tutoriel                                                                                                                                        |                                                                                 | 🟢 Actif                                                                                              |
| 27  | /00-…/Tuto/TUTO_RETRO-5S                         | Tutoriel                                                                                                                                        |                                                                                 | 🟢 Actif                                                                                              |

## 4. Vue corpus LLM : où la trouver, quoi partager

Le **pack de démarrage à froid** à fournir à tout assistant IA en début de session :

1. `ARCHITECTURE.md` §7 « Vue condensée pour l'assistant de développement (corpus LLM) » (format TSV) — le condensé du projet : architecture, vocabulaire, missions ;
2. `VUE_EXIGENCES_LLM.md` — le contrat de l'assistant : les règles qu'il doit tenir en travaillant ;
3. `registry_exigences.json` — si la tâche touche aux exigences (index machine, lisible directement) ;
4. `registry_tests.json` — si la tâche touche aux tests ou aux preuves (miroir côté recette) ;
5. `vue_domaines.md` — si la tâche touche à la couverture ou à la dette.
6. `ROADMAP.md` (§ Vagues & phases, statut de la phase active) — si la tâche touche
   à la trajectoire ou au planning.

Le pack amorce : la trajectoire et le récit se lisent aussi à la demande dans ROADMAP
et SCENARIO (documents actifs) ; le pack n'est pas une exhaustivité.

Toutes sont régénérées : toujours prendre la version du dernier commit. Un assistant qui travaille en continu avec un coffre de connaissances (démarrage à chaud) s'en passe — mais le pack reste le bootstrap de référence, indépendant de tout outil.

## 5. Structure du répertoire
```
DKG-CYBERSEC/
├── 00-Projet/                          # Gouvernance, Roadmap, scénario, templates
├── 01-Principes_Spécifications/        # Spécifications (SPC-*) et registres vivants
├── 02-Donnees/                         # Artefacts RDF Turtle (.ttl), zones TLP Master
├── 03-Application/                     # Outillage Python, agents IA, API Gateway, PyTest
|     └── Test/                         # Scripts de test
└── 04-Scripts/                         # Scripts de build et de generation
```

👉 **[CARTE_DOCUMENTS.md](CARTE_DOCUMENTS.md)** — l'antisèche du projet : principes essentiels, parcours de lecture, inventaire et rôles de tous les documents.
