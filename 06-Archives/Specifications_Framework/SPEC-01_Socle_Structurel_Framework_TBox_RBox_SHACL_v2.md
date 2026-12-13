# 📜 SPEC-01 — Spécification du Socle Structurel Framework (TBox, RBox & SHACL)

> **Classification** : `TLP:AMBER`  
> **Statut** : 🟢 Approuvé  
> **Domaine Principal** : Meta-Framework DKG (`TB`, `QU`, `SH`)  
> **Matrice de Rattachabilité** : `EXG-TB-01`, `EXG-TB-02`, `EXG-TB-03`, `EXG-TB-04`, `EXG-TB-05`, `EXG-QU-01`, `EXG-SH-01`

---

## 📖 1. Glossaire des Acronymes

| Acronyme | Définition Complète | Contextualisation DKG |
| :--- | :--- | :--- |
| **DKG** | Dynamic Knowledge Graph | Graphe de connaissances dynamique unifiant CTI et cartographie SI. |
| **TBox** | Terminological Box | Composante décrivant la structure abstraite (classes, hiérarchies et métadonnées). |
| **RBox** | Role Box | Composante décrivant les propriétés, rôles, domaines/portées et axiomes d'inversion. |
| **SHACL** | Shapes Constraint Language | Langage W3C de validation de contraintes structurelles. |
| **SKOS** | Simple Knowledge Organization System | Standard d'alignement et de représentation lexicale. |

---

## 🎯 2. Objet & Portée

La présente spécification définit la méta-architecture ontologique du **DKG Framework**.  
Elle est **strictement agnostique du domaine d'application** et fixe les règles formelles de construction :
1. De la couche Terminologique (**TBox** : typage OWL et règles d'héritage).
2. De la couche des Rôles (**RBox** : relations, domaines, portées et inverses formelles).
3. Du socle lexical multilingue (**SKOS**).
4. Des contraintes d'intégrité et de validation d'architecture (**SHACL Shapes**).

---

## 🏷️ 3. Conventions de Nommage & Identifiants

### 3.1 Identifiants d'Exigences (`EXG-[DOMAINE]-[NUMERO]`)
* **Format** : `EXG-[XX]-[09]` (ex: `EXG-TB-01`, `EXG-QU-01`).
* **Règle** : Les exigences se rattachent exclusivement aux domaines officiels `TB` (TBox Master), `QU` (Qualité) et `SH` (Shapes).

### 3.2 Représentation dans le Code Python
* **Scripts & Modules** : `generate_phase1_socle.py`.
* **Tests Pytest** : `test_EXG_TB_01_namespace()`, `test_EXG_QU_01_shacl_coverage()`.

### 3.3 URIs & Termes Ontologiques (TBox / RBox)
* **Classes & Datatypes** : `PascalCase` (ex: `dkg:Asset`, `dkg:Vulnerability`).
* **Propriétés & Rôles** : `camelCase` (ex: `dkg:hasVulnerability`, `dkg:exploitsWeakness`).

---

## 📐 4. Spécifications Formelles & Méta-Règles

### 4.1 Espaces de Noms & Séparateurs Abstraits
* **Séparateur dièse obligatoire** `[EXG-TB-01]` : Tout concept du Framework TBox/RBox doit résider sous l'espace de noms racine du framework et utiliser le séparateur `#` afin de garantir un chargement performant en mémoire du schéma d'ontologie.

### 4.2 Directives d'Architecture TBox (Classes & Typage)
* **Typage Formel Explicite** `[EXG-TB-02]` : Tout concept du schéma doit être explicitement typé `owl:Class`, `owl:ObjectProperty` ou `owl:DatatypeProperty`.
* **Héritage N-Tiers** : Les sous-classes doivent utiliser `rdfs:subClassOf` de manière stricte sans boucle cyclique.

### 4.3 Directives d'Architecture RBox (Relations & Inverses)
* **Domaine et Portée Explicites** `[EXG-TB-03]` : Toute relation entre entités doit être déclarée comme `owl:ObjectProperty` avec attribution stricte de son domaine (`rdfs:domain`) et de sa portée (`rdfs:range`).
* **Axiomes d'Inversion Systématiques** `[EXG-TB-04]` : Pour chaque relation binaire $R$, il doit exister une relation inverse $R^{-1}$ explicitée par l'attribut `owl:inverseOf`.

### 4.4 Directives Lexicales SKOS (Couche Multilingue)
* **Couverture Lexicale SKOS** `[EXG-TB-05]` : Chaque classe ou propriété abstraite déclarée doit obligatoirement comporter :
  * Un libellé principal `skos:prefLabel` en français (`@fr`) et anglais (`@en`).
  * Une définition textuelle explicite sous `skos:definition`.

### 4.5 Directives SHACL (Validation & Couplage Systématique)
* **Couplage Obligatoire TBox ↔ SHACL** `[EXG-QU-01]` : Toute classe déclarée dans la TBox (`owl:Class`) doit obligatoirement posséder une forme SHACL (`sh:NodeShape`) correspondante liée via `sh:targetClass`.
* **Méta-Shapes SHACL** `[EXG-SH-01]` : Le socle doit inclure la déclaration de `sh:NodeShape` et `sh:PropertyShape` conformes aux spécifications W3C pour valider sous *Closed World Assumption* (CWA) :
  * La cardinalité des propriétés (`sh:minCount`, `sh:maxCount`).
  * Le typage des valeurs pointées (`sh:class` ou `sh:datatype`).

---

## 📊 5. Matrice Synthétique des Exigences (Index de Traçabilité)

| Identifiant | Domaine | Intitulé de l'Exigence | Description & Critères d'Acceptation |
| :--- | :---: | :--- | :--- |
| **EXG-TB-01** | **`TB`** | **Espace de Noms & Séparateur `#`** | Obligation d'utiliser le séparateur `#` pour la TBox/RBox. |
| **EXG-TB-02** | **`TB`** | **Typage OWL Strict** | $100\%$ des classes et propriétés doivent avoir un typage OWL formel. |
| **EXG-TB-03** | **`TB`** | **Domaine et Portée Explicites** | Interdiction de déclarer une `owl:ObjectProperty` sans `rdfs:domain` ni `rdfs:range`. |
| **EXG-TB-04** | **`TB`** | **Symétrie RBox & Inverses** | Toute propriété d'objet possède une propriété inverse liée par `owl:inverseOf`. |
| **EXG-TB-05** | **`TB`** | **Couverture SKOS Complète** | Prescriptions `skos:prefLabel` (FR/EN) et `skos:definition` obligatoires. |
| **EXG-QU-01** | **`QU`** | **Couplage TBox ↔ SHACL** | $100\%$ des classes `owl:Class` possèdent au moins une `sh:NodeShape` dédiée. |
| **EXG-SH-01** | **`SH`** | **Méta-Shapes de Validation** | Présence de contraintes SHACL conformes aux spécifications W3C. |

---

## 🛡️ 6. Gouvernance, Outillage & Validation

* **Validation Automatisée** : Script `generate_phase1_socle.py` et contrôles Pytest.
* **Critère d'Acceptation** : Validation syntaxique RDF/Turtle et absence d'orphelins ou de propriétés sans inverse.
* **Artefact Produit** : Fichier TBox master du Framework (`DKG_TBox_Master.ttl`).

---

## 📚 7. Pour aller plus loin (Ressources Pédagogiques)

* **[W3C] OWL 2 Direct Semantics** : [W3C Recommendation](https://www.w3.org/TR/owl2-direct-semantics/)
* **[W3C] SHACL Core Language** : [W3C SHACL Specification](https://www.w3.org/TR/shacl/)