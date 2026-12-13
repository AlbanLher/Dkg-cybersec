# Spécification Technique : IHM & Contrats d'Échange SOC_1 (Phase 8)

## 1. Contexte & Alignement SSOT (`03-Application/config.py`)

Le fichier `config.py` centralise la gestion des chemins d'accès. L'API FastAPI (`routes_phase8.py`) s'appuie exclusivement sur ces variables :

- **`INPUT_RESIDENTIAL_JSON_PATH`** (`DIR_INPUTS_P7 / "input_residential_family_env.json"`) : Inventaire réseau et déclarations CTI.
    
- **`ABOX_RESIDENTIAL_PATH`** (`DIR_SNAPSHOT_P7 / "DKG_ABox_Residential.ttl"`) : Graph RDF d'instances (TLP:RED).
    
- **`DELTA_BUFFER_PATH`** (`DIR_SNAPSHOT_P8 / "frugal_delta_buffer.ttl"`) : Proposition d'enrichissement de l'Agent Gardien TBox.
    
- **`EXTERNAL_SOURCES_CATALOG_PATH`** / **`EXTERNAL_SOURCES_CONFIG_PATH`** : Catalogues des flux CTI.
    

## 2. Architecture de la Disposition IHM (Layout Vue 1)

L'onglet **« Audit & Raisonnement »** s'articule en 3 colonnes principales et 2 bandeaux inférieurs :

```
+-------------------------------------------------------------------------------------------------------+
| [Bandeau Supérieur] Toggle (Foyer/Hôte) | Checkboxes CTI (Dynamiques) | [Bouton Lancer l'Analyse]     |
+------------------------------------+-----------------------------------+------------------------------+
| COLONNE 1 (GAUCHE)                 | COLONNE 2 (CENTRE)                | COLONNE 3 (DROITE)           |
| Ontologie TBox & Agent Gardien     | Instance ABox (TLP:RED)           | Menaces & Frugalité          |
|                                    |                                   |                              |
| - Pre: TBox Transversale (.ttl)    | - Pre: Graph ABox (.ttl)          | - Pre: Graph CTI (.ttl)      |
| - Card: Delta Agent Gardien (HITM) |   (Bordure Rouge TLP:RED)         | - Footer: Métriques octets/  |
|   [Approuver] / [Rejeter]          |   Mise à jour directe au Toggle   |   taux de frugalité          |
+------------------------------------+-----------------------------------+------------------------------+
| [Carte Bulletin] Bulletin Brut Ingesté (Affiché si source CTI cochée)                                 |
+-------------------------------------------------------------------------------------------------------+
| [Carte Bilan] Bilan Synthétique en Langage Naturel & Diagnostic                                       |
+-------------------------------------------------------------------------------------------------------+
```

## 3. Contrat d'Échange API (`GET /api/phase8/audit`)

### Paramètres de la requête (Query Parameters)

|**Paramètre**|**Type**|**Valeur par défaut**|**Description**|
|---|---|---|---|
|`mode`|`string`|`"family"`|`"family"` (Foyer) ou `"host"` (PC Hôte 127.0.0.1)|
|`load_factor`|`integer`|`1`|Multiplicateur pour stress test (1 à 250)|
|`selected_sources`|`List[str]`|`[]`|IDs des sources CTI cochées (`anssi_bulletin_2024`, etc.)|

### Structure de la Réponse JSON (`200 OK`)

JSON

```
{
  "status": "success",
  "mode": "family",
  "load_factor": 1,
  "assets": [
    {
      "asset_id": "asset_win10_01",
      "name": "PC Portable Travail (Windows 10)",
      "ip_address": "192.168.1.10",
      "os": "Windows 10 Pro (Build 19042)",
      "exposed_services": ["SMBv1 (Port 445)", "RDP (Port 3389)"],
      "zone": "LAN_DOMESTIQUE"
    }
  ],
  "available_cti_sources": [
    {
      "id": "anssi_bulletin_2024",
      "label": "Bulletin ANSSI — Exploitation Active SMBv1",
      "type": "unstructured_nlp"
    }
  ],
  "raw_bulletins": [
    "[Bulletin ANSSI — Exploitation Active SMBv1]\nALERTE CTI : Le CERT-FR observe..."
  ],
  "abox_ttl": "@prefix data: <http://home.secure/data#> ...",
  "delta_ttl": "# --- ENRICHISSEMENT AGENT GARDIEN TBOX ---\nsoc1:Vulnerability owl:disjointWith soc1:CleanState .",
  "frugality": {
    "raw_bytes": 8500000,
    "filtered_bytes": 520,
    "reduction_pct": 99.9939
  }
}
```

## 4. Spécification de la Vue 2 : « Montée en Charge » (Stress Test)

L'onglet **« Montée en Charge »** permet d'évaluer la sobriété mémoire grâce à un étalonnage par type d'organisation :

1. **Boutons de Préréglage (Presets) :**
    
    - **🏠 Foyer Perso :** Facteur `x1` (~10 équipements)
        
    - **🚀 Start-up :** Facteur `x10` (~100 équipements)
        
    - **🏢 Petite Entreprise / PME :** Facteur `x50` (~500 équipements)
        
    - **🏭 ETI / Grand Groupe :** Facteur `x200` (~2000 équipements)
        
2. **Indicateurs affichés :**
    
    - **Volume Traitement Brut :** Calculé en Mégaoctets ($\text{Mo} = \frac{\text{raw\_bytes}}{1\,000\,000}$)
        
    - **Empreinte Frugale SOC_1 :** Calculé en Kilooctets ($\text{Ko} = \frac{\text{filtered\_bytes}}{1\,000}$)
        

## 5. Matrice des Comportements Événementiels (Frontend JS)

|**Événement IHM**|**Action Frontend**|**Impact Visuel**|
|---|---|---|
|**Chargement Page**|`loadAvailableCtiSources()`|Interroge l'API et génère les cases à cocher CTI en haut de page.|
|**Toggle Mode Source**|`runPhase8Audit()` immédiat|Bascule ABox (Foyer $\leftrightarrow$ Hôte 127.0.0.1) et met à jour l'encadré Rouge TLP:RED.|
|**Clic "Lancer l'Analyse"**|`runPhase8Audit()`|Lit les cases CTI cochées, rafraîchit les 3 colonnes Turtle, affiche le bulletin brut et génère le bilan en langage naturel.|
|**Clic Preset Entreprise**|`runStressTest()`|Positionne le curseur sur le facteur sélectionné (1, 10, 50, 200) et affiche l'empreinte mémoire comparative.|
|**Approuver (HITM)**|`approveAndMerge()`|Confirme la fusion TBox et masque la carte de proposition.|