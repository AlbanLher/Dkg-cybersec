# REVUE_ARCHI-P10-Exposition — Modélisation de l'exposition

> À poser en `00-Projet/phases/Phase10/REVUE_ARCHI-P10-Exposition.md`.
> **Contrat** : `VUE_EXIGENCES_LLM` fraction `[CONTEXT: REVUE_ARCHI]` — proposition + recommandation motivée, **jamais décision** ; l'humain tranche, puis le texte de traçage (§5) se pose.
> **Corpus de référence** : ARCHITECTURE §3 (canon vocabulaire) et §8 (TSV) ; SPC-FWK-P10-Exposition_01 rév. 1 (contrat à réaliser) ; registry_exigences v2.31 (125 EXG) ; Phase10_content (backlog actif : brique 1 TBox exposition).
> **État des lieux** : cadrage clos `2a589e5`+`714ffd4` ; 146 passed ; registre des modules sans anomalie ; 7 EXG P10 déclarées, ancrage tests attendu à l'implémentation.

## 1. Le nœud de décision

La métrique (`MET_1`) exige : `atteignable ? × (sévérité × facteurs de contrôle)`, avec l'atteignabilité définie comme « un chemin **zone × règle de filtrage × service exposé** vers le composant vulnérable » (ARCHITECTURE §2, conventions de calcul). Aujourd'hui, seul le **littéral** `dkg:exposesService` ("SMBv1") existe sur l'Asset ; il n'y a ni classe `Service`, ni règle de filtrage modélisée, ni posture. Trois questions d'architecture en découlent :

1. **Le joint** : sur quoi la requête d'atteignabilité (`REQ_1`) s'appuie-t-elle — un littéral, une entité première classe, ou un replay natif firewall ?
2. **La porte d'entrée des données** (régime d'écriture) : re-saisie opérateur M1 via `hitm_gateway` (SHACL), export/replay d'une configuration, ou capture de terrain ?
3. **La cohabitation avec l'existant** : le littéral `exposesService` (plancher de jointure `TBX_1`) survit-il, et sous quel régime (dépréciation progressive) ?

## 2. Table critères × options

| Critère | **OPT-1 — Service première classe + règles données du parc** | **OPT-2 — Littéral généralisé (TBox minimale)** | **OPT-3 — Replay natif firewall (nftables)** |
|---|---|---|---|
| **Joint graphe** (`REQ_1`) | Chemin formel `Asset --exposes--> Service --providedBy--> SoftwareComponent --porte--> Vuln` ; booléen SPARQL déterministe, langue-neutre | Joint par coïncidence de chaînes (comme l'EOL moteur) ; fonctionnel mais fragile (homonymies, variantes) | Joint sur le modèle nftables (chaînes, priorités) ; puissant mais surdimensionné pour un booléen |
| **Impact TBox / régimes d'écriture** | +1 classe, +2-3 propriétés (AMBER, promotion gardien) ; règles/postures = **instances ABox Interne (RED), saisie M1** SHACL-validée — cohérent avec M1 du TSV (« operator DIRECT graph writes ») | Aucune évolution TBox ; les règles restent… sans domicile sémantique (contredit la loi « le formel prime ») | Schéma nftables complet à modéliser ; l'import est un **flux**, pas une saisie — frôle le régime M2 sans en avoir la gouvernance |
| **Frugalité** (triplets, RAM, lot) | Ordre de grandeur : ~10-20 triplets par actif exposé, ~5 par règle — trivial pour l'abaque | Le plus frugal (0 triplet nouveau) | Lourd : priorités, chaînes, handles — coût de modélisation x5 pour un usage (binaire) qui n'en a pas besoin |
| **Charge de dev** | Moyenne : SHACL sur les nouvelles formes + requête d'atteignabilité + saisie M1 ; **réutilise `hitm_gateway` tel quel** (PASSED) | Faible à court terme, **mais rejette la charge sur P11+** : la formalisation (LKG_2) devient impossible (rien à formaliser), l'homonymie reste | Forte : parseur/export, différences d'implémentation par constructeur, recette complexe |
| **Réversibilité / idempotence** | Règles = données du parc : purge/reset du workset standard ; chaque instance porte provenance + timestamp M1 | Rien à purger… rien à tracer non plus | Replay = ré-ingestion à chaque sync ; idempotence à démontrer par famille de box |
| **Chaîne de formalisation** (`LKG_2`, `LLM_1M`) | **Seule option qui l'arme** : le delta proposé (créer l'entité Service, relier le composant) a une cible formelle ; l'homonymie contextuelle se joue sur `Service` (deux services homonymes = deux individus distincts + contexte différenciateur) | L'implicite reste implicite — le « D de DKG » s'arrête au constat | La formalisation n'a pas de sens (déjà formel, mais dans le vocabulaire du constructeur, pas du canon `dkg:`) |
| **Conformité au canon des natures** (§3) | ✔ règle = **donnée** (source = le parc, M1) ; requête = **moteur** ; la saisie reste à l'opérateur — aucun agent n'écrit | ✔ mais vide de sens structurel — viole « le sens structurel est porté par les relations » (§2) | ✖ le vocabulaire du graphe devient un calque du vocabulaire constructeur, pas le canon |
| **Témoin foyer / scalabilité** | Le témoin (ABox sans exposition) reste lecture pure — rien ne change pour lui | Idem | Idem, mais l'export devient une exigence implicite du terrain |

## 3. Répercussions en cascade (pour l'option retenue — OPT-1 si confirmée)

- **Spec P10 (rév. 2, `mise_a_niveau`)** : figer domaines/ranges/cardinalités (§ table 4 ci-dessous) + le régime d'entrée (M1) + la convention de pondération. Aucune EXG modifiée si les critères tiennent (sinon `arbitrages.json` override, `GOU_4` intact).
- **ARCHITECTURE** : §2 conventions de calcul (le point « à figer en spec au cadrage » devient « figé, arbitrage du [date] ») ; §3 vocabulaire (littéral `exposesService` en dépréciation progressive, plancher toléré) ; §6 flux (saisie M1 des règles/postures) ; §8 TSV (ligne EXPOSITION).
- **Données** : seed so2 enrichi (règles + postures en TTL, doctrine TO_seeds) ; workset réinscriptible inchangé ; Master TBox AMBER + les axiomes promotionnés via le gardien.
- **Code** : `hitm_gateway` inchangé (formes SHACL nouvelles) ; `audit_engine` (champ `linkage`, LKG_1) ; nouvelle requête d'atteignabilité (moteur, docstring `MOTEUR` + EXG) ; `config.py` (chemins SSOT si nouveaux fichiers seed).
- **Tests / vues** : 7 EXG ancrées à l'implémentation (liste ⚠️ 40 → se vide au fil des recettes) ; `mermaid_views` classDiagram TBox + la vue exposition ; registres régénérés.

## 4. Modélisation détaillée proposée (OPT-1) — à figer en spec rév. 2

| Élément | Type | Domaine → Range | Cardinalité | TLP / domicile |
|---|---|---|---|---|
| `dkg:Service` | owl:Class | — | — | TBox Master (AMBER) |
| `dkg:exposes` | owl:ObjectProperty | `dkg:Asset → dkg:Service` | `0..n` (un actif expose 0..n services) | TBox (AMBER) |
| `dkg:providedBy` | owl:ObjectProperty | `dkg:Service → dkg:SoftwareComponent` | `1..n` (fonctionnel : un service tourne sur ≥1 composant) | TBox (AMBER) ; `owl:inverseOf` `dkg:runsOn` |
| `dkg:FilteringRule` | owl:Class (instances = données du parc) | — | — | ABox Interne (**RED**), saisie M1 |
| `dkg:filters` (règle → service) | owl:ObjectProperty | `dkg:FilteringRule → dkg:Service` | `1..n` (une règle cible ≥1 service — par littéral ou URI) | ABox Interne (RED) |
| `dkg:inZone` / `dkg:direction` | DatatypeProperty (URI/chaîne close-world) | `FilteringRule → zone, direction` | `1..1` chacun | ABox Interne (RED) ; vocabulaire fermé (SHACL `in`) |
| `dkg:HardeningPosture` + `dkg:control` | Classe + propriété | `Asset → Posture ; Posture → contrôle (vocabulaire fermé)` | `1..1` posture par actif, `0..n` contrôles | ABox Interne (RED) |
| Littéral `dkg:exposesService` | DatatypeProperty existante | conservé **tel quel** | — | **Plancher de jointure** : dépréciation progressive, le formel prime après proposition approuvée (principe d'articulation n°2) |

**Porte d'entrée (à figer)** : saisie opérateur **M1** via `hitm_gateway` (SHACL-validé, provenance+timestamp) — l'export/replay (OPT-3) est écarté comme voie principale : la box réelle n'a pas d'API canonique, la discrétion AA3 s'oppose à une sonde ciblée, et le terrain so2 est un seed rejouable. *Si* un export existe un jour, il entrera comme **source M2 cataloguée** (même porte que le reste du catalogue), jamais comme schéma du graphe.

**Convention de pondération proposée** (à figer par arbitrage, `MET_1`) :
- `atteignable ?` ∈ {0, 1} — booléen `REQ_1` ;
- `sévérité` = max(CVSS base /10 ; KEV → 1.0 ; EOL `non-supported` → 0.7) — sourcées ABox Externe ;
- `facteurs de contrôle` = produit des facteurs des contrôles actifs fermant le vecteur : {absent = 1.0 ; partiel = 0.5 ; fermé = 0.1}, plancher 0.1 ;
- agrégat d'un contexte = somme des findings exploitables pondérés — **jamais un chiffre absolu**, comparaison CTXT1/2/3 uniquement.

## 5. Texte de traçage (projet — prêt à l'arbitrage humain)

**Entrée `arbitrages.json`** :
```json
{
  "date": "2026-12-18",
  "objet": "REVUE_ARCHI-P10 — modélisation de l'exposition (raccord Service/règles/postures)",
  "decision": "OPT-1 — Service première classe + règles données du parc : dkg:Service (TBox AMBER), dkg:exposes / dkg:providedBy (inverseOf runsOn), dkg:FilteringRule et dkg:HardeningPosture instanciées en ABox Interne (TLP:RED) par saisie opérateur M1 via hitm_gateway (SHACL, provenance+timestamp) ; le littéral dkg:exposesService survit comme plancher de jointure (dépréciation progressive, le formel prime après approbation) ; l'export/replay natif constructeur est écarté comme voie principale (une future exportation entrerait comme source M2 cataloguée, jamais comme schéma du graphe).",
  "motif": "Seule option compatible avec le contrat P10 publié (LKG_2 formalisation des implicites et LLM_1M moulage exigent une cible formelle) ; respecte le canon des natures (règle = donnée M1, requête = moteur, aucun agent n'écrit) ; frugale à la mesure du besoin (~15-25 triplets/actif) ; ouvre l'homonymie contextuelle (deux services homonymes = deux individus + contexte différenciateur) ; rien ne casse rétroactivement (plancher toléré). REVUE_ARCHI-P10-Exposition, table critères x options.",
  "registre": "dry-run attendu selon l'option : OPT-1 → 0 nouvelle / 0 disparue / 0-2 modifiées (mise_a_niveau et figage des conventions suffisent si les critères EXG tiennent) ; GOU_4 : 10 EXG P10 inchangées",
  "specs_impactees": ["SPC-FWK-P10-Exposition_01 (rév. 2 : domaines/ranges/cardinalités + convention de pondération figée)"],
  "revue": "REVUE_ARCHI-P10-Exposition (table critères × options, recommandation OPT-1)"
}
```

**Sections ARCHITECTURE à mettre à jour après décision** : §2 « Conventions de calcul » (figage) ; §3 vocabulaire (dépréciation progressive du littéral) ; §6 flux (saisie M1 des règles/postures) ; §8 TSV (ligne EXPOSITION).

## 6. Recommandation motivée (sans décision posée)

**OPT-1 — Service première classe + règles données du parc.** Motifs en clair :
1. **C'est la seule option compatible avec le contrat déjà publié** : `LKG_2` (formalisation des implicites) et `LLM_1M` (moulage) exigent une cible formelle à proposer ; OPT-2 les vide de sens, OPT-3 les rend étrangers au canon ;
2. **Elle respecte la loi de séparation des natures** : la règle est une donnée du parc (M1), la requête un moteur, l'humain saisit et arbitre — aucun agent n'écrit ;
3. **Elle est frugale à la mesure du besoin** : ~15-25 triplets par actif, contre un schéma nftables x5 pour un booléen ;
4. **Le plancher de jointure survit** : le littéral `exposesService` reste toléré (dépréciation progressive), donc rien ne casse rétroactivement — le témoins foyer et le fonds EOL actuels restent valides ;
5. **Elle ouvre l'homonymie contextuelle** : deux services homonymes = deux individus + contexte différenciateur, exactement la matière de la vision « D de DKG ».

L'humain arbitre — la table, la modélisation §4 et le traçage §5 sont prêts à porter la décision quelle qu'elle soit.