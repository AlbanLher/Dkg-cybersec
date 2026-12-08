# R1 — Quand régénérer, qui, et les deux barrières (hook local + CI)

## 1. Bloc « Atelier 01.1 §7 » (à ajouter aux règles)

> **R1 — Déclencheurs de régénération des registres (acté 2026-12-03).**
> Le registre des exigences est régénéré **à chaque commit qui touche** : (a) une spec `SPC-*` ou une note `type: spec` (frontmatter ou corps d'une exigence), (b) `arbitrages.json`, (c) le builder lui-même. Le registre des tests est régénéré à chaque commit qui touche un fichier de test (docstring `Recette :` ou marqueurs).
> **Par qui** : l'auteur du commit, dans le même geste que sa modification. **Le registre voyage dans le même commit que ce qui l'a déclenché** — jamais de « je régénérerai au prochain ».
> **Deux barrières** : le hook `pre-commit` local empêche de *créer* un commit dont les sources et le registre divergent (aide, contournable) ; la CI GitHub Actions interdit d'en *pousser* un (loi, incontournable). Un registre non fidèle à ses sources ne peut plus atteindre `main`.


## 2. Bloc « README_METHODE » (à ajouter après « Règles associées » du §2)

### Les deux barrières de cohérence des registres

| Barrière | Quand | Contournable | Rôle |
| :--- | :--- | :--- | :--- |
| Hook `pre-commit` (local) | avant la création du commit | oui (`--no-verify`) | aide : arrêter le défaut avant qu'il existe |
| Job CI « fidélité registre » (distant) | après le push | non | loi : `main` ne peut pas recevoir un registre divergent de ses sources |

Le hook exécute le dry-run du builder contre le registre posé : si `NOUVELLES`, `DISPARUES` ou `CHAMPS MODIFIES` > 0, ou si pytest échoue, le commit est refusé avec message explicite. La CI rejoue le même dry-run en garde finale : un rapport non vierge fait échouer le pipeline, exactement comme le plancher NonReg protège les tests.

## 3. Script de vérification local : `scripts/verifie_avant_commit.sh`

```bash
#!/usr/bin/env bash
# verifie_avant_commit.sh — barrière locale : registre fidèle à ses sources + tests verts.
# Usage : ./scripts/verifie_avant_commit.sh   (appelé par le hook pre-commit)
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

REG="01-Principes_Spécifications/registry_exigences.json"

echo "== 1/2 Fidélité du registre (dry-run builder) =="
RAPPORT=$(python3 scripts/build_registry.py --version verif \
  --compare "$REG" 2>&1) || { echo "$RAPPORT"; echo "❌ Builder en échec : commit refusé."; exit 1; }

echo "$RAPPORT"
if echo "$RAPPORT" | grep -qE 'NOUVELLES depuis specs \([1-9]|DISPARUES du registre \([1-9]|CHAMPS MODIFIES \([1-9]|⚠️'; then
  echo "❌ Registre non fidèle à ses sources (nouvelles/disparues/modifiées/warnings) : régénérer avant commit."
  echo "   Geste : python3 scripts/build_registry.py --version <vX.Y> --output $REG  (après relecture du dry-run)."
  exit 1
fi

echo "== 2/2 Plancher NonReg =="
python3 -m pytest -q 2>&1 | tail -1
python3 -m pytest -q 2>&1 | grep -qE '[0-9]+ passed' || { echo "❌ pytest rouge : commit refusé."; exit 1; }

echo "✅ Sources, registre et tests cohérents."
```

```bash
# Installation du hook (une fois, non versionné) :
chmod +x scripts/verifie_avant_commit.sh
ln -sf ../../scripts/verifie_avant_commit.sh .git/hooks/pre-commit
```

> Note : `--version verif` ne produit que le dry-run (pas de `--output`), donc le hook ne modifie jamais rien — il ne fait que refuser.

## 4. Job CI : fidélité du registre (garde finale, non contournable)

À ajouter dans `.github/workflows/ci.yml`, en complément du job tests existant :

```yaml
  fidélite-registre:
    name: Fidélité registre exigences (dry-run vierge)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Dry-run builder vs registre commité
        run: |
          python3 scripts/build_registry.py --version verif \
            --compare 01-Principes_Spécifications/registry_exigences.json > rapport.txt || exit 1
          cat rapport.txt
          # Le rapport doit être vierge : aucune EXG nouvelle, disparue ou modifiée, zéro warning.
          ! grep -qE 'NOUVELLES depuis specs \([1-9]|DISPARUES du registre \([1-9]|CHAMPS MODIFIES \([1-9]|⚠️' rapport.txt
      - name: YAML sain (aucune tabulation dans un frontmatter)
        run: |
          # Repli : même si le Linter local a été contourné, la CI rejette les tabs YAML.
          python3 - <<'EOF'
          import sys, glob
          fautes = []
          for p in glob.glob("01-Principes_Spécifications/**/*.md", recursive=True):
              t = open(p, encoding="utf-8").read().split("---", 2)
              if len(t) >= 3 and "\t" in t[1]:
                  fautes.append(p)
          if fautes:
              sys.exit(f"❌ Tabulation dans le frontmatter : {fautes}")
          print("✅ Frontmatter sains.")
          EOF
```

Plus tard, quand `registry_tests.json` existera (9bis), le job s'étend : même dry-run pour le registre des tests, déclenché par `paths` sur les fichiers de test.

## 5. Flux complet qui en résulte

```text
Édition spec (Obsidian + Linter anti-tab)
   ↓
git commit → hook pre-commit : dry-run vierge + pytest vert, sinon refus (aide)
   ↓
git push → CI : plancher NonReg 141 + dry-run registre vierge + YAML sain (loi)
   ↓
merge main → registre toujours fidèle à ses sources, vérifié deux fois
```

Le point clé : **le dry-run du builder devient l'unique juge**, aux deux barrières. Aucune heuristique nouvelle à maintenir : la même commande, exécutée localement avant le commit et distant après le push.