# README — 02-Donnees · les données du démonstrateur

> Carte locale (EXG-FWK-P1-GOU_26) : rôle, inventaire, renvois — le local renvoie au global, jamais l'inverse.

## Pourquoi ce répertoire

La matière du démonstrateur : l'étalon du graphe (le Master), les registres
de référence, les entrées de travail des phases, et le terrain où la
démonstration s'écrit sans jamais polluer l'étalon. Le besoin didactique
structure tout : le rejeu doit être possible, le Master ne se contamine pas.

## Ce qu'il contient

- `Master_Transversal/` — **l'étalon**, cinq zones à l'axe provenance+TLP :
	-  `TLP_AMBER_Socle_TBox` (le socle terminologique — **unique et partagé entre scénarios**), 
	- `TLP_CLEAR_Instances_ABox` (l'externe sourcé, deltas frugaux), 
	- `TLP_RED_Instances_ABox` (le parc), 
	- `TLP_RED_Infered_Graph` (l'inféré du raisonneur P5 : régénéré en delta direct au rejeu ; un`.ttl` vide n'est pas une anomalie — 0 fait déduit au jour J = résultat vrai), 
- `TLP_GREEN_API_Gateway` (les contrats exposés) ; - `Registres/` — **les registres transversaux curés**, non-graphe :   présélection des sources externes publiques (SOC MITRE, EOL, flux CTI) —   le filtrage frugal avant ingestion ;
- `Input_Phases/PhaseX…/` — entrées de travail par phase (scan M1, deltas,
  fonds de recette) ; **durée de vie = la phase** (cf. règles locales) ;
- `Workset_P8/` — **le terrain du démonstrateur** : copies de lecture des
  zones + artefacts runtime (tampon frugal, rapports). Le seul espace que
  la démo écrit ; un terrain par scénario, resettable ;
- ~~`Snapshots_Phases/`~~ — ABROGÉ (rejeu par tags git, `phaseX-vN`) ;
  reliquat purgé le 15/12. Historique : 06-Archives/Snapshots_Phases_Historique.

## Les règles locales

- **La pyramide, trois étages** : **Master** (étalon vivant, consolidé en delta direct, rejeu témoin avant tout commit de zone) → **Seed** (le point de départ réinitialisable du terrain) → **Workset** (le terrain d'exécution, seul espace écrit par la démo) ;
- **Le seed, deux mécanismes assumés (TO_seeds rév. 2)** : le **rejeu des phases** se fait par tags git (`phaseX-vN`) ; 
  Le **point de départ du terrain** est le répertoire `Input_Phases/PhaseX/seed/` (TLP-segmenté : TBox AMBER, ABox RED, CTI CLEAR — EXG-MET-P8-RES_1), consommé à l'initialisation du workset. 
  Le workset se reset depuis le seed, jamais édité depuis la démo. Une TBox, N ABox. 
  Le seed est l'exception à la durée de vie des entrées : il survit à  sa vague, c'est sa raison d'être ;
- **Durée de vie des données de travail** : ce qui sert à développer une brique vit dans `Input_Phases/PhaseX/` ou le workset — jamais dans le
  Master. À la clôture de vague, chacun reçoit son sort explicite : consolidation vers Master ou Registres si valeur pérenne, abrogation tracée sinon. Un dossier d'entrée ne survit pas à sa vague par inertie ;
- **Le workset se reset** : son contenu n'a pas de valeur canonique —  artefacts runtime régénérés, copies rechargées. Reset = recharger depuis le seed, pas nettoyer sélectivement à la main ;
- **Consolidation en delta direct** : tout `.ttl` est régénéré par le rejeu `phases/PhaseX/` puis consolidé en delta vers sa zone Master (fusion
  abrogée) ; un Master jamais rejouable à l'identique = suspect de pollution   manuelle, à auditer, pas à commiter ;
- **Aucun miroir `.md`/`.json` d'un `.ttl`** (dette connue : le raisonneur P5   écrit encore `DKG_ABox_Infered.md` — geste tracé au backlog) ;
- **SHACL sur toute écriture** ; régimes M1/M2/HITL — jamais d'écriture  d'agent hors sas ;
- **Chemins par `core/config.py` uniquement** (SSOT) ; volumes externes en   deltas filtrés, jamais en masse (frugalité).


## Renvois

CARTE_DOCUMENTS §1 et §3 · SCENARIO (pyramide, régimes d'écriture) ·
ARCHITECTURE (zones TLP, frugalité) · `TradeOff/TO_seeds.md` (l'arbitrage
des seeds) · `core/config.py`.