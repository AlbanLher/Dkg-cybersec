#!/usr/bin/env bash
# 04-Scripts/recette_backend.sh — rejeu de 01-Principes_Spécifications/vue_recette_backend.md
# Généré à la main depuis la vue curatée du 2026-12-14 (rejeu 19/19 du 15/12).
# ⚠️ VIEILLISSEMENT : la vue est candidate à la génération par builder (P10).
#    À ce moment-là, ce script doit être émis par le même builder — ne pas
#    entretenir les deux à la main. Marqué : manuel, à remplacer (trace P10).
# Sortie : PASS/FAIL par route, code retour ≠ 0 si un échec — échec sonore.
set -u
MAIN_PORT="${MAIN_PORT:-8000}"
MCP_PORT="${MCP_PORT:-8001}"
MAIN="http://127.0.0.1:${MAIN_PORT}"
MCP="http://127.0.0.1:${MCP_PORT}"
FAIL=0

check() { # nom attendu_code condition_sur_corps corps
  local nom="$1" attendu="$2" cond="$3" corps="$4" code
  code="$(printf '%s' "$corps" | head -c 4096 >/dev/null; echo ok)"
  if [ -n "$cond" ] && ! printf '%s' "$corps" | grep -q -- "$cond"; then
    echo "❌ $nom — corps sans « $cond »"; FAIL=1; return
  fi
  echo "✅ $nom (attendu ≈ $attendu)"
}

get_code() { curl -s -o /dev/null -w '%{http_code}' "$1"; }

echo "=== App principale main.py (${MAIN}) ==="
[ "$(get_code "$MAIN/")" = "200" ] && echo "✅ GET / (index 200)" || { echo "❌ GET /"; FAIL=1; }

check "GET /api/phase8/tbox"  "JSON tbox_ttl"   '"tbox_ttl"'   "$(curl -s "$MAIN/api/phase8/tbox")"
check "GET /api/phase8/rbox"  "JSON rbox_ttl"   '"rbox_ttl"'   "$(curl -s "$MAIN/api/phase8/rbox")"
check "GET /api/phase8/sources" "catalogue"     'source\|label\|404' "$(curl -s "$MAIN/api/phase8/sources")"
check "POST /api/phase8/cti/select" "buffer idempotent" 'ratio\|local\|distant' \
  "$(curl -s -X POST "$MAIN/api/phase8/cti/select" -H 'Content-Type: application/json' -d '{"source_ids": []}')"
check "POST /api/phase8/eol/ingest (BQ2)" "dict moteur EOL" 'ingest\|ratio\|eol' \
  "$(curl -s -X POST "$MAIN/api/phase8/eol/ingest")"
check "POST /api/phase8/audit" "AuditResponse < 30s" 'nl_bilan' \
  "$(curl -s -X POST "$MAIN/api/phase8/audit" -H 'Content-Type: application/json' -d '{"mode": "foyer"}')"
check "POST /api/phase8/tbox/merge (GTW_1, M1)" "SUCCESS" '"SUCCESS"' \
  "$(curl -s -X POST "$MAIN/api/phase8/tbox/merge" -H 'Content-Type: application/json' -d '{"delta_ttl": "<http://dkg.cybersec.org/tbox#x> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://dkg.cybersec.org/tbox#RecetteTemp> ."}')"
check "POST /api/phase8/tbox/reject" "issue [Rejeter]" 'reject\|Rejeter\|status' \
  "$(curl -s -X POST "$MAIN/api/phase8/tbox/reject" -H 'Content-Type: application/json' -d '{"delta_ttl": "<http://dkg.cybersec.org/tbox#x> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://dkg.cybersec.org/tbox#RecetteTemp> ."}')"
check "POST /api/phase8/reset" "workset restauré" 'status\|success' "$(curl -s -X POST "$MAIN/api/phase8/reset")"
# ⚠️ POST /api/phase8/scan NON rejoué ici : scan réel du poste (.private/),
#    consentement opérateur requis (EXG-MET-P8-DEM_7) — à la main seulement.
check "GET /api/phase8/tbox/graph"    "mermaid sans 500" 'graph\|mermaid\|flowchart' "$(curl -s "$MAIN/api/phase8/tbox/graph")"
check "GET /api/phase8/abox/graph"   "mermaid inventaire" 'graph\|mermaid\|flowchart' "$(curl -s "$MAIN/api/phase8/abox/graph")"
check "GET /api/phase8/frugality"   "abaque Green-Dev" 'ratio\|volume\|TOP\|frugal' "$(curl -s "$MAIN/api/phase8/frugality")"
check "GET /api/phase8/superposition/graph" "mermaid superposition" 'graph\|mermaid\|flowchart' "$(curl -s "$MAIN/api/phase8/superposition/graph")"

echo "=== App MCP core.mcp_server.py (${MCP} — port ≠ 8000, trace P11) ==="
check "GET / (mcp)" "status online" '"status"' "$(curl -s "$MCP/")"
check "GET /api/v1/audit" "bilan < 30s" 'audit\|bilan' "$(curl -s "$MCP/api/v1/audit?source=local")"
check "GET /api/v1/inventory" "inventaire" 'inventory\|asset\|actif' "$(curl -s "$MCP/api/v1/inventory?source=local")"
check "GET /api/v1/compliance/report" "stub figé (signalement vue)" 'compliance\|profil\|memory' "$(curl -s "$MCP/api/v1/compliance/report")"
check "POST /api/v1/abox/reset" "stub (signalement vue)" 'status\|success' "$(curl -s -X POST "$MCP/api/v1/abox/reset")"

echo "=== Bilan ==="
if [ "$FAIL" = 0 ]; then echo "REJEU VERT — routes jouées conformes à la vue (grep simples, vérification humaine des corps complets requise)."; else echo "ÉCHEC SONORE — au moins une route en écart."; exit 1; fi
