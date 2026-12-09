# CARTE_DOCUMENTS — Carte de pilotage documentaire

> **Rôle de cette page.** Index unique des documents de pilotage : titre, localisation, rôle étanche, angle/zoom, source canonique projetée, statut. Toute création, abrogation ou déplacement de document se répercute ici (jamais de suppression silencieuse). Dernière mise à jour : 2026-12-09 (doctrine 15 orchestrée) · registre exigences v2.21 · 103 EXG · registre tests (141/141) · NonReg 141 passed · vue ancrages 67/0/0/0 · **doctrine 15 posée : fm = canon unique, tables et vues générées par `build_all.py` (hook pre-commit)** · dette de couverture : 26 EXG.

## 1. Doctrine : vérités canoniques + vues déclarées

1. **Un contenu = un fichier canonique** (Règle 1 de l'Atelier 01.1 §7). Le canon ne bouge pas.
2. **Une vue est une projection déclarée, jamais une copie.** Toute vue porte en tête : `Source: <canon> · Angle: <perspective> · Zoom: <niveau>`. Elle ne contient rien qui n'existe pas dans sa source ; si un contenu manque, on enrichit d'abord la source.
3. **Aucune donnée d'état (versions, compteurs, statuts de phase) n'est recopiée** dans un document de présentation : on renvoie à la source (registre, Roadmap). Les chiffres recopiés divergent, comme le prouvent les « v2.5 / 130 passed » périmés constatés en 2026-12.
4. **Chaque répertoire porte son `README_#.md`** : carte locale (rôle du répertoire, inventaire, renvois). Cette carte est la vue globale ; le local renvoie au global.
5. **Règle de capitalisation (actée 2026-12-03)** : Framework (`EXG-FWK-*`) ne capitalise que des **principes et des contrats**, jamais d'instanciation du cas d'usage. TEC instancie le cas d'usage ; une brique TEC n'est **promue Framework que par arbitrage explicite** dans `arbitrages.json` (critère : réutilisable tel quel par un autre cas d'usage), jamais par déplacement silencieux. Le domaine (CT/IN/SE vs TEC/HW) fait foi pour la frontière fonctionnel/architecture ; l'hésitation se trace dans la spec ou l'arbitrage.
6. **Niveaux de test déclarés et vérifiés** : chaque EXG peut porter `test_niveau: unit|integration|nonreg` ; le registre des tests vérifie la cohérence marqueur↔déclaration avant commit. Le docstring `Recette : EXG-…` reste l'ancre canonique.
7. **Noms sans numéros (révisé 2026-12-08)** : les décimales (01.1, 01.2, 01.3…) sont **supprimées** : elles étaient des ordinaux d'apparition et brouillaient le sens. Les documents de pilotage portent des noms parlants, triés par rôle : la saga et le graphe de méthode vivent en `00-Projet` (récit et mode d'emploi du projet), l'Atelier et l'Architecture restent en `01-Principes_Spécifications` (au contact des specs). L'ordre de lecture est donné par le parcours §2 (une liste ordonnée, pas des niveaux). Aucun futur document ne reçoit de préfixe numérique. **Casse signal (acté 2026-12-08)** : le nom de base d'un document de référence est en MAJUSCULES (`README`, `ROADMAP`, `SCENARIO`, `GRAPHE_METHODE`, `ATELIER`, `ARCHITECTURE`) ; tout autre document (specs, notes, vues, registres, scripts) s'interdit le tout-majuscules. La casse indique le rôle au lecteur qui parcourt l'arborescence, comme `SPC-` indique une spec.
8. **La saga précède, les specs font foi** : le scénario (01.3) est le fil directeur humain, en amont narratif de la Roadmap (qui découpe l'histoire en vagues). Il ne déclare aucune EXG ; toute exigence vit dans les specs et le registre, seuls canons.
9. **Ancre EXG auto-suffisante et obligatoire (renforcé 2026-12-07, casse actée 2026-12-08, canon inversé 2026-12-09)** : tout docstring de fonction `test_*` exécutée cite **au moins un ID complet** `EXG-<portée>-P<phase>-<CODE>` **présent dans le registre des exigences**, le code du bloc final **en MAJUSCULES** (`AGE_1`, jamais `age_1`). Canon de la déclaration (doctrine 15) : **le frontmatter `exigences:` seul** ; la table « Matrice des EXG » du corps est une **vue générée** (marqueurs GENERATED, régénérée par `build_all.py`, jamais éditée). Abréviations (`mi_1`), ancres fantômes et tests sans référence sont des violations, vérifiées par `scripts/build_vue_ancrages.py` ; regex : `^EXG-(FWK|MET|TEC)-P[0-9]+-[A-Z0-9]+(?:[-_][A-Z0-9]+)*$`.
10. **Trace centralisée des arbitrages (actée 2026-12-08)** : les décisions d'arbitrage vivent **uniquement dans `arbitrages.json`** ; les specs les matérialisent par **ligne ⚰️ datée + UID barré + renvoi**, sans duplication du motif (pas de `mise_a_niveau` redondante). L'UID barré est le signal d'exclusion pour le builder v2 : une ligne `~~EXG-…~~` n'est jamais collectée.
11. **Casse des IDs EXG (actée 2026-12-08, migration exécutée)** : le code d'un ID est **en MAJUSCULES** partout (specs, tests, registre, données) — 18 renommages appliqués (`mi_1`→`MI_1`, `age_1`→`AGE_1`, `DEM_4b`→`DEM_4B`, etc.). Le builder est **fail-fast** : frontmatter YAML invalide ou spec collectée avec 0 exigence = build avorté, jamais de perte silencieuse (leçons des incidents EOL_01 et HAB_P6).
12. **Nommage des fichiers de test (acté 2026-12-08)** : un fichier de test suit le schéma `test_phase<N>_<suite>.py` — la phase dans le nom rend le fichier auto-localisable dans la trajectoire (rétabli en phase 9 : `test_hitm_gateway.py` → `test_phase9_hitm_gateway.py`, etc.). La dérive de nommage est une dette de lisibilité, corrigée par `git mv` + mise à jour du `FILE_DOMAIN_MAPPING` conftest.
13. **La preuve peut précéder la déclaration, mais elle la rejoint (acté 2026-12-08, cas CONFRONTATION_1)** : un test qui recette un comportement déclaré nulle part n'est pas rattachable par complaisance à une EXG approximative — le comportement est **déclaré** (EXG nouvelles dans la spec compétente, ici CON_1/CON_2 en MET-P8), puis le test l'ancre. Les codes de commodité sans canon (R1-R5) disparaissent au profit des IDs déclarés.
14. **Giron unique des tests (acté 2026-12-09)** : tout fichier `test_*.py` vit dans `03-Application/Test/` et suit le schéma `test_phase<N>_<suite>.py`. Le registre des tests scanne tout `03-Application` : tout test hors giron est une violation détectée au build (rapatriement du cas phase 3). Les IDs acceptent les traits d'union dans le code (`T-R_1`) : regex canonique `^EXG-(FWK|MET|TEC)-P[0-9]+-[A-Z0-9]+(?:[-_][A-Z0-9]+)*$`.
15. **Frontmatter = canon unique (acté 2026-12-09)** : la déclaration d'une exigence vit **une seule fois**, dans le frontmatter de sa spec — ce que le builder lit doit être ce que l'humain déclare. La table §4 « Matrice des Exigences » est déclassée en **vue générée** (marqueurs `GENERATED`, régénérée par builder, jamais éditée à la main) ; le §3 ne contient que de la prose (raisons, arbitrages, scénarios), jamais de données d'exigences. Motif : la passe MET/TEC a montré 9 EXG vivant dans les tables, absentes du registre pendant des semaines — deux sources de vérité garantissent la dérive. Même loi pour toute future représentation (graphe méthode, vues par domaine) : **une source, tout le reste généré**.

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