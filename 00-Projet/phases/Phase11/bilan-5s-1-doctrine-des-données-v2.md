# Bilan 5S-1 : doctrine des données v2

**Projet :** DKG-CyberSec  
**Chantier :** D-6, migration vers le Coffre unique  
**Date :** 23 décembre 2026  
**Commit témoin :** `47e95dc` sur `main`

> **Définition.** Le 5S est la grille de travail utilisée pour ce chantier : **Seiri** (trier), **Seiton** (ranger), **Seiso** (nettoyer), **Seiketsu** (standardiser), **Shitsuke** (entretenir la discipline par des preuves rejouées).
>
> **Périmètre.** Ce document capitalise D-6 comme premier chantier 5S appliqué aux données. La ventilation stricte entre 5S-1 (phases 1 à 7) et 5S-2 (vague en cours) reste à cadrer : ce bilan ne prétend pas que chaque fichier des phases 1 à 7 a été audité individuellement.

## 1. Résultat en une page

| Indicateur | Avant | Après | Preuve |
|---|---:|---:|---|
| Collecte des tests | 20 erreurs | 0 erreur | `pytest` |
| Plancher de tests | non jouable | **172 réussites, 0 échec** | hook de commit et rejeu |
| Exigences au registre | 135 | 135 | dry-run du registre |
| Nouvelles / disparues / modifiées | à vérifier | **0 / 0 / 0** | dry-run `registry_exigences.json` |
| Ancres testes-exigences fantômes | à vérifier | **0** | génération de `vue_ancrages_tests.md` |
| Tests sans exigence | à vérifier | **0** | génération du registre des tests |
| Volumes de données | dispersés entre plusieurs arborescences | Coffre unique par zone de diffusion | commit `47e95dc` |

**Commit :** 103 fichiers changés, 2 150 insertions, 1 015 suppressions.  
**État :** commité et poussé sur `main`.

## 2. Ce que chaque étape du 5S a produit

| Étape | Application concrète | Résultat observable |
|---|---|---|
| **Seiri, trier** | Supprimer les doubles emplois : anciens emplacements de données, constantes abrogées, inférences persistées sans besoin, artefacts MITM redondants | Une source de vérité par usage ; les anciens chemins ne pilotent plus le code |
| **Seiton, ranger** | Regrouper les graphes par zone de diffusion, déclarer les terrains, isoler le Workset jetable | Arborescence `Coffre/`, manifestes `fonc_01/02/03`, Workset exclu de Git |
| **Seiso, nettoyer** | Corriger les références résiduelles, les exports manquants, les messages obsolètes et les métriques qui sous-comptaient | Imports cohérents, métrique de frugalité de nouveau alimentée par le Coffre |
| **Seiketsu, standardiser** | Imposer les noms épinglés, la configuration centrale et le chargement par manifeste | `config.py` devient la source unique de vérité, `local_volumes.py` résout les terrains par ses constantes |
| **Shitsuke, entretenir** | Exiger dry-run, plancher de tests, vues générées et rejeu témoin | Le hook de commit a rejoué l'ensemble des contrôles avant acceptation |

## 3. Architecture livrée

```text
02-Donnees/
├── Coffre/
│   ├── Graph/
│   │   ├── TLP_AMBER_TBox/       # ontologies, règles, référentiels partagés
│   │   ├── TLP_RED_ABox_Int/     # terrains internes : foyer, hôte, exposition
│   │   ├── TLP_CLEAR_ABox_Ext/   # CTI externe et référentiels publics
│   │   └── TLP_GREEN_Com_Interne/# journaux et résultats d'exécution
│   └── Non_Graph/                # registres qui ne sont pas des graphes
├── Configuration_init_terrains/  # fonc_01.json, fonc_02.json, fonc_03.json
├── Source_Gene_Graph/            # sources ayant produit les graphes
├── Workset/                      # espace jetable, exclu de Git
└── runtime/                      # états d'exécution non capitalisés
```

TLP signifie ici **marquage de diffusion des informations** : CLEAR, GREEN, AMBER et RED séparent les zones selon leur sensibilité.

## 4. Défauts structurels corrigés

### 4.1 Une configuration doit être complète, pas seulement déplacée

Déplacer un répertoire sans exporter toutes les constantes attendues provoque des erreurs de collecte en cascade. La correction a rétabli les champs, propriétés et exports manquants de `core/config.py`.

**Règle capitalisée :** tout chemin consommé par un test ou un moteur doit exister dans la source unique de vérité, sous une forme directement importable.

### 4.2 Les tests patchent des constantes, pas des répertoires

Le chargeur résolvait initialement les terrains par répertoire. Les fixtures, qui remplacent les constantes de configuration, étaient donc contournées et le vrai Coffre était lu à leur place.

**Règle capitalisée :** la résolution doit passer par les constantes de configuration. La correspondance par nom épinglé est prioritaire ; le repli par position ne sert que pour les fixtures renommées.

### 4.3 Une source CTI absente ne doit pas effacer une exposition

Le chargement de l'union des graphes perdait l'exposition lorsque le fonds CTI était absent. C'est contraire au fonctionnement hors ligne : une donnée locale reste servable même si une source externe est indisponible.

**Règle capitalisée :** isoler la lecture de l'union, la confrontation CTI et la sérialisation. Une absence externe dégrade un enrichissement, jamais l'exposition locale.

### 4.4 Deux artefacts distincts ne doivent pas être fusionnés par commodité

La migration avait réuni sous un même terrain :

- l'**inventaire pur**, sans vulnérabilités préexistantes, utilisé par le démonstrateur et la confrontation ;
- le livrable **CyberChain**, contenant les chaînes CVE-CWE-CAPEC et les scores CVSS utilisés par les recettes de qualité des phases 2 et 3.

Aucun fichier unique ne pouvait satisfaire ces deux usages. La correction a rétabli :

- `ABOX_INT_FONC_02_PATH` pour l'inventaire pur ;
- `ABOX_P2_CYBERCHAIN_PATH` pour le livrable CyberChain ;
- le repointage des seuls tests de qualité concernés.

**Règle capitalisée :** un terrain d'exécution et un livrable de recette peuvent porter le même sujet métier tout en étant deux références différentes.

### 4.5 Une métrique peut se dégrader sans planter

Après abrogation des anciennes constantes, la métrique de frugalité ignorait silencieusement les fichiers absents. Elle ne plantait pas, mais sous-comptait le magasin de données.

**Contrôle après correction :** 63 209 octets disponibles, 12 250 octets chargés, ratio 19,38 %, aucune erreur de parsing.

**Règle capitalisée :** une robusteesse par attribut absent doit distinguer « absent sur ce déploiement » de « abrogé par une migration ».

## 5. Preuves de non-régression

Contrôles joués sur le contenu commité :

```bash
python -m pytest -q
# 172 passed
```

Le dry-run du registre a produit :

```text
NOUVELLES depuis specs : 0
DISPARUES du registre : 0
CHAMPS MODIFIES : 0
```

La génération des vues a produit :

```text
EXG ancrées : 77
ancres fantômes : 0
non conformes : 0
tests nus : 0
tests collectés : 172
ancres (test, exigence) : 175
```

La suppression de l'ancien artefact MITM a été vérifiée par comparaison des contenus dans Git : les deux fichiers sources étaient identiques dans `HEAD`. Aucun contenu SKOS n'a été perdu par cette opération.

## 6. Limites et points ouverts

Ces points ne sont **pas** présentés comme soldés :

1. **Fichier temporaire Git.** Un fichier swap `.config.py.bkpswp` a été inclus dans le commit et était encore visible sur `main` lors du dernier contrôle distant. Sa suppression et son exclusion restent à confirmer.
2. **Finition documentaire.** Les derniers messages utilisateur et la section de structure du README des données doivent être revérifiés sur le poste.
3. **Contenu du registre SKOS.** Le fichier `DKG_SKOS_Ref_Socle.ttl` contenait déjà un score d'alignement `candidate_99` avant D-6. Ce n'est pas une régression de la migration, mais le contenu métier reste à trancher avec le consolidateur SKOS.
4. **Dette de recette.** Le générateur signale 42 exigences marquées `recette=auto` sans test associé. Ce constat est antérieur au présent chantier et doit faire l'objet d'un arbitrage séparé.
5. **Ventilation 5S-1 / 5S-2.** Le présent lot a traité la doctrine et les consommateurs transverses. L'audit fichier par fichier des phases 1 à 7, puis celui de la vague en cours, reste à cadrer.

## 7. Backlog issu du bilan

- **5S-2, données de la vague en cours :** rejouer la même grille sur les terrains et livrables P8 à P10, sans préjuger du résultat.
- **5S-3, scripts :** réduire les 24 scripts de `phases/` vers `core/`, `api/`, `models/` et `scripts/`, avec fusions plutôt que copies pour les doublons de moteurs.
- **5S-4, tests :** ventiler en deux étapes. D'abord les tests des phases 1 à 7 ; ensuite, après finalisation et test des briques de la phase 11 et intégration, ranger les tests par assistance, par moteur ou par interface.
- **Gouvernance :** traiter les 42 exigences sans test et le contenu du registre SKOS dans des arbitrages dédiés.

## 8. Capitalisation : les neuf règles à réutiliser

1. Une migration de données commence par l'inventaire des **consommateurs**, pas par le déplacement des fichiers.
2. La source unique de vérité doit exposer **tous** les chemins consommés.
3. Le code de production et les fixtures doivent résoudre les données **par le même mécanisme**.
4. Une source externe absente ne doit jamais supprimer une donnée locale.
5. Un terrain d'exécution et un livrable de recette ne sont fusionnables que si leurs contenus et contrats sont identiques.
6. Une métrique doit rendre visible une perte de périmètre, pas seulement une erreur d'exécution.
7. Toute suppression ou fusion de fichiers se prouve par `diff` sur les contenus versionnés.
8. Les greps de fin de migration couvrent le code, les messages utilisateur et la documentation.
9. Un chantier n'est clos que par des témoins rejoués : tests, registre, vues et état Git.

---

**Conclusion.** Ce premier chantier a surtout démontré que la complexité venait des rôles implicites : deux contenus sous un nom, des chemins lus sans passer par la configuration, des dégradations silencieuses. La doctrine v2 réduit cette complexité en rendant les rôles explicites, déclarés et vérifiables. La suite ne devra pas déplacer davantage de fichiers avant d'avoir cadré les briques 5S-2, 5S-3 et 5S-4.