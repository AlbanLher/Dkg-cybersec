---
cssclasses: doc-scenario
TLP: CLEAR
---
![[NAV_DOCUMENTS]]

cette page scenario représente les cas dusage metier cyber mise en place dans ce demonstrateur.
Il s'agit d'un assistant SOC, il ne remplace pas l'humain
Une sélection de fonctionnalités de l'assistant a été retenue et décomposée en 3 contenus :
![[ROADMAP#scenarii]]

Chacun de ces contenus est développés dans les scenari dans chaque vagues et phase s qui les constituent.

Les scenari servent de fil directeur à la construction des phases, le développement des spécifications et exigences, la mise en place des jeu de données permettant à l'application d'illustrer ces fonctionnalités (avec le feed - permettant le reset et rejeux a des fin didactiques) , et enfin de construire l'architecture

| Mission | Énoncé | Livrable attendu | Régime d'écriture |
|---|---|---|---|
| **M1 — État des lieux** | Maintenir la carte du parc machine & réseau : ajouter, modifier l'architecture du parc | ABox TLP:RED à jour (actifs, composants, topologie) | **Direct opérateur** : écriture graphe validée SHACL, provenance + horodatage. Pas de boucle HITL (l'humain écrit lui-même) |
| **M2 — Sources externes** | Maintenir la liste des sources externes utiles pour identifier les vulnérabilités | Catalogue curaté `external_sources` (TLP:CLEAR) + deltas filtrés | **Gouverné** : ajout/retrait de source = décision opérateur journalisée |
| **M3 — Confrontation** | Croiser M1 × M2 pour identifier, hiérarchiser et recommander | Findings + bilan hiérarchisé (CVSS, CISA KEV, exposition WAN, EOL) + **playbooks de remédiation détaillés** (ammorce SOAR, acté 17/11) | **Lecture seule** pour le diagnostic ; recommandations = propositions, jamais d'écriture graphe |

#  Perimetres

**Frontières actées (17/11/2026)** :
1. M3 « recommander » = conseil **+ playbooks détaillés** (préfiguration de la vague SOAR V8).
2. M1 = **modification directe du graphe** par l'opérateur : la boucle HITL
   (`hitm_gateway`) vaut pour les **propositions d'agents** (enrichissement TBox,
   delta ABox proposé par le Gardien ABox), pas pour l'entretien du parc par l'humain.
   Deux régimes d'écriture, une seule règle : toute écriture est validée SHACL et
   n'atteint jamais le Master sans validation explicite (pyramide ci-dessous).

**Pyramide de données** : Master Transversal (étalon, replay gouverné) → seed de phase
(Master clôturé + delta didactique, resettable) → workset (seul espace écrit par la démo
et les agents). Le didactique ne remonte au Master que via validation explicite.

# Scenari
## 1. scenario vague 1(SOC_1)
Représentation basique de graphes avec une référence terminologique appelée TBox, qui reste la garante de la cohérence du corpus de connaissance des graphes.
La mise en place de données d'instance dans les ABox validée par SHACL
L'évolution des instances peut conduire à la nécessité d'enrichir la terminologie (TBox). Cette évolution reste toujours sous le controle de l'humain.


## 2. Scenario vague 2(SOC_1)
La représentation évolue avec des données externes. Suivant le principe qu'il n'est non seulement pas nécessaire de tout ré-inventer et mais aussi qu'il est souvent plus utile et efficace pouvoir intégrer des données externes fiables.
Dans le contexte cyber, il est évident que les listes de vulnérabilités publiques sont incontournables.
Illustration de l'évolution de la TBox imposée par les nouveaux élément externes et une demande d'approbation d'ajout dans la TBox
La cohabitation des données externes et interne, est l'occasion d'introduire la notion de confidentialité avec un marque TLP
Enfin la superposition des graph illustre les capacité des graph a fournir une analyse explicable

## 3. Scenario vague 3 (SOC_1)
La vague 3 met en place une application avec api sur une partie du contexte SOC_1 ( identification des vulnérabilité)
3 situations sont prises en compte
1. Un réseau familial
2. Un PC ayant des servers installés
3. Une situation **dynamique**, qui scan la machine sur laquelle est installé l'application. Cette dynamique contribue au coté démonstratif convaincant
   Dans ces trois situations un certain nombre de ressources externes pré-définies peuvent être activées et l'application ira sélectionner les données sémantiquement proches de la configuration locale.
## 4. Scénario vague 4 (SOC_1)
> En Phase 8, l'évolution principale a été d'intégrer le MCP
> Rôle : **fil directeur du développement des phases P9, P10 et P11** et matière  première de la piste didactique.
> Il consomme uniquement des briques PASSED  au moment où il les mobilise (loi de séparation brique/application, Roadmap § 4.bis) ; à chaque étape, le mode dégradé disponible est indiqué.
> Références : ![[ARCHITECTURE##Huit assistances quotidiennes et périodiques (SOC_1, acté 18/11/2026)]] · ![[ARCHITECTURE##Frugalité face aux volumes externes]] · ![[ARCHITECTURE##3. Vocabulaire canonique et Qui Fait Quoi]] · ![[ARCHITECTURE##7. Registre agents & outils par scope SOC (registre évolutif)]]

### Rappel: la vulnérabilité n'est pas l'exploitabilité

La phase précédente ne s'était basée que sur la vulnérabilités comme des faits bruts (« CVE critique présent »).
Mais opérationnellement une fois ces vulnérabilités identifiées plusieurs enjeux se présentent évaluer leur exploitabilité dans le contexte et mettre en place des plan d'action pour éradiquer les risques ou par étape réduire la surface d'attaque.
La vague a pour objectif pour compléter le scope du SOC_1 d'aborder ces points

| Dimension | Question posée | Données sources | Zone de données |
|---|---|---|---|
| **Vulnérabilité** (présence) | Le composant porte-t-il le CVE ? CVSS ? KEV ? EOL ? | Catalogues CTI, base EOL (deltas frugaux) | ABox Externe (TLP:CLEAR) |
| **Exploitabilité** (exposition conditionnelle) | Un chemin d'attaque existe-t-il **dans ce contexte** ? | Règles de filtrage, posture de durcissement OS, zone réseau (données du parc) | ABox Interne (TLP:RED) |

Un même CVE : vulnérabilité **identique** partout, exploitabilité **différente par contexte**. La hiérarchisation M3 croise les deux ; le rapport affiche les deux colonnes par finding.

**Candidat EXG-P9** : le **rapport évolutionné** (colonnes vulnérabilité × exploitabilité, hiérarchisation différenciée par contexte) est tracé comme exigence dès le cadrage P9 (spec rév. 3).

### Quantifier la surface d'attaque : la métrique d'exploitabilité (brique P10)

Il n'existe pas de métrique canonique de surface d'attaque, seulement des **conventions de pondération** (comptage pondéré de points d'exposition, graphes d'attaque probabilistes, métriques environnementales CVSS, couverture de contrôles). Le projet retient la convention la plus frugale et la plus **calculable dans le graphe** — pas de score probabiliste invérifiable :

> **Exploitabilité(finding, contexte) = atteignable ? × (sévérité × facteurs de contrôle)**

- **Atteignabilité** : existe-t-il un chemin (zone réseau × règle de   filtrage × service exposé) vers le composant vulnérable ? Booléen   SPARQL, langue-neutre, déterministe — requête d'atteignabilité (brique P10).
- **Sévérité** : CVSS, KEV, EOL — données sourcées de l'ABox Externe.
- **Facteurs de contrôle** : posture de durcissement qui ferme des vecteurs   (assistance 8) — pondération conventionnelle, figée par arbitrage P10.

**Critères d'acceptation de la métrique** (à recetter en P10) : comparable entre contexts, **reproductible par recette**, **sensible aux mitigations** (le what-if de l'étape 3 doit la faire bouger de façon visible et explicable). La surface d'un contexte s'agrège en nombre de findings exploitables pondérés — d'où les priorités P1-P4 de l'étape 2.
On ne recherche **jamais un chiffre absolu** : l'assistance se paie en ressources mesurées, jamais en hypothèses (voir ARCHITECTURE « Frugalité face aux volumes externes » — l'aide proportionnée et ses étages).

### Le scénario pilote : « le serveur domotique du Foyer »

Un seul actif suivi de bout en bout : un petit serveur du persona Foyer, hébergeant un composant **EOL** portant un **CVE critique référencé CISA KEV**. Trois contexts, chacun avec une exposition différente :

| Contexte | Exposition | Règles firewall | Durcissement OS |
|---|---|---|---|
| C1 — Exposé | Interface sur le WAN | Aucune restriction | Défaut usine |
| C2 — Filtré | Derrière firewall strict | Accès restreint au strict nécessaire | Défaut usine |
| C3 — Durci+filtré | Derrière firewall strict | Accès restreint | Benchmark appliqué (sous-ensemble frugal) |

### Les étapes du fil directeur

#### Étape 0 — État initial (= sortie P8, acquis)

Le rapport relève le CVE critique dans les 3 contexts, uniformément.
Tout paraît urgent partout : la vulnérabilité seule ne priorise rien.

#### Étape 1 — Briques P9 en action (phase P9)

- L'**intégration EOL** (moteur ✔ livré, brique P9-C2 PASSED : `eol_engine`)   ingère la date d'obsolescence sourcée sur le composant → la vulnérabilité s'étoffe (CVE + KEV + EOL). La **vague EOL de P10** (ouverte 2026-11-25,   spec `SPC-FWK-P10-EOL_01`, registre v2.5) fournit le record SMBv1 du fonds   de recette (EXG-FWK-P10-FOND_1), l'imbrication composant/actif hôte   (EXG-FWK-P10-ABL_1) et l'adaptateur front pur du contrat findings C2  (EXG-FWK-P10-EOL_4 : rendu des champs eol_date / sourceNote / successorVersion dans les findings, zéro logique front).
- Via **hitm_gateway** (sas commun, P9), l'**opérateur déclare** les règles de filtrage et la posture de durcissement de chaque contexte : écriture **directe opérateur** M1, SHACL-validée (pas de boucle HITL,
  conformément aux régimes d'écriture du SCENARIO — table Missions, section Périmètres ci-dessus). La TBox qui reçoit ces déclarations (règles de filtrage, posture de durcissement) est produite en **P10 — Modélisation Exposition & Métrique d'Exploitabilité**.
- **llm_bridge** (P9, **mode dégradé : templates figés**) produit la recommandation : « resserrer la règle de filtrage / durcir l'OS ».

*Pré-requis de modélisation (questions ouvertes P9 à clore au cadrage) :
règles de filtrage (zone, service, port, direction) et posture de durcissement (profil, services actifs, contrôles benchmark retenus) dans l'ABox Interne ; granularité frugale des contrôles benchmark.*

#### Étape 2 — Le rapport évolutionné (phase P11, livrable nouveau)

Deux colonnes par finding — vulnérabilité × exploitabilité :

| Contexte | Vulnérabilité | Exploitabilité | Priorité |
|---|---|---|---|
| C1 — Exposé | Critique (CVE+KEV+EOL) | **Élevée** (WAN accessible, non durci) | P1 — urgent |
| C2 — Filtré | Critique (identique) | **Réduite** (filtrage strict) | P3 — sous seuil |
| C3 — Durci+filtré | Critique (identique) | **Nulle** (filtré + durci) | P4 — surveiller |

La hiérarchisation devient différenciée : C1 remonte seul en tête.
*La même donnée, une priorisation enfin exploitable.*

#### Étape 3 — La boucle de remédiation (phase P11, cœur du récit)

1. L'analyste consulte la recommandation de l'assistant (llm_bridge).
2. Le **what-if** simule en **lecture seule** l'effet de la règle firewall /    du durcissement proposé : « si C1 adopte la posture de C3… ».
3. L'**opérateur applique** la mitigation (écriture directe M1,    SHACL-validée — **jamais l'agent**).
4. **Réévaluation** : l'exploitabilité de C1 tombe à zéro ; la vulnérabilité **reste tracée** — elle n'a pas disparu, elle n'est plus    exploitable. C'est l'illustration exacte de la nuance présence ≠ exploitabilité (ARCHITECTURE « Huit assistances quotidiennes et périodiques (SOC_1, acté 18/11/2026) », items 7 et 8).

#### Étape 4 — Clôture vérifiée et régression (phase P11)

- **Suivi des remédiations** (assistance 2) : le finding de C1 est clos, MTTR mesuré, dette mise à jour.
- **Régression** : un rollback simulé (la règle firewall saute au reboot) réintroduit l'exposition → le finding **réouvre** automatiquement.
  Démonstration de la détection de régression : le graphe continue de veiller après la clôture.

### Illustration de la sobriété intégrée au fil (ARCHITECTURE « Frugalité face aux volumes externes »)

Le scénario montre le pipeline frugal **en action**, pas seulement décrit :

- *Illustration chiffrée (démo P8)* : un flux externe brut de 1,2 Go n'est jamais chargé — le filtrage frugal n'en capture qu'un delta de **42 Ko (84 triplets pertinents)**, traité en RAM locale avec un pic de **34 Mo**, une fraction infime des 16 Go de la machine. C'est cela, mesuré, le Green Dev.
- Le **benchmark de durcissement** n'est capturé qu'en **sous-ensemble frugal** (contrôles retenus au cadrage), pas le check complet.
- Le **delta CTI** arrive par capture large périodique (CVE/KEV/EOL),   jamais par requête ciblée — pas d'empreinte de requête.
- La **confrontation parc × référentiels** se fait **en local**, par requêtes SPARQL sur le graphe ingéré — hors du pipeline de volume.
- Les traitements par lots et la reprise sur checkpoint peuvent être **montrés à l'image** (le delta tombe, les tâches s'enchaînent, le graphe se met à jour) : la piste didactique est consommatrice, jamais
  bloquante.

### Fil directeur ↔ phases et briques (vue de synthèse)

| Étape | Consomme | Mode dégradé si brique absente | Phase |
|---|---|---|---|
| 0 | Démonstrateur P8 tel quel | — | Acquis |
| 1 | Intégration EOL · hitm_gateway · llm_bridge · TBox exposition (P10) | llm_bridge : templates figés | P9, puis P10 |
| 2 | Rapport vulnérabilité×exploitabilité · métrique d'exploitabilité · hiérarchisation par contexte | Détection mot-clé v0 sur l'exposition | P11 |
| 3 | What-if (requêtes d'atteignabilité P10) · réévaluation · boucle opérateur | What-if = requêtes SPARQL existantes en lecture seule | P11 |
| 4 | Clôture vérifiée · MTTR · détection de régression | Suivi manuel, dégradation assumée (assistance v0) | P11 |

**Règle de non-dérive** : le scénario ne mobilise jamais une brique non
PASSED au moment de son étape ; si une brique manque, l'étape se joue en
assistance v0 documentée — jamais suspendue (règle de dépendance : ARCHITECTURE « Registre agents & outils par scope SOC (registre évolutif) »).

### Candidats EXG-* pour le cadrage P9 (spec rév. 3)

1. **Rapport évolutionné** : colonnes vulnérabilité × exploitabilité par contexte, hiérarchisation différenciée (acté candidat 18/11).
2. **Modélisation des règles de filtrage** dans l'ABox Interne (question ouverte — ARCHITECTURE « Huit assistances quotidiennes et périodiques (SOC_1, acté 18/11/2026) », item 7) — **brique P10**.
3. **Modélisation de la posture de durcissement OS** dans l'ABox Interne (question ouverte — ARCHITECTURE « Huit assistances quotidiennes et périodiques (SOC_1, acté 18/11/2026) », item 8) — **brique P10**.
4. **Métrique d'exploitabilité** : convention de pondération documentée, critères d'acceptation (comparable, reproductible, sensible aux mitigations) — **brique P10** (métrique ci-dessus).
5. **What-if en lecture seule** avant écriture opérateur (assistance 3) — requêtes d'atteignabilité **P10**, consommées en P11.
6. **Clôture vérifiée / régression / MTTR** (assistance 2).
7. **Pipeline frugal** comme exigence non fonctionnelle : RAM bornée par tâche, taille de lot, reprise sur checkpoint (ARCHITECTURE « Frugalité face aux volumes externes »).

### Recette de bout en bout (préfiguration, à préciser en spec P9)

Le fil directeur se recette comme une lecture continue : à chaque étape, une commande documentée et un résultat attendu.

| Étape | Commande (préfiguration) | Résultat attendu |
|---|---|---|
| 1 | Ingestion du delta EOL + saisie opérateur des règles/postures (M1) | Graphe mis à jour, SHACL vert, date EOL sourcée |
| 2 | Génération du rapport | Table vulnérabilité×exploitabilité par contexte, C1 en tête |
| 3 | What-if puis écriture opérateur puis réévaluation | Exploitabilité C1 → nulle, vulnérabilité toujours tracée |
| 4 | Rollback simulé | Finding C1 réouvert, régression détectée |

Chaque recette détaillée (curl + résultat attendu) sera figée dans la spec de la phase concernée, conformément au protocole de l'atelier 01.1.