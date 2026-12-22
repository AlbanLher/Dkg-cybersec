<!-- GENERATED:VUE_MODULES par build_modules_registry.py — ne pas éditer -->
# Vue modules — core/ (générée)

Tableau de correspondance module → nature → rôle → EXG tracées.
Source : docstrings d'en-tête de `03-Application/core/` (règle de nommage).

| Module | Nature | Rôle | EXG tracées |
|---|---|---|---|
| `agent_local_host_abox.py` | AGENT | matérialise le scan réel du poste en ABox TTL (TLP:RED, .private/) | — |
| `agent_tbox_guardian.py` | AGENT | orchestration du flux d'enrichissement TBox : filtrage frugal du catalogue externe (frugal_engine), delta buffer soumis à la validation HitM (hitm_gateway) qui seule applique ou rejette la fusion | EXG-FWK-P8-AGE_1<br>EXG-TEC-P8-SOC_3 |
| `hitm_gateway.py` | GATEWAY | sas HITL & régimes d'écriture (M1/M2/HITL) | EXG-FWK-P1-GOU_22<br>EXG-FWK-P9-GTW_1<br>EXG-MET-P8-DEM_3<br>EXG-MET-P8-RES_1 |
| `mcp_server.py` | GATEWAY | serveur MCP & API FastAPI centrale : exposition standardisée et souveraine (Air-Gapped) de toutes les capacités (Simulateur, Filtre Frugal, Agent MITM, Orchestrateur SOC, Agent TBox, Passerelle HITL) + API REST pour l'IHM | EXG-FWK-P9-GTW_1<br>EXG-TEC-P8-SOC_1<br>EXG-TEC-P8-SOC_3 |
| `cti_intake.py` | INTAKE | ingestion CTI frugale v-live (sonde des sources distantes, buffer workset TLP:CLEAR) | EXG-FWK-P8-AGE_1<br>EXG-FWK-P9-GTW_2<br>EXG-MET-P8-DEM_2 |
| `local_host_scanner.py` | INTAKE | scan RÉEL non intrusif du poste (TLP:RED, .private/), terrain « scan » du démonstrateur P8 | — |
| `audit_engine.py` | MOTEUR | audit SOC : bilan NL par SPARQL sur l'ABox (Local-First) et détection Gardien du vocabulaire non déclaré | EXG-FWK-P1-GOU_18<br>EXG-FWK-P1-GOU_22<br>EXG-FWK-P10-LKG_1<br>EXG-FWK-P9-EOL_2<br>EXG-FWK-P9-EOL_3<br>EXG-FWK-P9-FRG_1<br>EXG-MET-P8-DEM_1<br>EXG-MET-P8-DEM_7 |
| `confrontation.py` | MOTEUR | la seule porte d'entrée des vulnérabilités dans le graphe local (standard P9 : le scan/seed ne produit que de l'inventaire) | EXG-FWK-P10-LKG_1<br>EXG-FWK-P8-AGE_1<br>EXG-MET-P8-RES_1 |
| `eol_engine.py` | MOTEUR | intégration EOL (source) | EXG-FWK-P9-EOL_1<br>EXG-FWK-P9-EOL_2<br>EXG-FWK-P9-EOL_3<br>EXG-FWK-P9-GTW_2 |
| `exploitability.py` | MOTEUR | métrique d exploitabilité conventionnelle (brique BQ5, OPT-1) | EXG-FWK-P10-MET_1 |
| `frugal_engine.py` | MOTEUR | filtrage frugal amont & sobriété numérique (Green-by-Design), périmètre SOC_1 : Menaces & Vulnérabilités | — |
| `frugality_metrics.py` | MOTEUR | ratios de frugalité & TOP entités par SPARQL, lecture pure | EXG-FWK-P8-AGE_2<br>EXG-MET-P8-DEM_4C<br>EXG-TEC-P08-GR_1 |
| `linkage_formaliser.py` | MOTEUR | formalisation des implicites, brique LKG_2 (chaîne P10) | EXG-FWK-P10-LKG_2<br>EXG-MET-P8-RES_1 |
| `llm_bridge.py` | MOTEUR | propositionneur moulé lecture seule (brique BQ3, socle P9, arbitrage OPT-2 du 16/12) | EXG-FWK-P10-LLM_1M<br>EXG-FWK-P9-GTW_2<br>EXG-FWK-P9-LLM_1<br>EXG-FWK-P9-LLM_2<br>EXG-FWK-P9-LLM_3 |
| `mitm_engine.py` | MOTEUR | alignement sémantique & interception : rapprochement par embeddings (SentenceTransformer, seuil MITM_SIMILARITY_THRESHOLD) | — |
| `reachability.py` | MOTEUR | pass d atteignabilité lecture seule (brique BQ6, OPT-1) | EXG-FWK-P10-REQ_1 |
| `scan_engine.py` | MOTEUR | terrain « scan » (v-real) : orchestration du scan NON INTRUSIF du poste réel (TLP:RED) | EXG-MET-P8-DEM_7 |
| `soc_engine.py` | ORCHESTRATEUR | orchestration de l'audit SOC global et du rapport de conformité (Core Service) | — |
| `simulator.py` | SIMULATOR | banc d'essai de montée en charge : workload RDF synthétique et mesure de l'empreinte matérielle (Green-by-Design, Phase 10 & Transversal) | EXG-TEC-P8-SIM_1<br>EXG-TEC-P8-SIM_2 |
| `config.py` | SSOT | configuration centralisée du projet DKG-CyberSec, sécurisée et validée par Pydantic V2 | EXG-FWK-P1-GOU_5<br>EXG-FWK-P1-GOU_7<br>EXG-FWK-P9-EOL_3<br>EXG-TEC-P8-SIM_1 |
| `local_volumes.py` | SSOT | accès unique en lecture aux volumes locaux : ABox par terrain (foyer/hote simulés, so2 recette BQ2, scan réel .private/), buffer CTI actif, résolution catalogue | EXG-FWK-P1-GOU_5<br>EXG-FWK-P8-AGE_1<br>EXG-FWK-P9-EOL_3<br>EXG-MET-P8-CON_1<br>EXG-MET-P8-RES_1 |
| `mermaid_views.py` | VUE | générateurs des vues Mermaid : classDiagram TBox (promotion des classes du delta HITL), classDiagram ABox, superposition verticale TLP:RED/TLP:CLEAR par alerte | EXG-MET-P8-DEM_4A<br>EXG-MET-P8-DEM_4B |
