#!/usr/bin/env python3
"""
build_registry.py — Generation du registre canonique des exigences.

Pipeline Spec-Driven (arbitre architecture 2026-11-28) :
  specs (frontmatter exigences:)  +  arbitrages.json  ->  registry_exigences.json

- Les SPC-*.md sont la declaration humaine (source).
- arbitrages.json porte les decisions actees (divergences spec <-> registre) :
  abrogations, requalifications, renommages, conservations.
- Le registre genere est l'index machine qui fait foi, versionne a chaque pose.

Usage :
  python3 04-Scripts/build_registry.py --version 2.9 [--dry-run] \
      [--specs-dir 01-Principes_Spécifications] \
      [--arbitrations arbitrages.json] \
      [--compare 01-Principes_Spécifications/registry_exigences.json] \
      [--output 01-Principes_Spécifications/registry_exigences.json]

En --dry-run : ecrit dans /tmp/registry_dryrun.json et affiche le rapport,
aucun fichier du repo n est modifie. En --compare : diff qualifie contre le
registre courant (EXG nouvelles / disparues / champ modifie).
"""

import argparse
import re
import difflib
import json
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("ERREUR : module pyyaml requis (conda install pyyaml).")

EXG_KEYS = ("id", "uid")
# Toute note d un dossier de specs dont le frontmatter declare type: spec est
# collectee (SPC-*.md ET les notes structurantes, ex : 01.2 Architecture).
# Les notes sans type: spec ne sont JAMAIS collectees (01.1, README, ...).
def is_spec(path: Path, fm) -> bool:
    return (fm.get("type") == "spec") or path.name.startswith("SPC-")


def parse_spec(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    parts = text.split("---")
    if len(parts) >= 3 and "\t" in parts[1]:
        sys.exit(f"FRONTMATTER INVALIDE (tabulation detectee) : {path.name}. Remplacer les tabulations d'indentation par des espaces (incident P10, 2026-12-03).")
    """Extrait le frontmatter YAML d une spec SPC-*.md."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    try:
        return yaml.safe_load(text[3:end]) or {}
    except yaml.YAMLError as e:
        print(f"  ⚠️ YAML INVALIDE dans {path.name} (spec ignoree — "
              f"quoter les valeurs contenant un deux-points) : {e}")
        return None


def collect_exigences(specs_dir: Path) -> list:
    """Recolte toutes les exigences declares en spec, avec leur spec source."""
    items, seen, invalides = [], {}, []
    for spec_path in sorted(specs_dir.rglob("*.md")):
        if not spec_path.read_text(encoding="utf-8").startswith("---"):
            continue                     # pas de frontmatter : pas une spec
        fm = parse_spec(spec_path)
        if fm is None:
            invalides.append(spec_path.name)
            continue
        if not is_spec(spec_path, fm):
            continue
        for ex in fm.get("exigences") or []:
            uid = None
            for k in EXG_KEYS:
                if ex.get(k):
                    uid = str(ex[k]).strip()   # casse declaree PRESERVEE (convention registre)
                    break
            if not uid:
                continue
            entry = dict(ex)
            entry["id"] = uid
            entry.pop("uid", None)
            if not entry.get("phase") and fm.get("phase_code"):
                entry["phase"] = fm["phase_code"]
            entry["spec_source"] = fm.get("reference") or f"{spec_path.parent.name}/{spec_path.name}"
            entry["_spec"] = f"{spec_path.parent.name}/{spec_path.name}"
            # garde-fou : la phase encodee dans l ID fait foi
            m_ph = re.match(r"EXG-(?:MET|TEC|FWK)-P(\d+)-", uid)
            if m_ph and entry.get("phase"):
                id_phase = "P" + str(int(m_ph.group(1)))
                if str(entry["phase"]).strip() != id_phase:
                    print(f"  ⚠️ PHASE DIVERGENTE : {uid} dit {id_phase} mais declare "
                          f"{entry['phase']} ({spec_path.name}) — l ID fait foi, corriger la spec.")
            key = uid.upper()
            if key in seen:
                prev = seen[key]
                if _diff_fields(prev, entry):
                    print(f"  ⚠️ DOUBLON {uid} : {_spec2} vs {entry['_spec']}")
            seen[key] = entry
            items.append(entry)
    if invalides:
        print(f"  ⚠️ {len(invalides)} spec(s) au YAML invalide ignoree(s) : "
              f"{', '.join(invalides)}")
        print("     -> leurs exigences ne seront PAS au registre : corriger le frontmatter.")
    return items


def _diff_fields(a: dict, b: dict) -> bool:
    keys = ("critere", "recette", "titre", "phase", "domaine", "core", "test")
    return any(str(a.get(k)) != str(b.get(k)) for k in keys)


def apply_arbitrations(exigences: list, arbitrations: list,
                       current_entries: dict = None) -> tuple:
    """Applique les decisions et compte les operations machine traitees."""
    current_entries = current_entries or {}
    stats = {"applied": 0, "not_applied": []}
    removed_uids = {
        str(a.get("uid", "")).strip().upper()
        for a in arbitrations
        if a.get("decision") in {"abrogee", "absorbee"}
    }

    def active_entry(uid_key):
        return next(
            (e for e in exigences if e["id"].upper() == uid_key),
            None,
        )

    for arb in arbitrations:
        uid_key = str(arb.get("uid", "")).strip().upper()
        decision = arb.get("decision")
        entry = active_entry(uid_key) if uid_key else None
        uid = entry["id"] if entry else uid_key

        if decision in {"abrogee", "absorbee"}:
            existed = bool(entry)
            exigences = [
                e for e in exigences if e["id"].upper() != uid_key
            ]
            if existed:
                stats["applied"] += 1
            else:
                stats["not_applied"].append(
                    f"{uid_key} : {decision} sans EXG cible"
                )
            if decision == "absorbee":
                targets = arb.get("absorbee_par") or []
                print(f"  ♻️  ABSORBEE  : {uid} -> {', '.join(targets) or 'cibles à préciser'}")
            else:
                print(f"  ⚖️  ABROGEE   : {uid} ({arb.get('date', '?')})")
            continue

        if decision == "conservee":
            if entry is None and uid_key in current_entries:
                exigences.append(dict(current_entries[uid_key]))
                stats["applied"] += 1
                print(f"  📌 CONSERVEE  : {uid}: entree REINSEREE")
            else:
                stats["not_applied"].append(
                    f"{uid_key} : conservation sans réinsertion"
                )
                print(f"  📌 CONSERVEE  : {uid}: aucune réinsertion")
            continue

        champ = arb.get("champ")
        if champ and entry is not None:
            old = entry.get(champ)
            entry[champ] = arb.get("valeur_registre")
            stats["applied"] += 1
            print(f"  ✏️  OVERRIDE   : {uid}.{champ} : {old!r} -> {arb.get('valeur_registre')!r}")
        elif champ and uid_key in removed_uids:
            stats["not_applied"].append(
                f"{uid_key}.{champ} : override historique après retrait"
            )
            print(f"  ℹ️  OVERRIDE HISTORIQUE IGNORÉ : {uid_key}.{champ} (EXG retirée)")
        elif champ:
            stats["not_applied"].append(f"{uid_key}.{champ} : EXG absente")
            print(f"  ⚠️ OVERRIDE sur EXG absente des specs : {uid}: a arbitrer")
        else:
            label = uid_key or str(arb.get("objet", "entrée documentaire"))
            stats["not_applied"].append(
                f"{label} : entrée documentaire ou non reconnue"
            )

    print(
        f"  COMPTEUR : {stats['applied']} opérations appliquées / "
        f"{len(arbitrations)} entrées déclarées"
    )
    print(
        f"  ℹ️  {len(stats['not_applied'])} entrées non appliquées, "
        "historiques ou documentaires"
    )
    return exigences, stats


def compare_to_current(new: list, current_path: Path,
                       arbitrations: list, metadata: dict) -> None:
    """Diff qualifie des EXG et des metadonnees d arbitrage."""
    current = json.loads(current_path.read_text(encoding="utf-8"))
    cur_ids = {e["id"]: e for e in current.get("exigences", [])}
    new_by_id = {e["id"]: e for e in new}
    new_ids = set(new_by_id)
    added = sorted(new_ids - set(cur_ids))
    removed = sorted(set(cur_ids) - new_ids)

    print(f"\n== RAPPORT vs registre courant ({current_path.name}, "
          f"v{current.get('version', '?')}, {len(cur_ids)} EXG) ==")
    print(f"  NOUVELLES depuis specs ({len(added)}) : {', '.join(added) or 'aucune'}")
    print(f"  DISPARUES du registre ({len(removed)}) : {', '.join(removed) or 'aucune'}")

    changed = []
    for uid in sorted(new_ids & set(cur_ids)):
        for key in ("titre", "critere", "recette", "phase", "domaine", "core", "test"):
            if str(cur_ids[uid].get(key)) != str(new_by_id[uid].get(key)):
                changed.append(f"{uid}.{key}")
    print(f"  CHAMPS MODIFIES ({len(changed)}) : {', '.join(changed) or 'aucun'}")

    arbitrated_removals = {
        str(a.get("uid", "")).strip().upper()
        for a in arbitrations
        if a.get("decision") in {"abrogee", "absorbee"}
    }
    missing_arbitration = sorted(
        uid for uid in set(cur_ids) - new_ids
        if uid.upper() not in arbitrated_removals
    )
    if missing_arbitration:
        print("  ⚠️ Les DISPARUES doivent etre declarees 'conservee', "
              "'abrogee' ou 'absorbee' dans arbitrages.json : "
              + ", ".join(missing_arbitration))

    for key in ("arbitrations_declared", "arbitrations_applied"):
        old_value = current.get(key)
        new_value = metadata.get(key)
        if old_value != new_value:
            print(f"  MÉTADONNÉE {key} : {old_value!r} -> {new_value!r}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Generation du registre canonique des exigences")
    ap.add_argument("--version", required=True, help="version cible du registre, ex 2.9")
    ap.add_argument("--specs-dir", default="01-Principes_Spécifications")
    ap.add_argument("--arbitrations", default="01-Principes_Spécifications/arbitrages.json")
    ap.add_argument("--compare", default=None,
                    help="registre courant pour le rapport de diff (dry-run recommande)")
    ap.add_argument("--output", default=None,
                    help="fichier de sortie (defaut : dry-run, aucun fichier modifie)")
    args = ap.parse_args()

    specs_dir = Path(args.specs_dir)
    arb_path = Path(args.arbitrations)
    arbitrations = json.loads(arb_path.read_text(encoding="utf-8")) if arb_path.exists() else []
    if not arb_path.exists():
        print(f"⚠️ Aucun fichier arbitrages.json ({args.arbitrations}) : generation brute des specs.")

    print("== COLLECTE specs ==")
    exigences = collect_exigences(specs_dir)
    print(f"  {len(exigences)} EXG declarees en spec.")

    current_entries = {}
    compare_path = Path(args.compare) if args.compare else None
    if compare_path and compare_path.exists():
        current_entries = {e["id"].upper(): e for e in
                           json.loads(compare_path.read_text(encoding="utf-8")).get("exigences", [])}

    print("\n== APPLICATION DES ARBITRAGES ==")
    exigences, arb_stats = apply_arbitrations(exigences, arbitrations, current_entries)

    # tri stable pour des diffs lisibles
    exigences.sort(key=lambda e: e["id"].upper())
    for e in exigences:
        e.pop("_spec", None)

    registry = {
        "version": args.version,
        "generated": "build_registry.py",
        "arbitrations_declared": len(arbitrations),
        "arbitrations_applied": arb_stats["applied"],
        "exigences": exigences,
    }

    if args.compare and Path(args.compare).exists():
        compare_to_current(exigences, Path(args.compare), arbitrations, registry)

    out = Path(args.output) if args.output else Path("/tmp/registry_dryrun.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\n== SORTIE : {out} ({len(exigences)} EXG, version {args.version}) ==")
    if not args.output:
        print("Mode dry-run : aucun fichier du repo modifie.")


if __name__ == "__main__":
    main()
