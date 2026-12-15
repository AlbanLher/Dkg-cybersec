---
cssclasses: doc-projet
TLP: CLEAR
---

Étape 5/6 : **consommer les briques PASSED dans l'application** · Précédent :  [[TUTO_RECETTE-BACKEND]] · Suivant : [[TUTO_RETRO-5S]]
**Jumeau assistant** : [[PROMPT_STEP_INTEGRATION]]  · **Doctrine** : [[README_METHODE#1. Le Cycle en V]]

---
**Attendu** : 
- routes/API consommant uniquement des briques PASSED au moment de leur mobilisation (loi de séparation brique/application), 
- mode dégradé documenté par route, 
- front pur (zéro logique : les champs se rendent, 
- les EXG de rendu le disent). 
- Recette : le fil directeur du SCENARIO joue de bout en bout (étape du tuto concernée : commande documentée + résultat attendu), 
- la dégradation est visible et expliquée si une brique manque.

**Toi (le sens)** : 
- décider ce que l'application expose et ce qu'elle dégrade ; 
- tenir le récit (SCENARIO) à jour de ce qui devient jouable.

**Machine (automatique)** : 
- au commit, hook complet ; 
- en garde finale, l'action CI rejoue la fidélité — main ne reçoit pas un registre divergent.

**CLI (force de frappe)** : 
- câblage mécanique (routes appelant les briques),
- répercutions des changements de contrat de brique sur les routes, 
- recette curl de l'étape précédente rejouée côté application.

**Jumeau** : 
- `AssistanceLLM/Prompts/PROMPT_STEP_DEV_DATA.md` (partie intégration) ; 
- un prompt dédié si l'étape l'exige un jour.
