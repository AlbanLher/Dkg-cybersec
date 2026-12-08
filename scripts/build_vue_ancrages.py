#!/usr/bin/env python3
"""Vue des ancrages tests<->EXG. Règle : tout test execute ancre AU MOINS une EXG
presente dans registry_exigences.json (le registre fait foi, pas de registre de tests requis).
Vue generee : NE JAMAIS editer le .md produit."""
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = ROOT / "03-Application" / "Test"
OUT = ROOT / "01-Principes_Spécifications" / "vue_ancrages_tests.md"
REG = ROOT / "01-Principes_Spécifications" / "registry_exigences.json"

# ID_RE = re.compile(r"EXG-(FWK|MET|TEC)-P[0-9]+-[A-Za-z0-9_]+")
ID_RE = re.compile(r"EXG-(FWK|MET|TEC)-P[0-9]+-[A-Z0-9][A-Z0-9_-]*")
EXG_VAGUE = re.compile(r"EXG-[A-Za-z0-9_]+")
BARE_CODE_RE = re.compile(r"^[a-z][A-Za-z0-9_]*_[0-9]+ *: ")  # "mi_1 : ..." = ancre abrégée suspecte


def charge_registre():
    """Le registre fait foi : dict de haut niveau, EXG dans data['exigences']."""
    if not REG.exists():
        sys.exit("ERREUR : registre des exigences introuvable (faire tourner le builder d'abord).")
    data = json.loads(REG.read_text(encoding="utf-8"))
    ids = {e["id"] for e in data["exigences"] if isinstance(e, dict) and e.get("id")}
    if not ids:
        sys.exit("ERREUR : aucun ID extrait du registre (structure inattendue).")
    return ids


def main():
    registre = charge_registre()
    ancre, fantomes, invalides, nus = {}, [], [], []

    for f in sorted(TESTS_DIR.rglob("test_*.py")):
        if "legacy" in f.parts:
            continue
        tree = ast.parse(f.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if not isinstance(node, ast.FunctionDef) or not node.name.startswith("test"):
                continue
            src = f"{f.name}::{node.name}"
            doc = ast.get_docstring(node) or ""
            refs = [m.group(0) for m in ID_RE.finditer(doc)]
            if refs:
                for x in refs:
                    if x in registre:
                        ancre.setdefault(x, []).append(src)
                    else:
                        fantomes.append(f"{src} -> {x} (absente du registre)")
            elif EXG_VAGUE.search(doc) or "Recette" in doc or BARE_CODE_RE.match(doc):
                motif = EXG_VAGUE.search(doc)
                label = motif.group(0) if motif else ("Recette sans EXG" if "Recette" in doc else doc.splitlines()[0][:30] + " (code nu)")
                invalides.append(f"{src} -> {label}")
            else:
                nus.append(f"{src} | {(doc.splitlines()[0][:60] if doc else 'PAS DE DOCSTRING')}")

    L = [
        "---", "type: vue", "titre_court: vue_ancrages_tests",
        "source: 03-Application/Test (docstrings) x registry_exigences.json",
        "angle: couverture recettes <-> EXG", "zoom: toutes les EXG du registre",
        "generated: true", "---", "",
        "# Ancrages de recette (vue générée)", "",
        "> Générée par `scripts/build_vue_ancrages.py`. Ne pas éditer.",
        "> Règle : tout test exécuté ancre au moins une EXG présente au registre.", "",
        "## EXG recetées par au moins un test", "",
        "| EXG | Tests |", "| :--- | :--- |",
    ]
    for x in sorted(ancre):
        L.append(f"| `{x}` | {', '.join(sorted(set(ancre[x])))} |")
    for titre, lot in [
        ("Ancres vers des EXG ABSENTES du registre (fantômes)", sorted(set(fantomes))),
        ("Ancres non conformes §1.9 (IDs incomplets ou codes nus)", sorted(set(invalides))),
        ("Tests sans AUCUNE référence d'exigence (nus)", sorted(set(nus))),
    ]:
        L += ["", f"## {titre} ({len(lot)})", ""]
        L += [f"- {o}" for o in lot] or ["- (aucun) ✅"]
    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")

    print(f"Vue écrite : {OUT}")
    print(f"  EXG ancrées        : {len(ancre)}")
    print(f"  ancres fantômes    : {len(set(fantomes))}")
    print(f"  non conformes      : {len(set(invalides))}")
    print(f"  tests nus          : {len(set(nus))}")
    if fantomes or invalides or nus:
        sys.exit(1)  # règle : au moins une EXG du registre par test, ID complet


if __name__ == "__main__":
    main()

