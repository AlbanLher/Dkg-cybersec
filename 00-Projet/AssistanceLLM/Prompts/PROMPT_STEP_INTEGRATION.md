---
cssclasses: doc-projet
TLP: CLEAR
---
# 🔗 Intégration applicative — consommer les briques PASSED (`[CONTEXT: INTEGRATION]`)

Contrat : `VUE_EXIGENCES_LLM` — fraction applicable `[CONTEXT: INTEGRATION]`.
Jumeau humain : `00-Projet/Tutos/TUTO_INTEGRATION.md`.
Fichiers à joindre : ci-dessous ; à défaut, demander. État des lieux avant tout geste.

## 📌 Fichiers à joindre obligatoirement :
1. Les specs des briques PASSED consommées (leurs contrats, leurs recettes curl)
2. `registry_exigences.json` (version courante) — vérifier le statut PASSED des briques
3. `SCENARIO.md` — l'étape du fil directeur que l'intégration rend jouable
4. `03-Application/config.py`
5. L'étape bornée du backlog correspondante

## 📋 Check-list du travail délégué
- [ ] **Loi de séparation** : ne consommer QUE des briques PASSED au moment de
      leur mobilisation ; une brique manquante = **mode dégradé documenté**
      (jamais de code applicatif qui contourne la brique) ;
- [ ] **Front pur** : zéro logique métier dans le front — les champs se rendent,
      les EXG de rendu le disent ; l'application câble, elle ne calcule pas ;
- [ ] **Recette fil directeur** : l'étape du SCENARIO rendue jouable — commande
      documentée + résultat attendu, rejouable en mode dégradé si une brique manque ;
- [ ] **Tests d'intégration** : l'assemblage inter-phases est prouvé par les
      tests `integration` (V de vague), ancrés au registre comme tout test ;
- [ ] rejouer les curl de `vue_recette_backend.md` côté application : le
      contrat observable de chaque brique tient après intégration ;
- [ ] répercuter : SCENARIO (ce qui devient jouable), ROADMAP (statut de la
      phase), ATELIER (couverture), CARTE si un document nouveau apparaît.

## 📤 Livrables attendus
1. Les routes/câblages consommant les briques, avec mode dégradé documenté
2. La recette fil directeur de l'étape (commande + attendu)
3. SCENARIO et ROADMAP synchronés dans le même geste