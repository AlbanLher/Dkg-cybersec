#!/usr/bin/env python3
"""Normalisation casse des IDs EXG (acté 2026-12-08) : code en MAJUSCULES.
Usage : python3 scripts/normalise_casse_exg.py [--dry-run]"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "__pycache__", "06-Archives", ".obsidian", "models"}
SKIP_FILES = {"registry_exigences.json", "registry_tests.json"}  # générés : régénérer, pas sed-er
ID_RE = re.compile(r"(EXG-(?:FWK|MET|TEC)-P[0-9]+-)([A-Za-z0-9][A-Za-z0-9_-]*)")

DRY = "--dry-run" in sys.argv
changed = []
for ext in ("*.md", "*.py", "*.json", "*.sh", "*.ttl"):
    for p in ROOT.rglob(ext):
        if any(part in SKIP_DIRS for part in p.parts) or p.name in SKIP_FILES:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, PermissionError):
            continue
        new, n = ID_RE.subn(lambda m: m.group(1) + m.group(2).upper(), text)
        if n:
            if not DRY:
                p.write_text(new, encoding="utf-8")
            changed.append(f"{n:3d} × {p.relative_to(ROOT)}")
print(f"{len(changed)} fichiers ({'aperçu' if DRY else 'modifiés'}) :")
for c in sorted(changed):
    print("  ", c)
