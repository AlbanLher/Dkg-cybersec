---
TLP: CLEAR
---
Étape 1/6 : **Rédiger la spec d'une phase**   · Précédent :  [[TUTO_RETRO-5S]] · Suivant : [[TUTO_REVUE_ARCHI]]
**Jumeau assistant** : [[PROMPT_CADRAGE-SPEC]] · **Doctrine** : [[README_METHODE#1. Le Cycle en V]]

---


**Attendu** : 
- Création ou mise a jour des spécification et exigences conformément aux exigences dev [ , ] 
	- : `SPC-<FWK|MET|TEC>-P<phase>-…` 
	- frontmatter canon (`type: spec`, bloc `exigences:` : id, intitulé, formule, recette), . 
- Recette : dry-run du builder de registre à 0 écart (EXG nouvelles/dispersées/modifiées = 0 hors montée de version), candidats EXG listés, questions ouvertes fermées ou reportées.

**Le développeur (le sens)** : 
- Rédiger le frontmatter (jamais délégué), 
- Trancher les questions ouvertes (frontières, conventions), 
- Monter la version du registre si des EXG bougent   > 
    `build_registry.py --version vN` : acte dry run ne change pas le fichier, 
    `build_registry.py --version vN--output 01-Principes_Spécifications/registry_exigences.json` PUBLICATION 
- Tacer toute divergence dans >   `arbitrages.json` (une ligne sans motif est une alerte).

**Machine (automatique)** : 
- Au commit, le hook contrôle la fidélité specs↔registre en dry-run et refuse le commit en cas d'écart ; 
- Régènere les tables §4 de la spec.

**CLI (force de frappe)** : 
- Reformuler un candidat EXG depuis une discussion, 
- Détecter les doublons d'exigence, 
- Préparer la liste des répercutions (CARTE §3, vues, prompts) qu'une nouvelle EXG entraîne.

**Jumeau** : 
- `AssistanceLLM/Prompts/PROMPT_CADRAGE-SPEC.md`.