---
cssclasses: doc-projet
TLP: CLEAR
---


***`01-Principes_Spécifications/vue_recette_backend.md` (curatée, à remplir ensemble)***

**Vue curatée** (2026-12-14) : 
maintenue à la main au passage de chaque brique PASSED — TUTO_RECETTE_BACKEND. 
Candidate EXG P10 : génération par builder (OpenAPI mcp_server + recettes des specs) ; alors « générée, ne > jamais éditer » et posée au hook.

# Recette backend — curl par brique PASSED

| Brique (module) | Endpoint   | curl                                     | Attendu                                                                        |
| --------------- | ---------- | ---------------------------------------- | ------------------------------------------------------------------------------ |
| soc_engine (P8) | GET phase8 | `curl -s http://127.0.0.1:<port>/phase8` | rapport d'audit orchestré, réponse < 30 s (borne observable, EXG-TEC-P8-SOC_1) |
| (à compléter)   |            |                                          |                                                                                |

Ligne d'ouverture de chaque vague : une fonction exposée sans ligne curl n'est pas recettée.

(La première ligne est réelle — route GET phase8, recettée en observable.
Les suivantes se remplissent au premier passage ensemble : dis-moi quelles briques tu veux montrer en premier, je remplis depuis les specs.)

