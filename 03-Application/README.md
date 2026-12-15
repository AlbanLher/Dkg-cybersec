
**Application · l'implémentation**
> Carte locale (EXG-FWK-P1-GOU_26) : rôle, inventaire, renvois — le local renvoie au global, jamais l'inverse.
## Pourquoi ce répertoire
C'est le terrain du code : les phases s'y rejouent, les moteurs s'y capitalisent, l'application s'y assemble. 
Tout y est ancré sur `config.py`, le **Single Source of Truth** — incarnation du Seiton (ranger) et du Seiketsu (standardiser) : un seul fichier détient chemins,URIs et namespaces ; la structure évolue, on change une constante, pas vingt scripts.

## Ce qu'il contient
- `config.py` — SSOT des chemins, namespaces, seuils (Pydantic V2) —   tout script s'y ancre, jamais dans une chaîne en dur ;
- `core/` — moteurs et agents capitalisés, docstring d'en-tête au canon 8 natures (le registre `registry_modules` en est la vue générée) ;
- `phases/PhaseX/` — le rejeu des phases : amont du rejeu, jamais copié dans core (l'`import` fait le pont, core n'importe jamais phases) ;
- `api/` — les routes (contrats TLP:GREEN de la gateway) ;
- `Test/` — le giron unique des tests, `test_phase<N>_<suite>.py`,   ancrés `Recette : EXG-…` ;
- `main.py`, `static/`, `models/cache/` — entrée applicative, front, caches.

## Les règles locales

- **SSOT strict** :   Tout chemin ou namespace vient de `config.py` ; ancrage file-relatif (`Path(__file__).resolve()…`), jamais CWD-relatif ;
- **Loi de séparation brique/application** : un script de rejeu vit dans  `phases/`, un moteur partagé dans `core/` — jamais de copie ;
- **Filtre d'attention** : toute session d'assistance part du réel — `config.py`, les registres, la vue des recettes curl — jamais d'une   spécification théorique seule (amorce : CARTE §4 ; contrat :   VUE_EXIGENCES_LLM) ;
- **CI** : le hook pre-commit (`04-Scripts/build_all.py`, idempotent) régénère les vues et refuse un commit divergent ; l'action `ci.yml` rejoue la fidélité en garde finale.

## Renvois
- CARTE_DOCUMENTS §1 et §3 
- README_METHODE (doctrine, cycle, pipeline) · 
- TUTO_DEV-BRIQUE 
- TUTO_INTEGRATION · 
- `vue_recette_backend.md` (recettes curl des briques PASSED).