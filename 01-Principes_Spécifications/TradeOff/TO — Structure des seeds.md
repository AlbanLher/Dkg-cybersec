---
cssclasses: doc-projet
TLP: CLEAR
---
_(données de référence réinitialisables)_

**Question** : où vivent les seeds (jeux de données de référence remis en place à chaque réinitialisation du terrain) et les registres transversaux non-graphe ? · **Ouvert** : 2026-12-15 · **Décidé** : 2026-12-15, rév. 1
**Statut** : ✅ Arbitré — option B+ · **Réouverture** : sur fait nouveau (nouveau critère, nouveau scénario, besoin d'un reset en une commande) —
compléter la matrice en rév. n+1 dans ce fichier, ne jamais créer un doublon.

## Contexte

La pyramide de données assumée (carte 02) : 
**Master** (étalon vivant, consolidé en delta direct, rejeu témoin) → **Seed** (point de départ réinitialisable : TBox étalon partagée + ABox d'instance par scénario + registres non-graphe) → **Workset** (terrain d'exécution, seul espace écrit par la démo, reset depuis le seed). Le registre des sources externes (`external_sources_compliance_registry.json`, présenté en `Input_Phases/Phase8_Compliance/`) est transversal : sa localisation contredit sa durée de vie (règle « durée de vie des données », carte 02).

## Matrice critères × options (rév. 1, 2026-12-15)

| Critère                  | A · dossier `Seeds/` dédié         | B · tags git + registres      | C · seeds générés par script  |
| ------------------------ | ---------------------------------- | ----------------------------- | ----------------------------- |
| Lisibilité didactique    | 🟢 forte                           | 🔴 faible (concept implicite) | 🟡 moyenne (indirection)      |
| SSOT / non-duplication   | 🔴 graphs en 2 exemplaires, dérive | 🟢 rien de dupliqué           | 🟢 régénérés depuis le Master |
| Impact config.py / rejeu | 🟡 nouvelles constantes            | 🟢 nul                        | 🟡 constantes + script        |
| Frugalité                | 🔴 copies sur disque               | 🟢 zéro poids                 | 🟢 à la demande               |
| Durée de vie / 5S        | 🟡 un étage de plus                | 🟢 rien à maintenir           | 🟢 script idempotent          |
| Charge de dev            | 🟢 faible                          | 🟢 quasi nulle                | 🟡 builder + recettes         |
| Réversibilité            | 🟢                                 | 🟢                            | 🟡 script à maintenir         |

## Arbitrage : **B+** (décidé 2026-12-15, Alban l'Hermine)

Le seed **graphique** = les tags git existants (`phaseX-vN`), déjà la mécanique réelle du rejeu : zéro duplication, zéro poids. Le « + » explicite ce que B laissait implicite :
1. les **registres transversaux curés** déménagent dans un dossier dédié    (`external_sources_compliance_registry.json` le premier) ;
2. la **doctrine du seed est écrite en toutes lettres** dans la carte 02    (trois étages, reset documenté, une TBox / N ABox).
**Motif** : choix le plus frugal et le plus réversible — rien de détruit, tout tracé ; la duplication de graphs (A) est une future pollution à
auditer (leçon des 3 cas de pollution Master) ; le script (C) devient une EXG du cadrage si le besoin d'un reset en une commande émerge.

## Répercussions posées (chantier 5)

- `core/config.py` : constantes du dossier registres ;
- `Input_Phases/Phase8_Compliance/` : le JSON sources déménage ;
- carte 02 (README 02-Donnees) : doctrine finale ; CARTE §3 : ligne TradeOff/ ;
- passe specs : fichiers citant les anciens chemins ;
- NonReg au plancher courant — geste structurel, aucun contrat touché.

## Faits nouveaux (section ouverte, alimentée à la réouverture)
- (15/12, rév. 2) Découverte : une couche seed existe déjà dans le SSOT (`Input_Phases/Phase8_Compliance/seed/`, TLP-segmenté, consommé par l'init du workset). B+ reformulé : tags git = rejeu des phases ; répertoires `seed/` = réinitialisation du terrain. Les deux coexistent.
- Question ouverte : le workset doit-il être validé SHACL au chargement (la graine SHACL existe au seed mais n'est pas consommée) → cadrage P10.
- Artefact mixte : `Registres/external_sources_compliance_registry.json` contient `household_assets` (terrain P8) en plus des registres de   sources → candidat scission au cadrage P10. URLs vides (offline-first) : vraies URLs publiques à considérer.