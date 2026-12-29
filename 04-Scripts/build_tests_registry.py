#!/usr/bin/env python3
# Couvre EXG-FWK-P1-GOU_5 (SSOT), EXG-FWK-P1-GOU_8 (domaines),
# EXG-FWK-P1-GOU_35 (giron unique) et EXG-FWK-P11-REF_1 (D-6).
"""Registre des tests (9bis) : miroir preuve du registre des exigences.
Génère registry_tests.json : chaque test exécuté avec ses ancres Recette, marqueurs,
domaine (FILE_DOMAIN_MAPPING conftest). Garde-fous (doctrine §1.9 + CARTE 9bis) :
- ancre vers EXG absente du registre (fantôme) → échec
- test citant une exigence sans ID complet (non conforme) → échec
- test sans aucune ancre (nu) → échec
- EXG recette=auto sans aucun test l'ancrant → avertissement (dette de couverture)
Généré : NE JAMAIS éditer le .json produit."""
import argparse
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = ROOT / "03-Application" / "Test"
REG_EXG = ROOT / "01-Principes_Spécifications" / "registry_exigences.json"
CONFTEST = ROOT / "03-Application" / "conftest.py"

ID_RE = re.compile(r"EXG-(FWK|MET|TEC)-P[0-9]+-[A-Z0-9]+(?:[-_][A-Z0-9]+)*")
EXG_VAGUE = re.compile(r"EXG-[A-Za-z0-9_]+")


def file_domain_mapping():
    """Extrait FILE_DOMAIN_MAPPING du conftest sans l'exécuter."""
    if not CONFTEST.exists():
        return {}
    tree = ast.parse(CONFTEST.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name) and t.id == "FILE_DOMAIN_MAPPING":
                    try:
                        return ast.literal_eval(node.value)
                    except (ValueError, SyntaxError):
                        return {}
    return {}


def markers_of(node):
    """Marqueurs pytest : @pytest.mark.integration → 'integration'."""
    marks = []
    for dec in node.decorator_list:
        d = dec
        while isinstance(d, ast.Call):
            d = d.func
        if isinstance(d, ast.Attribute) and d.attr:
            marks.append(d.attr)
    return marks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", default="auto")
    ap.add_argument("--output",
                    default=str(ROOT / "01-Principes_Spécifications" / "registry_tests.json"))
    args = ap.parse_args()

    exg_reg = json.loads(REG_EXG.read_text(encoding="utf-8"))
    exigs = exg_reg.get("exigences") or exg_reg
    registre = {}
    for e in exigs:
        eid = e.get("id") or e.get("uid")
        if eid:
            registre[eid] = e
    if not registre:
        sys.exit("ERREUR : registre des exigences introuvable ou vide (builder d'abord).")

    mapping = file_domain_mapping()
    tests, fantomes, non_conf, nus = [], [], [], []
    exg_tests = {}

    for f in sorted(TESTS_DIR.rglob("test_*.py")):
        if "legacy" in f.parts:
            continue
        tree = ast.parse(f.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if not isinstance(node, ast.FunctionDef) or not node.name.startswith("test"):
                continue
            doc = ast.get_docstring(node) or ""
            refs = [m.group(0) for m in ID_RE.finditer(doc)]
            recettes = sorted(set(r for r in refs if r in registre))
            for r in refs:
                if r not in registre:
                    fantomes.append(f"{f.name}::{node.name} -> {r}")
            if not refs and (EXG_VAGUE.search(doc) or "Recette" in doc):
                motif = EXG_VAGUE.search(doc)
                non_conf.append(f"{f.name}::{node.name} -> "
                                f"{motif.group(0) if motif else 'Recette sans EXG'}")
            if not refs:
                nus.append(f"{f.name}::{node.name}")
            for r in recettes:
                exg_tests.setdefault(r, []).append(f"{f.name}::{node.name}")
            tests.append({
                "id": f"{f.name}::{node.name}",
                "fichier": f.name,
                "test": node.name,
                "domaine": mapping.get(f.name, "TEC"),
                "marqueurs": markers_of(node),
                "recettes": recettes,
                "docstring": doc.splitlines()[0][:120] if doc else None,
            })

    # Garde-fou couverture : EXG recette=auto sans aucun test l'ancrant
    sans_test = sorted(eid for eid, e in registre.items()
                       if e.get("recette") == "auto" and eid not in exg_tests)

    data = {
        "version": args.version,
        "registre_exigences_ref": exg_reg.get("version"),
        "stats": {
            "tests": len(tests),
            "ancres": sum(len(set(v)) for v in exg_tests.values()),
            "exg_ancrees": len(exg_tests),
            "exg_registre": len(registre),
            "exg_sans_test_recette_auto": len(sans_test),
        },
        "exg_vers_tests": {k: sorted(set(v)) for k, v in sorted(exg_tests.items())},
        "exg_sans_test_recette_auto": sans_test,
        "tests": sorted(tests, key=lambda t: t["id"]),
    }
    Path(args.output).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                                 encoding="utf-8")

    print(f"Registre des tests écrit : {args.output}")
    print(f"  tests collectés        : {len(tests)}")
    print(f"  EXG ancrées            : {len(exg_tests)} / {len(registre)} au registre")
    print(f"  ancres (test,EXG)      : {sum(len(set(v)) for v in exg_tests.values())}")
    if sans_test:
        print(f"⚠️  EXG recette=auto sans test ({len(sans_test)}) : {', '.join(sans_test)}")
    for label, lot in [("❌ fantômes", sorted(set(fantomes))),
                       ("❌ non conformes", sorted(set(non_conf))),
                       ("❌ nus", sorted(set(nus)))]:
        if lot:
            print(f"{label} ({len(lot)}) :")
            for x in lot:
                print(f"    {x}")
    if fantomes or non_conf or nus:
        sys.exit(1)


if __name__ == "__main__":
    main()
