 

### Acte 0 : Lancement de l'Application et Premier Écran

#### 1. Procédure de Lancement (Backend & Frontend)

Pour démarrer l'application **DKG-CyberSec**, l'utilisateur exécute deux composants légers en local (Air-Gapped) :

- **Démarrage du Backend FastAPI (Port 8000) :**    
```python
python 03-Application/stage_2_decoupled_api/api_backend.py
```
    
- **Ouverture du Dashboard Web Front-End (Port 8000 / HTTP Statique) :**
```bash
Ouvrir `03-Application/stage_2_decoupled_api/frontend_js/index.html` dans un navigateur.
```

#### 2. Description de l'Écran d'Accueil Dashboard

Au premier affichage, le dashboard présente une interface sombre à quatre blocs fonctionnels :

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│ 🛡️ DKG-CyberSec Dashboard (SCO_1)               [ 🤖 Agent Actif : En attente... ] │
├──────────────────────────────────────────────────────────────────────────────────┤
│ [🔄 Mode Actuel : Poste Local]  [⏮️ Reset ABox (Family)]  [🚀 Lancer Audit SOC]    │
├─────────────────────────────────────────┬────────────────────────────────────────┤
│ 📂 Inventaire des Actifs                │ 🤖 Diagnostic & Menaces (Asset / App)  │
│ (Affiche l'ABox active)                 │ (Affiche les résultats d'inférence)    │
├─────────────────────────────────────────┴────────────────────────────────────────┤
│ 🔒 Gouvernance T-Box & Validation Human-in-the-Loop (HitM)                       │
├──────────────────────────────────────────────────────────────────────────────────┤
│ 🌱 Enjeux GreenDev & Sobriété Mémoire (Profilage des ressources Phase 8)         │
└──────────────────────────────────────────────────────────────────────────────────┘
```

- **État Initial & Bouton de Réinitialisation :**
    
    Le bouton orange **`⏮️ Reset ABox (Situation Family)`** permet à tout moment de remettre le graphe d'instances (ABox) dans son état initial "cas d'école" (fichier `inventory.json` converti en Turtle `TLP:RED`). Il sert de ligne de départ (_Ground Truth_) pour démontrer l'enrichissement dynamique.
    
- **Sélecteur de Mode (`toggle-source-btn`) :**
    
    Commute entre le **Mode Famille** (`inventory.json`) et le **Mode Poste Local** (audit réel des applications et services du poste de l'utilisateur).
    

### Séquence Didactique d'Enrichissement par Superposition de Graphes (Graphes Sémantiques Superposés)

Pour faire comprendre visuellement à l'utilisateur comment le graphe se construit par strates successives, la séquence suit **4 niveaux de superposition sémantique** :

```
      [ Couche 4 : Règles d'Inférence & Recommandations ]  ---> (Risque Critique / Action)
                   │
      [ Couche 3 : Flux Menaces CTI / CVE (TLP:CLEAR) ]   ---> (Corrélation & skos:exactMatch)
                   │
      [ Couche 2 : Cartographie ABox (TLP:RED) ]           ---> (Famille ou Hôte Local)
                   │
      [ Couche 1 : Ontologie TBox & Shapes SHACL ]         ---> (TBox Master TLP:AMBER)
```

#### Étape A : Couche 1 - Le Socle Ontologique (TBox Master `TLP:AMBER`)

- **Ce que voit l'utilisateur :** L'encart _Conformité RGPD / GreenDev_ s'initialise avec la TBox de base.
    
- **En arrière-plan :** Chargement des classes universelles (`dkg:Asset`, `dkg:Service`, `dkg:Vulnerability`, `dkg:Threat`) et des shapes SHACL CWA.
    
- **À retenir :** C'est la grille de lecture formelle et immuable. Sans cette couche, aucune donnée ne peut être interprétée.
    

#### Étape B : Couche 2 - Injection de l'ABox Initiale (`TLP:RED`)

- **Action Utilisateur :** Clic sur **"⏮️ Reset ABox (Situation Family)"** ou **"📂 Voir l'Inventaire Actuel"**.
    
- **Ce que voit l'utilisateur :** La liste des équipements domestiques (Box Internet, NAS, Caméra IP, PC) s'affiche dans le panneau de gauche.
    
- **En arrière-plan :** `LocalInventoryAgent` lit `inventory.json` et génère les instances RDF.
    
- **Superposition :** Le graphe d'instances vient s'ancrer directement sur la TBox (ex: `dkg-data:NAS_123` est une instance de `dkg:Asset`).
    

#### Étape C : Couche 3 - Fusion avec le Flux de Menaces Externe CTI (`TLP:CLEAR`)

- **Action Utilisateur :** Clic sur **"🚀 Lancer l'Audit SOC & Corrélation"**.
    
- **Ce que voit l'utilisateur :** Le panneau de droite s'anime. Le badge affiche `🤖 Agent Actif : SOCEngine & MITMEngine`. Des vignettes d'alertes rouges et jaunes apparaissent.
    
- **En arrière-plan :** `ExternalCTIAgent` injecte les CVE/NVD en `TLP:CLEAR`. `mitm_engine.py` calcule les appariements vectoriels entre les services de la Couche 2 et les vulnérabilités de la Couche 3.
    
- **Superposition :** Création automatique de sommets `dkg:Vulnerability` et d'arcs `dkg:hasVulnerability` reliant la Couche 2 (Local/Famille) à la Couche 3 (CTI Externe).
    

#### Étape D : Couche 4 - Inférence de Risque et Action Human-in-the-Loop

- **Action Utilisateur :** Clic sur **"Inspecter & Proposer Enrichissement T-Box"** dans la section HitM.
    
- **Ce que voit l'utilisateur :** L'agent `TBoxGuardianAgent` propose un enrichissement ontologique qu'il soumet à validation. L'utilisateur clique sur **"✅ Valider (HitM)"**.
    
- **En arrière-plan :** Le graphe infère la qualification de risque (`CRITIQUE`, `MOYEN`) et enrichit la TBox maître.
    
- **Superposition :** La décision humaine scelle la mise à jour du graphe de connaissances avec traçabilité complète.
    

### Animation Proposée : Le GIF de Superposition des Graphes

Pour illustrer cette montée en charge sémantique dans vos présentations ou votre documentation, voici la structure de la séquence recommandée pour générer le GIF :

1. **Frame 1 (0s - 2s) :** Affichage de la **TBox seule** (Graphe vide de données, structure formelle bleue/grise).
    
2. **Frame 2 (2s - 4s) :** Superposition des **nœuds ABox verts** (Apparition des équipements de la Famille / Hôte local).
    
3. **Frame 3 (4s - 6s) :** Superposition des **nœuds CTI rouges** (Projections des vulnérabilités externes et création des liens de corrélation).
    
4. **Frame 4 (6s - 8s) :** Surbrillance du **nœud d'Inférence / HitM** (Approbation humaine et calcul du score de risque global).
    

### Tableau Récapitulatif du Parcours Mis à Jour

|**Séquence Étape**|**Action IHM**|**Agent Mobilisé**|**Couche du Graphe Alimentée**|**Ce qu'il faut retenir**|
|---|---|---|---|---|
|**0. Initialisation**|Lancement Backend API & `index.html`|`FastAPI` / `config.py`|**Couche 1 : TBox Master** (`TLP:AMBER`)|Le socle de règles est disponible localement.|
|**1. Reset / Inventaire**|Bouton `⏮️ Reset ABox`|`LocalInventoryAgent`|**Couche 2 : ABox Instances** (`TLP:RED`)|Ingestion immuable du périmètre d'actifs.|
|**2. Corrélation CTI**|Bouton `🚀 Lancer l'Audit`|`SOCEngine` & `MITMEngine`|**Couche 3 : Inférence CTI** (`TLP:CLEAR` + `RED`)|Rapprochement vectoriel local Air-Gapped.|
|**3. Validation HitM**|Bouton `✅ Valider (HitM)`|`TBoxGuardianAgent` & HitM|**Couche 4 : Gouvernance Ontologique**|L'humain reste le seul valideur des évolutions.|
|**4. Profilage Green**|Consultation Encart Bas|API Compliance / GreenDev|**Supervision Ressources**|Mesure continue de l'empreinte mémoire/CPU.|