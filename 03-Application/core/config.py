"""
SSOT — configuration centralisée du projet DKG-CyberSec, sécurisée et validée par Pydantic V2 — recette/EXG tracées :
  EXG-FWK-P1-GOU_5 (SSOT — déclarée dans la spec demonstrateur §4.2),
  EXG-FWK-P1-GOU_7, EXG-TEC-P8-SIM_1 (profil simulateur)
Phase 9 close le 2026-12-17 (V4-P9, RETRO_5S) : briques cœur SOC_1 livrées et
recettées — hitm_gateway (sas M1/HITL), intégration EOL (BQ2 ; terrain de
recette `so2`, seed dédié doctrine TO_seeds — EXG-FWK-P9-EOL_3), llm_bridge
socle OPT-2 (BQ3 ; moulage et runtime portés à P10). Plancher NonReg : 146
passed ; registre exigences : v2.30.
Référence courante au 2026-12-28 : 172 passed ; registre exigences v2.38 ;
172 tests, 176 ancres, 78 EXG ancrées, 134 EXG au registre, 41 dettes auto.
"""

from pathlib import Path
from rdflib import Namespace
from pydantic import Field, field_validator, BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict


class DKGConfig(BaseSettings):
    """Modèle Pydantic V2 centralisant et validant l'intégralité des paramètres.
    Sections : socle P1-P7, démonstrateur P8 (seed TLP-segmenté + workset),
    seuils IA, namespaces RDF."""

    model_config = SettingsConfigDict(
        env_prefix="DKG_",
        env_file=".env",
        extra="ignore"
    )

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


    # ==========================================================================
    # 2. SEUILS & PARAMETRES IA
    # ==========================================================================
    embedding_model_name: str = Field(default="sentence-transformers/all-MiniLM-L6-v2")
    mitm_similarity_threshold: float = Field(default=0.85, ge=0.0, le=1.0)
    ner_model_name: str = Field(default="urchade/gliner_large-v2.1")

    ner_fallback_model_name: str = Field(default="dslim/bert-base-NER")

    # ==========================================================================
    # 3. NAMESPACES RDF (Validation d'URL)
    # ==========================================================================
    dkg_tbox_uri: str = "http://dkg.cybersec.org/tbox#"
    dkg_data_uri: str = "http://dkg.cybersec.org/data#"
    dkg_cti_uri: str = "http://dkg.cybersec.org/cti#"

    @field_validator("dkg_tbox_uri", "dkg_data_uri", "dkg_cti_uri")
    @classmethod
    def validate_rdf_uri(cls, v: str) -> str:
        if not (v.startswith("http://") or v.startswith("https://")):
            raise ValueError(f"L'URI RDF doit débuter par http:// ou https:// : {v}")
        if not (v.endswith("#") or v.endswith("/")):
            raise ValueError(f"L'URI de namespace RDF doit se terminer par '#' ou '/' : {v}")
        return v

    # ==========================================================================
    # 4. PASSERELLE API (env-driven, GOU_5)
    # ==========================================================================
    api_gateway_host: str = Field(default="127.0.0.1")
    api_gateway_port: int = Field(default=8000, ge=1, le=65535)

    def ensure_directories_exist(self) -> None:
        """Garantit l'existence de tous les dossiers critiques au lancement."""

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
        for d in target_dirs:
            d.mkdir(parents=True, exist_ok=True)


class DemoConfig(BaseSettings):
    """Profil de démo + paramètres Simulateur (EXG-TEC-P8-SIM_1..4).
    Classe SÉPARÉE du SSOT principal (GOU_5 : un seul config.py, deux modèles)."""

    model_config = SettingsConfigDict(
        env_prefix="DKG_DEMO_",
        env_file=".env",
        extra="ignore"
    )

    # Profil d'ABox au lancement : foyer | hote (EXG-MET-P8-DEM_1, toggle IHM)
    profile: str = Field(default="foyer", pattern="^(foyer|hote)$")

    # Personas du Simulateur (EXG-TEC-P8-SIM_1) — défaut rév.2 (~3 actifs/pers, ×4 composants)
    persona_foyer_actifs: int = Field(default=5, ge=1)
    persona_startup_actifs: int = Field(default=60, ge=1)
    persona_pme_actifs: int = Field(default=250, ge=1)
    persona_eti_actifs: int = Field(default=800, ge=1)
    composants_par_actif: int = Field(default=4, ge=1, le=20)
    cve_par_composant: float = Field(default=0.5, ge=0.0, le=1.0)

    # Seuil de recette Green (EXG-FWK-P8-AGE_2)
    bilan_max_seconds: float = Field(default=1.0, gt=0.0)

#================================================================================
#  **Modèle de manifeste (pinning, A-5)** 
#================================================================================
class TerrainSelection(BaseModel):
    """Manifeste de terrain épinglé (A-5, doctrine v2) : liste ordonnée de
    fichiers Coffre + version. Symboles SSOT uniquement, jamais de chemin en dur."""
    terrain: str
    nature: str = "fonctionnel"             # fonctionnel | integration (réservée)
    description: str=""                     # sens du terrain, lisible sans le code
    fonctions_assistance: list[str] = []    # fonctions d'assistance recettées par ce terrain
    tbox: list[dict]                        # [{"fichier": "...", "version": "v1"}]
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

# ==============================================================================
# INSTANCIATION & EXPORTS (SSOT)
# ==============================================================================
_settings = DKGConfig()
_settings.ensure_directories_exist()
_demo = DemoConfig()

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
DIR_WORKSET_ABOX_INT = _settings.dir_workset_abox_int
DIR_WORKSET_ABOX_EXT = _settings.dir_workset_abox_ext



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

# --- TLP:RED sécurisés (inchangés, .private) ---
SECURE_INPUT_RESIDENTIAL_PATH = DIR_PRIVATE_RED / "input_residential_family_env.json"
SECURE_ABOX_INT_FONC_01_PATH = DIR_PRIVATE_RED / "DKG_ABox_Residential.ttl"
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


# --- Namespaces RDF & constantes (inchangés, ré-exportés après D-6) ---
DKG_TBOX = Namespace(_settings.dkg_tbox_uri)
DKG_DATA = Namespace(_settings.dkg_data_uri)
DKG_CTI = Namespace(_settings.dkg_cti_uri)
SH = Namespace("http://www.w3.org/ns/shacl#")
XSD = Namespace("http://www.w3.org/2001/XMLSchema#")
RDFS = Namespace("http://www.w3.org/2000/01/rdf-schema#")
RDF = Namespace("http://www.w3.org/1999/02/22-rdf-syntax-ns#")
OWL = Namespace("http://www.w3.org/2002/07/owl#")
SKOS = Namespace("http://www.w3.org/2004/02/skos/core#")

DIR_EMBEDDING_MODEL = _settings.dir_embedding_model
DIR_NER_MODEL = _settings.dir_ner_model
EMBEDDING_MODEL_NAME = _settings.embedding_model_name
NER_MODEL_NAME = _settings.ner_model_name
MITM_SIMILARITY_THRESHOLD = _settings.mitm_similarity_threshold
EOL_SOURCE_ID = "eol_source"
API_GATEWAY_HOST = _settings.api_gateway_host
API_GATEWAY_PORT = _settings.api_gateway_port

# Livrable P2/P3 (chaînes cyber CVE/CWE/CAPEC) — distinct de l'inventaire pur
# fonc_02 utilisé par le démonstrateur et la confrontation (P9).
ABOX_P2_CYBERCHAIN_PATH = DIR_COFFRE_ABOX_INT / "DKG_ABox-Int_fonc_02_CyberChain_v1.ttl"
