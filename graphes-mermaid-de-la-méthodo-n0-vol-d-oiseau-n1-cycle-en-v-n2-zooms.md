# Graphes Mermaid de la méthodo V-Cycle

Système de représentations graphiques multi-niveaux, générées comme code, harmonisées par une feuille de style commune, et intégrées au cycle de vie du projet (rappel par phase, revue par vague, amélioration continue).

## 1. Mode d'emploi pratique (Obsidian)

- Créer un dossier `_graphes/` dans le vault, à côté des dossiers `/00`, `/01`, `/02`, `/03`.
- Une note par graphe, nommée `G-N0-vol.doiseau.md`, `G-N1-cycle-V.md`, `G-N2-zoom-*.md`, `G-Rappel-phase.md`.
- Coller le bloc de style (section 2) en tête de chaque diagramme Mermaid : c'est ce qui garantit l'harmonisation.
- Chaque nœud peut pointer vers une note via `click` : le zoom « sur une boîte » devient une navigation dans Obsidian (aperçu au survol, ouverture au clic).
- Les ID concrets (EX-123, TC-456) dans les graphes sont des **exemples d'illustration** : la source de vérité reste les registres JSON, jamais le graphe.

## 2. Feuille de style commune (à copier en tête de chaque diagramme)

Code couleur identique au SVG de référence : bleu = dossier/arborescence, bleu clair = concept, jaune = fichier (.md, .json, .py), orange = script manuel, vert = CI / @non-reg, blanc pointillé = supervision.

```mermaid
flowchart LR
  EX["exemple dossier"]:::dossier
  CO["exemple concept"]:::concept
  FI["exemple fichier"]:::fichier
  SC["exemple script"]:::script
  CI["exemple CI"]:::ci
  SU["exemple supervision"]:::supervision
  EX --> CO --> FI --> SC --> CI --> SU
  classDef dossier fill:#dbeafe,stroke:#2563eb,stroke-width:2px
  classDef concept fill:#eff6ff,stroke:#2563eb,stroke-width:1.5px
  classDef fichier fill:#fde68a,stroke:#d97706,stroke-width:1.5px
  classDef script fill:#ffedd5,stroke:#ea580c,stroke-width:1.5px
  classDef ci fill:#bbf7d0,stroke:#16a34a,stroke-width:1.5px
  classDef supervision fill:#ffffff,stroke:#64748b,stroke-width:2px,stroke-dasharray:5 5
```

## 3. N0 : vol d'oiseau (steal sheet)

```mermaid
flowchart TD
  PROJ["📁 /00-Projet
  vagues V1 à V4
  cycle appliqué à chaque phase"]:::dossier
  SPEC["📁 /01-Principes_Specifications
  SPC-FWK · SPC-MET · SPC-TEC
  exemple : EX-123"]:::dossier
  TEST["📁 /03-Application/Test
  test#.py
  exemple : TC-456"]:::dossier
  APP["📁 /03-Application
  core/ · static/ · api/"]:::dossier
  DATA["📁 /02-Donnees
  Input_Ph · Master_T"]:::dossier
  SUP["🎯 Supervision V-Cycle
  Couverture Exigences
  via registres exigences / tests"]:::supervision
  CI["⚙️ GitHub CI
  ci.yml rejoue les non-reg"]:::ci

  SPEC -->|docstrings exigence| SUP
  TEST -->|docstrings test| SUP
  SUP -->|sélection non-reg| CI
  SUP -->|état de couverture| PROJ
  PROJ -->|cycle| SPEC
  PROJ -->|V| TEST
  APP -.->|exécuté par| TEST
  DATA -.->|alimente| APP

  click PROJ "00-INDEX" "ouvrir /00-Projet"
  click SPEC "01-INDEX" "ouvrir /01-Principes_Specifications"
  classDef dossier fill:#dbeafe,stroke:#2563eb,stroke-width:2px
  classDef supervision fill:#ffffff,stroke:#64748b,stroke-width:2px,stroke-dasharray:5 5
  classDef ci fill:#bbf7d0,stroke:#16a34a,stroke-width:1.5px
  class PROJ,SPEC,TEST,APP,DATA dossier
  class SUP supervision
  class CI ci
```

Lecture : la supervision au centre garantit la couverture des exigences ; /00-Projet pilote le cycle ; la CI rejoue les tests de non-régression à chaque commit. Un V en filigrane reste suggéré par le couple spec/test relié au projet.

## 4. N1 : cycle en V détaillé

```mermaid
flowchart TD
  UC["Cas d'usage · Fil directeur
  inspire la génération des spec"]:::concept
  UCF["01.3-Scenario_Fil_Directeur.md"]:::fichier
  SF["Spec · Fonctionnelle"]:::concept
  SA["Spec · Architecture"]:::concept
  SPC["SPC-###.md (FWK · MET · TEC)
  frontmatter id: EX-###
  docstring avec marqueur exigence"]:::fichier
  TF["Test · Fonctions intégrées"]:::concept
  TV["Test · Intégration vagues
  V1 à V4"]:::concept
  TP["Test · Intégration phases
  P1 à P8 en bout-en-bout"]:::concept
  TESTF["test#.py
  docstring avec marqueurs test et non-reg"]:::fichier
  BUILD["build_registry.py
  déclenchement MANUEL après modif"]:::script
  ATEL["Outil de supervision · Atelier
  01.1-Atelier_Gestion_Exigences_Tests.md"]:::supervision
  PROJ["/00-Projet · Roadmap · Phases/Vagues"]:::dossier
  APP["/03-Application : core/ · api/ · 02-data/"]:::dossier
  CI["ci.yml · GitHub CI
  rejoue les non-reg à chaque commit"]:::ci

  subgraph D02["📁 /02-Donnees"]
    REJ["registry_exigences.json"]:::fichier
    RET["registry_tests.json"]:::fichier
  end

  UC -->|inspire| SF
  UC -->|inspire| SA
  SF -->|vérifie| TF
  SA -->|vérifie| TV
  PROJ -->|Roadmap vérifiée| TP
  SPC -.->|instancie| SF
  SPC -.->|instancie| SA
  TESTF -.->|instancie| TF
  TESTF -.->|instancie| TV
  TESTF -.->|instancie| TP
  SPC -->|scan docstrings| BUILD
  TESTF -->|scan docstrings| BUILD
  BUILD -->|génère| REJ
  BUILD -->|génère| RET
  REJ --> ATEL
  RET --> ATEL
  RET -->|tests non-reg| CI
  APP -.->|exécuté par| TESTF
```

## 5. N2 : zooms

### 5.1 Zoom : supervision et registres

```mermaid
flowchart LR
  SRC["fichiers SPC-###.md et test#.py"]:::fichier
  BUILD["build_registry.py
  déclenchement manuel après modification"]:::script
  REJ["registry_exigences.json
  EX-123 · EX-124"]:::fichier
  RET["registry_tests.json
  TC-456 lié à EX-123"]:::fichier
  ATEL["Atelier 01.1 : couverture
  EX_01 · EX_02 · EX_03 suivies"]:::supervision
  CI["ci.yml rejoue les non-reg"]:::ci

  SRC -->|scan docstrings et marqueurs| BUILD
  BUILD --> REJ
  BUILD --> RET
  REJ --> ATEL
  RET --> ATEL
  RET -->|sélection non-reg| CI
```

### 5.2 Zoom : docstrings et marqueurs

```mermaid
flowchart LR
  SPC["SPC-123.md
  frontmatter id: EX-123
  docstring avec marqueur exigence"]:::fichier
  REG["registry_exigences.json
  EX-123 enregistrée"]:::fichier
  T["test_456.py
  def test_456 avec docstring
  marqueurs test et non-reg"]:::fichier
  RET["registry_tests.json
  TC-456 lié à EX-123"]:::fichier
  CI["ci.yml rejoue TC-456
  à chaque commit"]:::ci

  SPC -->|marqueur exigence| REG
  T -->|marqueur test| RET
  RET -->|non-reg| CI
```

### 5.3 Zoom : traçabilité exigence vers test

```mermaid
flowchart LR
  EX["EX-123
  exigence spécifiée"]:::supervision
  SPC["SPC-123.md
  frontmatter id: EX-123"]:::fichier
  REJ["registry_exigences.json"]:::fichier
  RET["registry_tests.json"]:::fichier
  TC["TC-456
  test lié à EX-123"]:::fichier
  CI["CI verte : EX-123 couverte"]:::ci

  EX --> SPC
  SPC --> REJ
  REJ -->|ID EX-123| RET
  RET --> TC
  TC -->|passe| CI
```

## 6. Rappel méthodologique par phase (modèle à dupliquer)

Dupliquer ce mini-graphe dans la note de chaque phase P1 à P8 (note `P#.md`), puis cocher la liste en dessous. C'est le « rituel » de phase.

```mermaid
flowchart LR
  A["Phase P# · vague V#
  entrée : exigences à couvrir"]:::concept
  B["1. Spec descendante
  SPC rédigées · marqueurs exigence"]:::fichier
  C["2. build_registry.py
  déclenchement manuel"]:::script
  D["3. Tests remontants
  test# rédigés · marqueurs test et non-reg"]:::fichier
  E["4. CI verte
  non-reg rejoués"]:::ci
  F["5. Revue de phase
  registres et graphes à jour"]:::supervision

  A --> B --> C --> D --> E --> F
```

Liste de contrôle de phase (à recopier dans la note de phase) :

1. Les SPC de la phase portent frontmatter `id: EX-###` et docstrings avec marqueur exigence
2. `build_registry.py` relancé après chaque modification de fichier source
3. Les tests de la phase portent le marqueur test avec les ID TC-### et EX-###, et non-reg si rejoués en CI
4. `ci.yml` verte sur la branche de la phase
5. Graphe N1 encore fidèle à la réalité (sinon : le corriger, c'est le test de cohérence)
6. Leçons apprises consignées pour la revue de vague

## 7. Vagues : rappel

| Vague | Phases | Rappel de lecture du V |
| --- | --- | --- |
| V1 | P1, P2 | première remontée : tests unitaires principaux |
| V2 | P3, P4, P5 | intégration des vagues intermédiaires |
| V3 | P6, P7 | intégration large |
| V4 | P8 | bout-en-bout, validation phases complète |

Chaque vague recommence le cycle : spec descendante, tests remontants, supervision permanente. Les vagues **remontent** le V : l'intégration grandit à chaque vague.

## 8. Intégration dans l'amélioration continue

- **Source de vérité** : les registres JSON. Les graphes illustrent, ne dupliquent jamais les ID réels (exemples seulement), donc jamais de divergence silencieuse.
- **Déclencheurs de mise à jour d'un graphe** : nouveau type de fichier (ex. nouveau répertoire dans /03-Application), nouveau marqueur, changement de rôle d'un registre, évolution des vagues.
- **Revue de fin de vague** : vérifier N0 (vol d'oiseau) et N1 (cycle détaillé) contre les registres ; si un écart existe, deux options : le graphe est faux (le corriger) ou la méthodo a dérivé (en discuter).
- **Le graphe comme test de cohérence** : si un graphe ne peut pas être dessiné sans contradiction, la méthodo a un défaut. C'est le principe même de ce document.
- **Versionnage** : les notes `_graphes/` vivent dans le dépôt Git avec le reste ; une évolution de graphe se relit en revue comme un diff de code.

## 9. Frontmatter proposé pour chaque note de graphe

```yaml
type: graphe
niveau: N0  # N0, N1, N2, Rappel
source: registres /02-Donnees
maj: 2026-12-04
phase-concernee: toutes  # ou P#, ou V#
```