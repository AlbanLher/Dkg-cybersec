---
cssclasses: doc-methode
TLP: CLEAR
---
![[NAV_DOCUMENTS]]
***Le mode d'emploi du projet***
Ce document est le **mode d'emploi complet** du projet DKG-CyberSec : la méthodologie **Spec-Driven** étendue au **cycle en V**, qui lie de manière bi-directionnelle les besoins fonctionnels, l'architecture, le design technique et la validation automatisée par les tests.

> [!IMPORTANT]
> **Mode d'emploi vs pilotage opérationnel.** Cette page explique le cycle, les artefacts et qui remplit quoi. L'antisèche du projet vit dans **CARTE_DOCUMENTS** ; l'état du terrain (dashboard, couverture, arbitrages, dette) vit dans **ATELIER** ; les principes essentiels et leurs références d'exigence sont dans **CARTE_DOCUMENTS §1**. Ne pas dupliquer : chaque vérité vit à un seul endroit — on ne recopie jamais une information de référence.

## 1. Le Cycle en V

Le principe en une phrase : **la spec est la déclaration humaine, le registre des exigences en est l'index machine généré, les tests en sont la preuve (indexée par le registre des tests), l'Atelier en est la lecture.**
### représentation du cycle


```mermaid
graph LR
    subgraph PRJ["Projet · 00-Projet"]
        direction TB
        R["ROADMAP"]
        S["SCENARIO"]
        T["Tutos/ + AssistanceLLM/<br/>(jumeaux par étape)"]
    end
    subgraph V["Vagues → Phases"]
        direction LR
        subgraph P1["Spécification · 01-Principes_Spécifications"]
            direction LR
            CAD["Cadrage"] --> SP
            subgraph SP["SPC-*.md"]
                direction LR
                EX["Exigences<br/>frontmatter `exigences:`"]
            end
            SP --> REG["registry_exigences.json"]
            REG --> RA["REVUE_ARCHI<br/>options comparées<br/>arbitrage humain tracé"]
        end
        subgraph P2["Développement · 03-Application"]
            direction LR
            A["ARCHITECTURE.md"] --> SD
            subgraph SD["Scripts & Données"]
                direction LR
                SCR[".py · .js · .html"]
                DON[".json · .ttl"]
            end
            SD --> RB["RECETTE_BACKEND<br/>vue_recette_backend.md<br/>curl par brique PASSED"]
        end
        subgraph P3["Vérification · Test + Git"]
            direction LR
            T["test_phase&lt;N&gt;_&lt;suite&gt;.py<br/>docstring : Recette : EXG-…<br/>@pytest.mark"]
            T --> RT["registry_tests.json"]
            subgraph GH["GitHub"]
                CI["ci.yml"]
            end
            RT --> CI
        end
        P1 --> P2 --> P3
    end
    S --> V
    R --> V
    T -.->|"chapeau humain / assistant"| V
    P3 -->|"REX / plancher observé"| R
```

### Les étapes du cycle, leurs tutos et leurs prompts

Chaque étape du cycle a **deux faces jumelles** : 
- un **tuto** (`00-Projet/Tutos/TUTO_<ÉTAPE>.md`, vu du contributeur humain : l'attendu, son rôle, l'automatique, le recours au CLI) et 
- un **prompt** (`00-Projet/AssistanceLLM/Prompts/PROMPT_<ÉTAPE>.md`, vu de l'assistant), reliés par renvois, jamais par recopie.
Le tuto ne répète ni la présente doctrine ni le contrat (`VUE_EXIGENCES_LLM`) : il renvoie. 

### La séquence du Cycle en V
`CADRAGE-SPEC → REVUE_ARCHI → DEV BRIQUE → RECETTE_BACKEND → INTÉGRATION → RETRO/5S`.

- **CADRAGE-SPEC** — déclarer : la spec au frontmatter canon, le registre monté à la main (`--version vN`, acte de publication) ;
- **REVUE_ARCHI**  — arbitrer : 2-3 options d'évolution d'architecture comparées sur critères fixes, arbitrage humain tracé (`arbitrages.json` + ARCHITECTURE). Aucune écriture de code de brique nouvelle sans cette étape passée ;
- **DEV BRIQUE** — développer le backend seul, test d'abord (TDD), docstring au canon, aucun front ni route ;
  _Les BRIQUE_5S_ : une `BRIQUE_5S` est une étape bornée de phase dont le livrable est **documentaire** (remise en ordre du corpus : ROADMAP, CARTE, README, TSV), au même titre qu'une brique technique. Sa recette naturelle : dry-run témoin, grep de sûreté, relecture des renvois. Convention actée le 2026-12-23 : aucune convention implicite, le nom ne s'abrège pas en « vague »
- **RECETTE_BACKEND**  — rendre visible : chaque brique PASSED obtient ses lignes curl dans `vue_recette_backend.md` ; une fonction exposée sans ligne curl n'est pas recettée ;
- **INTÉGRATION** — consommer uniquement des briques PASSED (loi de séparation brique/application), mode dégradé documenté, front pur ;
- **RETRO/5S** — assainir : fossiles abrogés avec bannières, noms qui portent le sens, index sans staleness, un chantier = un commit au message honnête.

### La trajectoire projet  _( /00-Projet )_

La descente du V commence par le sens. Le **SCENARIO** raconte l'histoire humaine : un chapitre par vague, amont narratif, ne déclare rien — les specs font foi. La **ROADMAP** découpe la trajectoire : **des phases regroupées en vagues**, et le sens de chacune.

**Les deux échelles du V.** Le cycle s'applique à deux échelles, et l'étendue d'une vague n'est pas celle d'une phase :

- le **P de phase** (P9, P10…) : un périmètre technique précis — des **modules techniques** dont on descend par la spec (EXG, critères, `recette`) et dont on monte par les tests ancrés ; clôture = recettes actées au registre ;
- le **V de vague** (V1…V8) : un élargissement du périmètre métier — la montée est une **double intégration** : des blocs techniques de la vague, **et en cumulatif des vagues précédentes**. Le tout en cohérence avec le chapitre du SCENARIO, qui illustre les fonctionnalités grâce aux données et aux **seeds permettant le rejeu avec l'application** — c'est le besoin didactique qui structure la vague.

Une vague n'est pas « un gros lot de phases » : les tests `integration` prouvent l'assemblage inter-phases, et la clôture exige le **rejeu de la saga** (chapitres 1..N vivants dans le démonstrateur) plus la gate d'arbitrage. Le cadrage de vague (transitoire, archivé à clôture) découpe la vague en phases et prépare les seeds.

### Les déclarations d'exigence dans les spécifications & l'architecture  _( /01-Principes_Spécifications/ )_

**Où vivent les spécifications** — trois sous-répertoires stricts, dont le pourquoi est édicté par les principes (CARTE_DOCUMENTS §1, en particulier la **capitalisation** : FWK déclare principes et contrats, TEC/MET instancient le cas d'usage ; promotion par arbitrage explicite seulement, `EXG-FWK-P1-GOU_27`) :

- **`TRANSVERSAL/`** : les spécifications du framework (applicables à tout DKG) ;
- **`USECASE_METIER/`** : le fonctionnel du cas d'usage (SOC, CTI) ;
- **`USECASE_TECHNIQUE/`** : le design technique, les APIs, l'implémentation des agents.

Chaque spec respecte le template de `/00-Projet/Templates/` et porte `type: spec` dans son frontmatter.

**Chaque exigence est rattachée à un domaine normé** (10 domaines officiels), qui sépare le fonctionnel pur de la technique, facilite le partage contextuel avec les LLMs et l'isolation des tests : `CT` (Cyber Threat Intelligence), `HW` (Hardware & Infrastructures), `IN` (Inférence & Graph Analytics), `OR` (Organisation & Processus), `QU` (Qualité & Conformité), `SE` (Sécurité & Isolation), `SH` (SHACL Shapes), `TB` (TBox & Ontologies Master), `TEC` (Technique & Core Framework), `MET` (Méthodologie & Agents).

**Déclarer une exigence** — dans le frontmatter, l'unique déclaration valide (la table « Matrice des EXG » du corps est une **vue générée**, jamais éditée) :

```yaml
exigences:
  - id: "EXG-FWK-P1-GOU_1"        # UID immuable — la phase encodée fait foi
    domaine: "OR"                 # un des 10 domaines officiels
    core: true                    # true = soumis au plancher NonReg
    phase: "P1"                   # doit correspondre à la phase de l'ID
    titre: "Intitulé court de l'exigence"
    critere: "Description formelle et vérifiable du comportement attendu."
    test: "Test associé"
    recette: "auto"               # auto | inspection | prevue | visuelle
```
Rappels de forme : ID au canon `EXG-<type-spec>-P<phase>-<ACRO>_<index>` (code en MAJUSCULES, `EXG-FWK-P1-GOU_9`) ; quotez toute valeur contenant un deux-points, jamais de tabulation — le builder est **fail-fast** : YAML invalide ou spec sans exigence interrompt le build (`EXG-FWK-P1-GOU_32`).

Le contrat de `recette` :
- `auto`  (**recette cible, le test reste à créer** ; le ⚠️ « auto sans test » du hook est l'état nominal d'une phase ouverte, il se referme à la clôture),
- `inspection` (relecture/grep),
- `prevue` (**exigence repoussée à une phase ultérieure**, ex. EOL_4 reportée en P11B),
- `visuelle` (à l'œil). Convention actée le 2026-12-23, complétée le 2026-12-26 (aucune convention implicite).

Une exigence absorbée ne reçoit pas de valeur `recette`. Elle est retirée des specs et disparaît du registre lors de sa régénération. L’arbitrage d’absorption, conservé dans arbitrages.json, nomme les EXG absorbantes et le reliquat éventuel. Seules les EXG absorbantes portent la couverture.

**Créer le registre** — les EXG déclarées n'existent pour la machine qu'une fois indexées dans `registry_exigences.json`, **généré** par le builder (jamais édité à la main, versionné à la main : l'acte de publication). Le geste complet :

```bash
python3 04-Scripts/build_registry.py --version X.Y \
    --compare "01-Principes_Spécifications/registry_exigences.json"   # dry-run + rapport
python -m pytest -q 2>&1 | tail -1                                    # verdir d'abord
python3 04-Scripts/build_registry.py --version X.Y \
    --output "01-Principes_Spécifications/registry_exigences.json"    # poser
git add "01-Principes_Spécifications/" 04-Scripts/ && git commit -m "... vX.Y — plancher observé"
```

Le rapport du dry-run liste : EXG nouvelles, disparues (à arbitrer `conservee`/`abrogee`), champs modifiés, garde-fous. **On ne pose jamais sans avoir relu ce rapport.**

**L'Architecture, à cheval sur la spécification et le développement.** `ARCHITECTURE.md` a un double statut, assumé :

- côté **déclaration** : elle **répond directement à de nombreuses exigences** (missions, vocabulaire canonique, règles de nommage) et est **plus abstraite que les scripts** — elle tend vers le régime EXG (phase P0, `EXG-FWK-P0-ARC_n`) pour que cette réponse soit elle-même vérifiable ;
- côté **conception** : elle décrit **l'articulation des scripts de l'application** — c'est pourquoi le mermaid la place dans le bloc Développement — et sa représentation (modules, flux, TBox) est **cruciale pour la maintenance et l'évolution** du projet. C'est la matière première de l'étape **REVUE_ARCHI** : avant tout code de brique nouvelle, ses options d'évolution sont comparées et l'arbitrage est tracé.

La règle de l'imbrication : la spec porte le **contrat** (ce qui est attendu et vérifiable), l'architecture porte la **conception** (comment le système le réalise), les scripts portent l'**implémentation** — aucune redite entre les trois, et la couverture de l'une par l'autre se lit à l'ATELIER.

### Le développement  : scripts et données  _( /03-Application/ )_

> [!NOTE]
> **Section à discuter ensemble** — squelette provisoire.

L'implémentation vit dans `03-Application/` : les scripts (`.py`, `.js`, `.html`), les données (`.json`, `.ttl`), sous l'autorité de `config.py` (SSOT : tous les chemins, variables et seuils en variables Pydantic V2, jamais de chaîne en dur) et de l'ARCHITECTURE qui leur donne sens.

Le développement se joue en trois étapes du cycle (tutos correspondants dans
`00-Projet/Tutos/`) : **DEV BRIQUE** (backend seul, test d'abord, docstring au
canon — la brique n'expose rien), **RECETTE_BACKEND** (curl par brique PASSED
dans `vue_recette_backend.md` — le contrat observable, sans l'application),
puis **INTÉGRATION** (consommer les briques PASSED, mode dégradé documenté,
front pur). *(À développer ensemble : le flux de développement d'une phase,
rôles du LLM et de l'humain, respect du SSOT, bornes des scripts d'une phase.)*

### Les vérifications et tests  _(  /03-Application/Test/  +  GitHub/Action)_

**L'objectif de la couverture : recetter en `auto` au maximum.** Les docstrings d'ancrage (`Recette : EXG-…`) et le marquage pytest sont là pour aider **la gestion et la vérification de la couverture** : chaque test déclare l'exigence qu'il prouve, les registres générés en font l'index, l'ATELIER en fait la lecture.

Tout fichier `test_*.py` vit sous `03-Application/Test/` (`EXG-FWK-P1-GOU_35`), avec un basename unique dans la famille fonctionnelle ou architecturale de sa recette (`EXG-FWK-P1-GOU_33`). La phase et les EXG recettées sont portées par les docstrings et les registres, pas par un préfixe `test_phase<N>` dans le nom du fichier.

**L'ancrage** (`EXG-FWK-P1-GOU_9`) : le docstring de la fonction, UID registre en tête — le nom du fichier ne fonde rien, sans le docstring la fonction remonte en orphelin :

```python
@pytest.mark.non_regression
def test_ma_fonction():
    """Recette : EXG-FWK-P1-GOU_1 — description courte du comportement prouvé."""
    assert True
```

**Le marquage** : `@pytest.mark.non_regression` est le marqueur **utilisé par la CI GitHub** (plancher `pytest -m non_regression --strict-markers`). Docstring `Recette:` obligatoire sur tout test marqué, marquage d'un test non recetté interdit, retrait du marqueur = décision en revue. Le plancher est **observé** et déclaré dans le message de commit, jamais codé en dur dans une vue.

**Les autres niveaux** (`unit`, `integration`, `visuelle`) : à clarifier — la cohérence marqueur↔déclaration est vérifiée par le registre des tests (`EXG-FWK-P1-GOU_28`), le niveau `integration` prouve l'assemblage inter-phases (V de vague), mais la palette exacte et sa vérification restent à préciser.

**La preuve rejoint la déclaration** (`EXG-FWK-P1-GOU_34`) : un test n'est jamais rattaché par complaisance à une exigence approximative — on déclare d'abord, on ancre ensuite. Les tests sont indexés dans `registry_tests.json` (généré à chaque commit) ; la CI rejoue la fidélité registre↔sources en garde finale : `main` ne peut pas recevoir un registre divergent.

## 2. Outils — Obsidian

Obsidian est l'atelier du projet ; il aide sur trois plans :

- **Lire sans dupliquer** : les embeds `![[…]]` **importent le contenu** d'une note dans une autre — le contenu vit à un seul endroit, tout le reste le référence ;
- **Référence et génération** : dans les documents, le **YAML du frontmatter sert de référence** et les contenus en clair (tables, vues) sont **générés** — ce duo rend le travail humain-machine plus efficace : l'humain édite la déclaration compacte, l'automatisme produit la lecture ;
- **Piloter** : la supervision des exigences et de leur couverture dans un cycle en V peut vite devenir complexe. C'est là qu'Obsidian, avec l'aide des règles édictées, permet une **supervision automatisée efficace**, illustrée dans le document **ATELIER** *(le nom pourrait peut-être être amélioré)* avec les techniques **dataviewjs** : dashboard de couverture, arbitrages actifs, tests orphelins, dette — tout en lecture pure, la page ne produit rien.

Plugins recommandés : **JupyMD**, **Mermaid view**, **VSCode Editor**, **Templater**, **DataView**. Conventions visuelles du coffre (snippet `marquage.css`) : barre de navigation `![[NAV_DOCUMENTS]]` avec surlignage du document ouvert (classes `cssclasses`), callouts `> [!SOURCE]` (vert, Référence) et `> [!VUE]` (orange, vue générée ou perspective).

## 3. Automatismes & actions manuelles

Présentés **dans la séquence du cycle en V** :

1. **Spec** — le builder **copie les tables** : depuis le frontmatter des specs, il génère les tables « Matrice des EXG » (§4 de chaque spec) et les vues (`vue_ancrages_tests`, `vue_domaines`, `registry_exigences.json` en index machine) — jamais éditées à la main (marqueurs GENERATED) ;
2. **Développement** — `config.py` (SSOT) valide chemins, variables et seuils avant tout accès aux données ;
3. **Test** — `build_tests_registry.py` indexe les tests (docstrings `Recette : EXG-…`, marqueurs) dans `registry_tests.json`, miroir côté preuve ;
4. **Git** — le **hook pre-commit** (via `04-Scripts/build_all.py`, idempotent) régénère toutes les vues et refuse le commit si le diff du registre n'est pas vierge ou si pytest échoue : contournable (`--no-verify`), c'est l'aide locale ;
5. **GitHub** — l'**Action `ci.yml`** rejoue la fidélité registre↔sources en garde finale : non contournable, c'est la loi — `main` ne peut pas recevoir un registre divergent.

> **Deux familles de générateurs — et ce qu'elles impliquent pour le contributeur.**  
> La chaîne distingue les **registres de publication** (contrôlés par le hook, **posés par l'humain**) et les **vues** (**posées par le hook** à chaque commit). Concrètement :
> 
> - **J'ai modifié une spec** (bloc `exigences:` d'un `SPC-*`) : la spec fait foi, le registre suit. Au commit, le hook contrôle la fidélité specs↔registre **en dry-run** ; s'il signale un écart (EXG nouvelle, disparue ou modifiée), **je monte la version du registre moi-même** (`build_registry.py --version vN`) : c'est l'**acte de publication**, le seul geste de pose qui reste humain. Le commit repart alors sans écart.
> - **J'ai ajouté, renommé ou ancré un test** (ancre `# [EXG-…]`, nom de fonction porteur de l'UID) : **rien à faire**. Au commit, `build_tests_registry.py`, `vue_ancrages_tests` et les tables §4 des specs se posent seuls ; je peux relire la vue générée pour vérifier l'ancrage, jamais l'éditer.
> - **J'ai modifié une docstring `core/` ou ajouté un module** : **rien à faire non plus**. Au commit, `build_modules_registry.py` repose `registry_modules.json/.md` ; toute correction passe par la docstring (la source), jamais par la vue.
> - **Le hook refuse mon commit** : c'est un échec sonore, pas un obstacle. Deux causes possibles — une divergence specs↔registre (je monte la version ou je corrige la spec à la source), un NonReg cassé (je corrige le code, jamais le test). `--no-verify` n'est pas un raccourci : c'est une décision, qui se trace.
> 
> Règle de construction : un builder **annonce sa famille dans son docstring d'en-tête** (« posé au hook » / « dry-run de fidélité, publication manuelle ») — le mode d'appel par défaut se déclare, il ne se devine pas.


Les **actions manuelles** restent celles qui engage le sens : rédiger le frontmatter, monter une version du registre (`--version vN`), tracer toute décision divergente dans `arbitrages.json` (une ligne sans motif est une alerte), observer le plancher NonReg et le déclarer au commit. La règle : **tout ce qui peut être généré l'est ; tout ce qui engage le sens reste humain.**

## 4. Le LLM dans le développement

Le triptyque du projet : **le LLM propose, le graphe garantit, l'humain arbitre.**

- **Les défis de l'attention** : une session LLM dérive quand le contexte est trop long ou trop mou — nouvelle discussion à chaque phase, recalage avec des données compactes, et surtout la **vue corpus LLM** (voir CARTE_DOCUMENTS §4 pour le pack de démarrage complet) ;
- **Le cadre** : `VUE_EXIGENCES_LLM.md` donne du cadre et le rappel des exigences qui gouvernent l'assistant (ancrage des tests, non-recopie, fail-fast, aucun rattachement par complaisance) ;
- **Les prompts d'étape** (cadre de session historique) restent rappelables quand le besoin revient : `[CONTEXT: CADRAGE-SPEC]` (cadrage et spécification, interdiction de coder), `[CONTEXT: DEV-DATA]` (code, données, tests sous contrainte SSOT), `[CONTEXT: RETRO-5S]` (rétrospective et clôture de phase) — peu utilisés récemment, mais à rappeler le cas échéant ;
- **Les modes d'interaction** (web, CLI, selon l'activité adressée, l'OS et le LLM utilisé) : le socle reste le **contexte TSV de base** (vue corpus LLM + spec + `config.py`) et ce qui se **customise par tâche** (registres, vue domaines). La place exacte de chaque mode dans ce document reste à préciser.

> [!NOTE]
> **Point ouvert — `public_vise`.** Le champ distingue aujourd'hui le public d'une **spec entière** (humain, LLM, les deux). Or le besoin est au niveau **exigence** : identifier les règles dont un assistant est le destinataire prioritaire, qu'un humain n'aurait pas besoin qu'on lui rappelle. L'extension du champ au bloc `exigences:` (permettant de générer le PROTOCOL_LLM par filtrage) reste à préciser — décision à tracer.


## 5. Le versionnage et les branches Git 
- **Deux axes, jamais confondus** : le registre des exigences (`v2.X`) = version du **contrat** ; la **GitHub Release** (archive) = version du **produit visible**. Vos deux pratiques actuelles, nommées et séparées.
- **La Release est un acte d'INTÉGRATION, au jugé de l'opérateur** : elle se pose quand le démonstrateur montre du nouveau à l'humain (P8 en est l'exemple) ; les phases briques n'en produisent normalement pas — donc **P9 n'en porte pas, votre réflexe était juste** — mais aucune règle stricte : la main reste à l'opérateur, au cas par cas, tel qu'arbitré.
- **Contenu normé** : titre `V<vague>-P<phase>`, notes avec étape du fil directeur, plancher NonReg observé, version du registre, commit de tête — une Release devient un témoin rejouable, pas un simple repère.
- **Branche unique par défaut** (`main` toujours livrable : plancher au commit + CI en garde) ; la branche reste l'exception motivée : un chantier long cassant le plancher (la dette B2, le futur benchmark P11) ouvre une éphémère `chantier/<nom>` à clôture tracée, sinon pas de branche.
- Les sorties du hook ou de `build_all.py` sont relues par l’auteur et incluses dans le même commit que leurs sources. Les tables et vues `GENERATED` ne sont jamais éditées manuellement.

## Règles transverses

1. **Registres générés** : dry-run relu → pytest vert → `--output` → commit unique. Aucun ⚠️ ne sort sans être traité.
2. **Cohérence marqueur↔déclaration** : une EXG `test_niveau: integration` est ancrée par un test `pytest.mark.integration` (vérifié par le registre des tests).
3. **Capitalisation** : Framework = principes et contrats seulement ; promotion TEC→FWK par arbitrage explicite (`EXG-FWK-P1-GOU_27`).
4. **TSV corpus LLM toujours vivant** : tout geste qui change la doctrine des données ou le référentiel des assistances met à jour le TSV corpus LLM (ARCHITECTURE §7) **dans le même commit** — le démarrage froid d'une session suivante ne doit jamais enseigner l'abrogé (la régénération est garantie par la règle, pas par un builder).

Vérifier la couverture locale : ouvrir **ATELIER** (dashboard, arbitrages actifs, tests orphelins, règles de sobriété documentaire qui s'imposent à tout le corpus).
