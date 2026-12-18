"""
SSOT — configuration centralisée du projet DKG-CyberSec, sécurisée et validée par Pydantic V2 — recette/EXG tracées :
  EXG-FWK-P1-GOU_5 (SSOT — déclarée dans la spec demonstrateur §4.2),
  EXG-FWK-P1-GOU_7, EXG-TEC-P8-SIM_1 (profil simulateur)
Phase 9 close le 2026-12-17 (V4-P9, RETRO_5S) : briques cœur SOC_1 livrées et
recettées — hitm_gateway (sas M1/HITL), intégration EOL (BQ2 ; terrain de
recette `so2`, seed dédié doctrine TO_seeds — EXG-FWK-P9-EOL_3), llm_bridge
socle OPT-2 (BQ3 ; moulage et runtime portés à P10). Plancher NonReg : 146
passed ; registre exigences : v2.30.
"""

from pathlib import Path
from rdflib import Namespace
from pydantic import Field, field_validator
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
    # 1. SOCLE REPERTOIRES (P1 -> P7)
    # ==========================================================================
    dir_app: Path = Field(default_factory=lambda: Path(__file__).resolve().parent.parent)

    @property
    def dir_root(self) -> Path:
        return self.dir_app.parent

    @property
    def dir_data(self) -> Path:
        return self.dir_root / "02-Donnees"

    @property
    def dir_master_tbox(self) -> Path:
        return self.dir_data / "Master_Transversal" / "TLP_AMBER_Socle_TBox"

    @property
    def dir_master_abox(self) -> Path:
        return self.dir_data / "Master_Transversal" / "TLP_RED_Instances_ABox"

    @property
    def dir_inputs_p3(self) -> Path:
        return self.dir_data / "Input_Phases" / "Phase3_CTI"

    @property
    def dir_abox_externe(self) -> Path:
        return self.dir_data / "Master_Transversal" / "TLP_CLEAR_Instances_ABox"

    @property
    def dir_infered_red(self) -> Path:
        return self.dir_data / "Master_Transversal" / "TLP_RED_Infered_Graph"

    @property
    def dir_inputs_p4(self) -> Path:
        return self.dir_data / "Input_Phases" / "Phase4_CTI"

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
    def dir_inputs_p6(self) -> Path:
        return self.dir_data / "Input_Phases" / "Phase6_API_Gateway"

    @property
    def dir_inputs_p7(self) -> Path:
        return self.dir_data / "Input_Phases" / "Phase7_Residential_Box"

    @property
    def dir_private_red(self) -> Path:
        return self.dir_root / ".private"

    @property
    def dir_inputs_p8(self) -> Path:
        return self.dir_data / "Input_Phases" / "Phase8_Compliance"

    @property
    def dir_registres(self) -> Path:
        return self.dir_data / "Registres"    

    @property
    def dir_inputs_p9(self) -> Path:
        # Seq6 : entrées P9 Briques_Coeur (doctrine TO_seeds)
        return self.dir_data / "Input_Phases" / "Phase9_Briques_Coeur"

    @property
    def dir_inputs_p10(self) -> Path:
        # Seq1 : entrées P10 Exposition (doctrine TO_seeds, OPT-1)
        return self.dir_data / "Input_Phases" / "Phase10"






    # ==========================================================================
    # 1.bis DÉMONSTRATEUR P8 — SEED (TLP-segmenté, EXG-MET-P8-RES_1, §31)
    # ==========================================================================
    @property
    def dir_seed_p8(self) -> Path:
        return self.dir_inputs_p8 / "seed"

    @property
    def dir_seed_tbox_amber(self) -> Path:
        return self.dir_seed_p8 / "TLP_AMBER_Socle_TBox"

    @property
    def dir_seed_abox_red(self) -> Path:
        return self.dir_seed_p8 / "TLP_RED_Instances_ABox"

    @property
    def dir_seed_cti_clear(self) -> Path:
        return self.dir_seed_p8 / "TLP_CLEAR_Instances_ABox"

    @property
    def seed_tbox_demo_path(self) -> Path:
        return self.dir_seed_tbox_amber / "DKG_TBox_DemoRef.ttl"

    @property
    def seed_rules_demo_path(self) -> Path:
        return self.dir_seed_tbox_amber / "DKG_Rules_DemoRef.ttl"

    @property
    def seed_abox_foyer_path(self) -> Path:
        return self.dir_seed_abox_red / "DKG_ABox_Residential.ttl"

    @property
    def seed_abox_hote_path(self) -> Path:
        return self.dir_seed_abox_red / "DKG_ABox_Master.ttl"

    @property
    def seed_abox_so2_path(self) -> Path:
        # Seq6 : terrain de recette EOL (V4-P9-BQ2, TO_seeds)
        return self.dir_inputs_p9 / "seed" / "so2_terrain_v0.ttl"

    @property
    def seed_cti_clear_path(self) -> Path:
        return self.dir_seed_cti_clear / "DKG_ABox_CTI_External.ttl"

    # ==========================================================================
    # 1.ter DÉMONSTRATEUR P8 — WORKING SET (seul espace écrit par la démo)
    # ==========================================================================
    @property
    def dir_workset_p8(self) -> Path:
        # Workset vivant relogé hors snapshots (doctrine 24/11) : runtime, gitignoré, jamais figé
        return self.dir_data / "Workset_P8"

    @property
    def dir_workset_tbox_amber(self) -> Path:
        return self.dir_workset_p8 / "TLP_AMBER_Socle_TBox"

    @property
    def dir_workset_abox_red(self) -> Path:
        return self.dir_workset_p8 / "TLP_RED_Instances_ABox"

    @property
    def dir_workset_cti_clear(self) -> Path:
        return self.dir_workset_p8 / "TLP_CLEAR_Instances_ABox"


    # ==========================================================================
    # 1.quater SEED P10 — EXPOSITION (TLP-segmenté, EXG-FWK-P10-TBX_1/TBX_2, TO_seeds)
    # ==========================================================================

    @property
    def dir_seed_p10(self) -> Path:
        return self.dir_inputs_p10 / "seed"

    @property
    def dir_seed_tbox_p10_amber(self) -> Path:
        return self.dir_seed_p10 / "TLP_AMBER_Socle_TBox"

    @property
    def dir_seed_abox_p10_red(self) -> Path:
        return self.dir_seed_p10 / "TLP_RED_Instances_ABox"

    @property
    def seed_tbox_exposition_path(self) -> Path:
        # OPT-1 (REVUE_ARCHI 18/12) : axiomes exposition
        return self.dir_seed_tbox_p10_amber / "DKG_TBox_Exposition.ttl"

    @property
    def seed_shacl_exposition_path(self) -> Path:
        # Shapes CWA de la TBox exposition (validation M1)
        return self.dir_seed_tbox_p10_amber / "DKG_SHACL_Exposition.ttl"

    @property
    def seed_so2_exposition_path(self) -> Path:
        # Terrain so2 enrichi exposition v1 (le terrain P9 v0 reste intact)
        return self.dir_seed_abox_p10_red / "so2_exposition_v1.ttl"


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
            self.dir_master_tbox, self.dir_master_abox, self.dir_abox_externe,
            self.dir_inputs_p3, self.dir_inputs_p4,
            self.dir_infered_red, self.dir_models, self.dir_embedding_model,
            self.dir_ner_model,
            self.dir_inputs_p6,
            self.dir_inputs_p7,
            self.dir_private_red,
            self.dir_registres,
            self.dir_inputs_p8,
            self.dir_inputs_p9,
            self.dir_inputs_p10,
            self.dir_seed_tbox_p10_amber, self.dir_seed_abox_p10_red,
            # Démonstrateur : seed (lecture seule) + workset (écriture démo)
            self.dir_seed_tbox_amber, self.dir_seed_abox_red,
            self.dir_seed_cti_clear,
            self.dir_workset_tbox_amber, self.dir_workset_abox_red,
            self.dir_workset_cti_clear,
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


# ==============================================================================
# INSTANCIATION & EXPORTS (SSOT)
# ==============================================================================
_settings = DKGConfig()
_settings.ensure_directories_exist()
_demo = DemoConfig()

# --- 1. CHEMINS DE REPERTOIRES ---
DIR_APP = _settings.dir_app

DIR_MASTER_TBOX = _settings.dir_master_tbox
DIR_MASTER_ABOX = _settings.dir_master_abox
DIR_INPUTS_P3 = _settings.dir_inputs_p3
DIR_TBOX_AMBER = _settings.dir_master_tbox
# ABox Externe (TLP:CLEAR) — canonique 01.2 §1.quater : ex-alias DIR_CTI_CLEAR (vivant) et DIR_CTI_ABOX (mort) abrogés en P9-LotD
DIR_ABOX_EXTERNE = _settings.dir_abox_externe
DIR_INFERED_RED = _settings.dir_infered_red
DIR_INPUTS_P4 = _settings.dir_inputs_p4
DIR_EMBEDDING_MODEL = _settings.dir_embedding_model
DIR_INPUTS_P6 = _settings.dir_inputs_p6
DIR_INPUTS_P7 = _settings.dir_inputs_p7
DIR_REGISTRES = _settings.dir_registres
DIR_PRIVATE_RED = _settings.dir_private_red
DIR_INPUTS_P8 = _settings.dir_inputs_p8
DIR_INPUTS_P9 = _settings.dir_inputs_p9
DIR_INPUTS_P10 = _settings.dir_inputs_p10
DIR_SEED_P10 = _settings.dir_seed_p10
DIR_SEED_TBOX_P10_AMBER = _settings.dir_seed_tbox_p10_amber
DIR_SEED_ABOX_P10_RED = _settings.dir_seed_abox_p10_red

# Brique C2 (EOL_1/2/3) : volume EOL de l ABox Externe + fonds de recette sandbox
ABOX_EXTERNE_EOL_PATH = DIR_ABOX_EXTERNE / "DKG_EOL_Source.ttl"
EOL_SOURCE_ID = "eol_source"
EOL_FONDS_RECETTE_PATH = DIR_INPUTS_P8 / "eol_fonds_recette.ttl"

# Démonstrateur : WORKSET (seul espace écrit, TLP-segmenté)
DIR_WORKSET_P8 = _settings.dir_workset_p8
DIR_WORKSET_TBOX_AMBER = _settings.dir_workset_tbox_amber
DIR_WORKSET_CTI_CLEAR = _settings.dir_workset_cti_clear

# Sortie du banc d'essai simulateur — VIVANT (preuve d'usage : simulateur, core/simulator.py)
SIMULATION_OUTPUT_DIR = DIR_WORKSET_P8 / "simulation"

SEED_TBOX_DEMO_PATH = _settings.seed_tbox_demo_path
SEED_RULES_DEMO_PATH = _settings.seed_rules_demo_path
SEED_SHACL_DEMO_PATH = _settings.dir_seed_tbox_amber / "DKG_SHACL_DemoRef.ttl"
SEED_ABOX_FOYER_PATH = _settings.seed_abox_foyer_path
SEED_ABOX_HOTE_PATH = _settings.seed_abox_hote_path
# Seq6 : terrain de recette EOL (V4-P9-BQ2, TO_seeds)
SEED_ABOX_SO2_PATH = _settings.seed_abox_so2_path
SEED_CTI_CLEAR_PATH = _settings.seed_cti_clear_path

# P10 Exposition (OPT-1) : TBox + shapes AMBER, terrain so2 enrichi (RED)
SEED_TBOX_EXPOSITION_PATH = _settings.seed_tbox_exposition_path
SEED_SHACL_EXPOSITION_PATH = _settings.seed_shacl_exposition_path
SEED_SO2_EXPOSITION_PATH = _settings.seed_so2_exposition_path

WORKSET_TBOX_PATH = DIR_WORKSET_TBOX_AMBER / "DKG_TBox_Working.ttl"
WORKSET_RULES_PATH = DIR_WORKSET_TBOX_AMBER / "DKG_Rules_Working.ttl"
WORKSET_CTI_BUFFER_PATH = DIR_WORKSET_CTI_CLEAR / "selected_cti_clear_buffer.ttl"
WORKSET_HITL_AUDIT_LOG_PATH = DIR_WORKSET_TBOX_AMBER / "hitl_validation_audit.log"

# --- 2. ARTEFACTS ET FICHIERS RDF (_PATH) ---
TBOX_MASTER_PATH = DIR_MASTER_TBOX / "DKG_TBox_Master.ttl"
# Registre SKOS de consolidation (SPC-TEC-P5-CONSO_01 §5) — la TBox Master reste sas opérateur
DKG_SKOS_MASTER_PATH = DIR_TBOX_AMBER / "DKG_SKOS_Master.ttl"
DKG_SKOS_MASTER_MD_PATH = DIR_TBOX_AMBER / "DKG_SKOS_Master.md"
MITM_ALIGNMENT_DEMO_PATH = DIR_TBOX_AMBER / "DKG_MITM_Test_Alignment.ttl"
SHACL_MASTER_PATH = DIR_MASTER_TBOX / "DKG_SHACL_Master.ttl"
ABOX_MASTER_PATH = DIR_MASTER_ABOX / "DKG_ABox_Master.ttl"
ABOX_MASTER_MD_PATH = DIR_MASTER_ABOX / "DKG_ABox_Master.md"
ABOX_RED_PATH = ABOX_MASTER_PATH

INPUT_CTI_JSON_PATH = DIR_INPUTS_P3 / "external_nvd_capec_feed.json"
ABOX_CTI_PATH = DIR_ABOX_EXTERNE / "DKG_ABox_CTI_External.ttl"
ABOX_CTI_MD_PATH = DIR_ABOX_EXTERNE / "DKG_ABox_CTI_External.md"
ABOX_CTI_U_PATH = DIR_ABOX_EXTERNE / "DKG_ABox_CTI_U_External.ttl"
ABOX_CTI_U_MD_PATH = DIR_ABOX_EXTERNE / "DKG_ABox_CTI_U_External.md"

ABOX_INFERED_PATH = DIR_INFERED_RED / "DKG_ABox_Infered.ttl"
ABOX_INFERED_MD_PATH = DIR_INFERED_RED / "DKG_ABox_Infered.md"

INPUT_P6_QUERY_PAYLOAD = DIR_INPUTS_P6 / "sample_query_payloads.json"

INPUT_RESIDENTIAL_JSON_PATH = DIR_INPUTS_P7 / "input_residential_family_env.json"
EXTERNAL_SOURCES_CONFIG_PATH = DIR_INPUTS_P7 / "external_sources_config.json"
EXTERNAL_SOURCES_CATALOG_PATH = DIR_INPUTS_P7 / "external_sources_catalog.json"

DELTA_BUFFER_PATH = DIR_WORKSET_P8 / "frugal_delta_buffer.ttl"     # VIVANT (P9/V0, preuve d usage) : frugal_engine ecrit, soc_engine et agent_tbox_guardian lisent
SOC_AUDIT_REPORT_PATH = DIR_WORKSET_P8 / "soc_audit_compliance_report.json"

# TLP:RED sécurisés et non versionnés
SECURE_INPUT_RESIDENTIAL_PATH = DIR_PRIVATE_RED / "input_residential_family_env.json"
SECURE_ABOX_RESIDENTIAL_PATH = DIR_PRIVATE_RED / "DKG_ABox_Residential.ttl"
SECURE_INPUT_HOST_SCAN_PATH = DIR_PRIVATE_RED / "input_host_scan.json"
SECURE_ABOX_HOST_SCAN_PATH = DIR_PRIVATE_RED / "DKG_ABox_HostScan.ttl"




# Registres Phase 8
EXTERNAL_SOURCES_COMPLIANCE_REGISTRY_PATH = DIR_REGISTRES / "external_sources_compliance_registry.json"

# --- 3. PARAMÈTRES DÉMO & SIMULATEUR ---
# (exports DEMO_PROFILE / SIM_PERSONAS / SIM_COMPOSANTS_PAR_ACTIF / SIM_CVE_PAR_COMPOSANT /
#  BILAN_MAX_SECONDS abrogés — audit SSOT 15/12 : zéro consommateur ; les champs DemoConfig restent)

# --- 4. PASSERELLE API (env-driven) ---
API_GATEWAY_HOST = _settings.api_gateway_host
API_GATEWAY_PORT = _settings.api_gateway_port

# --- 5. GRAPHS DE LECTURE TLP (empilement par niveau d'accès) ---
TLP_CLEAR_READ_GRAPH = [ABOX_CTI_PATH, ABOX_CTI_U_PATH]
TLP_AMBER_READ_GRAPH = TLP_CLEAR_READ_GRAPH + [TBOX_MASTER_PATH]
TLP_RED_READ_GRAPH = TLP_AMBER_READ_GRAPH + [ABOX_MASTER_PATH, ABOX_INFERED_PATH]

# --- 6. SOCLE IA LOCAL ---
EMBEDDING_MODEL_NAME = _settings.embedding_model_name
MITM_SIMILARITY_THRESHOLD = _settings.mitm_similarity_threshold
NER_MODEL_NAME = _settings.ner_model_name

# --- 7. NAMESPACES RDF CENTRALISÉS ---
DKG_TBOX = Namespace(_settings.dkg_tbox_uri)
DKG_DATA = Namespace(_settings.dkg_data_uri)
DKG_CTI = Namespace(_settings.dkg_cti_uri)

SH = Namespace("http://www.w3.org/ns/shacl#")
XSD = Namespace("http://www.w3.org/2001/XMLSchema#")
RDFS = Namespace("http://www.w3.org/2000/01/rdf-schema#")
RDF = Namespace("http://www.w3.org/1999/02/22-rdf-syntax-ns#")
OWL = Namespace("http://www.w3.org/2002/07/owl#")
SKOS = Namespace("http://www.w3.org/2004/02/skos/core#")

# --- Relogements v2.3 (etape 3, vague 3) ---
# P6 : zone Master TLP:GREEN de la passerelle API (audit HAB_3 + resultats de recette)
DIR_API_GATEWAY_GREEN = DIR_TBOX_AMBER.parent / "TLP_GREEN_API_Gateway"
PATH_P6_GATEWAY_LOG = DIR_API_GATEWAY_GREEN / "api_gateway_audit.log"
PATH_P6_EXECUTION_RESULTS = DIR_API_GATEWAY_GREEN / "execution_results.json"
# P7 : ABox residentielle relogee au Master RED (arbitrage acte, artefact dedie spec P7)
ABOX_RESIDENTIAL_PATH = DIR_MASTER_ABOX / "DKG_ABox_Residential.ttl"
ABOX_RESIDENTIAL_MD_PATH = DIR_MASTER_ABOX / "DKG_ABox_Residential.md"
