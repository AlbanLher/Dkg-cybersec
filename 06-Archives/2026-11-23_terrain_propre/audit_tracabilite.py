"""Audit de traçabilité Phase 8 : spec ↔ code ↔ tests (C6).
Croise les UID EXG-* déclarés dans les specs P8, annotés dans le code,
et référencés dans les tests. Sortie : écarts par catégorie."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
APP = ROOT / "03-Application"
SPEC = ROOT / "01-Principes_Spécifications"   # ajuste si ton chemin diffère


UID = re.compile(r"EXG-FWK-P8-[A-Z]+_\d+|EXG-MET-P8-[A-Z]+_\d+")

def uids_in(path, pattern):
    out = set()
    for f in path.rglob(pattern):
        try:
            out |= set(UID.findall(f.read_text(encoding="utf-8", errors="ignore")))
        except Exception:
            pass
    return out

spec_uids = set()
for f in SPEC.rglob("SPC-FWK-P8_*.md"):
    spec_uids |= set(UID.findall(f.read_text(encoding="utf-8", errors="ignore")))

code_uids = uids_in(APP, "*.py")
test_uids = uids_in(APP / "Test", "test_phase8_*.py")

print(f"Spec P8 : {len(spec_uids)} UID | Code : {len(code_uids)} | Tests P8 : {len(test_uids)}\n")

print("1. Exigences SANS test (à exiger → NonReg) :")
for u in sorted(spec_uids - test_uids):
    print("  ⚠️", u)
print("2. Tests ORPHELINS (UID absent de la spec) :")
for u in sorted(test_uids - spec_uids):
    print("  ⚠️", u)
print("3. UID annotés en CODE mais absents de la spec :")
for u in sorted((code_uids - spec_uids) - test_uids):
    print("  ·", u, "(info — code vivant sans exigence déclarée)")
print("4. Exigences sans annotation code (info — implémentation peut être ailleurs) :")
for u in sorted(spec_uids - code_uids):
    print("  ·", u)
