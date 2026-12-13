# 📜 SPEC-UC-01 — Instanciation UseCase Cyber (ABox SI & Cartographie)

> **Classification** : `TLP:AMBER`  
> **Statut** : 🟢 Approuvé  
> **Domaine Principal** : UseCase Cyber / Cartographie SI (`TB`, `QU`, `SE`)  
> **Matrice de Rattachabilité** : `EXG-TB-01`, `EXG-QU-02`, `EXG-QU-03`, `EXG-SE-01`

---

## 📖 1. Glossaire des Acronymes

| Acronyme | Définition Complète | Contextualisation DKG |
| :--- | :--- | :--- |
| **DKG** | Dynamic Knowledge Graph | Graphe de connaissances dynamique. |
| **ABox** | Assertional Box | Données factuelles et cartographie SI d'entreprise. |
| **CVE** | Common Vulnerabilities and Exposures | Référentiel des vulnérabilités. |
| **CAPEC** | Common Attack Pattern Enumeration | Modes opératoires d'attaque. |

---

## 🎯 2. Objet & Portée

La présente spécification encadre la réalisation du **Jeu de Données Factuelles de Synthèse (ABox)** pour le UseCase Cybersécurité (Vague 1 / Phase 2).  
Elle définit :
1. La structure du namespace et la convention de nommage des URIs d'instances.
2. Le modèle de population de la cartographie du SI (Actifs, Composants).
3. L'intégration des Référentiels Publics de Menaces et Vulnérabilités (CVE, CWE, CAPEC).
4. Les règles d'export et d'assemblage du fichier maître `DKG_ABox_Master.ttl`.

---

## 🏷️ 3. Conventions de Nommage & Identifiants

### 3.1 Identifiants d'Exigences (`EXG-[DOMAINE]-[NUMERO]`)
* **Format** : `EXG-TB-01`, `EXG-QU-02`, `EXG-QU-03`.

### 3.2 URIs & Nommage des Instances (ABox)
* **Namespace Référentiel Données** `[EXG-TB-01]` : L'espace de noms d'instanciation du UseCase Cyber est fixe à `http://dkg.cybersec.org/data/` (`dkg-data:`).
* **URIs Déterministes** `[EXG-QU-02]` : Nommage prévisible (`dkg-data:Asset-Srv-Prod-01`, `dkg-data:Comp-Apache-2-4`).

---

## 📐 4. Spécifications Formelles & Structure ABox

### 4.1 Complétude de la Chaîne Cyber
* **Graphe Cyber Métier** `[EXG-QU-02]` : Le jeu d'instances de synthèse doit obligatoirement inclure et relier la chaîne complète :
  * **Actifs du SI** (`dkg:Asset`) : Ex. Serveur Web Prod (`dkg-data:Asset-Srv-Prod-01`).
  * **Composants Logiques** (`dkg:SoftwareComponent`) : Ex. Service Apache HTTP (`dkg-data:Comp-Apache-2-4`).
  * **Vulnérabilités NIST** (`dkg:Vulnerability`) : Ex. `dkg-data:CVE-2021-41773`.
  * **Faiblesses Logicielles** (`dkg:Weakness`) : Ex. `dkg-data:CWE-22`.
  * **Modes Opératoires** (`dkg:ThreatPattern`) : Ex. `dkg-data:CAPEC-126`.
  * **Marquage TLP** (`dkg:TLPMarking`) : Level TLP dédié (`dkg-data:TLP-AMBER`).

```turtle
# --- Snippet de validation ABox Cyber ---
dkg-data:Asset-Srv-Prod-01 a dkg:Asset ;
    rdfs:label "Serveur Web de Production"@fr ;
    dkg:hasInstalledComponent dkg-data:Comp-Apache-2-4 ;
    dkg:hasTLPMarking dkg-data:TLP-AMBER .

dkg-data:Comp-Apache-2-4 a dkg:SoftwareComponent ;
    rdfs:label "Apache HTTP Server 2.4.41"@fr ;
    dkg:hasVulnerability dkg-data:CVE-2021-41773 .

dkg-data:CVE-2021-41773 a dkg:Vulnerability ;
    dkg:cvssScore "7.5"^^xsd:decimal ;
    dkg:exploitsWeakness dkg-data:CWE-22 .
```

## 📊 5. Matrice Synthétique des Exigences (Index de Traçabilité)

|**Identifiant**|**Domaine**|**Intitulé de l'Exigence**|**Description & Critères d'Acceptation**|
|---|---|---|---|
|**EXG-TB-01**|**`TB`**|**Namespace Instance Dedicated**|Utilisation exclusive de `http://dkg.cybersec.org/data/`.|
|**EXG-QU-02**|**`QU`**|**Format Identifiants & Datatypes**|Format URIs normé et respect du range CVSS decimal $[0.0, 10.0]$.|
|**EXG-QU-03**|**`QU`**|**Sanity Check ABox Zero Error**|$0$ erreur de validation sous CWA lors du contrôle Pytest.|

## 🛡️ 6. Gouvernance, Outillage & Validation

- **Validation Automatisée** : Exécution du script `03-Application/generate_phase2_abox.py`.
    
- **Artefact Produit** : Fichier maître `02-Donnees/Master_Transversal/DKG_ABox_Master.ttl`