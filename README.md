---
cssclasses: doc-readme
TLP: CLEAR
---
![[NAV_DOCUMENTS]]
**DKG-CyberSec : Framework de Solution IA Agentique Basé sur les Graphes de Connaissance**

Un Framework souverain pour concevoir des Graphes de Connaissances Dynamiques (DKG) sous la gouvernance stricte des standards W3C (OWL2, SKOS, SHACL), doté d'une sécurité et d'une isolation natives (Matrice TLP), et résolument **Green-by-Design & Local-First**.  
Le cas d'usage étalon didactique utilisé pour les démonstrateurs est un Security Operation Center (SOC) résidentiel et d'entreprise.

## 1. Le Défi de la gestion de connaissance à relever

Les ambiguïtés lexicales, le jargon cloisonné et la perte de contexte coûtent une énergie considérable et dégradent la qualité opérationnelle de toute organisation.  
Les technologies d'IA basées sur les Graphes de Connaissances Dynamiques (DKG) permettent de partager le sens tout en respectant les niveaux de confidentialité et en restant explicables. Mais pour que les graphes restent maintenables et cohérents, ils doivent être gouvernés par des standards formels.

## 2. La Vision & Les Piliers Techniques

> Trois notions clés : **Connaissances · Confidentialité · Frugalité** qu'une application doit gérer.
> Intuition que ce projet cherche à démontrer : l'IA frugale, locale, n'est pas incompatible avec la gestion de volumes. Le LLM propose sans jamais écrire ; le graphe garantit ce qui est écrit ; l'humain arbitre.

1. **Adhérence W3C Stricte (100% OWL2 / SKOS / SHACL) :** Traçabilité formelle, réversibilité et validation logique formelle.
2. **Sécurité & Isolation Native (TLP Matrix) :** Ségrégation des flux (CLEAR, GREEN, AMBER, RED) garantie par architecture et filtrage par passerelle.
3. **Green-by-Design & Local-First :** Calibré pour tourner en local et en mode Air-Gapped (poste standard de 16 Go de RAM, sans GPU dédié), minimisant l'empreinte carbone.
4. **L'Arbitrage de Rupture (W3C vs Moteurs Propriétaires) :** Évaluer empiriquement les limites de charge du modèle standard avant d'envisager, si nécessaire, une passerelle vers des moteurs de graphes non-standards (type Neo4j), tout en documentant formellement la perte sémantique associée.

| ![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg) | ![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg) | ![CI-Tests](https://github.com/AlbanLher/Dkg-cybersec/actions/workflows/ci.yml/badge.svg) |
| --- | --- | --- |

![Vision DKG — Dynamic Knowledge Graph powered by Agentic AI : LLM local propose, standards W3C garantissent, l'humain arbitre, triptyque Connaissances · Confidentialité · Frugalité sous marquage TLP](DKG_OA_vision_master_C.png)

---

## 3. État d'Avancement

![[Roadmap#Table des vagues]]

👉 **[Détail dans la Roadmap](00-Projet/ROADMAP.md)**

| Pour exécuter les tests localement : `cd 03-Application && pytest` |
| --- |

---

## 4. Méthodologie & Co-Développement IA

  Pour comprendre le projet, la [[CARTE_DOCUMENTS]] propose un parcours de lecture en mode Quickstart :
  ![[CARTE_DOCUMENTS#Brève introduction par les principaux documents de référence]]

Ce projet est aussi un laboratoire méthodologique : l'approche **Spec-Driven** (spécifications et exigences déclarées avant le code, registres générés, preuves ancrées) appliquée au **développement assisté par LLM**, aidé par les fonctionnalités de l'atelier **Obsidian**. Les détails sont présentés dans [[README_METHODE]]

![[README_METHODE#représentation du cycle]]


## 5. Les Principes du Framework

### Principes DKG

- **Usage des Standards W3C (OWL2, SKOS, SHACL) :** Modélisation formelle pour éviter tout enfer propriétaire.
- **Gouvernance & Qualité Stricte (SHACL CWA) :** Contrôle systématique aux portes d'entrée du graphe (_Closed World Assumption_).
- **Gestion de la Confidentialité (TLP) :** Marquage natif de la sensibilité de la donnée (`TLP:CLEAR`, `TLP:GREEN`, `TLP:AMBER`, `TLP:RED`).
- **Standardisation Agentique (MCP) :** Exposition des ressources du graphe et des outils de validation de manière découplée.
- **Souveraineté & Sobriété :** Capacité d'exécution complète sur PC standard (16 Go RAM, sans GPU dédié), y compris en mode Air-Gapped.

### Principes didactiques : l'Anti-Overlap (« qui fait quoi ? »)

Une idée reçue voudrait que la puissance des grands LLM permette de s'affranchir de la modélisation formelle ou du typage applicatif. **Ce projet prouve exactement l'inverse** : plus le LLM est puissant, plus ses garde-fous doivent être explicites pour garantir un résultat déterministe, explicable et souverain. Chaque brique possède un rôle étanche et complémentaire :

```mermaid
---
config: 
    markdownAutoWrap: false
---
graph TD
    Modele["LLM / SLM LOCAL<br/>Exploration textuelle, NER, formulation d'hypothèses, SPARQL RAG"]
    SSOT["PYDANTIC V2 & config.py (SSOT)<br/>Typage applicatif strict, Immutabilité, Adresses de fichiers (Path)"]
    W3C["STANDARDS W3C (OWL2, SKOS, SHACL)<br/>Garde-fou formel, Raisonnement déterministe, Closed World (CWA)"]
    Modele -->|Interface via MCP & Pydantic V2| SSOT
    SSOT -->|Injection & Validation| W3C
```

1. **`config.py` & Pydantic V2 (SSOT Code) :** Valide les chemins, les variables d'environnement et les seuils avant d'interroger la mémoire RDF. Interdit toute chaîne de caractères en dur.
2. **Standards W3C (SSOT Métier) :** Garantissent la cohérence logique. Une assertion proposée par l'IA est **rejetée sans sommation par SHACL** si elle ne respecte pas le schéma.
3. **Le LLM Collaborateur :** Capture l'ambiguïté du monde réel (texte brut CTI, logs non structurés) et la traduit vers des structures validées par SHACL.


## 6. Pour installer et/ou utiliser le démonstrateur en local

### Manipuler le demonstrateur 
1. Cloner le répertoire GitHub.
2. Mettre en place un environnement virtuel avec le fichier `requirements.txt`.
3. Configurer Obsidian et ses plugins recommandés (voir `README_METHODE.md`).
4. Lancer le backend : `python 03-Application/main.py`.
5. Connecter le front-end : `localhost:8000` dans le navigateur.
6. Sélectionner différents « terrains », observer la TBox, l'ABox, en `.ttl` et en graphe.
7. Cocher les sources externes et lancer l'analyse : observer les demandes de mise à jour de la TBox et les vulnérabilités remontées.

### Adapter le démonstrateur à votre contexte

1. Cloner le répertoire et créer l'environnement virtuel à partir de `requirements.txt`.
2. Configurer Obsidian et lire `CARTE_DOCUMENTS.md`, puis le parcours de lecture qu'elle propose.
3. Consulter les spécifications et exigences dans `01-Principes_Spécifications/`, en particulier :
   - `ATELIER.md` pour le suivi de couverture des exigences ;
   - `ARCHITECTURE.md` pour l'architecture canonique et sa vue corpus LLM au §7.
4. Consulter les données dans `02-Donnees/`, organisé en quatre zones :
   - `Source_Gene_Graph/` pour les sources des générateurs TTL ;
   - `Coffre/` pour les références épinglées, avec quatre zones TLP dans `Graph/` : AMBER, RED, CLEAR et GREEN, plus `Non_Graph/` pour les registres ;
   - `Configuration_init_terrains/` pour les manifestes de terrain et le pinning fichier + version ;
   - `Workset/` pour le runtime gitignoré, avec trois sous-répertoires SSOT : AMBER, RED et CLEAR.
5. Consulter l'arborescence et les scripts dans `03-Application/`, en particulier :
   - `core/config.py` pour les chemins et constantes SSOT ;
   - `Test/` pour les tests, le marquage NonReg et les références d'exigence en docstring.

### Appliquer la méthodologie DKG à d'autres cas d'usage

Vous souhaitez adapter la méthode DKG-Framework à un autre cas d'usage (Santé, Finance, Logistique) ?

1. **Adoptez la démarche _Spec-Driven_ :** Adaptez les exigences formelles dans `01-Principes_Spécifications/USECASE_METIER/` (le Framework capitalise des principes ; votre cas d'usage instancie).
2. **Adaptez les données d'entrée :** Placez vos données sources dans `02-Donnees/Source_Gene_Graph/`.
3. **Relancez les scripts :** Exécutez les scripts de chaque phase pour reconstruire TBox et ABox.
4. **Interagissez avec le LLM :** Respectez les consignes de partage de données et de génération de contextes de fin de phase (`VUE_EXIGENCES_LLM.md`).