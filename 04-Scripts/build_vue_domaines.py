#!/usr/bin/env python3
"""build_vue_domaines.py : vue par domaine (didactique) depuis les registres. Générée, ne jamais éditer."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "01-Principes_Spécifications"
reg = json.load(open(SPEC / "registry_exigences.json"))
tests = json.load(open(SPEC / "registry_tests.json"))
exigs = reg.get("exigences") or reg
exg_tests = tests.get("exg_vers_tests", {})

par_dom = {}
for e in exigs:
    eid = e.get("id") or e.get("uid")
    par_dom.setdefault(e.get("domaine", "?"), []).append((eid, e, eid in exg_tests))

L = ["---", "type: vue", "titre_court: vue_domaines", "source: registres", "generated: true", "---",
     "", "# Vue par domaine (générée)", "", "> `04-Scripts/build_vue_domaines.py`. Ne pas éditer.", "",
     "| Domaine | EXG | Ancrées | Dette (auto sans test) | Phases |", "| :--- | :--: | :--: | :--: | :--- |"]
mm = ["```mermaid", "flowchart LR"]
for dom in sorted(par_dom):
    rows = par_dom[dom]
    n = len(rows); anc = sum(1 for _,_,a in rows if a)
    dette = sum(1 for _,e,a in rows if not a and e.get("recette") == "auto")
    phases = sorted({str(e.get("phase")) for _,e,_ in rows})
    nom = next((e.get("domaine_nom") for _,e,_ in rows if e.get("domaine_nom")), dom)
    L.append(f"| **{nom}** | {n} | {anc} | {dette} | {', '.join('P'+p for p in phases)} |")
    mm.append(f'  D{dom}["{nom}<br/>{n} EXG · {anc} ancrées"]')
    for _,e,a in rows:
        if not a and e.get("recette") == "auto":
            mm.append(f'  D{dom} --> X{e["id"].replace("-","_")}')
mm.append("```")
L += ["", "## Carte didactique : domaines → dettes de recette", ""] + mm + [""]
(SPEC / "vue_domaines.md").write_text("\n".join(L), encoding="utf-8")
print("Vue écrite :", SPEC / "vue_domaines.md")
