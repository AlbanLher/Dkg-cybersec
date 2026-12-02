# 01.3.3 - Scenario Fil directeur de la Vague V3 
# 01.3.4 -  Scénario Fil Directeur de la Vague V4 (SOC_1)

> Document canonique — créé le 18/11/2026.
> Rôle : **fil directeur du développement des phases P9, P10 et P11** et matière  première de la piste didactique. 
> Il consomme uniquement des briques PASSED  au moment où il les mobilise (loi de séparation brique/application, Roadmap § 4.bis) ; à chaque étape, le mode dégradé disponible est indiqué.
> Références : 01.2 § 1.bis.1 (assistances), 01.2 § 1.bis.2 (frugalité),  01.2 § 1.quater (vocabulaire Source/Moteur/Agent/Orchestrateur),  Roadmap § 3.2.4 (registre agents & outils).

## 1. Principe : la vulnérabilité n'est pas l'exploitabilité

Le démonstrateur P8 relève les vulnérabilités dans les 3 contexts, mais les traite comme des faits bruts (« CVE critique présent »). Le rapport évolutionné sépare deux dimensions :

| Dimension | Question posée | Données sources | Zone de données |
|---|---|---|---|
| **Vulnérabilité** (présence) | Le composant porte-t-il le CVE ? CVSS ? KEV ? EOL ? | Catalogues CTI, base EOL (deltas frugaux) | ABox Externe (TLP:CLEAR) |
| **Exploitabilité** (exposition conditionnelle) | Un chemin d'attaque existe-t-il **dans ce contexte** ? | Règles de filtrage, posture de durcissement OS, zone réseau (données du parc) | ABox Interne (TLP:RED) |

Un même CVE : vulnérabilité **identique** partout, exploitabilité **différente par contexte**. La hiérarchisation M3 croise les deux ; le rapport affiche les deux colonnes par finding.

**Candidat EXG-P9** : le **rapport évolutionné** (colonnes vulnérabilité × exploitabilité, hiérarchisation différenciée par contexte) est tracé comme exigence dès le cadrage P9 (spec rév. 3).

## 1.bis - Quantifier la surface d'attaque : la métrique d'exploitabilité (brique P10)

Il n'existe pas de métrique canonique de surface d'attaque, seulement des **conventions de pondération** (comptage pondéré de points d'exposition, graphes d'attaque probabilistes, métriques environnementales CVSS, couverture de contrôles). Le projet retient la convention la plus frugale et la plus **calculable dans le graphe** — pas de score probabiliste invérifiable :

> **Exploitabilité(finding, contexte) = atteignable ? × (sévérité × facteurs de contrôle)**

- **Atteignabilité** : existe-t-il un chemin (zone réseau × règle de   filtrage × service exposé) vers le composant vulnérable ? Booléen   SPARQL, langue-neutre, déterministe — requête d'atteignabilité (brique P10).
- **Sévérité** : CVSS, KEV, EOL — données sourcées de l'ABox Externe. 
- **Facteurs de contrôle** : posture de durcissement qui ferme des vecteurs   (assistance 8) — pondération conventionnelle, figée par arbitrage P10.

**Critères d'acceptation de la métrique** (à recetter en P10) : comparable entre contexts, **reproductible par recette**, **sensible aux mitigations** (le what-if de l'étape 3 doit la faire bouger de façon visible et explicable). La surface d'un contexte s'agrège en nombre de findings exploitables pondérés — d'où les priorités P1-P4 de l'étape 2.
On ne recherche **jamais un chiffre absolu** : l'assistance se paie en ressources mesurées, jamais en hypothèses (01.2 § 1.bis).

## 2. Le scénario pilote : « le serveur domotique du Foyer »

Un seul actif suivi de bout en bout : un petit serveur du persona Foyer, hébergeant un composant **EOL** portant un **CVE critique référencé CISA KEV**. Trois contexts, chacun avec une exposition différente :

| Contexte | Exposition | Règles firewall | Durcissement OS |
|---|---|---|---|
| C1 — Exposé | Interface sur le WAN | Aucune restriction | Défaut usine |
| C2 — Filtré | Derrière firewall strict | Accès restreint au strict nécessaire | Défaut usine |
| C3 — Durci+filtré | Derrière firewall strict | Accès restreint | Benchmark appliqué (sous-ensemble frugal) |

## 3. Les étapes du fil directeur

### Étape 0 — État initial (= sortie P8, acquis)

Le rapport relève le CVE critique dans les 3 contexts, uniformément.
Tout paraît urgent partout : la vulnérabilité seule ne priorise rien.

### Étape 1 — Briques P9 en action (phase P9)

- L'**intégration EOL** (moteur ✔ livré, brique P9-C2 PASSED : `eol_engine`)   ingère la date d'obsolescence sourcée sur le composant → la vulnérabilité s'étoffe (CVE + KEV + EOL). La **vague EOL de P10** (ouverte 2026-11-25,   spec `SPC-FWK-P10-EOL_01`, registre v2.5) fournit le record SMBv1 du fonds   de recette (EXG-FWK-P10-FOND_1), l'imbrication composant/actif hôte   (EXG-FWK-P10-ABL_1) et l'adaptateur front pur du contrat findings C2  (EXG-FWK-P10-EOL_4 : rendu des champs eol_date / sourceNote / successorVersion dans les findings, zéro logique front).
- Via **hitm_gateway** (sas commun, P9), l'**opérateur déclare** les règles de filtrage et la posture de durcissement de chaque contexte : écriture **directe opérateur** M1, SHACL-validée (pas de boucle HITL,
  conformément aux régimes d'écriture du 01.2). La TBox qui reçoit ces déclarations (règles de filtrage, posture de durcissement) est produite en **P10 — Modélisation Exposition & Métrique d'Exploitabilité**.
- **llm_bridge** (P9, **mode dégradé : templates figés**) produit la recommandation : « resserrer la règle de filtrage / durcir l'OS ».

*Pré-requis de modélisation (questions ouvertes P9 à clore au cadrage) :
règles de filtrage (zone, service, port, direction) et posture de durcissement (profil, services actifs, contrôles benchmark retenus) dans l'ABox Interne ; granularité frugale des contrôles benchmark.*

### Étape 2 — Le rapport évolutionné (phase P11, livrable nouveau)

Deux colonnes par finding — vulnérabilité × exploitabilité :

| Contexte | Vulnérabilité | Exploitabilité | Priorité |
|---|---|---|---|
| C1 — Exposé | Critique (CVE+KEV+EOL) | **Élevée** (WAN accessible, non durci) | P1 — urgent |
| C2 — Filtré | Critique (identique) | **Réduite** (filtrage strict) | P3 — sous seuil |
| C3 — Durci+filtré | Critique (identique) | **Nulle** (filtré + durci) | P4 — surveiller |

La hiérarchisation devient différenciée : C1 remonte seul en tête.
*La même donnée, une priorisation enfin exploitable.*

### Étape 3 — La boucle de remédiation (phase P11, cœur du récit)

1. L'analyste consulte la recommandation de l'assistant (llm_bridge).
2. Le **what-if** simule en **lecture seule** l'effet de la règle firewall /    du durcissement proposé : « si C1 adopte la posture de C3… ».
3. L'**opérateur applique** la mitigation (écriture directe M1,    SHACL-validée — **jamais l'agent**).
4. **Réévaluation** : l'exploitabilité de C1 tombe à zéro ; la vulnérabilité **reste tracée** — elle n'a pas disparu, elle n'est plus    exploitable. C'est l'illustration exacte de la nuance présence ≠ exploitabilité (01.2 § 1.bis.1, items 7 et 8).

### Étape 4 — Clôture vérifiée et régression (phase P11)

- **Suivi des remédiations** (assistance 2) : le finding de C1 est clos, MTTR mesuré, dette mise à jour.
- **Régression** : un rollback simulé (la règle firewall saute au reboot) réintroduit l'exposition → le finding **réouvre** automatiquement.
  Démonstration de la détection de régression : le graphe continue de veiller après la clôture.

## 4. Illustration de la sobriété intégrée au fil (01.2 § 1.bis.2)

Le scénario montre le pipeline frugal **en action**, pas seulement décrit :

- Le **benchmark de durcissement** n'est capturé qu'en **sous-ensemble frugal** (contrôles retenus au cadrage), pas le check complet.
- Le **delta CTI** arrive par capture large périodique (CVE/KEV/EOL),   jamais par requête ciblée — pas d'empreinte de requête.
- La **confrontation parc × référentiels** se fait **en local**, par requêtes SPARQL sur le graphe ingéré — hors du pipeline de volume.
- Les traitements par lots et la reprise sur checkpoint peuvent être **montrés à l'image** (le delta tombe, les tâches s'enchaînent, le graphe se met à jour) : la piste didactique est consommatrice, jamais
  bloquante.

## 5. Fil directeur ↔ phases et briques (vue de synthèse)

| Étape | Consomme | Mode dégradé si brique absente | Phase |
|---|---|---|---|
| 0 | Démonstrateur P8 tel quel | — | Acquis |
| 1 | Intégration EOL · hitm_gateway · llm_bridge · TBox exposition (P10) | llm_bridge : templates figés | P9, puis P10 |
| 2 | Rapport vulnérabilité×exploitabilité · métrique d'exploitabilité · hiérarchisation par contexte | Détection mot-clé v0 sur l'exposition | P11 |
| 3 | What-if (requêtes d'atteignabilité P10) · réévaluation · boucle opérateur | What-if = requêtes SPARQL existantes en lecture seule | P11 |
| 4 | Clôture vérifiée · MTTR · détection de régression | Suivi manuel, dégradation assumée (assistance v0) | P11 |

**Règle de non-dérive** : le scénario ne mobilise jamais une brique non
PASSED au moment de son étape ; si une brique manque, l'étape se joue en
assistance v0 documentée — jamais suspendue (règle de dépendance § 3.2.4).

## 6. Candidats EXG-* pour le cadrage P9 (spec rév. 3)

1. **Rapport évolutionné** : colonnes vulnérabilité × exploitabilité par contexte, hiérarchisation différenciée (acté candidat 18/11).
2. **Modélisation des règles de filtrage** dans l'ABox Interne (question ouverte 01.2 § 1.bis.1, item 7) — **brique P10**.
3. **Modélisation de la posture de durcissement OS** dans l'ABox Interne (question ouverte 01.2 § 1.bis.1, item 8) — **brique P10**.
4. **Métrique d'exploitabilité** : convention de pondération documentée, critères d'acceptation (comparable, reproductible, sensible aux mitigations) — **brique P10** (§ 1.bis ci-dessus).
5. **What-if en lecture seule** avant écriture opérateur (assistance 3) — requêtes d'atteignabilité **P10**, consommées en P11.
6. **Clôture vérifiée / régression / MTTR** (assistance 2).
7. **Pipeline frugal** comme exigence non fonctionnelle : RAM bornée par tâche, taille de lot, reprise sur checkpoint (01.2 § 1.bis.2).

## 7. Recette de bout en bout (préfiguration, à préciser en spec P9)

Le fil directeur se recette comme une lecture continue : à chaque étape, une commande documentée et un résultat attendu.

| Étape | Commande (préfiguration) | Résultat attendu |
|---|---|---|
| 1 | Ingestion du delta EOL + saisie opérateur des règles/postures (M1) | Graphe mis à jour, SHACL vert, date EOL sourcée |
| 2 | Génération du rapport | Table vulnérabilité×exploitabilité par contexte, C1 en tête |
| 3 | What-if puis écriture opérateur puis réévaluation | Exploitabilité C1 → nulle, vulnérabilité toujours tracée |
| 4 | Rollback simulé | Finding C1 réouvert, régression détectée |

Chaque recette détaillée (curl + résultat attendu) sera figée dans la spec de la phase concernée, conformément au protocole de l'atelier 01.1.
