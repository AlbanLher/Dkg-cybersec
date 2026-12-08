#!/usr/bin/env python3
"""Injecte 'Recette : EXG-…' en tête des docstrings (phase A, mappings confirmés)."""
import re
from pathlib import Path

TESTS = Path("03-Application/Test")

MAP = [
    ("test_eol_engine.py", "test_fonds_corrompu_marqueur_visible_pas_de_crash", "EXG-FWK-P9-EOL_1"),
    ("test_eol_engine.py", "test_intrant_absent_pas_de_crash", "EXG-FWK-P9-EOL_1"),
    ("test_eol_engine.py", "test_v5_route_post_eol_ingest", "EXG-FWK-P9-EOL_1"),
    ("test_eol_engine.py", "test_greffon_v4_finding_enrichi_eol", "EXG-FWK-P9-EOL_3"),
    ("test_eol_engine.py", "test_greffon_v4_findings_non_eol_inchanges", "EXG-FWK-P9-EOL_3"),
    ("test_hitm_gateway.py", "test_exg_gtw_01_merge_shacl_accept", "EXG-FWK-P9-GTW_2"),
    ("test_hitm_gateway.py", "test_exg_gtw_02_merge_shacl_reject", "EXG-FWK-P9-GTW_2"),
    ("test_hitm_gateway.py", "test_exg_gtw_03_validate_delta_shacl_pure", "EXG-FWK-P9-GTW_2"),
    ("test_hitm_gateway.py", "test_exg_gtw_05_merge_unparsable_reject", "EXG-FWK-P1-GOU_22"),
    ("test_hitm_gateway.py", "test_exg_gtw_07_reject_operator_traced", "EXG-MET-P8-DEM_3, EXG-MET-P8-DEM_5"),
    ("test_hitm_gateway.py", "test_exg_gtw_08_record_write_m2", "EXG-FWK-P9-GTW_2"),
    ("test_hitm_gateway.py", "test_exg_gtw_09_record_write_m1_scan", "EXG-FWK-P9-GTW_2"),
    ("test_hitm_gateway.py", "test_exg_gtw_10_reset_seed_intact", "EXG-MET-P8-RES_1"),
    ("test_hitm_gateway.py", "test_exg_gtw_11_ensure_init_auto_reset", "EXG-MET-P8-RES_1"),
    ("test_hitm_gateway.py", "test_exg_gtw_12_mcp_tools_sas", "EXG-FWK-P9-GTW_1"),
    ("test_hitm_gateway.py", "test_exg_gtw_13_mcp_tools_registered", "EXG-FWK-P9-GTW_1"),
    ("test_local_volumes.py", "test_exg_age1_placeholder_pas_un_volume_actif", "EXG-FWK-P8-AGE_1"),
    ("test_local_volumes.py", "test_exg_age1_volume_actif_detecte", "EXG-FWK-P8-AGE_1"),
    ("test_local_volumes.py", "test_exg_res1_scan_reel_lecture_pure", "EXG-MET-P8-RES_1"),
    ("test_local_volumes.py", "test_exg_res1_seed_foyer_jamais_modifie_lecture_avec_cti", "EXG-MET-P8-RES_1"),
    ("test_local_volumes.py", "test_exg_res1_seed_foyer_jamais_modifie_lecture_inventaire_pur", "EXG-MET-P8-RES_1"),
    ("test_routes_phase8.py", "test_exg_age1_rbox_locale_zero_reseau", "EXG-FWK-P8-AGE_1"),
    ("test_routes_phase8.py", "test_exg_age2_frugalite", "EXG-FWK-P8-AGE_2"),
    ("test_routes_phase8.py", "test_exg_dem1_tbox_lue_depuis_workset", "EXG-MET-P8-DEM_1"),
    ("test_routes_phase8.py", "test_exg_dem2_audit_foyer_bilan_nl", "EXG-MET-P8-DEM_2"),
    ("test_routes_phase8.py", "test_exg_dem2_audit_scan_terrain_reel", "EXG-MET-P8-DEM_2"),
    ("test_routes_phase8.py", "test_exg_dem3_rejet_explicite_trace", "EXG-MET-P8-DEM_3"),
    ("test_routes_phase8.py", "test_exg_dem4b_graphes_mermaid", "EXG-MET-P8-DEM_4b"),
    ("test_routes_phase8.py", "test_exg_dem7_scan_echec_500_explicite", "EXG-MET-P8-DEM_7"),
    ("test_routes_phase8.py", "test_exg_dem7_scan_reel_ok_hitl_m1", "EXG-MET-P8-DEM_7"),
    ("test_routes_phase8.py", "test_exg_gtw1_merge_invalide_422", "EXG-FWK-P9-GTW_1"),
    ("test_routes_phase8.py", "test_exg_gtw1_merge_via_api", "EXG-FWK-P9-GTW_1"),
    ("test_routes_phase8.py", "test_exg_gtw2_cti_ingest_m2_journalise", "EXG-FWK-P9-GTW_2"),
    ("test_routes_phase8.py", "test_exg_res1_reset_via_api", "EXG-MET-P8-RES_1"),
]

for fname, tname, ids in MAP:
    p = TESTS / fname
    src = p.read_text(encoding="utf-8")
    m = re.search(rf"(def {re.escape(tname)}\(.*?\):\n)(\s*\"\"\")?", src, re.S)
    if not m:
        print(f"⚠️ ABSENT : {tname}")
        continue
    recette = f"    Recette : {ids}\n"
    if m.group(2):  # docstring existant → injecter après l'ouverture
        pos = m.end()
        src = src[:pos] + "\n" + recette + src[pos:]
    else:           # pas de docstring → en créer un
        src = src[:m.end(1)] + f'    """\n{recette}    """\n' + src[m.end(1):]
    p.write_text(src, encoding="utf-8")
    print(f"OK {tname} -> {ids}")
