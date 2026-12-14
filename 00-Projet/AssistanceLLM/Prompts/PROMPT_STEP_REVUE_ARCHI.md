---
cssclasses: doc-projet
TLP: CLEAR
---
**options & arbitrage (`[CONTEXT: REVUE_ARCHI]`)**

Contrat : `VUE_EXIGENCES_LLM` — fraction applicable `[CONTEXT: REVUE_ARCHI]`.
Jumeau humain : `00-Projet/Tutos/TUTO_REVUE_ARCHI.md`.
Fichiers à joindre : ci-dessous ; à défaut, demander. État des lieux avant tout geste.

## 📌 Fichiers à joindre obligatoirement :
1. `ARCHITECTURE.md` (canon §3 et TSV §8 au minimum)
2. La spec de la phase concernée (le contrat à réaliser)
3. `registry_exigences.json` (version courante)
4. Le backlog de la phase (l'étape bornée active)

## 📋 Check-list du travail délégué
- [ ] produire la **table critères × options** : impact graphe/TBox et régimes
      d'écriture, frugalité (RAM bornée, taille de lot), charge de dev,
      réversibilité, conformité au canon des natures ;
- [ ] citer `ARCHITECTURE` §3 (canon) et §8 (TSV) comme corpus de référence ;
- [ ] lister les **répercutions en cascade** de chaque option (specs, docstrings,
      vues, données, tests) ;
- [ ] **ne jamais arbitrer** : proposition + recommandation motivée,
      l'humain tranche ;
- [ ] proposer le **texte de traçage** après décision : `arbitrages.json`
      (décision + motif daté) + section ARCHITECTURE à mettre à jour.

## 📤 Livrables attendus
1. La table critères × options (2-3 options minimum)
2. La recommandation motivée (sans décision posée)
3. Le projet de texte de traçage, prêt à l'arbitrage humain