# 📜 SPEC-03 — Framework CTI Externe & Superposition Cross-TLP

> **Classification** : `TLP:CLEAR` (Ingestion) / `TLP:AMBER` (Modèle)  
> **Statut** : 🟢 Approuvé  
> **Domaine Principal** : Ingestion CTI Externe (`CT`, `SE`)  
> **Matrice de Rattachabilité** : `EXG-CT-01`, `EXG-CT-02`, `EXG-SE-01`

---

## 📖 1. Glossaire des Acronymes

| Acronyme | Définition Complète | Contextualisation DKG |
| :--- | :--- | :--- |
| **CTI** | Cyber Threat Intelligence | Renseignements sur les menaces informatiques (flux ouverts/publics). |
| **KEV** | Known Exploited Vulnerabilities | Catalogue CISA des vulnérabilités exploitées dans le sauvage. |
| **NVD** | National Vulnerability Database | Référentiel NIST des CVE et scores de sévérité CVSS. |
| **TLP** | Traffic Light Protocol | Protocole de partage d'informations sensible (`CLEAR`, `AMBER`, `RED`). |

---

## 🎯 2. Objet & Portée

Définir le cadre d'ingestion des référentiels CTI ouverts (NVD, MITRE, CISA KEV) et leur raccordement avec le socle TBox/ABox existant sans compromettre la confidentialité des données internes.

---

## 🏷️ 3. Conventions de Nommage & Identifiants

### 3.1 Identifiants d'Exigences (`EXG-[DOMAINE]-[NUMERO]`)
* **Format** : `EXG-CT-01`, `EXG-CT-02`, `EXG-SE-01`.

### 3.2 URIs & Termes Ontologiques (Graphe CTI)
* **Namespace CTI** : `http://dkg.cybersec.org/cti#` (`dkg-cti:`).
* **Instances CTI** : Identifiants officiels normalisés (ex: `dkg-cti:CVE-2024-SILENT`, `dkg-cti:CWE-22`).

---

## 📐 4. Spécifications Formelles & Modèle de Rôles

### 4.1 Modèle de Rôles Cross-TLP (RBox)
* **Lien Inter-Graphes** `[EXG-CT-01]` : Connection étanche entre l'ABox interne (`TLP:RED`) et la CTI publique (`TLP:CLEAR`) via la TBox commune (`TLP:AMBER`).

| Propriété | Domaine (Source) | Portée (Cible) | Nature OWL / TLP |
| :--- | :--- | :--- | :--- |
| `dkg:hasVulnerability` | `dkg:SoftwareComponent` (`TLP:RED`) | `dkg:Vulnerability` (`TLP:CLEAR`) | `owl:ObjectProperty` (Cross-TLP) |
| `dkg:exploitsWeakness` | `dkg:Vulnerability` (`TLP:CLEAR`) | `dkg:Weakness` (`TLP:CLEAR`) | `owl:ObjectProperty` |
| `dkg:hasThreatPattern` | `dkg:Weakness` (`TLP:CLEAR`) | `dkg:ThreatPattern` (`TLP:CLEAR`) | `owl:ObjectProperty` |

### 4.2 Dictionnaire de Données CTI (Datatype Properties)
* **Intégrité des Métriques CTI** `[EXG-CT-02]` : Ingestion obligatoire des attributs de sévérité et d'exploitation active.

| Propriété | Domaine | Type XSD | Description |
| :--- | :--- | :--- | :--- |
| `dkg:cvssScore` | `dkg:Vulnerability` | `xsd:float` | Score de sévérité CVSS (0.0 à 10.0). |
| `dkg:isCisaKev` | `dkg:Vulnerability` | `xsd:boolean` | Indicateur d'exploitation active CISA KEV. |

---

## 📊 5. Matrice Synthétique des Exigences (Index de Traçabilité)

| Identifiant | Domaine | Intitulé de l'Exigence | Description & Critères d'Acceptation |
| :--- | :---: | :--- | :--- |
| **EXG-CT-01** | **`CT`** | **Superposition Cross-TLP** | Connexion sans fuite de données entre ABox interne et CTI publique. |
| **EXG-CT-02** | **`CT`** | **Ingestion Référentiels CTI** | Mappings conformes des flux NVD, MITRE ATT&CK et CISA KEV. |
| **EXG-SE-01** | **`SE`** | **Marquage TLP Strict** | Isolation physique des fichiers Turtle par niveau de classification. |

---

## 🛡️ 6. Gouvernance, Outillage & Validation

* **Validation Automatisée** : Test d'ingestion sous `test_phase2_cti_ingestion.py`.
* **Artefacts Produits** : `DKG_ABox_CTI_Master.ttl` (`TLP:CLEAR`).