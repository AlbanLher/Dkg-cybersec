```
# PATCH — Intégration du scan réel du poste (3e terrain « Poste réel »)
# =============================================================================
# Principe : les seeds foyer/hote restent SIMULÉS (rejouables) ; le scan réel
# vit dans .private/ (TLP:RED, hors Git, jamais purgé par le reset).
# CONFRONTATION_1, le Gardien TBox et le HITL s'appliquent à l'identique.
# =============================================================================

# --- 1. core/config.py — ajouter près des chemins .private/ existants --------
#
# # Scan réel du poste (v-real — TLP:RED, .private/)
# SECURE_INPUT_HOST_SCAN_PATH = DIR_PRIVATE_RED / "input_host_scan.json"
# SECURE_ABOX_HOST_SCAN_PATH = DIR_PRIVATE_RED / "DKG_ABox_HostScan.ttl"

# --- 2. Fichiers à déposer (les agents vivent dans core/, cf. layout) ---------
#   core/local_host_scanner.py          (v2 — scan non intrusif → JSON)
#   core/local_host_abox_agent.py       (nouveau — JSON → ABox TTL TBox §29.1)
#   api/routes_phase8.py                (mode 'scan' + POST /scan HITL)
# Le routeur essaie core.* puis agents.* puis la racine — les trois layouts
# fonctionnent, mais core/ est le canonique du démonstrateur.

# --- 3. mcp_server.py — exposer le tool MCP -----------------------------------
# Dans list_tools() ajouter :
#     {"name": "scan_local_host",
#      "description": "Scan non intrusif du poste (TLP:RED, HITL) + ABox .private/"},
# Dans call_tool() ajouter :
#     elif tool_name == "scan_local_host":
#         from api.routes_phase8 import scan_local_host   # ou core.routes_phase8
#         return scan_local_host()
# Dans get_inventory/get_audit : étendre l'enum avec "scan".
#
# (le front appelle directement POST /api/phase8/scan — le tool MCP est
#  l'équivalent programmatique pour les clients MCP)

# --- 4. Front — bouton « Scanner mon poste » (index/app) ----------------------
# À côté du sélecteur de terrain :
#     <button id="btn-scan-host">Scanner mon poste</button>
# JS :
#     btn.onclick = async () => {
#         const r = await fetch("/api/phase8/scan", {method: "POST"});
#         setDidactic((await r.json()).message);
#     };
# Sélecteur de terrain : ajouter l'option « Poste réel (scan) » qui envoie
# mode="scan" à l'audit (et aux vues ABox/superposition).
# ⚠️ Pas d'auto-scan au chargement : le scan est un ACTE HITL (journalisé).

# --- 5. GARDE ANTI-RÉGRESSION (recette) ---------------------------------------
# R1. POST /scan → status SUCCESS, N actifs / M composants ; audit trail
#     contient une ligne [ts] SCAN_APPROVE user_click='scan'.
# R2. Audit mode='scan' sans CTI coché → 0 vulnérabilité (inventaire pur),
#     ABox = données réelles du poste (votre hostname/IP visibles = preuve).
# R3. Cocher NVD → confrontation sur les VRAIES versions : findings possibles
#     (ex. apache2 détecté) ou 0 finding — les deux sont pédagogiquement
#     corrects (matching réel, non truqué).
# R4. Reset → le scan EST TOUJOURS LÀ (.private/ non purgé) ; buffer CTI vidé.
# R5. .private/ absent de git status (vérifier .gitignore).
```

