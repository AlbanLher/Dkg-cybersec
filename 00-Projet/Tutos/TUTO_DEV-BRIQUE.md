---
cssclasses: doc-projet
TLP: CLEAR
---
Étape 3/6 : **Développer une brique backend seule (TDD)** · Précédent : [[TUTO_REVUE_ARCHI]] · Suivant : [[TUTO_INTEGRATION]]  
**Jumeau assistant** : [[PROMPT_STEP_DEV_DATA]] · **Doctrine** : [README_METHODE > 1. Le Cycle en V](app://obsidian.md/README_METHODE#1.%20Le%20Cycle%20en%20V)

---

**Attendu** : 
- la brique dans `03-Application/core/` : module au docstring canon 
  (nature parmi MOTEUR/AGENT/VUE/GATEWAY/INTAKE/SIMULATOR/ORCHESTRATEUR/SSOT + EXG tracées), 
- fonctions recettées, 
- test d'abord (docstring `Recette : EXG-…`),
- chemins et seuils via `config.py` (SSOT). 
- Recette : pytest vert sur la brique,
- plancher NonReg au vert, 
- registre modules cohérent (aucun ⚠️).

**Développeur  _Humain_ (le sens)** : 
- nommer (fonction, module, variable : le nom porte la nature), 
- écrire le test avant le code, 
- décider des seuils et conventions,
- garder la brique seule — aucun front, aucune route : l'exposition vient à l'étape Intégration.

**Machine (automatique)** : 
- au commit, 
- hook complet — fidélité registre, 
- plancher NonReg, 
- vues posées dont `registry_modules.md` (tes docstrings y vivent : corrige la source, jamais la vue).

**CLI (force de frappe)** : 
- refactorings, docstrings en masse, 
- grep des fossiles de vocabulaire, 
- dry-run de recette. Jamais de commit sans ton accord.

**Jumeau** : 
- `AssistanceLLM/Prompts/PROMPT_STEP_DEV_DATA.md`.

