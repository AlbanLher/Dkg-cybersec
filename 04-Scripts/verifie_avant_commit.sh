#!/usr/bin/env bash
# verifie_avant_commit.sh — barrière locale : registre fidèle à ses sources + tests verts.
# Usage : ./04-Scripts/verifie_avant_commit.sh   (appelé par le hook pre-commit)
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

REG="01-Principes_Spécifications/registry_exigences.json"

echo "== 1/2 Fidélité du registre (dry-run builder) =="
RAPPORT=$(python3 04-Scripts/build_registry.py --version verif \
  --compare "$REG" 2>&1) || { echo "$RAPPORT"; echo "❌ Builder en échec : commit refusé."; exit 1; }

echo "$RAPPORT"
if echo "$RAPPORT" | grep -qE 'NOUVELLES depuis specs \([1-9]|DISPARUES du registre \([1-9]|CHAMPS MODIFIES \([1-9]|⚠️'; then
  echo "❌ Registre non fidèle à ses sources (nouvelles/disparues/modifiées/warnings) : régénérer avant commit."
  echo "   Geste : python3 04-Scripts/build_registry.py --version <vX.Y> --output $REG  (après relecture du dry-run)."
  exit 1
fi

echo "== 2/2 Plancher NonReg =="
python3 -m pytest -q 2>&1 | tail -1
python3 -m pytest -q 2>&1 | grep -qE '[0-9]+ passed' || { echo "❌ pytest rouge : commit refusé."; exit 1; }

echo "✅ Sources, registre et tests cohérents."

echo "== 3/3 Génération des vues (doctrine 15) =="
python3 04-Scripts/build_all.py || { echo "❌ Génération des vues échouée : commit refusé."; exit 1; }
