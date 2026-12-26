---
type: spec
reference: SPC-FWK-P10-Exposition_01
revision: 4
titre: Modélisation Exposition & Métrique d'Exploitabilité (TBox · Métrique · Atteignabilité · Moulage)
titre_court: exposition_exploitabilite
description: "Cadrage P10 rév. 1 (18/12) : phase brique — TBox de l'exposition (filtrage AB7, postures AB8), métrique d'exploitabilité conventionnelle, requêtes d'atteignabilité (what-if AB3), chaîne de formalisation des implicites moteur (généralisation AA2), moulage LLM_1 « (b) bornée » (amendement P9 rév. 5 exécuté). Aucune intégration applicative (loi de séparation). 7 EXG nouvelles + 3 vague EOL = 10 EXG en P10, GOU_4 tenu."
phase_code: P10
phase_nom: SOC_1 — Modélisation Exposition & Exploitabilité (vague V4)
statut: 🟡 ACTIVE
portee: TRANSVERSAL
public_vise:
  - Architectes Ontologues
  - Développeurs DevSecOps
  - Analystes CTI / SOC
fichier_source: "ARCHITECTURE.md (§ Conventions de calcul P10, § 3 Vocabulaire canonique) ; SCENARIO.md §6 (contextes CTXT1-3, fil directeur étape 1) ; Phase9_content.md §3.7 (frontière P9/P10)"
mise_a_niveau:
  - "2026-12-18 — rév. 1 : cadrage. Étape 0 close (gatekeeper vert : P9 PASSED, plancher 146, registre v2.30 ; QO n°1 close en trois couches ; QO n°2 close : moulage « (b) bornée » ; garde-fou croissance §4.bis du Phase_Content). Périmètre complet en une phase (arbitrage opérateur 18/12), 10 EXG P10, GOU_4 tenu."
  - "2026-12-18 — rév. 2 : figage REVUE_ARCHI-P10 (OPT-1) : domaines/ranges/cardinalités de la modélisation exposition (table §4 de la revue), porte d'entrée M1 via hitm_gateway, convention de pondération figée (sévérité = max(CVSS/10, KEV 1.0, EOL 0.7) ; facteurs de contrôle {1.0/0.5/0.1}, plancher 0.1) ; littéral exposesService en dépréciation progressive (plancher de jointure) ; aucune EXG modifiée."
  - "2026-12-18 — rév. 3 : Revue critère de l'exigence EXG-FWK-P10-MET_1."
  - "2026-12-19 — rév. 4 : REQ_1 précisé — pass atteignabilité, composite contextuel (arbitrages A1/A2 du 19/12)"
exigences:
  - id: EXG-FWK-P10-LKG_1
    domaine: QU
    domaine_nom: Qualité & Explicabilité
    core: true
    phase: P10
    titre: Statut de jointure des findings
    critere: "Tout finding enrichi porte son mode de jointure dans un champ `linkage` à vocabulaire fermé (`chemin_graphe` | `implicite_litteral`), propagé jusqu'à la sortie audit — y compris les enrichissements `eol_*` de P9 (amendement du contrat findings figé : ajout de champ rétro-compatible, aucun champ existant modifié)."
    test: "Recette : POST /audit mode so2 → finding Windows 7 `linkage: chemin_graphe` ET finding SMBv1 `linkage: implicite_litteral` ; témoin foyer : findings non enrichis sans champ `linkage`."
    recette: auto
  - id: EXG-FWK-P10-LKG_2
    domaine: QU
    domaine_nom: Qualité & Explicabilité
    core: true
    phase: P10
    titre: Formalisation des implicites moteur (généralisation AA2)
    critere: "Pour tout `linkage: implicite_litteral`, le moteur produit une proposition de delta formalisant l'implicite (littéral source, record matché, TTL candidat, confiance), soumise au sas hitm_gateway — jamais d'écriture directe ; en cas de conflit d'homonymie (même terme, sens divergent selon un contexte absent de la TBox), la proposition intègre le contexte différenciateur, jamais de fusion aveugle ; le pass SPARQL formel prime après approbation."
    test: "Recette : finding SMBv1 → proposition de raccord Service/SoftwareComponent (EOL_4) soumise au sas ; rejet journalisé → finding inchangé, proposition retraçable à l'audit trail."
    recette: auto
  - id: EXG-FWK-P10-TBX_1
    domaine: SE
    domaine_nom: Sécurité & Isolation
    core: true
    phase: P10
    titre: TBox de l'exposition — règles de filtrage (AB7)
    critere: "Les règles de filtrage (zone, service, port, direction) sont modélisées dans l'ABox Interne (TLP:RED) via le vocabulaire TBox uniquement, saisie M1 validée SHACL via hitm_gateway ; le plancher de jointure est garanti avec témoin observable : parc sous le plancher (aucun SoftwareComponent, aucun littéral exposesService) → zéro jointure, signalée, jamais silencieuse."
    test: "Recette : saisie M1 d'une règle isolant SMBv1 du WAN → SHACL vert, règle lisible en SPARQL ; parc sous le plancher → témoin 'zéro jointure' visible dans le bilan."
    recette: auto
  - id: EXG-FWK-P10-TBX_2
    domaine: SE
    domaine_nom: Sécurité & Isolation
    core: true
    phase: P10
    titre: Postures de durcissement OS (AB8)
    critere: "La posture de durcissement de chaque actif (profil, sous-ensemble frugal de contrôles benchmark) est une donnée du parc (TLP:RED), saisie M1 ; les référentiels publics (CIS, ANSSI) restent des sources cataloguées M2 (TLP:CLEAR), jamais ingérés en bloc — « ce qui ne joint pas ne reste pas » ; la granularité retenue est l'arbitrage de clôture documenté."
    test: "Recette : posture Windows 7 saisie M1 → contrôles actifs/inactifs lisibles en SPARQL ; ratios frugalité mesurés au canon (triplets ajoutés, persisté/RAM)."
    recette: auto
  - id: EXG-FWK-P10-MET_1
    domaine: MET
    domaine_nom: Pertinence métier SOC_1
    core: true
    phase: P10
    titre: Métrique d'exploitabilité conventionnelle
    critere: "Le DKG calcule, en lecture pure, l'exploitabilité de chaque service exposé : `exploitabilité(service) = sévérité_effective × facteur_contrôle`, où sévérité_effective = max(CVSS/10, KEV=1.0, EOL=0.7) sur les composants fournis (`dkg:providedBy`) et facteur_contrôle = min des facteurs {1.0/0.5/0.1, plancher 0.1} des contrôles actifs de la posture de l'actif exposant qui couvrent le vecteur du service, la couverture étant portée par la TBox (`dkg:ControlCoverage`, jointure `dkg:controlId`, arbitrage A2 du 18/12). Score borné [0,1] ; aucune persistance en BQ5 (arbitrage A3 : lecture pure, what-if par recompute en mémoire ; l'atteignabilité `FilteringRule` reste hors périmètre, portée par REQ_1)."
    test: "Pytest test_phase10_exploitability.py : sévérité effective, couverture des contrôles SHACL/SPARQL, score borné, what-if en mémoire et plancher."
    recette: auto
  - id: EXG-FWK-P10-REQ_1
    domaine: TEC
    domaine_nom: Sobriété & Local-First
    core: true
    phase: P10
    titre: Requêtes d'atteignabilité (what-if, AB3)
    critere: "Le DKG fournit un pass SPARQL lecture seule d'atteignabilité : `atteignable(service, zone, direction)` est un booléen déterministe (une `FilteringRule` existante filtrant le service depuis `inZone` dans `direction` bloque la voie ; service inconnu du graphe = False observable) ; le chemin `zone × règle × service exposé × composant × vulnérabilité` est lisible en SPARQL pur dans ses deux lectures (voies bloquées, voies ouvertes) ; le composite contextuel `exploitabilite_contextuelle = atteignable ? × (sévérité × facteurs de contrôle)` (formule canonique du carnet) vaut 0.0 sur voie bloquée. Aucune écriture graphe ; exploitable en what-if par recompute en mémoire."
    test: "Pytest test_phase10_reachability.py : booléen déterministe, deux lectures du chemin, composite contextuel, what-if en mémoire et lecture pure."
    recette: auto
  - id: EXG-FWK-P10-LLM_1M
    domaine: TEC
    domaine_nom: Sobriété & Local-First
    core: true
    phase: P10
    titre: Moulage du propositionneur — « (b) bornée » (exécution de l'amendement P9 rév. 5)
    critere: "Les candidats TTL/SPARQL pré-contraints sont moulés sur la TBox exposition (vocabulaire déclaré uniquement) ; moulage « (b) bornée » (arbitrage 18/12) : le modèle peut proposer des évolutions de vocabulaire sur preuve du graphe, cantonnées à la chaîne de formalisation, jamais d'écriture directe, l'humain garant de la TBox (AA1) ; dégradé templates figés si runtime absent (0 token) ; branchement runtime avec mesure RAM reportée à l'abaque couche 3."
    test: "Recette : recommend moulé → candidat TTL pré-contraint conforme au vocabulaire TBox ; runtime absent → degrade/tpl_durcissement, service maintenu ; RAM mesurée au branchement."
    recette: auto
renvois:  # exigences déclarées canoniquement ailleurs — non dupliquées ici
  - EXG-FWK-P10-FOND_1
  - EXG-FWK-P10-EOL_4
---

# 📜 Modélisation Exposition & Métrique d'Exploitabilité (P10)

## 📖 1. Résumé
Phase brique de la vague 4 : le terrain so2 gagne sa TBox d'exposition (règles de filtrage, postures de durcissement), sa métrique d'exploitabilité conventionnelle et son pass d'atteignabilité lecture seule. Le fil : l'implicite du moteur devient visible (`linkage`), formalisable par proposition au sas — le « D » de DKG à l'œuvre.
## 2. Modélisation détaillée proposée (OPT-1) — à figer en spec rév. 2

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

## 🏗️ 3. Critères d'entrée (gatekeeper)
- P9 🟢 PASSED (clôture 17/12, réconciliation 18/12) ; plancher NonReg 146 passed ; registre v2.30, dry-run 0/0/0.
- Frontière §3.7 héritée : findings `eol_*` figés (amendés par LKG_1, ajout rétro-compatible), fonds EOL 6 records au SSOT, moteur + greffon câblés dans /audit.

## 🎯 4. Critères de sortie (Definition of Done)
- Les 7 EXG ci-dessus recettées (`auto`, preuve de commits) + vague EOL (FOND_1, EOL_4) close.
- **Clôture = arbitrage documenté** : convention de pondération figée + granularité benchmark retenue.
- Registre publié (v2.31 attendu à la pose) ; plancher NonReg au commit ; budgets mesurés par brique (triplets, persisté/RAM, durée) au §4.bis du Phase_Content.

## 📊 5. Matrice des Exigences & Critères d'Acceptation (EXG-)
<!-- GENERATED:TABLE_EXG ne pas éditer -->


## 🚫 5. Hors périmètre
Intégration applicative (rapport évolutionné, vues front, bilan NL des enjeux : P11 — héritage écrit) ; veille des connaissances externes (carnet, portée P11) ; renommages physiques restants (fichiers DKG_ABox_CTI_External*.ttl, namespace dkg-cti, variables DIR_CTI_* : chantier de consolidation P10, geste séparé).