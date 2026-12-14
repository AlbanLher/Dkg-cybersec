#!/usr/bin/env python3
"""BUILDER — registre des modules de core/ et vue lisible — docstrings d'en-tête (règle nommage 23/11/2026).

Usage :
    python3 04-Scripts/build_modules_registry.py    # pose registre + vue (défaut, usage hook)
    python3 04-Scripts/build_modules_registry.py --dry-run   # contrôle : rapport seul

Scanne 03-Application/core/*.py, lit chaque docstring d'en-tête
(\"\"\"NATURE — rôle — recette/EXG tracés\"\"\"), en extrait :
  - nature  : MOTEUR | AGENT | VUE | GATEWAY | INTAKE | SIMULATOR | ORCHESTRATEUR | (inconnue -> ⚠️)
  - role    : texte libre entre les tirets cadratins
  - exgs    : tous les EXG-… cités dans la docstring (regex canon ^EXG-)
Les EXG citées sont confrontées au registry_exigences.json (--registry) :
inconnues -> ⚠️. Aucune vue n'est éditable à la main (marqueur GENERATED).
"""

from __future__ import annotations
import argparse
import ast
import json
import re
import sys
from pathlib import Path
from datetime import datetime, timezone

GENERATED = "<!-- GENERATED:VUE_MODULES par build_modules_registry.py — ne pas éditer -->"
NATURES = ("MOTEUR", "AGENT", "VUE", "GATEWAY", "INTAKE", "SIMULATOR", "ORCHESTRATEUR", "CONFIG")
EXG_RE = re.compile(r"EXG-[A-Z0-9]+(?:[-_][A-Z0-9]+)*")
NATURE_RE = re.compile(r"^\s*(MOTEUR|AGENT|VUE|GATEWAY|INTAKE|SIMULATOR|ORCHESTRATEUR|CONFIG|SSOT)\b")
ROOT = Path(__file__).resolve().parent.parent          # ancrage file-relatif (doctrine SSOT)
SEPARATORS = ("—", " - ", " – ")


def parse_header(docstring: str | None) -> dict:
    """Extrait nature, rôle et EXG d'une docstring d'en-tête de module."""
    info = {"nature": None, "role": "", "exgs": [], "raw": docstring}
    if not docstring:
        return info
    text = docstring.strip()
    first = text.splitlines()[0] if text else ""
    m = NATURE_RE.match(first)
    if m:
        info["nature"] = m.group(1)
        # rôle = segments après la nature, jusqu'à 2e séparateur ou fin de 1re ligne
        rest = first[m.end():].strip(" —–-")
        for sep in SEPARATORS:
            rest = rest.split(sep)[0]
        info["role"] = rest.strip()
    elif first:
        info["role"] = first[:120]
    info["exgs"] = sorted(set(EXG_RE.findall(text)))
    return info


def scan_core(core_dir: Path) -> tuple[list[dict], list[str]]:
    modules, anomalies = [], []
    if not core_dir.is_dir():
        return modules, [f"répertoire core introuvable : {core_dir}"]
    for path in sorted(core_dir.glob("*.py")):
        if path.name.startswith("_"):
            continue  # __init__ etc. : outillage, pas des modules déclarés
        rel = path.name
        try:
            source = path.read_text(encoding="utf-8")
        except Exception as e:  # noqa: BLE001
            anomalies.append(f"{rel} : illisible ({e})")
            continue
        try:
            tree = ast.parse(source)
        except SyntaxError as e:  # noqa: BLE001
            anomalies.append(f"{rel} : syntaxe invalide ({e})")
            continue
        doc = ast.get_docstring(tree)
        info = parse_header(doc)
        if not doc:
            anomalies.append(f"{rel} : pas de docstring d'en-tête (règle nommage 23/11 — obligatoire)")
        elif not info["nature"]:
            anomalies.append(f"{rel} : nature illisible en tête (attendu MOTEUR|AGENT|VUE|GATEWAY… — {info['role'][:60]})")
        loc = len([l for l in source.splitlines() if l.strip() and not l.strip().startswith("#")])
        modules.append({
            "file": rel,
            "nature": info["nature"] or "?",
            "role": info["role"],
            "exgs": info["exgs"],
            "loc": loc,
            "has_docstring": bool(doc),
        })
    return modules, anomalies


def cross_check(modules: list[dict], registry_path: Path | None) -> list[str]:
    warnings = []
    if not registry_path or not registry_path.is_file():
        return warnings
    known = set()
    try:
        data = json.loads(registry_path.read_text(encoding="utf-8"))
        for exg in data.get("exigences", []):
            if "id" in exg:
                known.add(exg["id"])
    except Exception as e:  # noqa: BLE001
        return [f"registry_exigences illisible ({e}) — contrôle d'existence EXG sauté"]
    for mod in modules:
        for exg in mod["exgs"]:
            if exg not in known:
                warnings.append(f"{mod['file']} : EXG citée introuvable au registre -> {exg}")
    return warnings


def build_vue(modules: list[dict]) -> str:
    lines = [
        GENERATED,
        "# Vue modules — core/ (générée)",
        "",
        "Tableau de correspondance module → nature → rôle → EXG tracées.",
        "Source : docstrings d'en-tête de `03-Application/core/` (règle de nommage).",
        "",
        "| Module | Nature | Rôle | EXG tracées |",
        "|---|---|---|---|",
    ]
    for m in sorted(modules, key=lambda x: (x["nature"], x["file"])):
        exgs = "<br>".join(m["exgs"]) if m["exgs"] else "—"
        lines.append(f"| `{m['file']}` | {m['nature']} | {m['role'] or '—'} | {exgs} |")
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Registre des modules core/ (générateur)")
    ap.add_argument("--core-dir", default="03-Application/core", help="répertoire core à scanner")
    ap.add_argument("--registry", default="01-Principes_Spécifications/registry_exigences.json",
                    help="registry_exigences.json pour le contrôle d'existence des EXG")
    ap.add_argument("--output", default=str(ROOT / "01-Principes_Spécifications" / "registry_modules.json"),
                help="fichier JSON de sortie (défaut : chemin canonique, usage hook)")
    ap.add_argument("--dry-run", action="store_true",
                help="contrôle seul : rapport + anomalies, rien posé")
    # ap.add_argument("--output", default=None, help="fichier JSON de sortie (pose ; sinon dry-run)")
    ap.add_argument("--version", default=None, help="version à inscrire au registre posé")
    ap.add_argument("--strict", action="store_true", help="code retour 1 si anomalies")
    args = ap.parse_args()

    core_dir, registry = Path(args.core_dir), Path(args.registry)
    modules, anomalies = scan_core(core_dir)
    anomalies += cross_check(modules, registry)

    print(f"core/ : {len(modules)} modules scannés dans {core_dir}")
    for m in modules:
        exgs = ", ".join(m["exgs"]) if m["exgs"] else "aucune EXG tracée"
        print(f"  [{m['nature']:>5}] {m['file']:<28} {m['role'][:60]} | {exgs}")
    if anomalies:
        print(f"\n⚠️ {len(anomalies)} anomalie(s) :")
        for a in anomalies:
            print(f"  ⚠️ {a}")
    else:
        print("\nAucun ⚠️ — registre et docstrings cohérents.")

    if not args.dry_run:
        out = Path(args.output)
        if args.version:
            version = args.version
        elif out.exists():
            version = json.loads(out.read_text(encoding="utf-8")).get("version", "v0.1")
        else:
            version = "v0.1"
        payload = {
            "version": version,
            "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "core_dir": str(core_dir),
            "modules": modules,
            "anomalies": anomalies,
        }
        existing = None
        if out.exists():
            try:
                existing = json.loads(out.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                existing = None

        def _sans_horodatage(d):
            return {k: v for k, v in d.items() if k != "generated_utc"}

        if existing is not None and _sans_horodatage(existing) == _sans_horodatage(payload):
            print("\nRegistre inchangé — non reposé (idempotence du hook).")
        else:
            out.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            vue_path = out.with_name(out.stem + ".md")
            vue_path.write_text(build_vue(modules), encoding="utf-8")
            print(f"\nRegistre posé : {out}")
            print(f"Vue écrite    : {vue_path}  (ne jamais éditer : générée)")
    else:
        print("\nDry-run : contrôle seul, rien posé.")

    return 1 if (args.strict and anomalies) else 0


if __name__ == "__main__":
    sys.exit(main())
