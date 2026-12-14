---
cssclasses: doc-projet
TLP: CLEAR
---
**Recette Backend — curl par brique PASSED (`[CONTEXT: RECETTE-BACKEND]`)**

Contrat : `VUE_EXIGENCES_LLM` — fraction applicable `[CONTEXT: RECETTE-BACKEND]`.
Jumeau humain : `00-Projet/Tutos/TUTO_RECETTE-BACKEND.md`.
Fichiers à joindre : ci-dessous ; à défaut, demander. État des lieux avant tout geste.

##  Fichiers à joindre obligatoirement :
1. La spec de la brique concernée (section recettes : curl + attendu)
2. `01-Principes_Spécifications/vue_recette_backend.md` (la vue curatée)
3. `config.py` (ports et chemins du serveur)

##  Check-list du travail délégué
- [ ] extraire de la spec de chaque brique PASSED ses recettes (curl + attendu) ;
- [ ] remplir la vue curatée (`vue_recette_backend.md`) : endpoint, méthode,
      commande curl, résultat attendu — une ligne par fonction exposée ;
- [ ] **signaler toute fonction exposée sans ligne curl** (échec sonore : une
      fonction exposée sans ligne curl n'est pas recettée) ;
- [ ] rejouer les curl et comparer à l'attendu ; tout écart = échec sonore,
      corrigé à la source (le code ou la spec), jamais dans la vue.

##  Livrables attendus
1. La vue curatée complétée (brique par brique)
2. Le rapport de rejeu : curl × attendu, conformes ou écarts signalés