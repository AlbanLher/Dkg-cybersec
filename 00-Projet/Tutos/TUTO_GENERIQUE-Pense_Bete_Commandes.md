# TUTO GÉNÉRIQUE — Pense-bête des commandes de base (trans-étapes)

> Document vivant, non spécifique à une étape. Positionnement : aucune étape du V —
> c'est un outillage transversal. À poser en coffre (TUTO/) ou à fusionner dans
> `TUTO_DEV-BRIQUES`. Les compteurs (plancher de tests, version de registre) sont
> des exemples : la valeur de référence est toujours celle du dernier commit.

## 1. Non-régression (le plancher)

```bash
# Plancher complet — TOUJOURS à la racine du coffre (pytest.ini à la racine fait foi)
python -m pytest -q

# Un seul fichier de recette
python -m pytest -q tests/test_phase9_eol_engine.py     # adapter le chemin

# Filtre par mot-clé (sélection de tests)
python -m pytest -q -k "llm"
python -m pytest -q -k "frg1 or eol"
```

**Doctrine** : le plancher ne descend jamais ; la valeur attendue = celle observée au
dernier commit (ex. 141 passed, 146 après la fenêtre BQ3). Avant tout commit :
NonReg vert. Les avertissements conftest « fichier non mappé FILE_DOMAIN_MAPPING »
sont une dette connue et tracée : non bloquants, à consolider à leur fenêtre.

## 2. Serveurs

```bash
# Démonstrateur (API démo, routes /api/phase8/...)
python main.py                          # → http://127.0.0.1:8000

# Serveur MCP (rejeu : port 8000 y est codé en dur → servir sur 8001)
python -m uvicorn core.mcp_server:app --port 8001
```

## 3. Recettes curl (contrats incarnés — le PASSED est le contrat)

```bash
# Audit sur un terrain (mode = foyer | hote | so2 | scan)
curl -s -X POST http://127.0.0.1:8000/api/phase8/audit \
  -H 'Content-Type: application/json' -d '{"mode": "so2"}'

# Recommandation dégradée (brique BQ3 socle)
curl -s "http://127.0.0.1:8000/api/phase8/recommend?finding=Windows%207"

# Ingestion EOL (régime M2, sas, fonds — jamais le volume Master en exploitation)
curl -s -X POST http://127.0.0.1:8000/api/phase8/eol/ingest

# Passerelle HITL : fusion / rejet d'un delta TBox (régime M1)
curl -s -X POST http://127.0.0.1:8000/api/phase8/tbox/merge \
  -H 'Content-Type: application/json' -d '{"delta_ttl": "..."}'
curl -s -X POST http://127.0.0.1:8000/api/phase8/tbox/reject \
  -H 'Content-Type: application/json' -d '{"delta_ttl": "..."}'

# Autres lectures : /tbox, /rbox, /sources, /frugality?mode=...,
# /tbox/graph, /abox/graph?mode=..., /superposition/graph?mode=...
# Écriture/durables : /reset (retour départ, seeds intacts),
# /scan (HITL journalisé, TLP:RED, .private/ — jamais purgé)
```

**Astuce** : pour lire proprement une sortie JSON, brancher
`| python -c "import json,sys; print(json.dumps(json.load(sys.stdin), indent=2, ensure_ascii=False))"`.

## 4. Git (doctrine des gestes)

```bash
git status                          # état du working tree — toujours AVANT un geste
git diff <fichier>                  # vérifier le diff avant de poser un livrable
git log --oneline -5                # derniers gestes
git add <fichier1> <fichier2>       # JAMAIS git add -A — nommer les fichiers
git commit -m "<le geste en une phrase> (plancher : <N> passed)"
git restore <fichier>               # retour à l'état commité (undo d'un rejeu d'écriture)
```

**Au commit, les hooks jouent** : (1) fidélité du registre en dry-run — si
« 0 nouvelles / 0 disparues / N modifiées » ≠ l'attendu de la fenêtre, S'ARRÊTER ;
(2) plancher NonReg ; (3) régénération des vues et registres
(specs, ancrages, tests, modules, domaines). Une anomalie de hook se lit et se
trace, jamais ne se contourne.

## 5. Greps de contrôle (avant/après tout geste)

```bash
# Avant/après un renommage (doctrine : jamais à chaud, toujours vérifié)
grep -rn "ancien_nom" --include="*.py" --include="*.md" .

# Loi de séparation : fastapi/api/phases bannis dans core/
grep -n "fastapi" 03-Application/core/<module>.py     # attendu : rien
# ⚠️ Leçon P9 (17/12) : la preuve de séparation ne NOMME jamais l'interdit dans une
# docstring (le scanner lit les chaînes) — écrire « aucun import applicatif
# (api/, phases/) », jamais le mot banni (le mot « fastapi » dans une docstring
# déclenchait INC_1 + le test de la brique : le module était innocent, le texte le dénonçait).

# Lexique : « Brique Cx » interdit dans le corpus vivant (BQx sinon)
grep -rn "Brique C" 03-Application/ 01-Principes_Spécifications/

# Où vit une EXG, un terme, un chemin SSOT ?
grep -rn "EXG-FWK-P9-LLM_3" 01-Principes_Spécifications/ 03-Application/
grep -rn "exposesService" 01-Principes_Spécifications/ 02-Donnees/Master_Transversal/
```

## 5.bis. Rejeu témoin d'une zone Master (avant tout commit de zone)

```bash
# 0) Sûreté git : aucun diff non commité attendu sur la zone
git status --porcelain 02-Donnees/Master_Transversal/

# 1) Snapshot AVANT, 2) rejeu PAR LA PORTE D'ENTRÉE CANONIQUE (le générateur de fait)
cp 02-Donnees/Master_Transversal/TLP_CLEAR_Instances_ABox/DKG_EOL_Source.ttl /tmp/avant.ttl
curl -s -X POST http://127.0.0.1:8000/api/phase8/eol/ingest \
  -H 'Content-Type: application/json' -d '{"source": "eol_source"}'

# 3) Diff + témoin idempotence (le rejeu doit se stabiliser)
diff /tmp/avant.ttl 02-Donnees/Master_Transversal/TLP_CLEAR_CTI_External/DKG_EOL_Source.ttl
```

**Lecture du diff (leçon P9, 17/12)** : un delta **non nul n'est pas forcément une
pollution**. Trois cas : (a) bruit attendu (re-ID de BNodes, score flottant) ;
(b) **rajeunissement suspect** = pollution manuelle à auditer, jamais commiter ;
(c) **rattrapage cumulatif attendu** (ex. ingestion par delta idempotente :
+1 record manquant au 1er appel, +0 ensuite, triplets stables). Le cas (c) se
prouve par le comportement documenté en recette ET se croise avec le témoin
observable de la frontière : un vivant en retard sur son témoin (§ 3.7 du
Phase_Content) se révèle au rejeu. Le verdict (accepter/restaurer) tranche chez
l'humain.

## 6. Volumes et fichiers de référence (SSOT `config.py`)

| Volume | Rôle |
|---|---|
| `02-Donnees/Input_Phases/Phase8_Compliance/eol_fonds_recette.ttl` | fonds de recette EOL — les rejeux d'ingestion se font sur lui, jamais sur le volume Master |
| `02-Donnees/Workset_P8/TLP_AMBER_Socle_TBox/hitl_validation_audit.log` | journal du sas HITL (traces merge/reject/REJECT, sha256) |
| `02-Donnees/Workset_P8/TLP_CLEAR_CTI_External/selected_cti_clear_buffer.ttl` | buffer CTI cumulatif (seul /reset le purge) |
| `02-Donnees/Master_Transversal/TLP_CLEAR_CTI_External/DKG_EOL_Source.ttl` | volume EOL de l'ABox Externe (destination M2) |
| `02-Donnees/Input_Phases/Phase9_Briques_Coeur/seed/so2_terrain_v0.ttl` | seed terrain so2 (figé, TLP:RED, doctrine TO_seeds) |

Tout chemin nouveau passe par un `@property` + export dans `config.py`
(EXG-FWK-P1-GOU_5) — jamais une constante brute en code.

## 7. Règles de survie (méthode, pas optionnelles)

1. **Preuve d'abord** : un écart se démontre (sortie, diff, grep) avant toute réparation ; jamais de correction à chaud.
2. **Les verdicts tranchent chez l'humain** : PASSED/écart, arbitrages, amendements — l'assistant propose.
3. **Une session = une étape bornée** ; un commit = un geste (plusieurs fichiers liés peuvent partager un geste s'ils forment un seul changement).
4. **Livraisons = fichiers complets prêts à remplacer**, jamais de fragments/deltas.
5. Positionnement en grammaire `V<vague>-P<phase>-BQ<brique>-Seq<n>` ; M1/M2 = régimes d'écriture, jamais des étapes.
6. Le plancher observé va dans le message de commit ; NonReg vert avant de pousser.
7. **Diff vérifié ligne à ligne avant remise** : toute livraison se compare à l'état
   reçu du coffre avant d'être posée — deux coquilles (URI RDF, déplacement de
   property) ont été évitées ainsi en P9.
## 8. build registery - dry-run

```bash
python 04-Scripts/build_registry.py --version <version_cible> \
  --compare 01-Principes_Spécifications/registry_exigences.json
```


