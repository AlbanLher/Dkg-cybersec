# D-6 — script de migration (brique technique Seq0, embarquant BRIQUE_5S_2)

**Base : `main` (structure `02-Donnees` et `config.py` vérifiées le 23/12).** Arbitrages A-1 à A-6 tous clos (voir canvas « D-6 Seq0 — préparation »). Convention : script **one-shot** (pratique du projet : exécuté puis supprimé avant le commit), dry-run d'abord, un seul commit D-6.

## A. Migration des fichiers (bash, à exécuter à la racine du repo)

```bash
#!/usr/bin/env bash
# D-6 — migration 02-Donnees vers la doctrine v2. One-shot : supprimer après le commit.
set -euo pipefail
DRY="${DRY:-1}"   # DRY=1 : affiche seulement ; DRY=0 : exécute
run() { echo ">> $*"; [ "$DRY" = "0" ] && "$@"; }
G="02-Donnees"; C="$G/Coffre/Graph"; S="$G/Source_Gene_Graph"

# 1. Structure cible
for d in "$C/TLP_AMBER_TBox" "$C/TLP_RED_ABox_Int" "$C/TLP_CLEAR_ABox_Ext" "$C/TLP_GREEN_Com_Interne" \
         "$G/Coffre/Non_Graph" "$S/CTI_structuree" "$S/CTI_textuelle" "$S/Scan_poste" "$S/Gateway_payloads" "$S/Residentiel" \
         "$G/Configuration_init_terrains"; do run mkdir -p "$d"; done

# 2. Coffre AMBER (ontologie de référence, pseudo-terrain Ref)
M="$G/Master_Transversal/TLP_AMBER_Socle_TBox"
run git mv "$M/DKG_TBox_Master.ttl" "$C/TLP_AMBER_TBox/DKG_TBox_Ref_Socle.ttl"
run git mv "$M/DKG_TBox_Master.json" "$C/TLP_AMBER_TBox/DKG_TBox_Ref_Socle.json"
run git mv "$M/DKG_TBox_Master.md"   "$C/TLP_AMBER_TBox/DKG_TBox_Ref_Socle.md"
run git mv "$M/DKG_SHACL_Master.ttl" "$C/TLP_AMBER_TBox/DKG_SHACL_Ref_Socle.ttl"
run git mv "$M/DKG_SKOS_Master.ttl"  "$C/TLP_AMBER_TBox/DKG_SKOS_Ref_Socle.ttl"
run git mv "$M/DKG_SKOS_Master.md"   "$C/TLP_AMBER_TBox/DKG_SKOS_Ref_Socle.md"
# A-6 : abrogation (rôle qualifiant mort, seul usage = existence/parsabilité dans GOU_2)
run git rm -q "$M/synthetic_qualification.ttl"
# A-4 : intermédiaire P5, produit runtime — quitte le stock versionné, régénéré au workset
run git rm -q "$M/DKG_MITM_Test_Alignment.ttl" "$M/DKG_MITM_Test_Alignment.md"
# A-3 : DemoRef et exposition deviennent références épinglées
P10="$G/Input_Phases/Phase10/seed/TLP_AMBER_Socle_TBox"; P8="$G/Input_Phases/Phase8_Compliance/seed/TLP_AMBER_Socle_TBox"
run git mv "$P10/DKG_TBox_Exposition.ttl"  "$C/TLP_AMBER_TBox/DKG_TBox_Ref_Exposition_v1.ttl"
run git mv "$P10/DKG_SHACL_Exposition.ttl" "$C/TLP_AMBER_TBox/DKG_SHACL_Ref_Exposition_v1.ttl"
run git mv "$P8/DKG_TBox_DemoRef.ttl"  "$C/TLP_AMBER_TBox/DKG_TBox_Ref_Demo_v1.ttl"
run git mv "$P8/DKG_Rules_DemoRef.ttl" "$C/TLP_AMBER_TBox/DKG_Rules_Ref_Demo_v1.ttl"
run git mv "$P8/DKG_SHACL_DemoRef.ttl" "$C/TLP_AMBER_TBox/DKG_SHACL_Ref_Demo_v1.ttl"

# 3. Coffre RED (terrains ABox internes)
R="$G/Master_Transversal/TLP_RED_Instances_ABox"
run git mv "$R/DKG_ABox_Residential.ttl" "$C/TLP_RED_ABox_Int/DKG_ABox-Int_fonc_01_Foyer_v1.ttl"
run git mv "$R/DKG_ABox_Residential.md"  "$C/TLP_RED_ABox_Int/DKG_ABox-Int_fonc_01_Foyer_v1.md"
run git mv "$R/DKG_ABox_Master.ttl"      "$C/TLP_RED_ABox_Int/DKG_ABox-Int_fonc_02_Hote_v1.ttl"
run git mv "$R/DKG_ABox_Master.md"      "$C/TLP_RED_ABox_Int/DKG_ABox-Int_fonc_02_Hote_v1.md"
run git mv "$G/Input_Phases/Phase9_Briques_Coeur/seed/so2_terrain_v0.ttl"          "$C/TLP_RED_ABox_Int/DKG_ABox-Int_fonc_03_v0.ttl"
run git mv "$G/Input_Phases/Phase10/seed/TLP_RED_Instances_ABox/so2_exposition_v1.ttl" "$C/TLP_RED_ABox_Int/DKG_ABox-Int_fonc_03_Exposition_v1.ttl"
# duplicata seeds P8 (recouvrement photographie abrogé)
run git rm -q "$G/Input_Phases/Phase8_Compliance/seed/TLP_RED_Instances_ABox/DKG_ABox_Master.ttl" \
               "$G/Input_Phases/Phase8_Compliance/seed/TLP_RED_Instances_ABox/DKG_ABox_Residential.ttl"

# 4. Coffre CLEAR (ABox externes)
E="$G/Master_Transversal/TLP_CLEAR_Instances_ABox"
run git mv "$E/DKG_ABox_CTI_External.ttl"     "$C/TLP_CLEAR_ABox_Ext/DKG_ABox-Ext_CTI_v1.ttl"
run git mv "$E/DKG_ABox_CTI_External.md"      "$C/TLP_CLEAR_ABox_Ext/DKG_ABox-Ext_CTI_v1.md"
run git mv "$E/DKG_ABox_CTI_U_External.ttl"    "$C/TLP_CLEAR_ABox_Ext/DKG_ABox-Ext_CTI_U_v1.ttl"
run git mv "$E/DKG_ABox_CTI_U_External.md"     "$C/TLP_CLEAR_ABox_Ext/DKG_ABox-Ext_CTI_U_v1.md"
run git mv "$E/DKG_EOL_Source.ttl"             "$C/TLP_CLEAR_ABox_Ext/DKG_ABox-Ext_EOL_v1.ttl"
run git mv "$E/abox_compliance_standards_clear.ttl" "$C/TLP_CLEAR_ABox_Ext/DKG_ABox-Ext_Compliance_v1.ttl"
run git rm -q "$G/Input_Phases/Phase8_Compliance/seed/TLP_CLEAR_Instances_ABox/DKG_ABox_CTI_External.ttl"
# A-6 : fonds EOL de recette épinglé au Coffre
run git mv "$G/Input_Phases/Phase8_Compliance/eol_fonds_recette.ttl" "$C/TLP_CLEAR_ABox_Ext/DKG_ABox-Ext_EOL_Recette_v1.ttl"

# 5. A-1 : fossile inféré archivé (fichier vide, 1 octet) ; A-2 : zone GREEN conservée dans Graph
run mkdir -p "06-Archives/TLP_RED_Infered_Graph"
run git mv "$G/Master_Transversal/TLP_RED_Infered_Graph/DKG_ABox_Infered.ttl" "06-Archives/TLP_RED_Infered_Graph/"
run git mv "$G/Master_Transversal/TLP_RED_Infered_Graph/DKG_ABox_Infered.md"  "06-Archives/TLP_RED_Infered_Graph/"
run git mv "$G/Master_Transversal/TLP_GREEN_API_Gateway/api_gateway_audit.log"  "$C/TLP_GREEN_Com_Interne/"
run git mv "$G/Master_Transversal/TLP_GREEN_API_Gateway/execution_results.json" "$C/TLP_GREEN_Com_Interne/"

# 6. Non_Graph + Source_Gene_Graph
run git mv "$G/Registres/external_sources_compliance_registry.json" "$G/Coffre/Non_Graph/"
run git mv "$G/Input_Phases/Phase2_ABox/inventory.json" "$S/Scan_poste/"
run git mv "$G/Input_Phases/Phase3_CTI/CERT-FR_2024_APT29.txt"          "$S/CTI_structuree/"
run git mv "$G/Input_Phases/Phase3_CTI/external_nvd_capec_feed.json"   "$S/CTI_structuree/"
run git mv "$G/Input_Phases/Phase4_CTI/bulletin_apt29.txt"              "$S/CTI_textuelle/"
run git mv "$G/Input_Phases/Phase6_API_Gateway/sample_query_payloads.json" "$S/Gateway_payloads/"
run git mv "$G/Input_Phases/Phase7_Residential_Box/external_sources_catalog.json" "$S/Residentiel/"
run git mv "$G/Input_Phases/Phase7_Residential_Box/external_sources_config.json"  "$S/Residentiel/"
run git mv "$G/Input_Phases/Phase7_Residential_Box/input_residential_family_env.json" "$S/Residentiel/"
run git mv "$G/Input_Phases/Phase7_Residential_Box/sample_query_payloads.json" "$S/Residentiel/"

# 7. Workset (runtime gitignoré : mv local, pas git mv)
run mv "$G/Workset_P8" "$G/Workset"
echo "Terminé. Répertoires vidés à vérifier : Master_Transversal, Input_Phases, Registres."
```

⚠️ **Pré-requis** : `sample_query_payloads.json` (Phase6) est supprimé en local non committé — le restaurer (`git restore`) avant la migration, sinon `git mv` échoue (fail-fast voulu). Les suppressions Phase10 en attente se règlent avant ce geste.

## B. `config.py` — blocs de remplacement

Remplacer la **section 1 (SOCLE REPERTOIRES)** et les sections **1.bis / 1.ter / 1.quater** par le bloc ci-dessous, et mettre à jour les exports (sections 1-2-5 du bas) selon la table. Les sections 2 (seuils IA), 3 (namespaces), 4 (passerelle) et `DemoConfig` sont **inchangées**.

```python
    # ==========================================================================
    # 1. DOCTRINE 02-DONNEES v2 (D-6, EXG-FWK-P11-REF_1) — 4 zones + pinning
    # ==========================================================================
    dir_app: Path = Field(default_factory=lambda: Path(__file__).resolve().parent.parent)

    @property
    def dir_root(self) -> Path:
        return self.dir_app.parent

    @property
    def dir_data(self) -> Path:
        return self.dir_root / "02-Donnees"

    @property
    def dir_coffre(self) -> Path:
        return self.dir_data / "Coffre"

    @property
    def dir_coffre_graph(self) -> Path:
        return self.dir_coffre / "Graph"

    @property
    def dir_coffre_tbox_amber(self) -> Path:
        # Ontologie de référence (pseudo-terrain Ref) — épinglée, promotions arbitrées
        return self.dir_coffre_graph / "TLP_AMBER_TBox"

    @property
    def dir_coffre_abox_int(self) -> Path:
        return self.dir_coffre_graph / "TLP_RED_ABox_Int"

    @property
    def dir_coffre_abox_ext(self) -> Path:
        return self.dir_coffre_graph / "TLP_CLEAR_ABox_Ext"

    @property
    def dir_coffre_green(self) -> Path:
        # A-2 : communications internes de la passerelle (produits runtime)
        return self.dir_coffre_graph / "TLP_GREEN_Com_Interne"

    @property
    def dir_coffre_non_graph(self) -> Path:
        # Catalogues et registres (non-RDF)
        return self.dir_coffre / "Non_Graph"

    @property
    def dir_source_gene_graph(self) -> Path:
        # Matière première des générateurs TTL
        return self.dir_data / "Source_Gene_Graph"

    @property
    def dir_gene_cti_structuree(self) -> Path:
        return self.dir_source_gene_graph / "CTI_structuree"

    @property
    def dir_gene_cti_textuelle(self) -> Path:
        return self.dir_source_gene_graph / "CTI_textuelle"

    @property
    def dir_gene_scan_poste(self) -> Path:
        return self.dir_source_gene_graph / "Scan_poste"

    @property
    def dir_gene_gateway_payloads(self) -> Path:
        return self.dir_source_gene_graph / "Gateway_payloads"

    @property
    def dir_gene_residentiel(self) -> Path:
        return self.dir_source_gene_graph / "Residentiel"

    @property
    def dir_configuration_init_terrains(self) -> Path:
        # Pinning (A-5) : manifestes JSON épinglant fichier + version par terrain
        return self.dir_data / "Configuration_init_terrains"

    @property
    def dir_workset(self) -> Path:
        # Runtime, gitignoré, initialisé sur une configuration de terrain
        return self.dir_data / "Workset"

    @property
    def dir_workset_tbox_amber(self) -> Path:
        return self.dir_workset / "TLP_AMBER_TBox"

    @property
    def dir_workset_abox_int(self) -> Path:
        return self.dir_workset / "TLP_RED_ABox_Int"

    @property
    def dir_workset_abox_ext(self) -> Path:
        return self.dir_workset / "TLP_CLEAR_ABox_Ext"

    @property
    def dir_models(self) -> Path:
        return self.dir_app / "models" / "cache"

    @property
    def dir_embedding_model(self) -> Path:
        return self.dir_models / "embeddings"

    @property
    def dir_ner_model(self) -> Path:
        return self.dir_models / "ner"

    @property
    def dir_private_red(self) -> Path:
        # Inchangé (doctrine v2) : TLP:RED réel, non versionné, racine
        return self.dir_root / ".private"
```

**Modèle de manifeste (pinning, A-5)** — à ajouter dans `config.py` (après `DemoConfig`) :

```python
class TerrainSelection(BaseModel):
    """Manifeste de terrain épinglé (A-5, doctrine v2) : liste ordonnée de
    fichiers Coffre + version. Symboles SSOT uniquement, jamais de chemin en dur."""
    terrain: str
    nature: str = "fonctionnel"          # fonctionnel | integration (réservée)
    tbox: list[dict]                    # [{"fichier": "...", "version": "v1"}]
    rules: list[dict] = []
    shacl: list[dict] = []
    abox: list[dict]
    contrat: str = "conformite_shacl_selection"   # fail-fast au montage (GOU_32)

def charger_terrain(nom_terrain: str) -> TerrainSelection:
    p = _settings.dir_configuration_init_terrains / f"{nom_terrain}.json"
    if not p.exists():
        raise FileNotFoundError(f"Manifeste de terrain introuvable : {p} (fail-fast)")
    return TerrainSelection.model_validate_json(p.read_text(encoding="utf-8"))

# Aiguillage mode → manifeste (A-5) : ajout d'un terrain = données sans code
MODE_TERRAINS = {"foyer": "fonc_01", "hote": "fonc_02", "so2": "fonc_03"}
```

**Exports (bas de `config.py`)** — ancien → nouveau :

```python
# --- 1. CHEMINS DE REPERTOIRES ---
DIR_APP = _settings.dir_app
DIR_COFFRE = _settings.dir_coffre
DIR_COFFRE_GRAPH = _settings.dir_coffre_graph
DIR_COFFRE_TBOX_AMBER = _settings.dir_coffre_tbox_amber
DIR_COFFRE_ABOX_INT = _settings.dir_coffre_abox_int
DIR_COFFRE_ABOX_EXT = _settings.dir_coffre_abox_ext
DIR_COFFRE_GREEN = _settings.dir_coffre_green
DIR_COFFRE_NON_GRAPH = _settings.dir_coffre_non_graph
DIR_SOURCE_GENE_GRAPH = _settings.dir_source_gene_graph
DIR_GENE_CTI_STRUCTUREE = _settings.dir_gene_cti_structuree
DIR_GENE_CTI_TEXTUELLE = _settings.dir_gene_cti_textuelle
DIR_GENE_SCAN_POSTE = _settings.dir_gene_scan_poste
DIR_GENE_GATEWAY_PAYLOADS = _settings.dir_gene_gateway_payloads
DIR_GENE_RESIDENTIEL = _settings.dir_gene_residentiel
DIR_CONFIGURATION_INIT_TERRAINS = _settings.dir_configuration_init_terrains
DIR_WORKSET = _settings.dir_workset
DIR_WORKSET_TBOX_AMBER = _settings.dir_workset_tbox_amber
DIR_PRIVATE_RED = _settings.dir_private_red
DIR_MODELS = _settings.dir_models

# --- 2. ARTEFACTS RDF (_PATH) — Coffre (références épinglées) ---
TBOX_REF_SOCLE_PATH = DIR_COFFRE_TBOX_AMBER / "DKG_TBox_Ref_Socle.ttl"
TBOX_REF_SOCLE_JSON_PATH = DIR_COFFRE_TBOX_AMBER / "DKG_TBox_Ref_Socle.json"
TBOX_REF_SOCLE_MD_PATH = DIR_COFFRE_TBOX_AMBER / "DKG_TBox_Ref_Socle.md"
SHACL_REF_SOCLE_PATH = DIR_COFFRE_TBOX_AMBER / "DKG_SHACL_Ref_Socle.ttl"
SKOS_REF_SOCLE_PATH = DIR_COFFRE_TBOX_AMBER / "DKG_SKOS_Ref_Socle.ttl"
SKOS_REF_SOCLE_MD_PATH = DIR_COFFRE_TBOX_AMBER / "DKG_SKOS_Ref_Socle.md"
TBOX_REF_EXPOSITION_PATH = DIR_COFFRE_TBOX_AMBER / "DKG_TBox_Ref_Exposition_v1.ttl"
SHACL_REF_EXPOSITION_PATH = DIR_COFFRE_TBOX_AMBER / "DKG_SHACL_Ref_Exposition_v1.ttl"
TBOX_REF_DEMO_PATH = DIR_COFFRE_TBOX_AMBER / "DKG_TBox_Ref_Demo_v1.ttl"
RULES_REF_DEMO_PATH = DIR_COFFRE_TBOX_AMBER / "DKG_Rules_Ref_Demo_v1.ttl"
SHACL_REF_DEMO_PATH = DIR_COFFRE_TBOX_AMBER / "DKG_SHACL_Ref_Demo_v1.ttl"
ABOX_INT_FONC_01_PATH = DIR_COFFRE_ABOX_INT / "DKG_ABox-Int_fonc_01_Foyer_v1.ttl"      # foyer
ABOX_INT_FONC_01_MD_PATH = DIR_COFFRE_ABOX_INT / "DKG_ABox-Int_fonc_01_Foyer_v1.md"
ABOX_INT_FONC_02_PATH = DIR_COFFRE_ABOX_INT / "DKG_ABox-Int_fonc_02_Hote_v1.ttl"       # hôte
ABOX_INT_FONC_02_MD_PATH = DIR_COFFRE_ABOX_INT / "DKG_ABox-Int_fonc_02_Hote_v1.md"
ABOX_INT_FONC_03_PATH = DIR_COFFRE_ABOX_INT / "DKG_ABox-Int_fonc_03_v0.ttl"             # so2 v0 (INTACT)
ABOX_INT_FONC_03_EXPOSITION_PATH = DIR_COFFRE_ABOX_INT / "DKG_ABox-Int_fonc_03_Exposition_v1.ttl"
ABOX_EXT_CTI_PATH = DIR_COFFRE_ABOX_EXT / "DKG_ABox-Ext_CTI_v1.ttl"
ABOX_EXT_CTI_MD_PATH = DIR_COFFRE_ABOX_EXT / "DKG_ABox-Ext_CTI_v1.md"
ABOX_EXT_CTI_U_PATH = DIR_COFFRE_ABOX_EXT / "DKG_ABox-Ext_CTI_U_v1.ttl"
ABOX_EXT_CTI_U_MD_PATH = DIR_COFFRE_ABOX_EXT / "DKG_ABox-Ext_CTI_U_v1.md"
ABOX_EXT_EOL_PATH = DIR_COFFRE_ABOX_EXT / "DKG_ABox-Ext_EOL_v1.ttl"
ABOX_EXT_COMPLIANCE_PATH = DIR_COFFRE_ABOX_EXT / "DKG_ABox-Ext_Compliance_v1.ttl"
ABOX_EXT_EOL_RECETTE_PATH = DIR_COFFRE_ABOX_EXT / "DKG_ABox-Ext_EOL_Recette_v1.ttl"    # A-6 : épinglé recette

# --- Entrées générateurs (Source_Gene_Graph) ---
INPUT_CTI_JSON_PATH = DIR_GENE_CTI_STRUCTUREE / "external_nvd_capec_feed.json"
INPUT_CTI_TXT_PATH = DIR_GENE_CTI_STRUCTUREE / "CERT-FR_2024_APT29.txt"
INPUT_NER_TXT_GLOB = DIR_GENE_CTI_TEXTUELLE          # ner_cti_extractor : glob("*.txt")
INPUT_SCAN_INVENTORY_PATH = DIR_GENE_SCAN_POSTE / "inventory.json"
INPUT_P6_QUERY_PAYLOAD = DIR_GENE_GATEWAY_PAYLOADS / "sample_query_payloads.json"
INPUT_RESIDENTIAL_JSON_PATH = DIR_GENE_RESIDENTIEL / "input_residential_family_env.json"
EXTERNAL_SOURCES_CONFIG_PATH = DIR_GENE_RESIDENTIEL / "external_sources_config.json"
EXTERNAL_SOURCES_CATALOG_PATH = DIR_GENE_RESIDENTIEL / "external_sources_catalog.json"

# --- Non_Graph ---
EXTERNAL_SOURCES_COMPLIANCE_REGISTRY_PATH = DIR_COFFRE_NON_GRAPH / "external_sources_compliance_registry.json"

# --- Workset (runtime) ---
WORKSET_TBOX_PATH = DIR_WORKSET_TBOX_AMBER / "DKG_TBox_Working.ttl"
WORKSET_RULES_PATH = DIR_WORKSET_TBOX_AMBER / "DKG_Rules_Working.ttl"
WORKSET_CTI_BUFFER_PATH = DIR_WORKSET_ABOX_EXT / "selected_cti_clear_buffer.ttl"
WORKSET_HITL_AUDIT_LOG_PATH = DIR_WORKSET_TBOX_AMBER / "hitl_validation_audit.log"
MITM_ALIGNMENT_PATH = DIR_WORKSET_TBOX_AMBER / "DKG_SKOS_MITM_Alignment.ttl"   # A-4 : intermédiaire P5
DELTA_BUFFER_PATH = DIR_WORKSET / "frugal_delta_buffer.ttl"
SOC_AUDIT_REPORT_PATH = DIR_WORKSET / "soc_audit_compliance_report.json"
SIMULATION_OUTPUT_DIR = DIR_WORKSET / "simulation"
# NB : DIR_WORKSET_ABOX_EXT doit être exporté aussi (ligne ci-dessus à compléter : DIR_WORKSET_ABOX_EXT = _settings.dir_workset_abox_ext)

# --- TLP:RED sécurisés (inchangés, .private) ---
SECURE_INPUT_RESIDENTIAL_PATH = DIR_PRIVATE_RED / "input_residential_family_env.json"
SECURE_ABOX_RESIDENTIAL_PATH = DIR_PRIVATE_RED / "DKG_ABox_Residential.ttl"
SECURE_INPUT_HOST_SCAN_PATH = DIR_PRIVATE_RED / "input_host_scan.json"
SECURE_ABOX_HOST_SCAN_PATH = DIR_PRIVATE_RED / "DKG_ABox_HostScan.ttl"

# --- A-2 : communications internes passerelle ---
PATH_P6_GATEWAY_LOG = DIR_COFFRE_GREEN / "api_gateway_audit.log"
PATH_P6_EXECUTION_RESULTS = DIR_COFFRE_GREEN / "execution_results.json"

# --- 5. GRAPHS DE LECTURE TLP (A-1 : plus d'inféré persisté) ---
TLP_CLEAR_READ_GRAPH = [ABOX_EXT_CTI_PATH, ABOX_EXT_CTI_U_PATH]
TLP_AMBER_READ_GRAPH = TLP_CLEAR_READ_GRAPH + [TBOX_REF_SOCLE_PATH]
TLP_RED_READ_GRAPH = TLP_AMBER_READ_GRAPH + [ABOX_INT_FONC_02_PATH]

# --- Terrains (pinning) ---
TERRAIN_FONC_01 = charger_terrain("fonc_01")
TERRAIN_FONC_02 = charger_terrain("fonc_02")
TERRAIN_FONC_03 = charger_terrain("fonc_03")
```

**Abrogations** (supprimer, aucun consommateur ne doit rester — grep §G) : `dir_master_tbox`, `dir_master_abox`, `dir_abox_externe`, `dir_infered_red`, `dir_inputs_p3/p4/p6/p7/p8/p9/p10`, `dir_seed_p8`, `dir_seed_tbox_amber`, `dir_seed_abox_red`, `dir_seed_cti_clear`, `dir_seed_p10`, `dir_seed_tbox_p10_amber`, `dir_seed_abox_p10_red`, `dir_workset_p8`, `dir_registres`, `dir_workset_abox_red`, `dir_workset_cti_clear` et tous les exports associés (`DIR_MASTER_*`, `DIR_ABOX_EXTERNE`, `DIR_INFERED_RED`, `ABOX_INFERED_PATH`, `ABOX_INFERED_MD_PATH`, `DIR_INPUTS_*`, `DIR_SEED_*`, `SEED_*_PATH`, `DIR_WORKSET_P8`, `DIR_REGISTRES`, `TBOX_MASTER_PATH`, `DKG_SKOS_MASTER_PATH`, `DKG_SKOS_MASTER_MD_PATH`, `MITM_ALIGNMENT_DEMO_PATH`, `SHACL_MASTER_PATH`, `ABOX_MASTER_PATH`, `ABOX_MASTER_MD_PATH`, `ABOX_RED_PATH`, `ABOX_CTI_PATH`→`ABOX_EXT_CTI_PATH` etc., `DIR_API_GATEWAY_GREEN`, `ABOX_RESIDENTIAL_PATH`, `ABOX_RESIDENTIAL_MD_PATH`, `EOL_FONDS_RECETTE_PATH`→`ABOX_EXT_EOL_RECETTE_PATH`, `ABOX_EXTERNE_EOL_PATH`→`ABOX_EXT_EOL_PATH`).

**`ensure_directories_exist`** — nouvelle liste cible :

```python
        target_dirs = [
            self.dir_coffre_graph, self.dir_coffre_non_graph,
            self.dir_coffre_tbox_amber, self.dir_coffre_abox_int,
            self.dir_coffre_abox_ext, self.dir_coffre_green,
            self.dir_source_gene_graph,
            self.dir_configuration_init_terrains,
            self.dir_models, self.dir_embedding_model, self.dir_ner_model,
            self.dir_private_red,
            self.dir_workset, self.dir_workset_tbox_amber,
            self.dir_workset_abox_int, self.dir_workset_abox_ext,
        ]
```

⚠️ `.gitignore` : remplacer `Workset_P8` par `Workset` (le runtime reste ignoré). Décision GREEN en suspens : par défaut les deux fichiers restent versionnés comme aujourd'hui.

## C. Manifestes de terrain (`Configuration_init_terrains/`)

**`fonc_01.json`** :
```json
{
  "terrain": "fonc_01", "nature": "fonctionnel",
  "tbox":  [{"fichier": "DKG_TBox_Ref_Demo_v1.ttl", "version": "v1"}],
  "rules": [{"fichier": "DKG_Rules_Ref_Demo_v1.ttl", "version": "v1"}],
  "shacl": [{"fichier": "DKG_SHACL_Ref_Demo_v1.ttl", "version": "v1"}],
  "abox":  [{"fichier": "DKG_ABox-Int_fonc_01_Foyer_v1.ttl", "version": "v1"}],
  "contrat": "conformite_shacl_selection"
}
```

**`fonc_02.json`** : identique, `"terrain": "fonc_02"`, abox = `DKG_ABox-Int_fonc_02_Hote_v1.ttl` (v1).

**`fonc_03.json`** :
```json
{
  "terrain": "fonc_03", "nature": "fonctionnel",
  "tbox":  [{"fichier": "DKG_TBox_Ref_Demo_v1.ttl", "version": "v1"},
            {"fichier": "DKG_TBox_Ref_Exposition_v1.ttl", "version": "v1"}],
  "rules": [{"fichier": "DKG_Rules_Ref_Demo_v1.ttl", "version": "v1"}],
  "shacl": [{"fichier": "DKG_SHACL_Ref_Demo_v1.ttl", "version": "v1"},
            {"fichier": "DKG_SHACL_Ref_Exposition_v1.ttl", "version": "v1"}],
  "abox":  [{"fichier": "DKG_ABox-Int_fonc_03_v0.ttl", "version": "v0"},
            {"fichier": "DKG_ABox-Int_fonc_03_Exposition_v1.ttl", "version": "v1"}],
  "contrat": "conformite_shacl_selection"
}
```

Note : le comportement actuel du démonstrateur (reset sur DemoRef + ABox du mode) est **strictement préservé** — le manifeste dit aujourd'hui ce que le if/elif faisait. Terrain scanné (`.private`) : hors manifeste, pseudo-terrain `Ref`, inchangé. Famille `Int` : aucune config.

## D. Recâblage des consommateurs

**Règles séd mécaniques** (à jouer puis revoir au cas par cas, `03-Application/` + `04-Scripts/` + `Test/`) :

```bash
grep -rl "SEED_TBOX_DEMO_PATH" --include="*.py" . | xargs -r sed -i 's/SEED_TBOX_DEMO_PATH/TBOX_REF_DEMO_PATH/g'
grep -rl "SEED_RULES_DEMO_PATH" --include="*.py" . | xargs -r sed -i 's/SEED_RULES_DEMO_PATH/RULES_REF_DEMO_PATH/g'
grep -rl "SEED_SHACL_DEMO_PATH" --include="*.py" . | xargs -r sed -i 's/SEED_SHACL_DEMO_PATH/SHACL_REF_DEMO_PATH/g'
grep -rl "SEED_ABOX_FOYER_PATH" --include="*.py" . | xargs -r sed -i 's/SEED_ABOX_FOYER_PATH/ABOX_INT_FONC_01_PATH/g'
grep -rl "SEED_ABOX_HOTE_PATH" --include="*.py" . | xargs -r sed -i 's/SEED_ABOX_HOTE_PATH/ABOX_INT_FONC_02_PATH/g'
grep -rl "SEED_ABOX_SO2_PATH" --include="*.py" . | xargs -r sed -i 's/SEED_ABOX_SO2_PATH/ABOX_INT_FONC_03_PATH/g'
grep -rl "SEED_SO2_EXPOSITION_PATH" --include="*.py" . | xargs -r sed -i 's/SEED_SO2_EXPOSITION_PATH/ABOX_INT_FONC_03_EXPOSITION_PATH/g'
grep -rl "SEED_TBOX_EXPOSITION_PATH" --include="*.py" . | xargs -r sed -i 's/SEED_TBOX_EXPOSITION_PATH/TBOX_REF_EXPOSITION_PATH/g'
grep -rl "SEED_SHACL_EXPOSITION_PATH" --include="*.py" . | xargs -r sed -i 's/SEED_SHACL_EXPOSITION_PATH/SHACL_REF_EXPOSITION_PATH/g'
grep -rl "SEED_CTI_CLEAR_PATH" --include="*.py" . | xargs -r sed -i 's/SEED_CTI_CLEAR_PATH/ABOX_EXT_CTI_PATH/g'
grep -rl "MITM_ALIGNMENT_DEMO_PATH" --include="*.py" . | xargs -r sed -i 's/MITM_ALIGNMENT_DEMO_PATH/MITM_ALIGNMENT_PATH/g'
grep -rl "TBOX_MASTER_PATH" --include="*.py" . | xargs -r sed -i 's/TBOX_MASTER_PATH/TBOX_REF_SOCLE_PATH/g'
grep -rl "SHACL_MASTER_PATH" --include="*.py" . | xargs -r sed -i 's/SHACL_MASTER_PATH/SHACL_REF_SOCLE_PATH/g'
grep -rl "DKG_SKOS_MASTER_PATH" --include="*.py" . | xargs -r sed -i 's/DKG_SKOS_MASTER_PATH/SKOS_REF_SOCLE_PATH/g'
grep -rl "DKG_SKOS_MASTER_MD_PATH" --include="*.py" . | xargs -r sed -i 's/DKG_SKOS_MASTER_MD_PATH/SKOS_REF_SOCLE_MD_PATH/g'
grep -rl "ABOX_CTI_U_PATH" --include="*.py" . | xargs -r sed -i 's/ABOX_CTI_U_PATH/ABOX_EXT_CTI_U_PATH/g'
grep -rl "ABOX_CTI_PATH" --include="*.py" . | xargs -r sed -i 's/ABOX_CTI_PATH/ABOX_EXT_CTI_PATH/g'
grep -rl "EOL_FONDS_RECETTE_PATH" --include="*.py" . | xargs -r sed -i 's/EOL_FONDS_RECETTE_PATH/ABOX_EXT_EOL_RECETTE_PATH/g'
grep -rl "ABOX_EXTERNE_EOL_PATH" --include="*.py" . | xargs -r sed -i 's/ABOX_EXTERNE_EOL_PATH/ABOX_EXT_EOL_PATH/g'
grep -rl "ABOX_RESIDENTIAL_PATH" --include="*.py" . | xargs -r sed -i 's/ABOX_RESIDENTIAL_PATH/ABOX_INT_FONC_01_PATH/g'
grep -rl "ABOX_MASTER_PATH" --include="*.py" . | xargs -r sed -i 's/ABOX_MASTER_PATH/ABOX_INT_FONC_02_PATH/g'
grep -rl "DIR_MASTER_TBOX\|DIR_TBOX_AMBER" --include="*.py" . | xargs -r sed -i 's/DIR_MASTER_TBOX/DIR_COFFRE_TBOX_AMBER/g; s/DIR_TBOX_AMBER/DIR_COFFRE_TBOX_AMBER/g'
grep -rl "DIR_MASTER_ABOX" --include="*.py" . | xargs -r sed -i 's/DIR_MASTER_ABOX/DIR_COFFRE_ABOX_INT/g'
grep -rl "DIR_ABOX_EXTERNE\|DIR_SEED_CTI_CLEAR" --include="*.py" . | xargs -r sed -i 's/DIR_ABOX_EXTERNE/DIR_COFFRE_ABOX_EXT/g; s/DIR_SEED_CTI_CLEAR/DIR_COFFRE_ABOX_EXT/g'
grep -rl "DIR_INPUTS_P3" --include="*.py" . | xargs -r sed -i 's/DIR_INPUTS_P3/DIR_GENE_CTI_STRUCTUREE/g'
grep -rl "DIR_INPUTS_P4" --include="*.py" . | xargs -r sed -i 's/DIR_INPUTS_P4/DIR_GENE_CTI_TEXTUELLE/g'
grep -rl "DIR_INPUTS_P6" --include="*.py" . | xargs -r sed -i 's/DIR_INPUTS_P6/DIR_GENE_GATEWAY_PAYLOADS/g'
grep -rl "DIR_INPUTS_P7" --include="*.py" . | xargs -r sed -i 's/DIR_INPUTS_P7/DIR_GENE_RESIDENTIEL/g'
grep -rl "DIR_WORKSET_P8" --include="*.py" . | xargs -r sed -i 's/DIR_WORKSET_P8/DIR_WORKSET/g'
grep -rl "DIR_REGISTRES" --include="*.py" . | xargs -r sed -i 's/DIR_REGISTRES/DIR_COFFRE_NON_GRAPH/g'
```

**Recâblages sémantiques (à la main, pas au sed)** :

1. **`core/local_volumes.py`** : `_load_abox_by_mode` remplacé par la lecture du manifeste : `terrain = MODE_TERRAINS[mode] ; sel = charger_terrain(terrain)` ; l'ABox du terrain = `sel.abox` (liste ordonnée, union rdflib en mémoire pour fonc_03, ordre préservé) ; le mode `scan` reste branché sur `.private`. Docstring d'en-tête mise à jour (plus de « doctrine TO_seeds »).
2. **`core/hitm_gateway.py`** : `ensure_workset_initialized` copie désormais selon le manifeste : TBox/Rules → depuis `TBOX_REF_DEMO_PATH`/`RULES_REF_DEMO_PATH` (comportement DemoRef préservé), cibles `WORKSET_TBOX_PATH`/`WORKSET_RULES_PATH` inchangées.
3. **`phases/Phase5/reasoning_engine.py`** (A-1) : supprimer `serialize` + `mkdir` vers l'inféré ; le graphe déduit reste en mémoire (retourné/consommé par le pipeline) ; logger « inférences non persistées (doctrine v2) ». Supprimer l'import `ABOX_INFERED_PATH, DIR_INFERED_RED`.
4. **`phases/Phase5/mitm_agent.py`** : `save_and_document(subgraph, "DKG_MITM_Test_Alignment")` → cible workset `MITM_ALIGNMENT_PATH` (le `.md` compagnon suit, au workset).
5. **`phases/Phase5/skos_consolidator.py`** : lecture `MITM_ALIGNMENT_PATH` (workset), fail-fast inchangé ; sortie SKOS → `SKOS_REF_SOCLE_PATH` (Coffre, promotion).
6. **`Test/test_phase1_quality.py`** : dans `test_exg_fwk_p1_gou_2_...`, retirer `synthetic_qualification.ttl` de la liste des artefacts (TBox/SHACL/MD restent) ; l'ancre et le critère de l'EXG sont inchangés.
7. **`Test/test_phase5_inference.py`** : le mock `ABOX_INFERED_PATH` disparaît avec la persistance ; réécrire le test pour prouver que le raisonneur retourne le delta **en mémoire** sans écrire de fichier (assertion : aucun fichier créé — la preuve rejoint la doctrine, `EXG` P5 inchangée).
8. **`Test/test_dette_gouvernance.py` l.324** : chemin en dur `02-Donnees/Input_Phases/Phase8_Compliance/eol_fonds_recette.ttl` → `str(ABOX_EXT_EOL_RECETTE_PATH)` (fin des chemins en dur, GOU_5).
9. **`Test/test_phase1_quality.py` l.104 + `conftest.py`** : `DIR_MASTER_TBOX` → couvert par le sed (l.104 `cwd` du `git tag` : le tag `phase1-v1` se résout depuis n'importe quel chemin intérieur du repo — vérifier quand même que le nouveau répertoire reste dans le repo, ce qui est le cas du Coffre).
10. **`.gitignore`** : `Workset_P8` → `Workset`.

## E. BRIQUE_5S_2 (même commit)

1. **README racine** (l.~104/114) : quickstart « Placez vos données dans `02-Donnees/Input_Phases/` » → `02-Donnees/Source_Gene_Graph/` + paragraphe 4 zones (Source_Gene_Graph / Coffre / Configuration_init_terrains / Workset).
2. **`02-Donnees/README.md`** : réécriture doctrine v2 complète (abroge Master_Transversal/seed TO_seeds/Workset_P8 ; enseigne pinning + contrat de terrain + nommage `fonc_01/02/03` + `Ref`).
3. **`ARCHITECTURE.md` §3** (arborescence l.~220-247) : nouvelle structure + zones ; **TSV §7 ligne `DATA PYRAMID`** (l.~440) : `Source_Gene_Graph (générateurs) -> Coffre/Graph (références épinglées, promotions arbitrées) + Configuration_init_terrains (pinning fichier+version, contrat SHACL fail-fast) -> Workset (seul espace écrit, reset sur config) ; inférences non persistées` ; incrémenter le stamp « canonique ».
4. **`arbitrages.json`** : une ligne par arbitrage A-1..A-6 (motifs ci-dessus, references aux greps du 23/12).
5. **`vue_recette_backend.md`** : le chemin du fonds EOL et la note ⚠️ zone Master → nouvelles cibles (le constat historique reste, la localisation est corrigée).

## F. Vérification (rejeu témoin)

```bash
pytest -q 2>&1 | tail -1                      # plancher observé : 172 (aucun test abrogé — le test GOU_2 est conservé, l'artefact retiré de sa liste)
python3 04-Scripts/build_registry.py --version 2.36 --compare "01-Principes_Spécifications/registry_exigences.json"   # idempotent 0/0/0
# Greps de sûreté (attendu : rien)
grep -rnE "Master_Transversal|Input_Phases|Workset_P8|TLP_RED_Infered_Graph|DIR_SEED_|SEED_[A-Z_]*_PATH|DIR_INPUTS_P|DIR_MASTER_|DIR_ABOX_EXTERNE|DIR_REGISTRES|ABOX_INFERED" --include="*.py" 03-Application/ 04-Scripts/
# Tolerance docs closes : exclure 00-Projet/phases/Phase1..10, REX, TradeOff, 06-Archives, brique_5s.md
# Rejeu applicatif
curl -s -X POST localhost:8000/api/phase8/reset ; curl -s -X POST localhost:8000/api/phase8/audit -H 'Content-Type: application/json' -d '{"mode":"so2"}' | head -c 400
# Delta RED attendu : nul (DKG_ABox_Infered.ttl vide, 1 octet)
```

Commit unique : `D-6 — remise en sens 02-Donnees (doctrine v2 : Coffre/Source_Gene_Graph/pinning/Workset) + BRIQUE_5S_2 — plancher <N> passed, registre v2.36 idempotent`. Le script de migration est ensuite supprimé (one-shot).

## G. Risques connus et garde-fous

- **`test_phase8_demonstrateur.py`** monkeypathe `settings.SEED_*` → couvert par le sed, mais **relire** chaque site (les noms des clés sandbox changent aussi).
- **`frugality_metrics.py`** utilise `getattr` avec des noms en chaîne (`"SEED_TBOX_PATH"`, `"SEED_RULES_PATH"` — noter : `SEED_TBOX_PATH`/`SEED_RULES_PATH` n'existent pas dans config.py, probablement déjà des noms dérivés) : à relire à la main, le sed des chaînes ne matchera pas tous les sites.
- `routes_phase8.py` (`ensure_workset_initialized`), `api/` divers : vérifier par le grep final.
- Le tag `phase1-v1` (test GOU_2) : `git tag -l` résolu depuis le Coffre — dans le repo, OK.
- CI (clone vierge) : `ensure_directories_exist` crée les nouveaux répertoires ; les manifestes sont versionnés (présents au clone) — compatible situation 4.