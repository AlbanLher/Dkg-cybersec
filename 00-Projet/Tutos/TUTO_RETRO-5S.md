---
cssclasses: doc-projet
TLP: CLEAR
---
Étape 6/6 ** : Chasser les fossiles, purger, assainir le corpus** · Précédent :  [[TUTO_INTEGRATION]] · Suivant : [[TUTO_CADRAGE-SPEC]]
**Jumeau assistant** : [[PROMPT_STEP_RETRO_5S]]  · **Doctrine** : [[README_METHODE#1. Le Cycle en V]]

---

**Attendu** : 
- un coffre propre : 
	- fossiles abrogés avec bannières vers leur domicile actuel, 
	- doublons fusionnés, noms qui portent le sens, index (CARTE §3) sans staleness, 
	- un chantier = un commit au message honnête (le commit dit ce qui est posé, rien d'autre — vérifier par ls/grep, jamais par le message).
- Recette : 
	- grep des fossiles = 0 hors 06-Archives, 
	- tous les embeds résolvent,
	- build_all sans diff.

**Toi (le sens)** : 
- arbitrer ce qui meurt (abrogation) et ce qui déménage (recasage) ;
- écrire les bannières ; 
- accepter ou refuser chaque geste proposé.

**Machine (automatique)** : 
- le hook refuse un commit qui casse la cohérence ; 
- les archives versionnées gardent l'histoire (les noms d'époque restent).

**CLI (force de frappe)** : 
- inventaires (grep fossiles, staleness de l'index),
- répercussions en masse d'un renommage,
- blocs de gestes autoportants. 
- Règle d'or : le CLI pose des diffs mécaniques ; la rédaction des documents de référence reste humaine.

**Jumeau** : 
- `AssistanceLLM/Prompts/PROMPT_STEP_RETRO_5S.md`.