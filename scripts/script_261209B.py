#!/usr/bin/env python3
"""one-shot : remplace les code_exigence cités en §3 par les IDs complets, puis purge le champ."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
for f in sorted((ROOT / "01-Principes_Spécifications").rglob("SPC-*.md")):
    txt = f.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    if not m: continue
    fm, body = m.group(1), txt[m.end():]
    # table code -> id depuis le fm
    mapping, cur = {}, None
    for l in fm.splitlines():
        i = re.match(r"\s*-\s*id:\s*(\S+)", l)
        c = re.match(r"\s*code_exigence:\s*(\S+)", l)
        if i: cur = i.group(1)
        elif c and cur: mapping[c.group(1)] = cur
    n = 0
    for code, uid in mapping.items():
        body, k = re.subn(re.escape(code), uid, body)
        n += k
    if not mapping:
        continue
    fm2 = "\n".join(l for l in fm.splitlines() if not re.match(r"\s*code_exigence:", l))
    f.write_text(f"---\n{fm2}\n---\n" + body, encoding="utf-8")
    print(f"OK {f.name} : {n} citations réécrites, {len(mapping)} codes retirés du fm")
