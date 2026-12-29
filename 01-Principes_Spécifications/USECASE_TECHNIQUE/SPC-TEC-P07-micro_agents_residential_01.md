---
type: spec
reference: SPC-TEC-P07-micro_agents_residential_01
revision: 4
titre: "Micro-agents residentiels : API agnostique & isolation"
titre_court: micro_agents_residential
description: Spécification technique de l'orchestrateur, des micro-agents, du découplage d'API et de la robustesse de lecture des propriétés.
phase_code: P7
phase_nom: P7 (Micro-Agents Télémétrie PME)
statut: 🟢 ACTIVE
portee: USECASE_TECHNIQUE
public_vise:
  - Architectes Ontologues
  - Développeurs DevSecOps
exigences:
  - id: EXG-TEC-P07-MI_1
    domaine: TEC
    domaine_nom: Technique & Core Framework
    core: true
    phase: P7
    titre: Immuabilité & Parsers Défensifs
    critere: "Classes Pydantic V2 frozen=True et gestion anti-crash des clés JSON[cite: 6]."
    test: PyTest unitaire
    recette: auto
  - id: EXG-TEC-P07-MI_2
    domaine: TEC
    domaine_nom: Technique & Core Framework
    core: true
    phase: P7
    titre: Isolation TLP & Config Externe
    critere: "Respect de la ségrégation TLP:CLEAR et lecture dynamique des sources JSON à chaque exécution."
    test: "PyTest hors ligne avec sources JSON temporaires et HTTP simulé"
    recette: auto
  - id: EXG-TEC-P07-MI_3
    domaine: TEC
    domaine_nom: Technique & Core Framework
    core: true
    phase: P7
    titre: Contrat d'API Agnostique
    critere: Exposition des services par routes JSON pour découplage d'IHM.
    test: Tests de contrat API
    recette: auto
---

# 📜 Architecture des Micro-Agents, API Agnostique & Sécurisation des Données 
## 📖 1. Résumé Exécutif & Glossaire 
### 1.1 Objectif Formaliser l'implémentation logicielle des micro-agents de la Phase 7 en garantissant : 
1. **L'indépendance technologique (Découplage IHM / Backend)** : Le moteur fonctionne de manière autonome via une API REST ou des modules Python purs, acceptant n'importe quel front-end (Streamlit, React, JS natif). 
2. **La robustesse de la lecture des propriétés** : Sécurisation totale face aux erreurs de parsing (clés absentes, types incorrects, dictionnaires mal formés). 

### 1.2 Glossaire Technique
| Acronyme / Concept | Définition | Contexte DKG | 
| :--- | :--- | :--- |
| **Parser Défensif** | Logique de lecture sécurisée avec valeurs par défaut et gestion d'exceptions. | Empêche les plantages sur données tierces incomplètes. |
| **Pydantic V2 `frozen=True`** | Immuabilité garantie des objets de télémétrie en mémoire[cite: 6]. | Intégrité des états ABox. | 

## 🏗️ 2. Architecture & Découplage Framework 

```mermaid
graph LR
	A[Clients IHM: Streamlit - JS Web] -->|Requêtes REST - JSON| B[API Backend Python] 
	B --> C[Home_SOC_Orchestrator]
	C --> D[LocalInventoryAgent] 
	C --> E[ExternalCTIAgent -Config.json-]
	C --> F[AdvisorAgent]
```

## 📐 3. Spécifications Formelles & Sécurisation Code

### 3.1 Exigences de Robustesse sur la Lecture des Propriétés

Pour éviter les échecs de lecture de propriétés (constatés lors des phases précédentes), tout script d'ingestion (JSON d'actifs ou flux CTI) doit appliquer le patron de conception **Parser Défensif** :

- Interdiction d'accéder directement à une clé d'un dictionnaire par `data["cle"]`.
    
- Utilisation systématique de la méthode sécurisée `data.get("cle", "valeur_par_defaut")`.
    
- Validation par modèle Pydantic V2 avec des champs optionnels (`Optional[...]`) ou des valeurs par défaut explicites.
    

### 3.2 Exemple de Schéma d'Entrée Externe (`external_sources_config.json`)

Stocké dans `02-Donnees/Source_Gene_Graph/Residentiel/` pour piloter les connecteurs réseau de l'agent CTI sans modifier le code source. Le catalogue `external_sources_catalog.json` suit le même contrat de marquage.

```json
{
  "sources": [
    {
      "source_id": "cisa_kev",
      "name": "CISA Known Exploited Vulnerabilities",
      "type": "Structured",
      "target_tlp": "TLP:CLEAR",
      "endpoint_url": "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",
      "timeout_seconds": 10,
      "enabled": true
    }
  ]
}
```

Les fichiers live et catalogue sont relus à chaque appel de `fetch_all_cti()`. Toute source absente de marquage `target_tlp: TLP:CLEAR`, ou portant un autre marquage, est refusée avant tout appel réseau. Une absence de fichier ou un JSON illisible produit un log visible et une liste vide, afin de préserver le fonctionnement hors ligne sans masquer l'erreur.

## 📊 4. Matrice d'Exigences Techniques (EXG-)

<!-- GENERATED:TABLE_EXG ne pas éditer -->
| EXG | Domaine | Core | Titre | Critère | Test | Recette |
| :--- | :--: | :--: | :--- | :--- | :--- | :--: |
| `EXG-TEC-P07-MI_1` | TEC | ✅ | Immuabilité & Parsers Défensifs | Classes Pydantic V2 frozen=True et gestion anti-crash des clés JSON[cite: 6]. | PyTest unitaire | auto |
| `EXG-TEC-P07-MI_2` | TEC | ✅ | Isolation TLP & Config Externe | Respect de la ségrégation TLP:CLEAR et lecture dynamique des sources JSON à chaque exécution. | PyTest hors ligne avec sources JSON temporaires et HTTP simulé | auto |
| `EXG-TEC-P07-MI_3` | TEC | ✅ | Contrat d'API Agnostique | Exposition des services par routes JSON pour découplage d'IHM. | Tests de contrat API | auto |
<!-- /GENERATED:TABLE_EXG -->


## 🛡️ 5. Outillage & Traçabilité Pytest

- **Scripts d'Implémentation :** `03-Application/phases/Phase7/external_cti_agent.py`, `correlation_agent.py`, `residential_agent.py` et `home_soc_orchestrator.py`
    
- **Suite de Test Associée :** `03-Application/Test/Moteurs_Modules_Fonctions/residential/test_phase7_residential.py`
    
- **Artefacts Produits :** chemins portés par `03-Application/core/config.py`. L'ancien chemin `Snapshots_Phases` est historique. Toute fusion ou relocation des modules et artefacts reste arbitrée dans la brique 5S3.