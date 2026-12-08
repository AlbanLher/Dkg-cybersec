#!/usr/bin/env python3
"""Phase B : injection Recette des 9 derniers nus + nettoyage des codes R1-R5."""
import re
from pathlib import Path

TESTS = Path("03-Application/Test")

MAP = [
    ("test_phase9_hitm_gateway.py",  "test_exg_gtw_06_merge_empty_reject",        "EXG-FWK-P1-GOU_22"),
    ("test_phase8_local_volumes.py", "test_exg_res1_scan_absent_message_explicite", "EXG-MET-P8-RES_1"),
    ("test_phase8_confrontation.py", "test_r1_inventory_pure_zero_vulnerability",  "EXG-MET-P8-CON_1"),
    ("test_phase8_confrontation.py", "test_r2_confrontation_produces_findings",     "EXG-MET-P8-CON_1"),
    ("test_phase8_confrontation.py", "test_r4_unaffected_version_zero_finding",     "EXG-MET-P8-CON_1"),
    ("test_phase8_confrontation.py", "test_r3_purge_restores_pure_inventory",       "EXG-MET-P8-CON_2"),
    ("test_phase8_confrontation.py", "test_r5_idempotent_no_duplicate",             "EXG-MET-P8-CON_2"),
    ("test_phase8_confrontation.py", "test_res1_seeds_never_modified",              "EXG-MET-P8-RES_1"),
    ("test_routes_phase8.py",        "test_exg_sources_catalogue_ssqot",            "EXG-FWK-P8-AGE_1"),
]

for fname, tname, ids in MAP:
    p = TESTS / fname
    src = p.read_text(encoding="utf-8")
    m = re.search(rf"(def {re.escape(tname)}\(.*?\):\n)(\s*\"\"\")?", src, re.S)
    if not m:
        print(f"⚠️ ABSENT : {tname}")
        continue
    if m.group(2):
        src = src[:m.end()] + "\n    Recette : " + ids + "\n" + src[m.end():]
    else:
        src = src[:m.end(1)] + f'    """\n    Recette : {ids}\n    """\n' + src[m.end(1):]
    p.write_text(src, encoding="utf-8")
    print(f"OK {tname} -> {ids}")

# Nettoyage : les codes de commodité R1-R5 cèdent la place aux IDs déclarés
p = TESTS / "test_phase8_confrontation.py"
src = p.read_text(encoding="utf-8")
for r, c in {"R1": "CON_1", "R2": "CON_1", "R3": "CON_2", "R4": "CON_1", "R5": "CON_2"}.items():
    src = src.replace(f"{r} :", f"{c} :")
p.write_text(src, encoding="utf-8")
print("Codes R1-R5 remplacés par CON_1/CON_2")
