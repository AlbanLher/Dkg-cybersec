# Geste de clôture P9 — mode d'emploi (un geste unique, arbitré)

## Fichiers à poser (remplacement complet, jamais de fragments)

1. `00-Projet/ROADMAP.md` ← ROADMAP.md livré (P9 → 🟢 PASSED, Mermaid, lignes briques)
2. `03-Application/core/config.py` ← config.py livré (docstring d'en-tête seule retouchée)
3. `00-Projet/phases/Phase9/Phase_Content.md` ← Phase9_content.md livré (historique + § 7 Synthèse de Clôture)
4. `00-Projet/SCENARIO.md` ← SCENARIO.md livré (condensation § Vague en cours, acte d'intégration)
5. Zone Master : `02-Donnees/Master_Transversal/TLP_CLEAR_CTI_External/DKG_EOL_Source.ttl` — **déjà à l'état accepté** (6 records, 54 triplets) suite au rejeu témoin : ne rien restaurer, c'est le delta arbitré.

## Témoin idempotence FRG_1 (recommandé avant le commit, preuve in vivo)

```bash
cp 02-Donnees/Master_Transversal/TLP_CLEAR_CTI_External/DKG_EOL_Source.ttl /tmp/apres1.ttl
curl -s -X POST http://127.0.0.1:8000/api/phase8/eol/ingest \
  -H 'Content-Type: application/json' -d '{"source": "eol_source"}'
diff /tmp/apres1.ttl 02-Donnees/Master_Transversal/TLP_CLEAR_CTI_External/DKG_EOL_Source.ttl \
  && echo "DELTA NUL — FRG_1 idempotence confirmée in vivo"
```
Attendu : delta NUL (54/54 stables, +0 ajout). Si non nul : ne pas commiter, me joindre la sortie.

## Commit unique (fichiers nommés, jamais `git add -A`)

```bash
git add 00-Projet/ROADMAP.md 00-Projet/SCENARIO.md \
        00-Projet/phases/Phase9/Phase_Content.md \
        03-Application/core/config.py \
        02-Donnees/Master_Transversal/TLP_CLEAR_CTI_External/DKG_EOL_Source.ttl
# Capitalisation méthodologique (mêmes domiciles que les originaux) :
git add 00-Projet/Tutos/TUTO_GENERIQUE-Pense_Bete_Commandes.md \
        00-Projet/AssistanceLLM/Prompts/PROMPT_STEP_RETRO_5S.md \
        00-Projet/VUE_EXIGENCES_LLM.md
git commit -m "Clôture P9 (V4-P9, RETRO_5S) : phase PASSED - plancher 146 passed, registre v2.30"
git push
```
*(Chemins des 3 fichiers de capitalisation à ajuster aux domiciles réels dans le coffre : le pense-bête selon l'arbitrage de domiciliation encore ouvert, le prompt dans `AssistanceLLM/Prompts/`, la vue à son domicile actuel.)*

Attendu au hook : dry-run registre **0/0/0** contre v2.30, **146 passed**, vues régénérées.
(Anomalie connue réaffichée `EXG-CONF_1 introuvable` : dette consignée, attendue.)

## Ce que le message de commit ne dit pas (et qui fait foi au § 7 du Phase_Content)

- Acte INTEGRATION PASS acté 17/12 : audit so2 → « Windows 7 » étoffé (eol_date 2020-01-14) → recommend (degrade, tpl_durcissement, run null, HITL) ;
- Rejeu témoin zone Master : delta accepté par arbitrage (+record SMBv1, volume EOL 6 records), idempotence FRG_1 confirmée ;
- FRG_1 soldé par témoignage NonReg ; fenêtre BQ3 close (commit b6d0d7e) ;
- Dettes re-portées avec fenêtres : B2, conftest (6 fichiers), EXG-CONF_1, résidus « Brique C2 » (fenêtre BQ2), renommage routes_phase8 (candidat P11), tutos (sort non arbitré), bind dkg-eol (Lot D), mcp_server (P11).

## Après le geste

P9 est close : la Vague 4 continue avec le cadrage P10 (modélisation d'exposition). À ouvrir au cadrage P10 : les deux questions ouvertes du § 5 du Phase_Content (statut des liens implicites ; le modèle comme source de connaissance métier cyber), la vérification de cohérence du lexique « modélisation d'exposition » dans spec P10 / REVUE_ARCHI / TRACE, et l'héritage de la frontière § 3.7.
