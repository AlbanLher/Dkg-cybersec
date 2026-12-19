# CADRAGE — BQ6 : pass d'atteignabilité (REQ_1), session V4-P10-BQ6

> Contrat `[CONTEXT: DEV]`. S'appuie sur BQ4 (TBox exposition, `FilteringRule` R1-SMBv1-WAN posée) et BQ5 (métrique, commits `9e4f13f`/`a406243`).
> Sémantique figée (BQ4, OPT-1) : une `FilteringRule` **existante** BLOQUE le service ciblé depuis `inZone` dans `direction` — close-world, déterministe, SPARQL pur.
> Critère REQ_1 (spec rév. 3) : « Pass SPARQL lecture seule : existence d'un chemin (zone × règle de filtrage × service exposé) vers le composant vulnérable — booléen déterministe, langue-neutre, exploitable en what-if sans aucune écriture graphe. »
> Formule canonique du carnet (Brique 2) : `exploitabilité(finding, contexte) = atteignable ? × (sévérité × facteurs de contrôle)`.

## ⚖️ Arbitrages à trancher (HITL)

### A1 — Domicile du pass : module dédié `reachability.py`
- **Recommandé** : nouveau moteur `03-Application/core/reachability.py` (MOTEUR, lecture pure) avec :
  - `atteignable(g, svc, zone, direction) -> bool` : `NOT EXISTS { ?r dkg:filters ?svc ; dkg:inZone ?zone ; dkg:direction ?direction }` — booléen déterministe ;
  - `chemin_expose(g, zone, direction) -> list` : la chaîne complète `actif × service × composant × vulnérabilité` lisible en SPARQL (le « chemin » du critère REQ_1) ;
  - **responsabilité unique** : l'atteignabilité ne partage pas le module de la métrique ; la couche composite (ci-dessous) fait le pont en important `exploitability` (core → core, autorisé ; jamais core → phases).
- Alternative écartée : tout replier dans `exploitability.py` — deux EXG distinctes (MET_1, REQ_1), deux modules ; le registre des modules trace plus fin.

### A2 — Le composite contextuel entre dans BQ6
- **Recommandé** : oui — `exploitabilite_contextuelle(g, svc, zone, direction) -> float` dans `reachability.py` : `exploitabilite(g, svc).score` si atteignable, **0.0** sinon. C'est exactement la formule canonique du carnet (« atteignable ? × … »), et BQ6 est l'endroit naturel pour la recetter : le terrain le raconte tout seul (SMBv1 WAN bloqué → 0.0 ; SMBv1 LAN ouvert → 0.81).
- Alternative : ne livrer que le booléen et repousser le composite — mais la formule est déjà canonique au carnet, la recetter maintenant évite une EXG orpheline de test.

## 🎯 D-cards de recette (DEV BQ6, découpage proposé)

- **D1 — booléen déterministe** : `atteignable(SVC-SMBv1-so2, WAN, entrant) == False` (R1 bloque) ; `atteignable(SVC-SMBv1-so2, LAN, entrant) == True` (aucune règle → voie ouverte, matière what-if) ; zone sans service → `False` observable, jamais de silence.
- **D2 — chemin zone×règle×service×composant** : `chemin_expose(g, WAN, entrant)` retourne l'unique chaîne `R1-SMBv1-WAN → SVC-SMBv1-so2 → Comp-Win7-so2 → Local-CVE-2017-0144` ; lisible en SPARQL pur (jamais regex).
- **D3 — composite contextuel** : `exploitabilite_contextuelle(SVC, WAN, entrant) == 0.0` (bloqué) ; `exploitabilite_contextuelle(SVC, LAN, entrant) == approx(0.81)` (0.81 × 1.0, la métrique BQ5 sur voie ouverte).
- **D4 — what-if & lecture pure** : pose en mémoire d'une règle `R2-SMBv1-LAN` (inZone LAN, direction entrant) → `atteignable(SVC, LAN, entrant) == False` et composite LAN → 0.0 ; aucun fichier écrit (A3 toujours en vigueur) ; budget mesuré `[RATIO-P10-BQ6]`.

## 📄 Amendement de spec (SPC-FWK-P10-Exposition_01.md, rév. 3 → rév. 4)

Amender **uniquement** le bloc `EXG-FWK-P10-REQ_1` : recette explicite + précision du composite. Texte proposé :

> `EXG-FWK-P10-REQ_1` — *critère* : « Le DKG fournit un pass SPARQL lecture seule d'atteignabilité : `atteignable(service, zone, direction)` est un booléen déterministe (une `FilteringRule` existante filtrant le service depuis `inZone` dans `direction` bloque la voie) ; le chemin `zone × règle × service exposé × composant × vulnérabilité` est lisible en SPARQL pur ; le composite contextuel `exploitabilite_contextuelle = atteignable ? × (sévérité × facteurs de contrôle)` (formule canonique) vaut 0.0 sur voie bloquée. Aucune écriture graphe ; exploitable en what-if par recompute en mémoire. » — *recette* : `test_phase10_reachability.py` (D1–D4, session V4-P10-BQ6-Seq2).

Conséquence registre : **CHAMPS MODIFIES (2-3)** attendu (critère, recette, test) au dry-run → publication **v2.33** (125 EXG).

## ▶️ Séquence (V CLORES)

1. **CADRAGE-SPEC (Seq1)** : arbitrer A1/A2, amendement spec rév. 4, dry-run (attendu 0/0/2-3) puis publication v2.33, commit borné `V4-P10-BQ6-Seq1 (CADRAGE)…`.
2. **DEV BQ6 (Seq2)** : `core/reachability.py`, `test_phase10_reachability.py` (D1-D4, ancrage `test_exg_req1_*`), mapping conftest `"test_phase10_reachability.py": "TEC"` **à poser au même geste que le commit** (leçon BQ5 : git add sur conftest non modifié = no-op silencieux — vérifier par `git diff --cached` avant commit), plancher attendu **158**, ancrage **74/125**, « auto sans test » **36**.

> Après BQ6, restent sur P10 : LKG_1, LKG_2 (chaîne de formalisation AA2), LLM_1M (moulage bornée), consolidation (renommages CTI, bug builder l.103), chantier 5S (fin P10 / avant cadrage P11).