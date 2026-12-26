# 02-Donnees : doctrine des données v2

- **Canon documentaire :** commit `686dfb23f69535461dc9b63f4bd35587a67fc967`
- **Réalignement :** BRIQUE_5S_2, 26 décembre 2026
- **Source unique de vérité des chemins :** `03-Application/core/config.py`

Quatre zones, une règle : **la nature d'un fichier se lit depuis l'arborescence**. Les exemples ci-dessous distinguent les fichiers présents au canon des familles seulement réservées.

## Les quatre zones

### 1. `Source_Gene_Graph/`

Matière première des générateurs TTL :

- `CTI_structuree/` ;
- `CTI_textuelle/` ;
- `Scan_poste/` ;
- `Gateway_payloads/` ;
- `Residentiel/`.

Lecture seule pour l'application. Les générateurs y puisent les sources et n'y écrivent pas.

### 2. `Coffre/`

Références épinglées consommées par l'application. Le Coffre contient **quatre zones de diffusion TLP** :

```text
Coffre/
├── Graph/
│   ├── TLP_AMBER_TBox/          # ontologie de référence, règles et shapes
│   ├── TLP_RED_ABox_Int/        # ABox internes par terrain fonctionnel
│   ├── TLP_CLEAR_ABox_Ext/      # CTI, EOL et référentiels externes
│   └── TLP_GREEN_Com_Interne/   # produits d'exécution prévus par le SSOT
└── Non_Graph/                   # catalogues et registres non RDF
```

La zone GREEN du Coffre est bien une zone du Coffre. Le SSOT y épingle notamment `api_gateway_audit.log` et `execution_results.json`. Elle ne doit pas être confondue avec le Workset.

Les références du Coffre évoluent par **promotions arbitrées**, tracées dans `arbitrages.json`.

### 3. `Configuration_init_terrains/`

Manifestes de terrain et **pinning** fichier + version. Au canon, les manifestes réellement présents sont :

| Manifeste | Terrain |
|---|---|
| `fonc_01.json` | Résidentiel |
| `fonc_02.json` | Hôte simulé et inventaire pur |
| `fonc_03.json` | Terrain fonctionnel du récit SOC_1, anciennement appelé `so2` |

Un terrain s'ajoute en données selon le contrat de manifeste, sans dupliquer les chemins dans le code.

### 4. `Workset/`

Espace d'exécution **gitignoré et réinitialisable** sur une configuration épinglée. Contrairement au Coffre, le Workset possède **trois sous-répertoires** dans le SSOT :

```text
Workset/
├── TLP_AMBER_TBox/
├── TLP_RED_ABox_Int/
├── TLP_CLEAR_ABox_Ext/
└── TLP_GREEN_Com_Interne/
```

**Il n'existe pas de `Workset/TLP_GREEN_Com_Interne/` dans le SSOT au canon.** Toute évolution de cette structure relève d'un arbitrage et d'une modification de `config.py`, pas d'une simple retouche documentaire.

## Nommage des terrains et des fichiers

- **Terrains fonctionnels :** préfixe `fonc_XX`, par exemple `fonc_01`, `fonc_02`, `fonc_03`. L'acronyme identifie le terrain, pas une assistance.
- **Terrains d'intégration :** manifestes JSON en `int_XX`, par exemple `int_01.json`. Famille réservée au cadrage P11B ; **aucun manifeste Int n'est présent au canon**.
- **Ontologie de référence :** marque documentaire `Ref_`, réservée aux fichiers de l'ontologie TLP:AMBER. Le pseudo-terrain `Ref` reste le terme employé par le SSOT.
- **Fichiers RDF :** `DKG_<Structure>_[<Terrain>]_<Complément>[_vN].ttl`, avec Structure ∈ {TBox, Rules, SHACL, SKOS, ABox-Int, ABox-Ext}.

Les identifiants de récit `so1`, `so2`, `so3` ne sont pas des noms de manifestes. La correspondance actée est `so2` → terrain `fonc_03`.

## Contrats

- **Contrat de terrain :** la sélection TBox impose la conformité SHACL de la sélection, validée au montage (fail-fast GOU_32).
- **Inférences non persistées :** le delta déduit vit en mémoire. L'ancien `DKG_ABox_Infered.ttl` est un fossile archivé dans `06-Archives/`.
- **Résolution par constantes :** la production et les fixtures résolvent les terrains par les constantes de `config.py`, jamais par une jointure implicite de répertoire.
- **Mode hors ligne :** l'absence d'une source externe dégrade un enrichissement, jamais l'exposition locale.
- **Double référence :** un terrain d'exécution et un livrable de recette ne sont fusionnés que si leurs contrats et contenus sont identiques.

## Abrogé par cette doctrine (D-6)

Les mentions suivantes sont conservées uniquement pour l'historique :

- `Master_Transversal/` ;
- `Input_Phases/PhaseX/seed/` et la doctrine `TO_seeds` ;
- `Workset_P8/` ;
- `Registres/` à la racine des données ;
- `TLP_RED_Infered_Graph/` comme zone persistée.

Le figeage par copie est abrogé au profit du **pinning** fichier + version avec témoin de rejeu. L'historique reste dans les tags Git et dans `06-Archives/`.

## Références de contrôle

- `03-Application/core/config.py` : chemins et constantes canoniques.
- `00-Projet/phases/Phase11/bilan-5s-1-doctrine-des-données-v2.md` : résultat et limites de D-6.
- `00-Projet/phases/Phase11/Phase11_content.md` : arbitrages et carnet de la BRIQUE_5S_2.