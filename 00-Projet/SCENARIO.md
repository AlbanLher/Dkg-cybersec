---
cssclasses: doc-scenario
TLP: CLEAR
---
![[NAV_DOCUMENTS]]


---
---
Dans la table « assistances visées / scénario illustrateur » : ligne P10 inchangée (AA1, AB7/AB8 initiées, AB3 initiée, so2 enrichi) — elle est déjà juste.
Dans « Le fil en étapes — récit condensé », l'étape 1 (P10 en cours) se précise :

> **Étape 1 (P10, en cours)** : les briques arment le démonstrateur (P9 ✔), puis la TBox exposition : règles de filtrage et postures deviennent des données du parc (M1), l'implicite du moteur devient visible (`linkage`) et formalisable par proposition au sas — le D de DKG à l'œuvre : l'assistant propose l'évolution, l'humain arbitre, le graphe devient maintenable. *(Détail vivant : `Phase_Content` P10.)*
---
---



Cette page représente les cas d'usage métier cyber mis en place dans ce démonstrateur.
Il s'agit d'un assistant SOC, il ne remplace pas l'humain.
Une sélection de fonctionnalités de l'assistant a été retenue et décomposée en 3 contenus :
![[ROADMAP#scenarii]]

Les scenari servent de fil directeur à la construction des phases, le développement des spécifications et exigences, la mise en place des jeux de données permettant à l'application d'illustrer ces fonctionnalités (avec le feed — permettant le reset et rejeu à des fins didactiques), et enfin de construire l'architecture.

> **Structure du récit (règle de domiciliation)** : ce document déclare le **quoi-pour-l'humain** — missions, assistances, régimes d'écriture, récit. Le *comment* (couches, vocabulaire, frugalité structurelle, conventions de calcul) vit dans ARCHITECTURE ; les exigences et recettes vivent dans les specs. Et la règle de fin de vague : **une vague passée se résume (figée), la vague en cours seule se détaille — un général par vague, un détail par phase** ; à la clôture, le détail se condense en résumé et tout contenu de design migre vers ARCHITECTURE ou vers la spec de son cadrage.

# 1. Découpage macro des activités du SOC

Chaque scope SOC porte ses missions de l'analyste : les actes métier que l'assistant doit aider à accomplir. Une mission est un besoin humain stable ; les assistances (section suivante) sont les projections de l'outil sur ces missions et sur le socle lui-même, et se développent vague après vague.

## SOC_1 — identification et hiérarchisation des vulnérabilités (V1 → V4)

- **M1 — État des lieux** : maintenir la carte du parc machine & réseau (ajouter, modifier l'architecture du parc). Livrable : ABox TLP:RED à jour (actifs, composants, topologie). Régime d'écriture : **direct opérateur** — écriture graphe validée SHACL, provenance + horodatage, pas de boucle HITL (l'humain écrit lui-même).
- **M2 — Sources externes** : maintenir la liste des sources externes utiles pour identifier les vulnérabilités. Livrable : catalogue curaté `external_sources` (TLP:CLEAR) + deltas filtrés. Régime d'écriture : **gouverné** — ajout/retrait de source = décision opérateur journalisée.
- **M3 — Confrontation** : croiser M1 × M2 pour identifier, hiérarchiser et recommander. Livrable : findings + bilan hiérarchisé (CVSS, CISA KEV, exposition WAN, EOL) + **playbooks de remédiation détaillés** (amorce SOAR, acté 17/11). Régime d'écriture : **lecture seule** pour le diagnostic ; les recommandations sont des propositions, jamais d'écriture graphe.
- **Analyse de l'exploitabilité** et **mise en œuvre des mitigations** : levers de M3, détaillés en vague 4 (§5, Général).
- **Analyse du risque** : mission à qualifier au cadrage.
## SOC_2 — conformité réglementaire (V5, à cadrer)

Vérifier la conformité du parc aux obligations réglementaires (RGPD, NIS2), produire les preuves d'audit et porter les taxonomies multilingues (SKOS, i18n). Le durcissement technique reste une posture (SOC_1) ; la conformité réglementaire est un périmètre distinct, avec ses propres registres TLP:CLEAR. Missions détaillées au cadrage V5.

## SOC_3 — surveillance et corrélation (V6, à cadrer)

Surveiller en continu les événements du parc (ingestion de logs par deltas), corréler les événements entre eux et avec les findings existants, tenir la montée en charge (seuils, abaques). Missions détaillées au cadrage V6.

# 2. Opportunités pour l'assistant IA

L'assistant n'aide pas seulement les missions SOC de l'analyste : **le DKG lui-même est un bien commun qu'il faut entretenir**. Les assistances se répartissent donc en **deux familles** :

- **Famille A — gouvernance du DKG** : maintenir les graphes vivants, cohérents et sobres (TBox, ABox interne, ABox externe). C'est la gestion du socle, moins visible dans la fonction SOC mais indispensable : un graphe sale dégrade silencieusement toutes les missions.
- **Famille B — la boucle SOC de l'analyste** : les huit assistances du quotidien (acté 18/11/2026).

Chaque assistance se développe **par étages** (détection mot-clé v0 → NER local → embeddings → modèle local fine-tuné) et **au fil des vagues** : cette section porte la définition et le statut ; le **récit de développement** d'une assistance absente ou initiée vit dans la vague ou la phase qui le porte (voir le récit ci-dessous). Toutes obéissent à la même loi : **aider, jamais décider ni écrire** — la proposition passe par le sas (`hitm_gateway`), l'écriture validée est SHACL, l'humain arbitre.

## Famille A — gouvernance du DKG (le bien commun)

**AA1. Cohérence de la TBox dans ses évolutions** (rôle *Gardien TBox*). La TBox est la garante du sens : toute évolution du vocabulaire (nouvelle classe, nouvelle propriété, alignement entre concepts) est supervisée. L'assistant contrôle les propositions d'enrichissement (vocabulaire déclaré, doublons, axiomes, domaines/ranges), recommande des alignements (SKOS, `owl:equivalentProperty`) et garde l'ontologie-avant-sources : une source externe ne peut pas imposer une structure, elle propose, l'humain tranche via la boucle HITL. *Ce que l'assistant ne fait jamais* : écrire dans la TBox Master sans approbation.

**AA2. Cohérence de l'ABox interne dans ses évolutions** (rôle *Gardien ABox*). Le parc décrit par l'opérateur recèle des liens implicites non formalisés : un littéral textuel qui désigne un service, un composant mentionné sans être rattaché, une topologie lisible entre les lignes. L'assistant détecte ces implicites, propose un delta ABox avec **preuve et confiance** (vocabulaire TBox uniquement), soumet à la boucle HITL ; après approbation, **le pass SPARQL formel prime** sur le mot-clé. Les décisions humaines (approbations comme rejets) nourrissent l'audit trail — la matière première du détecteur v1. *Ce que l'assistant ne fait jamais* : enrichir le parc en dehors du sas, ni au-delà du vocabulaire TBox.

**AA3. Cohérence et sobriété de l'ABox Externe** (rôles *Gardien TBox* + moteurs d'ingestion). Profiter des communs (CTI, EOL, référentiels de durcissement) sans réinventer, **sans charger les référentiels complets en local** : filtrage frugal à haute densité sémantique, ingestion par deltas idempotents, séparation des sources par origine (namespace dédié), chaque donnée porte sa source. La **contrainte de discrétion** s'applique ici : des requêtes trop ciblées sur les sources publiques divulgueraient indirectement la composition du parc privé — capture périodique large, croisement en local, jamais côté source. *Ce que l'assistant ne fait jamais* : requêter une source publique par actif du parc.

## Famille B — la boucle SOC de l'analyste (huit, acté 18/11/2026)

**AB1. Réévaluation de l'existant** : la valeur d'une source ne réside pas que dans ses nouvelles lignes, mais dans ses **changements d'état** — un CVE déjà connu qui passe en CISA KEV, un CVSS réévalué, une date EOL annoncée, un exploit rendu public. L'assistant détecte le delta de **statut** et ré-agit sur la priorisation des findings existants, distinct de l'import du nouveau.

**AB2. Suivi des remédiations et clôture vérifiée** : après implémentation d'une mitigation, confronter l'état revendiqué du parc au graphe — finding réellement clos ? **régression** (rollback, composant vulnérable réintroduit) ? Dette : findings ouverts par âge, MTTR, taux de recouvrement.

**AB3. Analyse d'impact préalable (what-if)** : avant un ajout/modification du parc (M1), simuler l'impact en lecture seule — « si j'expose ce service sur cette zone, quels findings/expositions en résultent ? ». La confrontation M1×M2 jouée en prospective, avant l'écriture opérateur.

**AB4. Hygiène et fraîcheur du graphe parc (M1)** : actifs orphelins, composants sans version ni source, état des lieux périmé (dernier scan daté de X jours), incohérences topologiques. Sans cette assistance, les recommandations M3 se dégradent silencieusement.

**AB5. Santé du catalogue de sources (M2)** : fraîcheur des deltas par source, volumétrie utile vs bruit, sources muettes ou redondantes → recommandations d'ajustement du catalogue. La métrologie de M2, alignée sur la sobriété.

**AB6. Bilan de posture et tendance** : consolidation périodique (semaine/mois) — évolution des findings par sévérité, courbe de dette, KPI de posture remédiable. L'état de sortie de la boucle quotidienne, adressable à une revue de direction.

**AB7. Assistance à la configuration du firewall** : les règles de filtrage conditionnent l'**exploitabilité** des vulnérabilités — un CVE critique sur un service isolé par un firewall strict n'appelle pas la même urgence que le même CVE exposé sur le WAN. L'assistant (a) importe l'état des règles de filtrage comme donnée du parc (M1), (b) hiérarchise les findings M3 selon l'exposition réelle (présence ≠ exploitabilité), (c) détecte règles permissives, redondantes ou obsolètes, et (d) **recommande** un durcissement, simulable par le what-if. **Recommandation uniquement** : l'écriture de règles firewall est un acte opérateur ; leur automatisation relève du SOAR (V8).

**AB8. Assistance au durcissement des systèmes d'exploitation** : même mécanique que le firewall, appliquée à la configuration des OS — Linux, Windows, iOS, Android. Les référentiels publics de durcissement (ex. CIS Benchmarks, guides ANSSI) sont des **sources** à cataloguer (M2, TLP:CLEAR) ; la posture de configuration de chaque actif est une **donnée du parc** (M1, ABox Interne, TLP:RED). L'assistant confronte l'une à l'autre : détection des écarts (drift), hiérarchisation par surface d'attaque réellement ouverte, **recommandation** de durcissement, simulable par le what-if. **Frontières** : recommandation uniquement (l'automatisation relève du SOAR, V8) ; le durcissement est une posture technique, pas une conformité réglementaire (SOC_2) ; la capture des référentiels est générique, la confrontation est locale.

## 3. Statut cumulé des assistances (au 2026-12-17, vague 4 en cours — P10 initiée)

Légende : ◻ absente · 🚧 initiée (un étage fonctionne) · ✔ finalisée (recettée sur son étage cible).

| #   | Assistance                               | Famille     | Statut     | Acquis en                                                                       | Récit de développement porté par                                              |
| --- | ---------------------------------------- | ----------- | ---------- | ------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| AA1 | Cohérence TBox (Gardien TBox)            | Gouvernance | 🚧 initiée | V1 (évolutions sous contrôle humain), V2 (approbation d'ajout TBox via HITL)    | V4/P9-P10 (vocabulaire exposition), P11+ (alignements, modèle local v1)       |
| AA2 | Cohérence ABox interne (Gardien ABox)    | Gouvernance | 🚧 initiée | V3 (détection mot-clé v0, HITL journalisé : merge/reject)                       | P11+ (modèle local v1 sur l'audit trail, pass formel premier)                 |
| AA3 | Sobriété ABox Externe                    | Gouvernance | 🚧 initiée | V2 (TLP, sources externes), V3 (filtrage frugal), V4 (EOL par delta idempotent) | P10+ (référentiels durcissement frugaux), continu (métrologie)                |
| AB1 | Réévaluation de l'existant               | Boucle SOC  | 🚧 initiée | V2-V3 (findings CVE/KEV), V4 (étoffe EOL)                                       | P9 (étoffe CVE+KEV+EOL), P11 (réévaluation post-mitigation, étape 3)          |
| AB2 | Suivi des remédiations, clôture vérifiée | Boucle SOC  | ◻ absente  | —                                                                               | P11 (étape 4 : clôture, MTTR, régression)                                     |
| AB3 | What-if                                  | Boucle SOC  | ◻ absente  | —                                                                               | P10 (requêtes d'atteignabilité), P11 (étape 3 : simulation lecture seule)     |
| AB4 | Hygiène et fraîcheur du graphe parc      | Boucle SOC  | 🚧 initiée | V1 (validation SHACL systématique)                                              | P10+ (orphelins, fraîcheur des scans, incohérences)                           |
| AB5 | Santé du catalogue de sources            | Boucle SOC  | 🚧 initiée | V3 (catalogue curaté + ratios distant/local/RAM)                                | P10+ (fraîcheur, bruit, sources muettes)                                      |
| AB6 | Bilan de posture et tendance             | Boucle SOC  | 🚧 initiée | V3 (bilan NL par findings)                                                      | P11 (consolidation périodique, courbe de dette)                               |
| AB7 | Assistance firewall                      | Boucle SOC  | ◻ absente  | —                                                                               | P10 (modélisation des règles, donnée du parc), P11 (recommandation simulable) |
| AB8 | Assistance durcissement OS               | Boucle SOC  | ◻ absente  | —                                                                               | P10 (modélisation de la posture), P11 (drift, recommandation)                 |

**Règles de lecture** : une assistance initiée fonctionne à l'étage disponible (le mode dégradé est documenté, jamais suspendu) ; une assistance ne passe à ✔ que recettée sur son étage cible au moment de sa vague ; le statut se met à jour **à la clôture de chaque vague**, en même temps que le résumé figé.

# 4. Contenu des scenarios so1..so3 _(remise a jour fin de phase)_


Chaque scénario suit le même patron, en cinq temps :

1. **La situation** : un acteur humain (persona : foyer, startup, PME, ETI), un terrain, un enjeu de sécurité compréhensible. *C'est l'histoire.*
2. **La donnée à construire** : ce que le DKG doit contenir pour que la situation existe — fonds de recette, seed (ABox du parc, TBox requise), sources externes à capturer. *C'est la matière du jeu ; elle vit dans le seed et se reset.*
3. **L'assistance qui se joue** : la (ou les) assistance(s) des familles A et B mobilisées, à leur étage disponible — avec le mode dégradé si l'étage cible manque. *C'est la fonction.*
4. **L'observable de démo** : ce que l'humain voit dans l'application — un graphe, un finding, une proposition HITL, un rapport. *C'est la preuve visuelle.*
5. **La recette** : la commande documentée et le résultat attendu, figés dans la spec de la phase. *C'est le contrat.*

## Commun des scénarios

- **TBox initiale**, observable en TTL et en graphe.
- Liste des ressources externes pré-définies, activables en un clic : MITRE, bulletins ANSSI, CISA KEV, NVD NIST.
- **Manipulations types de l'utilisateur** : observation de la TBox initiale → lancement de l'analyse, qui **ne donne rien tant que les sources externes n'ont pas été sélectionnées** → sélection frugale des données externes au plus proche sémantique du parc (l'ABox Externe se construit, propositions d'évolution TBox et ABox soumises au SOC ; la TBox n'évolue que si acceptée) → lecture du bilan NL de l'assistant, avec lien vers la représentation en graphes superposés → dans le bilan, on observe la **différence entre analyse formelle et implicite**.
- Assistances mobilisées par ce parcours commun : **AA1**, **AA3**, **AB1**, **AB4**, **AB5**.
- **La lecture des graphes superposés** : comme des calques transparents sur une carte — le calque SI interne (TLP:RED), le calque CTI externe (TLP:CLEAR), le calque modèle et règles (TLP:AMBER) ; leur superposition fait apparaître des connexions invisibles à l'œil nu.
## so1 — Scénario familial


- **Situation** : un foyer, un enjeu de sécurité compréhensible sans jargon. **Mode agent conseil** inclus : avant toute installation d'un nouveau logiciel, l'assistant évalue la réputation du dépôt, les failles associées, et propose des alternatives sûres — la confrontation M1×M2 jouée _en prospective_ (assistance **AB3**, what-if).
- **Donnée à construire** : parc figé de **cinq actifs hétérogènes** — un PC Windows 10 (partage SMB), un PC Fedora 44 (serveur Plex exposé sur le WAN), une caméra IP (Telnet ouvert), une tablette Android, un thermostat à API (ABox interne en seed, TBox initiale) ; sources externes activées sur les composants réels du parc.
- **Assistance qui se joue** : AA3 (sélection frugale des sources — capture large, croisement local, jamais requêtée par actif), AB1 (étoffe des findings), AA1 (propositions d'évolution TBox arbitrées par le SOC), AB3 en prospective (conseil avant installation).
- **Observable de démo** : le **graphe du foyer** (5 actifs × composants × topologie) qui se construit, puis les **graphes superposés** (parc × ABox Externe × findings) ; le bilan NL de l'assistant, où se lit la différence entre analyse formelle et implicite.
- **Recette** : à figer au cadrage du scénario (réseau local simulé, aucune télémétrie réelle du foyer).
## so2 — Scénario PC individuel (pilote de la vague 4)

- **Situation** : un PC individuel, avec un serveur **SMBv1** — composant en fin de support.
- **Donnée à construire** : seed ABox interne (PC + serveur SMBv1) ; catalogue sources CVE / CISA KEV / EOL ; fonds de recette dédié (`eol_fonds_recette.ttl`, pas le volume Master).
- **Assistance qui se joue** : **AA3** (delta EOL idempotent, chaque donnée porte sa source) et **AB1** (étoffe CVE + KEV + EOL des findings) ; recommandation en mode dégradé (**templates figés** — socle llm_bridge livré et recetté le 17/12, moulage P10) ; en P10-P11 : AB3 (what-if) et AB2 (clôture vérifiée).
- **Observable de démo** : findings hiérarchisés avec date EOL sourcée ; en P11, le rapport vulnérabilité × exploitabilité par contexte (CTXT1/CTXT2/CTXT3).
- **Recette** : recette backend (19 routes, `vue_recette_backend.md`) + ingestion du delta EOL sur fonds — l'étape 1 du fil directeur (§6).

## so3 — Scénario scan du PC local

- **Situation** : le parc n'est pas figé ; il est **scanné à partir du PC hôte** de l'application — démo dynamique qui s'adapte au contexte réel de l'auditoire. *C'est le côté démonstratif convaincant.*
- **Donnée à construire** : outillage de scan local (à cadrer : périmètre, format de sortie, mapping vers l'ABox interne), puis sources externes sur les composants découverts.
- **Assistance qui se joue** : AB4 (hygiène et fraîcheur du graphe parc), AA2 (implicites du scan à formaliser), AB5 (santé du catalogue).
- **Observable de démo** : graphe parc actualisé sur le contexte réel, findings sur les composants réellement présents.
- **Recette** : à cadrer (dépend de l'outillage scan — proposition : ne l'ouvrir qu'en fin de vague 4).



# 5. Vagues passées (figées)

> Rappel de la règle : ces résumés sont figés — **un discours unifié par vague**, sans décomposition par phase : c'est l'intégration qui fait le récit. Tout ajout s'écrit dans la vague en cours ; le design vit en ARCHITECTURE, les contrats dans les specs.

**V1-V3 — la montée intégrée.** Le démonstrateur s'est construit comme une seule histoire : les standards W3C d'abord (TBox OWL2, SHACL sous CWA, SSOT) ; le parc privé ensuite (ABox Interne TLP:RED — actifs, composants, topologie) ; les communs qui entrent frugalement (NVD, CAPEC, CISA KEV en deltas TLP:CLEAR, NER air-gapped sur le textuel) ; la superposition qui fait apparaître les risques invisibles (rapprochement sémantique cosinus, inférence locale, bilan NL) ; la gateway qui garantit la ségrégation TLP cross-zone avec audit ; enfin le SOC résidentiel qui se joue sur cinq actifs hétérogènes du foyer — inventaire, exposition WAN, rapport de remédiations. Chaque vague a rejoué et consommé la précédente : le démonstrateur des chapitres 1..N, jamais le chapitre isolé. Le terrain du foyer ainsi constitué vit au §4 (so1 en est l'héritage direct).

# 6. Vague en cours _( 4 )_ 

### Général de la vague
> Rôle : **fil directeur du développement des phases P9, P10 et P11** et matière première de la piste didactique.
> Il consomme uniquement des briques PASSED au moment où il les mobilise (loi de séparation brique/application, Roadmap § 4.bis) ; à chaque étape, le mode dégradé disponible est indiqué.
> Le fil consomme les assistances des deux familles (statuts ci-dessus) et la frugalité structurelle (voir ARCHITECTURE).
> 
### Niveau haut de la vague : assistances et scénarios illustrateurs

| Phase             | Assistances à intégrer                                                                                                                                            | Scénario illustrateur                                                                 | Détail vivant                                               |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| **P9** ✔ PASSED (17/12) | **AA3** + **AB1** (EOL, delta idempotent) ; AA2 consolidée par le journal M1 ; recommandation en mode dégradé (socle llm_bridge, templates figés)                                                              | **so2** (PC + serveur SMBv1)                                                          | `00-Projet/phases/Phase9/Phase_Content.md` (historique) + spec P9 rév. 5 |
| **P10**           | **AA1** (vocabulaire exposition sous gouvernance TBox) ; **AB7** et **AB8** s'initient (règles et postures = données du parc) ; **AB3** s'initie (atteignabilité) | **so2** enrichi des règles/postures du parc                                           | `Phase_Content.md` de P10 (au cadrage) + specs P10          |
| **P11**           | **AB2**, **AB3**, **AB6** finalisées ; **AB1** (réévaluation post-mitigation)                                                                                     | **so2** (rapport CTXT1/CTXT2/CTXT3, boucle remédiation, régression) ; **so3** (démo dynamique) | spec P11                                                    |


Nouvelles notions : le rapport évolutionné (livrable nouveau)

**Les trois contextes d'exposition de la vague — déclarés ici (leur domicile)**. Un contexte est l'environnement de contrôle d'un actif : 
- **CTXT1 — exposé** (service accessible depuis le WAN), 
- **CTXT2 — filtré** (même service, isolé par un filtrage strict), 
- **CTXT3 — durci+filtré** (filtré, plus posture de durcissement). Ils incarnent la nuance présence ≠ exploitabilité : 
	- la même vulnérabilité, trois environnements de contrôle, trois priorités. 
	  Le terrain du foyer (§4, so1) les incarne : 
		  le serveur Plex exposé sur le WAN (CTXT1), 
		  le partage SMB (CTXT2), 
		  la caméra IP en Telnet, 
		  service legacy non maintenu (CTXT3).

Deux colonnes par finding — vulnérabilité × exploitabilité :

| Contexte             | Vulnérabilité          | Exploitabilité                         | Priorité        |
| -------------------- | ---------------------- | -------------------------------------- | --------------- |
| CTXT1 — Exposé       | Critique (CVE+KEV+EOL) | **Élevée** (WAN accessible, non durci) | P1 — urgent     |
| CTXT2 — Filtré       | Critique (identique)   | **Réduite** (filtrage strict)          | P3 — sous seuil |
| CTXT3 — Durci+filtré | Critique (identique)   | **Nulle** (filtré + durci)             | P4 — surveiller |

La hiérarchisation devient différenciée : CTXT1 remonte seul en tête.
*La même donnée, une priorisation enfin exploitable.*

#### Fait P9 — les briques arment le démonstrateur (clôturée le 2026-12-17)
Les trois briques cœur sont livrées et recettées, aucune intégration applicative dans le palier : le **sas hitm_gateway** garantit les régimes d'écriture (M1/M2/HITL, audit trail) ; l'**intégration EOL** ingère par delta idempotent (fonds TLP:CLEAR, chaque donnée porte sa source) et étoffe les findings du triptyque CVE+KEV+EOL ; le **socle llm_bridge** propose en mode dégradé, lecture seule, jamais d'écriture. L'acte d'intégration a été rejoué de bout en bout le 17/12 : audit du terrain `so2` → finding « Windows 7 » étoffé de sa date EOL sourcée (2020-01-14, Microsoft Lifecycle) → recommandation dégradée (`tpl_durcissement`, régime HITL, run null). Le graphe dit, la passerelle garantit, le propositionneur propose, l'humain décide. Le moulage du LLM et le raccord exposition (rôle AA2) ouvrent P10. *Détail figé : `Phase_Content` P9 (historique), Synthèse de Clôture § 7.*

#### Fait Phase 8 
Le SOC résidentiel se joue : 
- l'agent explorateur capture frugalement les communs (MITRE, CVE) en deltas TLP:CLEAR ; 
- le **Gardien TBox** analyse l'écart ontologique et formule une proposition d'enrichissement ; 
- l'**analyste humain** valide, amende ou rejette via le dashboard (HitM) ; 
- la **confrontation** croise les menaces validées avec la cartographie TLP:RED du foyer, pendant que 
- le **simulateur** trace les abaques de performance — Green-by-Design. 
Aucune donnée TLP:RED brute ne fuit vers les flux externes : la corrélation est sémantique et locale.

### Le fil en étapes — récit condensé

- **(P9 ✔ 17/12, P10 en cours)** : les briques arment le démonstrateur — ingestion EOL sourcée, sas hitm_gateway, recommandation dégradée (toutes trois livrées, recettées et enchaînées en un acte d'intégration PASS le 17/12), puis TBox exposition. _Détail vivant : `Phase_Content` de P10 ; P9 est figé (historique)._
- **(P10, en cours)** : les briques arment le démonstrateur (P9 ![✔](https://cdn.jsdelivr.net/gh/jdecked/twemoji@16.0.1/assets/72x72/2714.png)), puis la TBox exposition : règles de filtrage et postures deviennent des données du parc (M1), l'implicite du moteur devient visible (`linkage`) et formalisable par proposition au sas — le D de DKG à l'œuvre : l'assistant propose l'évolution, l'humain arbitre, le graphe devient maintenable. _(Détail vivant : `Phase_Content` P10.)_
- **(P11)** : le rapport évolutionné — deux colonnes par finding, hiérarchisation différenciée par contexte (la table ci-dessus).
- **(P11, cœur du récit)** : la boucle de remédiation — recommandation, what-if en lecture seule, **application opérateur seule**, réévaluation : l'exploitabilité de CTXT1 tombe à zéro, la vulnérabilité **reste tracée**. Illustration exacte de présence ≠ exploitabilité.
- **(P11)** : clôture vérifiée — finding clos, MTTR mesuré, dette à jour ; et **régression** : un rollback qui réintroduit l'exposition **réouvre** le finding. Le graphe continue de veiller après la clôture.

### Synthèse : étapes ↔ phases et briques

| Étape | Consomme | Mode dégradé si brique absente | Phase |
|---|---|---|---|
| 0 | Démonstrateur P8 tel quel | — | Acquis |
| 1 | Intégration EOL · hitm_gateway · llm_bridge · TBox exposition (P10) | llm_bridge : templates figés | P9, puis P10 |
| 2 | Rapport vulnérabilité×exploitabilité · métrique d'exploitabilité · hiérarchisation par contexte | Détection mot-clé v0 sur l'exposition | P11 |
| 3 | What-if (requêtes d'atteignabilité P10) · réévaluation · boucle opérateur | What-if = requêtes SPARQL existantes en lecture seule | P11 |
| 4 | Clôture vérifiée · MTTR · détection de régression | Suivi manuel, dégradation assumée (assistance v0) | P11 |

**Règle de non-dérive** : le scénario ne mobilise jamais une brique non PASSED au moment de son étape ; si une brique manque, l'étape se joue en assistance v0 documentée — jamais suspendue.

Les exigences issues de ce fil directeur sont toutes tracées dans les specs : cadrage P9 rév. 5 (`SPC-FWK-P9-Briques_Coeur_01`, 10 EXG, clôture 17/12), vague EOL P10 (`SPC-FWK-P10-EOL_01`), et à venir : specs P10 (modélisation exposition, métrique) et P11 (rapport, boucle, clôture).

### Recette de bout en bout (lecture d'étapes)

|Étape|Commande (préfiguration)|Résultat attendu|
|---|---|---|
|1|Ingestion du delta EOL + saisie opérateur des règles/postures (M1)|Graphe mis à jour, SHACL vert, date EOL sourcée|
|2|Génération du rapport|Table vulnérabilité×exploitabilité par contexte, CTXT1 en tête|
|3|What-if puis écriture opérateur puis réévaluation|Exploitabilité CTXT1 → nulle, vulnérabilité toujours tracée|
|4|Rollback simulé|Finding CTXT1 réouvert, régression détectée|

Chaque recette détaillée (curl + résultat attendu) sera figée dans la spec de la phase concernée, conformément au protocole de l'atelier 01.1.