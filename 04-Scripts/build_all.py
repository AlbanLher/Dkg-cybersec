#!/usr/bin/env python3
"""Point d'entrée unique des générations (doctrine 15).
Lancé par le hook pre-commit et à l'ouverture de session. Idempotent."""
import subprocess
import sys
from pathlib import Path

S = Path(__file__).resolve().parent
BUILDERS = ["build_tables_specs.py", "build_vue_ancrages.py",
            "build_tests_registry.py", "build_vue_domaines.py","build_modules_registry.py"]

for b in BUILDERS:
    print(f"== {b} ==")
    r = subprocess.run([sys.executable, str(S / b)])
    if r.returncode != 0:
        sys.exit(f"❌ {b} a échoué — génération interrompue, vérifier avant commit.")
print("✅ Toutes les vues générées sont à jour.")

