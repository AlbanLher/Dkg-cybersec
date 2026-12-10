# CARTE_DOCUMENTS — Carte de pilotage documentaire

> **Rôle de cette page.** Antisèche du projet (quick-start / cheat sheet) : **une sélection déclarée**, pas une source. Deux contenus — les principes essentiels (vue de GOUVERNANCE + ATELIER, §1) et l'index des documents (§2-§3). Critère de sélection : ce qu'un contributeur doit avoir en tête avant sa première contribution. Toute création, abrogation ou déplacement de document s'y répercute (jamais de suppression silencieuse). **L'état du projet** (registres, couverture, dette) vit dans l'ATELIER ; le mode d'emploi complet vit dans `README_METHODE` — cette page n'est ni l'un ni l'autre. Dernière mise à jour : 2026-12-09 (5S en cours).

## 1. Principes essentiels (vue : titres → domiciles)

> **Loi mère : on ne recopie jamais une information de référence.** On la déclare (domicile unique), on la projette (vue), ou on y renvoie. Les quinze règles ci-dessous en sont les instances.
>
> **Vue déclarée.** Source : registre des exigences (`GOU_*`) · Angle : sélection pour première contribution · Zoom : nom + formule. Toute règle a pour domicile une EXG — jamais un document de pilotage. Rapatriement complété le 2026-12-09 (commit 5914c5a, GOU_23..36) ; le principe 11 est scindé : la casse vit dans `GOU_9`, le fail-fast dans `GOU_32`.

| # | Règle : formule | Domicile (EXG) |
| :--: | :--- | :--- |
| 1 | **Domicile unique** : une information de référence vit dans un seul fichier ; toute autre occurrence est vue ou renvoi | `EXG-FWK-P1-GOU_23` |
| 2 | **Une vue ne recopie jamais** : elle projette sa Référence, déclarée en tête (Source · Angle · Zoom) | `EXG-FWK-P1-GOU_24` |
| 3 | **Zéro état recopié** : versions, compteurs, statuts renvoient à leur source | `EXG-FWK-P1-GOU_25` |
| 4 | **Un README par répertoire** : le local renvoie au global | `EXG-FWK-P1-GOU_26` |
| 5 | **Capitalisation** : FWK déclare principes et contrats, TEC instancie ; promotion par arbitrage explicite seulement | `EXG-FWK-P1-GOU_27` |
| 6 | **Niveaux de test** : déclarés (`test_niveau`), vérifiés avant commit | `EXG-FWK-P1-GOU_28` |
| 7 | **Noms sans numéros** : casse signal (MAJUSCULES = document de référence) | `EXG-FWK-P1-GOU_29` |
| 8 | **La saga précède** : le scénario ne déclare rien ; les specs font foi | `EXG-FWK-P1-GOU_30` |
| 9 | **Ancre EXG** : toute fonction `test_*` cite un ID complet du registre dans son docstring | `EXG-FWK-P1-GOU_9` |
| 10 | **Arbitrages centralisés** : la règle est une EXG, le contenu vit dans `arbitrages.json` | `EXG-FWK-P1-GOU_31` |
| 11 | **Casse et fail-fast** : IDs en MAJUSCULES ; un build invalide s'interrompt, jamais de perte silencieuse | `GOU_9` + `EXG-FWK-P1-GOU_32` |
| 12 | **Nommage des scripts de test** : `test_phase<N>_<suite>.py` | `EXG-FWK-P1-GOU_33` |
| 13 | **La preuve rejoint la déclaration** : pas d'ancrage par complaisance | `EXG-FWK-P1-GOU_34` |
| 14 | **Giron unique** : tout test vit dans `03-Application/Test/` | `EXG-FWK-P1-GOU_35` |
| 15 | **Le frontmatter est l'unique déclaration** : tables et vues sont générées, jamais éditées | `EXG-FWK-P1-GOU_36` |

## 2. Le parcours de lecture (ordre, pas niveaux)

Les niveaux numérotés (M, 0, 0.bis, 1-5…) ont été **supprimés (5S, acté 2026-12-08)** : avec un document par niveau, le numéro ne portait plus aucune information que l'ordre de la liste ne donne déjà. Ce qui reste porteur de sens : **l'ordre de lecture** (la liste ci-dessous) et les **rôles binaires** portés par l'inventaire §3 (canon/généré, lecteur/contributeur, déclaration/index).

Un visiteur lit dans cet ordre, chaque document répondant à la question soulevée par le précédent :

1. `README.md` (racine) — **Vitrine** : vision, triptyque, badges, quickstart.
2. `00-Projet/SCENARIO.md` — **Saga** : l'histoire humaine qui motive tout. Un chapitre par vague. Amont narratif, déclare rien.
3. `00-Projet/ROADMAP.md` — **Trajectoire** : la saga découpée en vagues, statuts, table des vagues unique.
4. `ARCHITECTURE.md` (01) — **Le quoi** : architecture canonique, vocabulaire, règles de nommage, vue LLM unique (§8).
5. `ATELIER.md` (01) — **Le pilotage** : dashboard, couverture, arbitrages, règles corpus.
6. `SPC-*.md` + `registry_exigences.json` (01) — **Le canon** : déclaration humaine / index machine généré.

Hors parcours, deux familles par rôle :

- **Vues (jamais éditées)** : vue LLM (Architecture §8, unique) · vues dataviewjs (Atelier) · vues générées (`vue_ancrages_tests`, `vue_domaines`, tables §4 des specs, `registry_tests.json`).
- **Méta (pour le contributeur)** : `README_METHODE.md` + `GRAPHE_METHODE.md` (00-Projet) : le mode d'emploi du projet (cycle en V, pipeline, qui remplit quoi). Ne racontent aucun état du terrain.

## 3. Inventaire des documents de pilotage

| # | Titre | Localisation | Rôle étanche | Source canonique | Statut |
| :--: | :--- | :--- | :--- | :--- | :--- |
| 1 | README (vitrine projet) | `/README.md` | Vision, triptyque, badges, quickstart, renvois | Roadmap + README_METHODE | 🟢 Actif — à alléger (table des vagues → renvoi Roadmap) |
| 2 | **README_METHODE** (ex-README_Gestion…VModel v3) | `/README_METHODE.md` **à créer** (copie de la v3 livrée) | Méthodologie de développement : cycle en V, pipeline artefacts, dictionnaire « qui remplit quoi », descente du V, niveaux de test | Lui-même (niveau M) | 🟡 À poser |
| 3 | CARTE_DOCUMENTS | `/CARTE_DOCUMENTS.md` (cette page) | Index global : rôles, localisations, angles, statuts | Lui-même | 🟡 À poser |
| 4 | Roadmap | `/00-Projet/ROADMAP.md` | Trajectoire par vagues/phases + statuts ; table des vagues unique | Specs | 🔴 Actif — à remettre à son rôle (§4 → renvois, §5 Vue LLM → abrogée au profit de ARCHITECTURE §8) |
| 5 | Atelier — Gestion Exigences & Tests | `/01-Principes_Spécifications/ATELIER.md` (v3.8) | Pilotage opérationnel : dashboard, couverture, arbitrages (§4), règles corpus (§7) | Registre + arbitrages.json | 🟢 Actif — référence pour les règles |
| 6 | Architecture | `…/Architecture.md` | Architecture canonique : missions SOC_1, assistances, vocabulaire canonique, règles de nommage, **vue LLM unique (§8)** | Lui-même | 🟢 Actif — prochain passage au régime EXG (phase P0, `EXG-FWK-P0-ARC_n`) |
| 7 | Scénario Fil Directeur | `/00-Projet/SCENARIO.md` | Scénario d'usage de bout en bout (démo) | Specs + Architecture | 🔴 Actif — à alléger (titre dupliqué, §6 candidats EXG → renvoi registre, « v2.5 » → v2.15) |
| 7bis | Graphe de la Méthode | `/00-Projet/GRAPHE_METHODE.md` | Note méthodologique : le cycle en V et ses deux V emboîtés, schéma SVG, lexique | README_METHODE | 🟡 À créer (ex-01.4, renommé) |
| 8 | Registre des exigences | `…/registry_exigences.json` | Index machine **généré** (build_registry.py v5). Jamais édité à la main | Specs | 🟢 Généré — **v2.19, 103 EXG** ; incidents résolus (EOL_01, HAB_P6, casse DEM_4B) ; **fail-fast** posé ; passe MET/TEC refermée (9 EXG de tables orphelines déclarées) |
| 9 | Arbitrages | `…/arbitrages.json` | Décisions humaines (HAB_3, com_1, SIL_1, inc_1, soc_1, DEM_1, **CTI_2 2026-12-08**) — dont **promotions TEC→Framework** (règle §1.5) | Humain | 🟢 Actif |
| 9bis | **Registre des tests** | `…/registry_tests.json` | Index machine **généré** des tests : nom, suite, docstring `Recette : EXG-…`, marqueurs, domaine. Miroir du registre des exigences côté preuve. Garde-fous : ancre vers EXG inconnue ⚠️ · test sans ancrage ⚠️ · test hors giron ⚠️ · EXG recette=auto sans test (dette de couverture) | Suites pytest via `build_tests_registry.py` | 🟢 Généré — **141/141 tests = miroir exact du plancher**, régénéré à chaque commit (version auto) ; dette de couverture : 26 EXG recette auto sans test, inventoriées |
| 20 | **Vue par domaine** | `…/vue_domaines.md` | Vue générée **didactique** : table par domaine (EXG, ancrées, dette, phases) + carte Mermaid domaines→dettes | Registres (exigences + tests) | 🟢 Générée (2026-12-09, doctrine 15) |
| 21 | **Orchestration des générations** | `scripts/build_all.py` (appelé par le hook pre-commit) | Point d'entrée unique : régénère tables §4, vue ancrages, registre tests, vue domaines à **chaque commit** (idempotent) ; `registry_exigences.json` seul versionné à la main (`--version vN`, acte de publication) ; one-shots exécutés puis supprimés, jamais commités | Scripts | 🟢 Actif (hook, 2026-12-09) |
| 10 | README_Gestion (v3, copie actuelle) | `/01-Principes_Spécifications/…README_Gestion…VModel.md` | Doublon de #2 après pose de README_METHODE | — | ⚪ À abroger en faveur de #2 (bannière de renvoi) |
| 11 | Cadrage P9 Backlog | `/00-Projet/phases/Phase9/…` | Cadrage de vague close (B1-B4 exécutés, §6 clôturé 23/11) | — | ⚪ Clos — **à archiver** en `06-Archives/Cadrages/` avec bannière « clos, ne plus éditer » |
| 12 | README_00 | `/00-Projet/README_00-.md` | Ancienne vitrine (vision antérieure : Neo4j en pilier, SPEC-00, Phases_Projet.md, répertoires Phase1/Phase2) | — | ⚪ **Fossile** — contredit README.md et la doctrine de sobriété W3C pur ; à archiver avec bannière historique |
| 13 | README_02 | `/02-Donnees/README_02-.md` | Note technique (import config.py après déplacement de script) — pas une carte de répertoire | config.py | 🔴 À réécrire en vrai README de 02-Donnees (rôle, contenu Master/Snapshots, TLP, renvois) ; la note sys.path va dans un commentaire du script ou un REX |
| 14 | README_03 | `/03-Application/README_03-.md` | Carte locale 03-Application : rôle pivot de config.py (SSOT, Seiton/Seiketsu), filtre d'attention, CI | config.py | 🟡 Actif — vérifier les chemins `Phase1/Phase2` cités vs arborescence actuelle |
| 15 | Specs `SPC-*.md` | `01-Principes_Spécifications/{TRANSVERSAL,USECASE_METIER,USECASE_TECHNIQUE}/` | Canon : déclaration humaine des exigences (table §4 = canon, frontmatter = vue machine) | Humain | 🟢 Actif — **103 EXG collectées = déclarées** ; FWK + MET/TEC audités (casse, parité fm/table, giron unique) ; vue ancrages à nus 0 |
| 16 | Templates de spec | `/00-Projet/Templates/` | Gabarit normatif des specs (frontmatter `type: spec` obligatoire) | — | 🟢 Actif |
| 17 | Archives | `/06-Archives/` | Historique des documents clos, bannières d'abrogation explicite | — | 🟢 Actif |

## 4. Vues LLM : une seule, canonique

- **Canonique** : `01.2 Architecture §8` (TSV). Toute demande de « vue LLM » renvoie là.
- **Abrogées** : Roadmap §5 (bloc géant) et README.md §2.2 (prompts) → remplacés par un renvoi d'une ligne.
- Une nouvelle vue (ex. « vue LLM tests », « vue LLM données ») n'est légitime que si elle projette un canon différent, avec son bloc `Source · Angle · Zoom` en tête.

## 5. Règle de maintenance

À chaque commit documentaire : mettre à jour la ligne concernée de la §3 (statut, version, localisation). À chaque fermeture de vague : mettre à jour la date/compteurs de l'en-tête de cette page uniquement — nulle part ailleurs.