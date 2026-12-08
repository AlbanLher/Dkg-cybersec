# Vue « Ancrages de recette » — colis interim avant le registre des tests (9bis)

## 1. Script `scripts/build_vue_ancrages.py` (v2, parsing AST — remplace le tir naïf)

> **Pourquoi v2** : le premier tir (lignes `"""`) comptait les fermetures de docstrings et tous les docstrings descriptifs comme orphelins (183 « orphelins »), et laissait passer `mi_1` comme « conforme ». La v2 parse l'AST : seuls les docstrings de fonctions `test_*` sont classés, et la classification suit la doctrine §1.9 :
> - **ANCRE** : ID complet présent ✅
> - **NON CONFORME** : cite une exigence (`Recette`, ou `EXG-…` sous forme quelconque) sans ID complet → échec du script (le `mi_1` sera détecté ici)
> - **ORPHELIN** : `Recette` sans aucune référence EXG → avertissement en interim (vocation à trancher au 9bis)
> - **Descriptif** : sans vocation d'ancrage → ignoré

```python
#!/usr/bin/env python3
"""Génère la vue des ancrages tests<->EXG (Source: tests, Angle: couverture, Zoom: toutes les EXG).
Vue générée : NE JAMAIS éditer le .md produit. Fait foi pour l'Atelier 01.1 jusqu'au registre des tests (9bis)."""
import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = ROOT / "03-Application" / "Test"
OUT = ROOT / "01-Principes_Spécifications" / "vue_ancrages_tests.md"

ID_RE = re.compile(r"EXG-(FWK|MET|TEC)-P[0-9]+-[A-Za-z0-9_]+")
EXG_VAGUE = re.compile(r"EXG-[A-Za-z0-9_]+")


def main():
    ancre, orphelins, invalides = {}, [], []

    for f in sorted(TESTS_DIR.rglob("test_*.py")):
        if "legacy" in f.parts:
            continue
        tree = ast.parse(f.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if not isinstance(node, ast.FunctionDef) or not node.name.startswith("test"):
                continue
            doc = ast.get_docstring(node)
            if not doc:
                continue  # pas de docstring : vocation a trancher au 9bis
            refs = [m.group(0) for m in ID_RE.finditer(doc)]
            if refs:
                for x in refs:
                    ancre.setdefault(x, []).append(f"{f.name}::{node.name}")
            elif EXG_VAGUE.search(doc) or "Recette" in doc:
                motif = EXG_VAGUE.search(doc)
                label = motif.group(0) if motif else "Recette sans EXG"
                invalides.append(f"{f.name}::{node.name} -> {label} | {doc.splitlines()[0][:60]}")
            # sinon : docstring descriptif, ignore.

    L = [
        "---",
        "type: vue",
        "titre_court: vue_ancrages_tests",
        "source: 03-Application/Test (scan docstrings)",
        "angle: couverture recettes <-> EXG",
        "zoom: toutes les EXG du registre",
        "generated: true",
        "---",
        "",
        "# Ancrages de recette (vue générée)",
        "",
        "> Générée par `scripts/build_vue_ancrages.py`. Ne pas éditer.",
        "",
        "## EXG recetées par au moins un test",
        "",
        "| EXG | Tests |",
        "| :--- | :--- |",
    ]
    for x in sorted(ancre):
        L.append(f"| `{x}` | {', '.join(sorted(set(ancre[x])))} |")
    L += ["", "## Ancres non conformes (violation §1.9)", ""]
    L += [f"- {o}" for o in sorted(set(invalides))] or ["- (aucune) ✅"]
    L += ["", "## Docstrings `Recette` sans aucune EXG rattachée", ""]
    L += [f"- {o}" for o in sorted(set(orphelins))] or ["- (aucun) ✅"]
    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")

    print(f"Vue écrite : {OUT} ({len(ancre)} EXG ancrées, "
          f"{len(set(invalides))} ancres non conformes, {len(set(orphelins))} orphelins)")
    if invalides:
        sys.exit(1)  # ancre cassee : toujours un echec (doctrine §1.9)
    # orphelins : avertissement en interim, a trancher au 9bis


if __name__ == "__main__":
    main()
```

## 1. Script `scripts/build_vue_ancrages.py` (v3 — règle : tout test exécuté ancre au moins une EXG **présente au registre**)

> **Règle (acté 2026-12-07, renforce §1.9)** : tout docstring de fonction `test_*` doit contenir **au moins un ID complet `EXG-…` qui existe dans `registry_exigences.json`**. Le registre des exigences fait foi ; aucun registre de tests n'est nécessaire.
> Classification v3 d'un docstring de `test_*` :
> - **ANCRE** : ID(s) complet(s) **ET présent(s) au registre** ✅
> - **FANTÔME** : ID complet bien formé mais **absent du registre** (ancre vers rien)
> - **NON CONFORME** : cite une exigence sans ID complet (`mi_1`, `EXG-…` malformé, code nu) ou `Recette` sans EXG
> - **NU** : aucune référence d'exigence du tout → violation de la règle (« au moins une »)

```python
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

ID_RE = re.compile(r"EXG-(FWK|MET|TEC)-P[0-9]+-[A-Za-z0-9_]+")
EXG_VAGUE = re.compile(r"EXG-[A-Za-z0-9_]+")
BARE_CODE_RE = re.compile(r"^[a-z][a-z0-9_]*_[0-9]+ *: ")  # "mi_1 : ..." = ancre abrégée suspecte


def main():
    registre = {e.get("id") or e.get("uid") for e in json.loads(REG.read_text(encoding="utf-8"))} \
        if REG.exists() else set()
    if not registre:
        sys.exit("ERREUR : registre des exigences introuvable ou vide (faire tourner le builder d'abord).")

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
        "source: 03-Application/Test (docstrings) × registry_exigences.json",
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
        sys.exit(1)  # regle stricte : au moins une EXG du registre par test, ID complet


if __name__ == "__main__":
    main()
```

> **Attendez-vous à un premier rapport bruyant** : 141 tests, dont beaucoup de docstrings purement descriptifs. La v3 les classe tous en « nus ». C'est **volontaire** : la règle que tu poses rend la dette visible en bloc, et la vue est l'outil de triage. Le rattrapage se fait fichier par fichier (une EXG souvent couvre plusieurs tests d'une même suite — ex. `EXG-TEC-P07-MI_1` pour toute la famille `test_exg_mi1_*`). Le dosage strict (échec du hook) peut être retardé d'un cran si le volume surprise : garder `sys.exit(1)` seulement pour fantômes + non conformes, et tolérer les nus en avertissement le temps du rattrapage — c'est un choix à acter explicitement, pas un défaut.

## 1.bis (remplacé par la v3 ci-dessus)

```python
#!/usr/bin/env python3
"""Génère la vue des ancrages tests<->EXG (Source: tests, Angle: couverture, Zoom: toutes les EXG).
Vue générée : NE JAMAIS éditer le .md produit. Fait foi pour l'Atelier 01.1 jusqu'au registre des tests (9bis)."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = ROOT / "03-Application" / "Test"
OUT = ROOT / "01-Principes_Spécifications" / "vue_ancrages_tests.md"

# Doctrine CARTE §1.9 : ID complet obligatoire.
ID_RE = re.compile(r"EXG-(FWK|MET|TEC)-P[0-9]+-[A-Za-z0-9_]+")

def test_files():
    return sorted(p for p in TESTS_DIR.rglob("test_*.py") if "legacy" not in p.parts)

def main():
    ancre, orphelins, invalides = {}, [], []
    for f in test_files():
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            s = line.strip()
            if not (s.startswith('"""') or s.startswith("'''")):
                continue
            ids = ID_RE.findall(s) if ID_RE.search(s) else []
            # récupérer les IDs complets (findall ne rend que les groupes) :
            ids = ID_RE.finditer(s)
            full = [m.group(0) for m in ids]
            if full:
                for x in full:
                    ancre.setdefault(x, []).append(f"{f.name}")
            elif re.match(r'^("""|\'\'\')\s*EXG-[a-z_0-9]+', s) or "Recette" in s:
                invalides.append(f"{f.name}:{i} ancre non conforme : {s[:60]}")
            else:
                orphelins.append(f"{f.name}:{i} docstring sans EXG : {s[:60]}")
    # rendu markdown
    L = [
        "---",
        "type: vue",
        "titre_court: vue_ancrages_tests",
        "source: 03-Application/Test (scan docstrings)",
        "angle: couverture recettes <-> EXG",
        "zoom: toutes les EXG du registre",
        "generated: true",
        "---",
        "",
        "# Ancrages de recette (vue générée)",
        "",
        f"> Générée par `scripts/build_vue_ancrages.py`. Ne pas éditer.",
        "",
        "## EXG recetées par au moins un test",
        "",
        "| EXG | Tests |",
        "| :--- | :--- |",
    ]
    for x in sorted(ancre):
        L.append(f"| `{x}` | {', '.join(sorted(set(ancre[x])))} |")
    L += ["", "## Tests ou docstrings sans EXG rattachée (orphelins)", ""]
    L += [f"- {o}" for o in sorted(set(orphelins))] or ["- (aucun) ✅"]
    L += ["", "## Ancres non conformes (violation §1.9)", ""]
    L += [f"- {o}" for o in sorted(set(invalides))] or ["- (aucune) ✅"]
    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"Vue écrite : {OUT} ({len(ancre)} EXG ancrées, "
          f"{len(set(orphelins))} orphelins, {len(set(invalides))} non conformes)")
    # Code retour pour le hook/CI : orphelins ou non-conformes = échec.
    if orphelins or invalides:
        sys.exit(1)

if __name__ == "__main__":
    main()
```

> Note : la détection « orphelin » est volontaire conservative ici (docstring contenant `Recette` ou commençant par EXG incomplet). Un docstring purement descriptif sans `Recette` n'est pas un orphelin — c'est un test sans vocation d'EXG, ou un test à ancrer plus tard. Le vrai registre 9bis affinera la règle ; en interim, la vue liste et l'Atelier juge.

## 2. La vue générée

`01-Principes_Spécifications/vue_ancrages_tests.md` — générée par le script, `type: vue`, `generated: true`. À régénérer à chaque commit touchant les tests (R1) :

```bash
python3 scripts/build_vue_ancrages.py
```

## 3. Ligne à ajouter dans l'Atelier 01.1 (section dashboard/couverture)

```markdown
## Ancrages de recette

![[vue_ancrages_tests]]
```

Transclusion, jamais copie : le dashboard 01.1 montre toujours la vue régénérée, et les tests sans EXG rattachée y apparaissent nominalement (section « orphelins »), avec les ancres non conformes (violations §1.9, comme le `mi_1` repéré le 2026-12-07).

## 4. Intégration au hook (interim CI)

Ajouter dans `scripts/verifie_avant_commit.sh` avant le pytest :

```bash
echo "== 1bis/2 Vue ancrages tests (orphelins interdits) =="
python3 scripts/build_vue_ancrages.py || { echo "❌ Ancrages orphelins/non conformes : commit refusé (doctrine §1.9)."; exit 1; }
```

Option douce en interim : laisser passer les orphelins (seulement avertissement) mais refuser les **non conformes** (code de sortie distinct à prévoir dans le script si tu préfères ce dosage).

## 5. Ligne CARTE §3 à ajouter

| # | Titre | Localisation | Rôle étanche | Source canonique | Statut |
| :--: | :--- | :--- | :--- | :--- | :--- |
| 19 | Vue ancrages de recette | `01-Principes_Spécifications/vue_ancrages_tests.md` | Vue générée : couverture tests↔EXG, orphelins et ancres non conformes | 03-Application/Test (docstrings) | 🟢 Actif (vue générée, interim avant 9bis) |