> [!IMPORTANT]
> **Abrogé au profit de `README_METHODE.md` (racine).** Ne plus éditer cette copie : la vérité canonique de la méthodologie vit désormais à la racine. (Acté 2026-12-03, cf. CARTE_DOCUMENTS.md §3 ligne 10.)
Ce répertoire centralise les spécifications système, le registre des exigences et les scripts de gouvernance du projet **DKG-CyberSec**. 
L'approche adoptée est **Spec-Driven**, étendue au **cycle en V**, permettant de lier de manière bi-directionnelle les besoins fonctionnels, l'architecture, le design technique et la validation automatisée par les tests.

> [!IMPORTANT]
> **Vue d'ensemble vs pilotage opérationnel.** Cette page explique le cycle, les artefacts et qui remplit quoi. Le pilotage quotidien (dashboard, couverture, arbitrages, orphelins) vit dans **`01.1 - Atelier_Gestion_Exigences_Tests.md`** ; ses règles (§7) s'imposent à l'ensemble du corpus, README compris. Ne pas dupliquer : chaque vérité vit à un seul endroit (Règle 1).

## 0. Structure et Arborescence des Dossiers

Conformément à la gouvernance du projet, les spécifications sont réparties dans trois sous-répertoires stricts :

- **`./TRANSVERSAL/`** : Destiné à recevoir les spécifications du framework applicables indépendamment du cas d'usage (socles, TBox, SHACL, règlements).
- **`./USECASE_METIER/`** : Destiné à recueillir la description fonctionnelle du cas d'usage (ex: Cybersécurité, SOC, CTI).
- **`./USECASE_TECHNIQUE/`** : Destiné à recevoir les aspects techniques du design, les APIs et les choix d'implémentation des agents.

> [!NOTE]
> Chaque spécification doit obligatoirement respecter le template défini dans `/00-Projet/Templates/` et comporter `type: spec` dans son frontmatter YAML.

## 1. Cartographie des Domaines Officiels

Chaque exigence est rattachée à un **Domaine** normé permettant de ségréger le fonctionnel pur de l'architecture technique, facilitant le partage contextuel avec les LLMs et l'isolation des tests :

|**Code Domaine**|**Nom Complet**|**Description & Périmètre**|**Exemples de Périmètre**|
|---|---|---|---|
|**`CT`**|Cyber Threat Intelligence|Modélisation des données CTI externes, vulnérabilités et menaces.|CVE, CWE, CAPEC, CISA KEV, scores CVSS.|
|**`HW`**|Hardware & Infrastructures|Contraintes matérielles, d'exécution locale et de performance système.|Limites RAM 16 Go, absence de GPU, mode Air-Gapped.|
|**`IN`**|Inférence & Graph Analytics|Règles de raisonnement sémantique, déduction de liens et calculs de propagation.|Détection de cascade de risque, classe `HighRiskAsset`.|
|**`OR`**|Organisation & Processus|Gouvernance du projet, méthodologie Spec-Driven et standards de livraison.|Traçabilité des phases, conventions Git, parité Master/Snapshot.|
|**`QU`**|Qualité & Conformité|Règles de validation de la qualité des données et métriques d'intégrité.|Contrôles pySHACL, fermetures CWA, 0 violation SHACL.|
|**`SE`**|Sécurité & Isolation|Étanchéité, marquage TLP et politiques de contrôle d'accès aux graphes.|Ségrégation TLP:CLEAR vs TLP:RED, isolation des snapshots.|
|**`SH`**|SHACL Shapes|Modélisation abstraite et concrète des formes de validation de structures.|`sh:NodeShape`, `sh:PropertyShape`, méta-shapes.|
|**`TB`**|TBox & Ontologies Master|Définition formelle des classes, propriétés, relations inverses et SKOS.|Classes OWL, `rdfs:domain`/`range`, `owl:inverseOf`, SKOS.|
|**`TEC`**|Technique & Core Framework|Socle applicatif, gestion des types de données, immutabilité et bas niveau.|Schemas Pydantic V2, horodatage UTC, immutabilité payloads.|
|**`MET`**|Méthodologie & Agents|Standards d'ingénierie et comportement des agents assistants.|Protocoles d'assistance au développement.|

## 2. Le Pipeline des Artefacts : qui déclare, qui indexe, qui prouve

Le principe en une phrase : **la spec est la déclaration humaine, le registre en est l'index machine généré, les tests en sont la preuve, l'Atelier en est la lecture.**

```mermaid
flowchart LR
    subgraph Declaration["Déclaration humaine"]
        SPC["SPC-*.md + notes type: spec\n(frontmatter YAML, bloc exigences:)\ndont 01.2 Architecture"]
        ARB["arbitrages.json\ndécisions datées et motivées"]
    end
    subgraph Generation["Génération (geste explicite)"]
        B["scripts/build_registry.py\ngarde-fous : YAML, phases,\ndoublons, portage"]
        REG["registry_exigences.json vN\n(fait foi, jamais édité à la main)"]
    end
    subgraph Preuve["Preuve"]
        T["03-Application/Test/test_*.py\ndocstring canonique\n« Recette : EXG-... »"]
        PY["pytest\nplancher NonReg observé"]
    end
    subgraph Lecture["Lecture pure (poste de pilotage)"]
        A["01.1 Atelier\n§2 couverture · §4 arbitrages\n§5 orphelins · dashboard"]
    end
    SPC --> B
    ARB --> B
    B --> REG
    REG --> A
    T --> A
    PY -->|"statut NonReg\n(message de commit)"| A
    T -->|"prouve"| SPC
```

**Les étages de la descente du V.** Le régime EXG couvre l'ensemble de la descente, chaque étage déclarant ses contraintes dans le même langage :

- **Architecture** (`01.2 - Architecture.md`, `type: spec`, phase `P0`) : les invariants structurels (séparation brique/application, front adaptateur pur, SSOT, local-first...) se déclarent comme EXG et se recettent — `auto` quand un grep exécutable les prouve (cf. `inc_1` et son test d'architecture), `inspection` pour les invariants non automatisables. Les exigences déjà déclarées dans une spec plus spécifique sont en **`renvois`**, jamais dupliquées.
- **Spécification** (`SPC-*.md`) : les exigences fonctionnelles et techniques par phase.
- **Conception** (canvas de design) : mappés aux EXG par le §6 de l'Atelier.
- **Code et tests** : la preuve, docstring canonique + pytest.

Trois invariants gouvernent ce flux :

1. **Une seule sémantique d'ancrage** : l'UID registre vit dans le **docstring de la fonction de test** (`"""Recette : EXG-... — ..."""`). Le nom du test (`test_exg_gou_5_...`) est un aide-mémoire non normatif — jamais porteur du sens officiel, symétrie exacte avec le slug des specs (Règle 8 de l'Atelier §7).
2. **Le registre fait foi et il est généré** : jamais d'édition manuelle du JSON. Toute divergence specs ↔ registre s'écrit dans `arbitrages.json` (abrogation, requalification, conservation/portage), visible en table au §4 de l'Atelier. Le builder signale (et n'excuse) : YAML invalide, phase déclarée ≠ phase de l'ID (l'ID fait foi), EXG en spec non portée, doublons.
3. **Verdir avant de figer** : `--dry-run` pour relire, `--output` pour poser, pytest vert avant commit, plancher NonReg **observé** dans le message de commit (Règle 2 de l'Atelier §7). Un registre posé avant les correctifs de spec fige l'état intermédiaire : l'ordre des gestes compte.

## 3. Données, Paramètres et Métadonnées : qui remplit quoi

| Artefact | Données portées | Rempli par | Vérifié par |
|---|---|---|---|
| **Spec `SPC-*.md`** | En-tête : `type, reference, revision, titre, phase_code, statut, portee, public_vise`. Bloc `exigences:` : `id, code_exigence, domaine, core, phase, titre, critere, test, recette` (+ `domaine_nom`, `mise_a_niveau`, `renvois` le cas échéant) | Vous, à la rédaction et au cadrage | Builder : YAML valide, phase = phase de l'ID, unicité |
| **`arbitrages.json`** | `uid, decision` (abrogee / conservee) **ou** `champ + valeur_spec + valeur_registre, date, motif` | Vous, lorsqu'un échange tranché diverge des specs (requalification, abrogation, portage) | Vue §4 Atelier : une ligne sans motif est une alerte |
| **`registry_exigences.json`** | Aggloméré de toutes les EXG, versionné (`version`), champs de la spec + `spec_source` | `build_registry.py` — **jamais à la main** | Garde-fous du builder + diff relu avant commit |
| **`test_*.py`** | Docstring `Recette : EXG-...` en tête de chaque fonction ; marqueur `@pytest.mark.non_regression` | Le geste DEV, au moment d'écrire le test | Scan §5 Atelier (orphelins) ; pytest (la preuve elle-même) |
| **`01.1 Atelier`** | Aucune donnée propre : lecture pure du registre + scan des tests | Personne (vues dataviewjs) | Votre œil de superviseur — la page ne produit rien |

## 4. Structure Normalisée d'une Exigence (YAML Frontmatter)

Dans chaque note de spécification, les exigences sont déclarées sous forme de bloc YAML structuré selon les clés suivantes :

```yaml
exigences:
  - id: "EXG-FWK-P1-GOU_1"      # UID immuable — la phase encodée fait foi
    code_exigence: "EXG-OR-01"  # code historique de périmètre (optionnel)
    domaine: "OR"                # un des 10 domaines officiels (§1)
    core: true                   # true = soumis au plancher NonReg
    phase: "P1"                  # doit correspondre à la phase de l'ID
    titre: "Intitulé court de l'exigence"
    critere: "Description formelle et vérifiable du comportement attendu."
    test: "PyTest associé"
    recette: "auto"              # auto | inspection | prevue | visuelle
```

- **`id`** : Identifiant unique (`EXG-[\w-]+`). **La phase encodée dans l'ID fait foi** ; le builder refuse le silence sur une divergence.
- **`core`** : Booléen (`true` pour le périmètre Core soumis à la non-régression, `false` pour du spécifique/transitoire).
- **`recette`** : contrat de validation de l'exigence — `auto` (un pytest **doit** exister), `inspection` (relecture/grep, aucun pytest attendu), `prevue` (recette future, rouge assumé en phase en cours), `visuelle` (rendu à valider à l'œil). Une `auto` sans test = anomalie ; une `inspection` sans test = licite.

## 5. Le Cycle en V et le Rebouclage des Tests

```mermaid
sequenceDiagram
    autonumber
    participant Spec as Spécifications (01-Principes...)
    participant B as build_registry.py
    participant Reg as Registre JSON (fait foi)
    participant Obsidian as Atelier 01.1 (dataviewjs)
    participant Code as Application & Tests (03-Application)
    participant CI as Pipeline CI/CD

    Note over Spec, Obsidian: Conception & Pilotage
    Spec->>B: frontmatter exigences:
    Spec->>B: arbitrages.json (décisions)
    B->>Reg: génération versionnée (dry-run relu, puis --output)
    Reg->>Obsidian: index machine
    Code->>Obsidian: docstrings canoniques (scan §2/§5)

    Note over Code, CI: Validation & Exécution
    Code->>CI: Push (pytest -m non_regression, --strict-markers)
    CI-->>Code: plancher observé (message de commit)
    CI-->>Obsidian: statuts de non-régression (✅ / ❌)
```

L'objectif de la couverture : **toute exigence `auto` est couverte par un test portant son UID en docstring** ; toute divergence ou exception est une décision écrite (`arbitrages.json`), jamais un silence.

## 6. Tutoriels et Guides Opérationnels pour les Contribuants

### Tuto 1 : Créer ou mettre à jour une Spécification

1. Créez ou modifiez un fichier markdown dans le sous-dossier adéquat (`TRANSVERSAL`, `USECASE_METIER` ou `USECASE_TECHNIQUE`).
2. Déclarez les exigences dans le **frontmatter YAML** (bloc `exigences:`, §4 ci-dessus) — c'est lui que lit le builder, le tableau Markdown de la page n'est qu'une lecture humaine.
3. Valeurs YAML : **quotez** toute valeur contenant un deux-points, **jamais de tabulation** (espaces uniquement) — le builder signale et saute toute spec au YAML invalide.

### Tuto 2 : Rattacher un Test Python à une Exigence (doctrine canonique)

L'ancrage canonique est le **docstring** de la fonction, UID registre en tête :

```python
@pytest.mark.non_regression
def test_ma_fonction():
    """Recette : EXG-FWK-P1-GOU_1 — description courte du comportement prouvé."""
    # Logique de test...
    assert True
```

Le nom du test peut rappeler l'UID (`test_exg_gou_5_...`) mais il **ne fonde rien** : sans le docstring, la fonction remonte en orphelin au §5 de l'Atelier.

### Tuto 3 : Non-régression

Le marqueur (règle officielle) :

```python
@pytest.mark.non_regression
def test_ma_fonction():
    """Recette : EXG-FWK-P1-GOU_1 — ..."""
    assert True
```

Les 3 règles d'application : docstring `Recette:` obligatoire sur tout test marqué, marquage d'un test non recetté interdit, retrait du marqueur = décision en revue. La CI est inchangée (`pytest -m non_regression` + `--strict-markers` + déclaration dans `pytest.ini`). Le plancher NonReg est **observé** et déclaré dans le message de commit, jamais codé en dur dans une vue.

### Tuto 4 : Monter une version du registre (le geste complet)

```bash
python3 scripts/build_registry.py --version X.Y \
    --compare "01-Principes_Spécifications/registry_exigences.json"   # dry-run + rapport
python -m pytest -q 2>&1 | tail -1                                    # verdir d'abord
python3 scripts/build_registry.py --version X.Y \
    --output "01-Principes_Spécifications/registry_exigences.json"    # poser
git add "01-Principes_Spécifications/" scripts/ && git commit -m "... vX.Y — plancher N observé"
```

Le rapport du dry-run liste : EXG nouvelles, disparues (à arbitrer `conservee`/`abrogee`), champs modifiés, garde-fous (YAML, phases). **On ne pose jamais sans avoir relu ce rapport.**

### Tuto 5 : Niveaux de test — unitaire, intégration, visuel

Le niveau d'un test est étiqueté par un **marqueur pytest**, jamais par une seconde numérotation :

- **`@pytest.mark.non_regression`** (existant) : le test entre au plancher NonReg.
- **`@pytest.mark.integration`** : le test **traverse plusieurs briques** (API → moteur → fonds → workset) en conditions réelles du workset de recette. Posé au niveau module (`pytestmark = pytest.mark.integration`) sur les suites concernées (`test_dkg_pipeline.py`, `test_routes_phase8.py`, `test_hitm_gateway.py`, `test_eol_engine.py`).
- Un test unitaire isole sa brique (tmp_path, mocks) ; un test d'intégration prouve l'assemblage ; une recette `visuelle` se valide à l'œil (étage le plus à droite du V).

La CI reste inchangée (`pytest -m non_regression --strict-markers`) : le marqueur `integration` déclare le niveau pour la lecture, il ne crée pas une seconde suite.

### Tuto 6 : Vérifier la couverture locale des tests

Ouvrez **`01.1 - Atelier_Gestion_Exigences_Tests.md`** dans Obsidian :

- **Dashboard + §2** : couverture par exigence (registre × tests), ventilation backend/front.
- **§4 Vérification de couverture & arbitrages** : la table des décisions actives (`arbitrages.json`) — une décision non écrite ici n'existe pas.
- **§5 Tests Orphelins** : toute fonction de test sans UID registre valide en docstring.
- **§7 Règles de Sobriété Documentaire** : le contrat qui s'impose à tout le corpus.
