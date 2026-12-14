---
cssclasses: doc-projet
TLP: CLEAR
---

Étape 4/6 : **Rendre les fonctions visibles par curl**  _(avant Intégration)_ · Précédent :  [[TUTO_DEV-BRIQUE]]] · Suivant : [[TUTO_INTEGRATION]]
**Jumeau assistant** : [[PROMPT_STEP_RECETTE_BACKEND]] · **Doctrine** : [[README_METHODE#1. Le Cycle en V]]

**Attendu** : 
- pour chaque brique PASSED, ses lignes curl dans `01-Principes_Spécifications/vue_recette_backend.md` : endpoint, méthode, 
- commande curl, 
- résultat attendu. 
- Une fonction exposée sans ligne curl n'est pas recettée. 
- Recette : chaque curl de la vue joue et rend l'attendu, sans l'application (backend seul).

**Toi (le sens)** : 
- valider que la ligne curl est le **contrat observable** (ce que l'analyste verra, pas la mécanique interne — cf. la borne 30 s recettée en observable) ;
- décider ce qui doit être visible et de quoi non.

**Machine (automatique)** : 
- aujourd'hui, rien — la vue est **curatée** au passage de chaque brique. 
- À terme (candidate EXG, cadrage P10) : builder générant la vue depuis l'OpenAPI de `mcp_server` + les recettes des specs ; 
- elle rejoindra alors la famille des vues posées au hook.

**CLI (force de frappe)** : 
- jouer les curl et comparer à l'attendu, remplir les lignes depuis les specs, détecter les fonctions exposées orphelines.

**Jumeau** : 
- `AssistanceLLM/Prompts/PROMPT_STEP_RECETTE_BACKEND.md` (🆕).
