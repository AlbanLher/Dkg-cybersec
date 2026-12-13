# 📜 SPEC-02 — Spécification des Contraintes & Règles de Validation ABox

> **Classification** : `TLP:AMBER`  
> **Statut** : 🟢 Approuvé  
> **Domaine Principal** : Meta-Framework DKG (`QU`, `TB`)  
> **Matrice de Rattachabilité** : `EXG-QU-02`, `EXG-QU-03`, `EXG-TB-04`

---

## 📖 1. Glossaire des Acronymes

| Acronyme | Définition Complète | Contextualisation DKG |
| :--- | :--- | :--- |
| **DKG** | Dynamic Knowledge Graph | Graphe de connaissances dynamique unifiant cartographie et faits. |
| **ABox** | Assertional Box | Composante décrivant les individus, données factuelles et instances. |
| **TBox** | Terminological Box | Schéma, concepts ontologiques et hiérarchies. |
| **SHACL** | Shapes Constraint Language | Langage W3C de validation de contraintes d'instances. |
| **CWA** | Closed World Assumption | Hypothèse du monde fermé appliquée lors de la validation. |

---

## 🎯 2. Objet & Portée

La présente spécification définit les **règles formelles d'intégrité et de validation génériques de l'ABox** au sein du DKG Framework.  
Elle est **strictement agnostique du domaine d'application** et fixe :
1. Les critères d'intégrité référentielle entre individus (liens inter-instances).
2. Le typage strict et la validation des plages/formats de littéraux.
3. Les règles d'alignement formel avec les axiomes inverses définis dans la RBox.
4. Le sas de recette qualité et de tolérance aux violations SHACL.

---

## 🏷️ 3. Conventions de Nommage & Identifiants

### 3.1 Identifiants d'Exigences (`EXG-[DOMAINE]-[NUMERO]`)
* **Format** : `EXG-[XX]-[09]` (ex: `EXG-QU-02`, `EXG-QU-03`).

### 3.2 Représentation dans le Code Python
* **Scripts & Modules** : `validate_abox.py`.
* **Tests Pytest** : `test_EXG_QU_02_datatypes()`, `test_EXG_QU_03_zero_violation()`.

### 3.3 URIs (ABox / Instances)
* **Instances** : `snake_case` ou identifiants préfixés déterministes (ex: `dkg_data:asset_srv_web_01`).

---

## 📐 4. Spécifications Formelles & Règles Métier

### 4.1 Intégrité Référentielle Inter-Instances
* **Intégrité Référentielle Stricte** `[EXG-QU-02]` : Toute relation binaire `owl:ObjectProperty` instanciée dans l'ABox entre un individu $A$ et un individu $B$ doit pointer vers un individu $B$ obligatoirement déclaré et typé dans le graphe RDF. Aucun lien vers une URI orpheline non instanciée n'est toléré.

### 4.2 Typage & Restriction des Littéraux (Datatype Properties)
* **Typage et Conformation des Datatypes** `[EXG-QU-02]` : Tout littéral d'instance doit porter un typage XML Schema explicite (`xsd:string`, `xsd:integer`, `xsd:decimal`, `xsd:dateTime`). La validation SHACL associée doit vérifier les critères de cardinalité (`sh:minCount`, `sh:maxCount`), les plages de valeurs (`sh:minInclusive`, `sh:maxInclusive`) et les motifs d'expressions régulières (`sh:pattern`).

### 4.3 Cohérence RBox & Inverses Factuels
* **Matérialisation des Relations Inverses** `[EXG-TB-04]` : Pour toute assertion d'instance $A \xrightarrow{R} B$ où la propriété $R$ possède un inverse déclaré $R^{-1}$ via `owl:inverseOf` dans la RBox, l'assertion réciproque $B \xrightarrow{R^{-1}} A$ doit être formellement matérialisée dans l'ABox ou dérivable sans ambiguïté par le moteur de raisonnement.

### 4.4 Sanity Check & Tolérance de Recette
* **Recette CWA Tolérance Zéro** `[EXG-QU-03]` : L'ABox est soumise à un contrôle automatisé pySHACL exécuté sous *Closed World Assumption*. Le statut d'acceptation de l'ABox exige **$0$ violation** de sévérité `sh:Violation`.

---

## 📊 5. Matrice Synthétique des Exigences (Index de Traçabilité)

| Identifiant | Domaine | Intitulé de l'Exigence | Description & Critères d'Acceptation |
| :--- | :---: | :--- | :--- |
| **EXG-QU-02** | **`QU`** | **Intégrité Référentielle & Datatypes** | Interdiction des URIs orphelines et contrôle strict des types `xsd`. |
| **EXG-QU-03** | **`QU`** | **Sanity Check Zero Violation** | $0$ violation `sh:Violation` détectée lors du contrôle pySHACL. |
| **EXG-TB-04** | **`TB`** | **Matérialisation des Inverses** | Conformité des paires de relations inverses $(R, R^{-1})$ d'instances. |

---

## 🛡️ 6. Gouvernance, Outillage & Validation

* **Validation Automatisée** : Script `03-Application/validate_abox.py` et suite Pytest (`test_phase2_quality.py`).
* **Artefacts Produits** : `DKG_ABox_Master.ttl` validé et snapshot d'immuabilité Phase 2.

---

## 📚 7. Pour aller plus loin (Ressources Pédagogiques)

* **[W3C] SHACL Property Shapes & Constraints** : [W3C SHACL Constraints](https://www.w3.org/TR/shacl/#core-components)
* **[RDF] RDF 1.1 Concepts and Abstract Syntax** : [W3C RDF 1.1](https://www.w3.org/TR/rdf11-concepts/)