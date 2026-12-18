---
cssclasses: doc-projet
TLP: CLEAR
---
***`01-Principes_Spécifications/vue_recette_backend.md` (curatée, à remplir ensemble)***

**Vue curatée** (2026-12-14) : 
maintenue à la main au passage de chaque brique PASSED — TUTO_RECETTE_BACKEND. 
Candidate EXG P10 : génération par builder (OpenAPI mcp_server + recettes des specs) ; alors « générée, ne > jamais éditer » et posée au hook.

# Recette backend — curl par brique PASSED

**Rejeu 2026-12-15** : 19 routes / 19 jouées — conformes au contrat observable ci-dessous ; écarts de forme et doctrinaux en § Signalements.

Ligne d'ouverture de chaque vague : une fonction exposée sans ligne curl n'est pas recettée.

## App principale — `main.py` (127.0.0.1:8000, `config.API_GATEWAY_HOST/PORT` — IHM + démonstrateur P8)

| Brique (module) | Endpoint | curl | Attendu |
| --------------- | -------- | ---- | ------- |
| hitm_gateway (P8) | GET `/api/phase8/tbox` | `curl -s http://127.0.0.1:8000/api/phase8/tbox` | JSON `{"tbox_ttl": <TBox du workset>, "tbox_source": "workset"}` (EXG-MET-P8-DEM_1) |
| hitm_gateway (P8) | GET `/api/phase8/rbox` | `curl -s http://127.0.0.1:8000/api/phase8/rbox` | JSON `{"rbox_ttl": <règles du workset>}`, zéro requête réseau (EXG-FWK-P8-AGE_1) |
| local_volumes (P8) | GET `/api/phase8/sources` | `curl -s http://127.0.0.1:8000/api/phase8/sources` | liste du catalogue sources externes (id, label, TLP, catégorie) lue au registre ; 404 si registre absent |
| cti_intake (P8) | POST `/api/phase8/cti/select` | `curl -s -X POST http://127.0.0.1:8000/api/phase8/cti/select -H 'Content-Type: application/json' -d '{"source_ids": []}'` | buffer CTI cumulatif idempotent + ratios distant/local/RAM ; 0 source ⇒ 0 requête réseau ; repli hors-ligne silencieux (EXG-MET-P8-DEM_2, GOU_13) |
| eol_engine (P9, BQ2) | POST `/api/phase8/eol/ingest` | `curl -s -X POST http://127.0.0.1:8000/api/phase8/eol/ingest` | dict du moteur : ingestion frugale par delta idempotent, ratios distant/local/RAM, volume EOL de l'ABox Externe TLP:CLEAR (EXG-FWK-P9-EOL_1) |
| audit_engine (P8) | POST `/api/phase8/audit` | `curl -s -X POST http://127.0.0.1:8000/api/phase8/audit -H 'Content-Type: application/json' -d '{"mode": "foyer"}'` | AuditResponse : `nl_bilan` (bilan NL par SPARQL), `delta_tbox_proposed`, `network_requests_made` ; réponse < 30 s (borne observable EXG-TEC-P8-SOC_1) |
| hitm_gateway (P9, GTW_1) | POST `/api/phase8/tbox/merge` | `curl -s -X POST http://127.0.0.1:8000/api/phase8/tbox/merge -H 'Content-Type: application/json' -d '{"delta_ttl": "<ttl valide>"}'` | sas HITM : parse + SHACL + fusion idempotente au workset, `{"status": "SUCCESS", "message": …}` (régime M1 journalisé) ; 422 si delta invalide (DEM_3, DEM_6) |
| hitm_gateway (P8) | POST `/api/phase8/tbox/reject` | `curl -s -X POST http://127.0.0.1:8000/api/phase8/tbox/reject -H 'Content-Type: application/json' -d '{"delta_ttl": "<ttl>"}'` | issue [Rejeter] explicite, tracée au journal du sas (EXG-MET-P8-DEM_3) |
| hitm_gateway (P8) | POST `/api/phase8/reset` | `curl -s -X POST http://127.0.0.1:8000/api/phase8/reset` | workset restauré depuis les seeds, buffer CTI purgé ; seeds byte-identiques avant/après ; scan `.private/` non purgé (EXG-MET-P8-RES_1) |
| scan_engine (P8) | POST `/api/phase8/scan` | `curl -s -X POST http://127.0.0.1:8000/api/phase8/scan` | ABox du poste réel (`.private/`), HITL journalisé (EXG-MET-P8-DEM_7) — consentement opérateur requis |
| mermaid_views (P8) | GET `/api/phase8/tbox/graph` | `curl -s http://127.0.0.1:8000/api/phase8/tbox/graph` | diagramme Mermaid de la TBox de référence ; jamais de 500, erreur visible dans le graphe (EXG-MET-P8-DEM_4B) |
| mermaid_views (P8) | GET `/api/phase8/abox/graph` | `curl -s http://127.0.0.1:8000/api/phase8/abox/graph` | diagramme Mermaid de l'ABox du terrain (inventaire pur, sans confrontation — CONF_1) |
| frugality_metrics (P8) | GET `/api/phase8/frugality` | `curl -s http://127.0.0.1:8000/api/phase8/frugality` | abaque Green-Dev : volumes chargés vs disponibles, ratio, TOP entités (EXG-FWK-P8-AGE_2) |
| mermaid_views (P8) | GET `/api/phase8/superposition/graph` | `curl -s http://127.0.0.1:8000/api/phase8/superposition/graph` | Mermaid de superposition TBox/ABox/CTI pour une alerte (nœuds internes TLP:RED / externes TLP:CLEAR) (EXG-MET-P8-DEM_4B) |
| IHM (main.py) | GET `/` | `curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8000/` | 200 — index.html servi (IHM) |

## App MCP — `mcp_server.py` (REST v1 ; port 8000 codé en dur — trace P11 « 2 apps FastAPI »)

| Brique (module) | Endpoint | curl | Attendu |
| --------------- | -------- | ---- | ------- |
| mcp_server | GET `/` | `curl -s http://127.0.0.1:<port>/` | `{"status": "online", "system": "DKG-CyberSec SOC Backend", …}` + index des endpoints |
| mcp_server / soc_engine (P8) | GET `/api/v1/audit` | `curl -s 'http://127.0.0.1:<port>/api/v1/audit?source=local'` | bilan d'audit SOC + corrélation de menaces ; réponse < 30 s (EXG-TEC-P8-SOC_1) ; `source=scan` délègue au pipeline phase 8 (findings réels) |
| mcp_server | GET `/api/v1/inventory` | `curl -s 'http://127.0.0.1:<port>/api/v1/inventory?source=local'` | inventaire des actifs du contexte (`local`/`family` simulés, `scan` réel depuis `.private/`) |
| mcp_server | GET `/api/v1/compliance/report` | `curl -s http://127.0.0.1:<port>/api/v1/compliance/report` | rapport conformité + profilage mémoire Green-Dev (valeurs figées — stub, voir signalements) |
| mcp_server | POST `/api/v1/abox/reset` | `curl -s -X POST http://127.0.0.1:<port>/api/v1/abox/reset` | `{"status": "success", …}` ABox restaurée au contexte « family » (stub — voir signalements) |

## Outils MCP (non jouables en curl — recette par pytest NonReg)

`run_simulation_benchmark` (simulator, SIM_1) · `run_frugal_filtering` (frugal_engine) · `run_mitm_reconciliation` (mitm_engine) · `run_soc_audit_pipeline` (soc_engine) · `run_tbox_guardian_pipeline` (agent_tbox_guardian) · `scan_local_host` (scan_engine) · `hitm_merge_delta` / `hitm_reject_delta` / `hitm_reset_workset` / `hitm_audit_tail` (hitm_gateway, EXG-FWK-P9-GTW_1 — le Golden Path P9 se rejoue « via exposition API **et** MCP, sortie identique »).

## Signalements (échecs sonores)

- **⚠️ `POST /api/phase8/eol/ingest` écrit dans la zone Master** (rejeu 2026-12-15 : 1 instance EOL ajoutée à `02-Donnees/Master_Transversal/TLP_CLEAR_Instances_ABox/DKG_EOL_Source.ttl`, restaurée depuis git après rejeu). Contrevient à la pyramide de données : rien ne remonte au Master sans validation explicite. Correction à la source (eol_engine → workset ou sas), pas dans la vue.
- **BQ3 (spec P9 §4)** : `GET .../recommend?finding=<id>` (llm_bridge, mode dégradé) — **aucune route `/recommend` exposée, aucun module llm_bridge dans le code**. Fonction specifiée non exposée : dette ou abrogation à arbitrer à la spec.
- **BQ1 (spec P9 §4)** : forme specifiée `POST .../gateway/propositions/<id>/decision -d '{"decision":"approve"}'` ≠ route réelle `POST /api/phase8/tbox/merge -d '{"delta_ttl": …}'` (réponse réelle `{"status":"SUCCESS",…}`, non `{"status":"written","regime":"M1",…}`). Contrat présent, forme à réaligner à la spec.
- **Stubs `mcp_server`** : `/api/v1/compliance/report` renvoie des valeurs figées ; `/api/v1/abox/reset` renvoie un succès sans logique de reset. Exposées mais sans brique derrière — à traiter (implémenter ou abroger).
- **Port en dur** : `mcp_server.__main__` code 127.0.0.1:8000, identique à `config.API_GATEWAY_PORT` de `main.py` — les deux apps ne peuvent pas tourner ensemble (trace P11 « à arbitrer ») ; en rejeu, mcp_server a été monté sur 8001 (`python -m uvicorn core.mcp_server:app --port 8001`).
- **19 des 21 specs PASSED** n'ont aucune recette curl (recettes « Pytest / inspection ») — conforme à leur nature (briques internes sans exposition HTTP), signalé pour mémoire.
