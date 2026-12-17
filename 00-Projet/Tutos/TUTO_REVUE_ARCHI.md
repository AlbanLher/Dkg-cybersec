---
cssclasses: doc-projet
TLP: CLEAR
---
git adÉtape 2/6 : **Arbitrer l'évolution d'architecture** · Précédent :  [[TUTO_CADRAGE-SPEC]] · Suivant : [[TUTO_DEV-BRIQUE]]
**Jumeau assistant** : [[PROMPT_STEP_REVUE_ARCHI]] · **Doctrine** : [[README_METHODE#1. Le Cycle en V]]

**Attendu** : 
- 2-3 options d'évolution comparées sur critères fixes (impact graphe/TBox et régimes d'écriture, frugalité : RAM bornée et taille de lot, charge de dev, réversibilité, conformité au canon des natures), 
- une recommandation motivée, 
- un arbitrage humain tracé. 
- Recette : décision dans `arbitrages.json` + section ARCHITECTURE à jour + aucun delta d'architecture non arbitré en aval.

**Toi (le sens)** : 
- choisir l'option. C'est l'étape la plus humaine du cycle : elle engage la trajectoire. 
- Tracer le choix et son motif ; 
- mettre à jour ARCHITECTURE (section concernée, TSV §8 si le vocabulaire bouge) ; 
-  répercuter sur ROADMAP si la vague est touchée.

**Machine (automatique)** : 
- rien — étape de pensée. Le hook ne vérifie pas l'architecture ; c'est à toi qu'elle revient. 
- Seule trace automatique : le registre modules reflétera les docstrings après le Dev (étape suivante).

**CLI (force de frappe)** : 
- produire la comparaison d'options (table critères × options), 
- citer le canon et le TSV §8 comme corpus, lister les répercutions en cascade de chaque option. 
- Ne jamais choisir à ta place : l'arbitrage reste humain, tracé, motivé.

**Jumeau** : `AssistanceLLM/Prompts/PROMPT_STEP_REVUE_ARCHI.md` (🆕).
