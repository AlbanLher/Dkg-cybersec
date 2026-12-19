# CONSOLIDATION P10 — programme de session (19/12)

> Contrat : session de gouvernance technique (arbitrages, rangement, dette) — pas de nouvelle brique.
> Ordre par risque croissant : les gestes mécaniques d'abord (réversibles, immédiats), les arbitrages ensuite (traces définitives au registre), les chantiers de fond last.

## G0 — Quick wins (un commit, ~5 min, zéro arbitrage)

1. **Conftest** : suppression de la clé dupliquée `test_phase10_reachability.py` (fin de dictionnaire) ;
2. **`lint_ttl.py`** : `git mv 03-Application/Test/lint_ttl.py 04-Scripts/lint_ttl.py` (loi des répertoires : un utilitaire vit avec les outils de rejeu) ;
3. **Rangement livrables P10** : add des 3 `.md` non suivis (`cadrage-P10-bq6`, `dev-P10-BQ5`, `dev-p10-bq6`) + des 2 suppressions (`cadrage-P10-bq5`, `dev-p10-brique-1`) dans `00-Projet/phases/Phase10/` ;
4. **Leçons rdflib au carnet** : coller le bloc §8 du canvas des principes (7 leçons datées).

```bash
git add 03-Application/conftest.py
git add 04-Scripts/lint_ttl.py            # après le git mv
git add 00-Projet/phases/Phase10/
git diff --cached --stat                   # conftest + lint_ttl (D+A) + 5 md
git commit -m "CONSOLIDATION-P10-G0 : rangement — clé conftest dupliquée supprimée, lint_ttl.py rapatrié en 04-Scripts, livrables P10 rangés, leçons rdflib tracées"
git push
```

> Hook : plancher **158**, ancrage **74**, idempotence. Le `git mv` ne casse rien : `lint_ttl.py` n'était ni collecté ni mappé.

## G1 — Dossier `SPC-FWK-P10-EOL.md` : arbitrages + spec rév. 2 (le dossier complet est prêt)

Trois EXG `recette: prevue` à trancher, à inscrire dans le mécanisme d'arbitrage du builder (date + motif), avec la spec passée en rév. 2 (refs v2.5→v2.34, plancher 130→158) :

| EXG | Proposition (motif) | Statut proposé |
|---|---|---|
| **FOND_1** (record SMBv1 dans le fonds EOL) | **CONSERVÉE** — nourrit directement le terme EOL=0.7 de la convention de sévérité BQ5 (le terrain so2 est `supportStatus "unknown"` tant que l'enrichissement n'a pas lieu) ; recette à planifier avec la vague LKG | conserve, recette prévue |
| **ABL_1** (imbrication composant→actif via agent local) | **À ARBITRER** — BQ4 a posé le formel (`exposes`, `providedBy`, `runsOn` en TBox exposition) ; le reste du périmètre (l'agent `agent_local_host_abox`, module sans EXG tracée) est-il encore une exigence P10, absorbé par BQ4 avec mention, ou reporté ? | options : absorbée par BQ4 / conservée restreinte / reportée |
| **EOL_4** (adaptateur front) | **REPORTÉE à P11/INTÉGRATION** (style COM_1 : le besoin est réel mais hors phase brique — loi de séparation : pas de route, pas d'IHM ; le contrat findings BQ2 est figé et l'attendra) — plutôt qu'abrogée (style HAB_3), car le besoin n'est pas fantôme, seulement hors périmètre | portée, aucune implémentation |

Conséquences attendues au dry-run : champs modifiés (statut/recette des 3 EXG selon le mécanisme du builder) → publication **v2.34**.

## G2 — Bug `build_registry.py` (l.103, `_spec2`)

À diagnostiquer sur pièces : **joindre `04-Scripts/build_registry.py`**. Le symptôme date de plusieurs sessions (une variable `_spec2` résiduelle suspecte autour de la ligne 103). Fix + NonReg 158 + un test si le bug est silencieux (règle : un bug de builder ne se répare jamais sans garde).

## G3 — Renommages CTI (fenêtre consolidation P10)

À exécuter sur pièces : **joindre la liste des renommages** (ou le carnet/la section qui la porte). Contraintes connues du protocole :
- tout renommage = rejeu des données + NonReg **avant** consolidation ;
- tout renommage de fichier de test touche le conftest **dans le même geste** (leçon n°7 du carnet, fraîchement acquise) ;
- registres et vues régénérés, jamais édités à la main.

## G4 — Chantier 5S (arbitré : fin P10 / avant cadrage P11)

Le plan était prêt à la revue d'archi : **joindre le texte 5S** (ou indiquer où il vit — carnet, ARCHITECTURE, ou un `.md` du dépôt). On l'exécutera après G1-G3, la table étant alors propre.

## Clôture de session

- Table d'état des dettes mise à jour (carvel P10 → carnet) : quoi reste, quoi remboursé, avec commits ;
- Si tout passe : P10 n'a plus que LKG_1, LKG_2, LLM_1M en attente de briques, et le cadrage P11 peut s'ouvrir sur un sol propre.