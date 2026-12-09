#!/usr/bin/env python3
"""build_tables_specs.py : régénère les tables §4 depuis le fm (canon unique, doctrine 15).
En place, entre marqueurs GENERATED. Fail-safe : ne touche rien si le fm est illisible."""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPECS = [ROOT / "01-Principes_Spécifications"]
MARK_A = "<!-- GENERATED:TABLE_EXG ne pas éditer -->"
MARK_B = "<!-- /GENERATED:TABLE_EXG -->"
HEAD_RE = re.compile(r"^#{2,3}\s.*Matri[xc]", re.M)

def parse_fm(fm):
    ex, cur = [], None
    for l in fm.splitlines():
        m = re.match(r"\s*-\s*id:\s*(\S+)", l)
        if m:
            cur = {"id": m.group(1)}; ex.append(cur); continue
        if cur is None: continue
        m = re.match(r"\s*(domaine|titre|critere|test|recette|core):\s*(.*)", l)
        if m: cur[m.group(1)] = m.group(2).strip().strip('"\'')
    return ex

def table(ex):
    L = ["| EXG | Domaine | Core | Titre | Critère | Test | Recette |",
         "| :--- | :--: | :--: | :--- | :--- | :--- | :--: |"]
    for e in ex:
        L.append(f"| `{e['id']}` | {e.get('domaine','')} | {'✅' if str(e.get('core')).lower()=='true' else ''} "
                 f"| {e.get('titre','')} | {e.get('critere','')} | {e.get('test','')} | {e.get('recette','')} |")
    return "\n".join(L)

changed, skipped = 0, []
for d in SPECS:
    for f in sorted(d.rglob("SPC-*.md")):
        txt = f.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
        if not m: skipped.append(f.name); continue
        ex = parse_fm(m.group(1))
        if not ex: skipped.append(f.name); continue
        bloc = f"{MARK_A}\n{table(ex)}\n{MARK_B}"
        if MARK_A in txt:  # régénération
            txt = re.sub(re.escape(MARK_A) + r".*?" + re.escape(MARK_B), lambda _: bloc, txt, flags=re.S)
        else:              # migration : remplacer la table existante sous le titre §4
            h = HEAD_RE.search(txt)
            if not h: skipped.append(f.name); continue
            after = txt[h.end():]
            tm = re.search(r"\n(\|[^\n]+\n)+", after)
            if tm:
                txt = txt[:h.end()] + after[:tm.start()] + "\n" + bloc + after[tm.end():]
            else:          # pas de table : insérer après le titre
                txt = txt[:h.end()] + "\n" + bloc + txt[h.end():]
        f.write_text(txt, encoding="utf-8")
        print(f"OK {f.name} ({len(ex)} EXG)")
        changed += 1

print(f"\n{changed} specs régénérées ; {len(skipped)} ignorées : {skipped}")
sys.exit(1 if skipped else 0)
