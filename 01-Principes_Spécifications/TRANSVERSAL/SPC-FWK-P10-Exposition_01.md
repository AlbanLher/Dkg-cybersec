---
type: spec
reference: SPC-FWK-P10-Exposition_01
revision: 1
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
    test: "Recette : finding SMBv1 → proposition de raccord Service/SoftwareComponent (ABL_1/EOL_4) soumise au sas ; rejet journalisé → finding inchangé, proposition retraçable à l'audit trail."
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
    critere: "Exploitabilité(finding, contexte) = atteignable ? × (sévérité × facteurs de contrôle) : calculable dans le graphe par convention de pondération figée par arbitrage ; comparable entre contextes (CTXT1/CTXT2/CTXT3), reproductible par recette, sensible aux mitigations ; jamais de score probabiliste invérifiable ; la surface d'un contexte s'agrège en findings exploitables pondérés."
    test: "Recette : même CVE sur CTXT1/2/3 → priorités différenciées conformes à la table SCENARIO §6 (CTXT1 en tête) ; what-if (bascule CTXT1→CTXT2) → métrique change de façon visible et explicable."
    recette: auto
  - id: EXG-FWK-P10-REQ_1
    domaine: TEC
    domaine_nom: Sobriété & Local-First
    core: true
    phase: P10
    titre: Requêtes d'atteignabilité (what-if, AB3)
    critere: "Pass SPARQL lecture seule : existence d'un chemin (zone × règle de filtrage × service exposé) vers le composant vulnérable — booléen déterministe, langue-neutre, exploitable en what-if sans aucune écriture graphe."
    test: "Recette : terrain so2 — SMBv1 filtré → atteignable = false ; SMBv1 exposé WAN → atteignable = true ; zéro écriture (grep preuve lecture seule)."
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
  - EXG-FWK-P10-ABL_1
  - EXG-FWK-P10-EOL_4
---

# 📜 Modélisation Exposition & Métrique d'Exploitabilité (P10)

## 📖 1. Résumé
Phase brique de la vague 4 : le terrain so2 gagne sa TBox d'exposition (règles de filtrage, postures de durcissement), sa métrique d'exploitabilité conventionnelle et son pass d'atteignabilité lecture seule. Le fil : l'implicite du moteur devient visible (`linkage`), formalisable par proposition au sas — le « D » de DKG à l'œuvre.

## 🏗️ 2. Critères d'entrée (gatekeeper)
- P9 🟢 PASSED (clôture 17/12, réconciliation 18/12) ; plancher NonReg 146 passed ; registre v2.30, dry-run 0/0/0.
- Frontière §3.7 héritée : findings `eol_*` figés (amendés par LKG_1, ajout rétro-compatible), fonds EOL 6 records au SSOT, moteur + greffon câblés dans /audit.

## 🎯 3. Critères de sortie (Definition of Done)
- Les 7 EXG ci-dessus recettées (`auto`, preuve de commits) + vague EOL (FOND_1, ABL_1, EOL_4) close.
- **Clôture = arbitrage documenté** : convention de pondération figée + granularité benchmark retenue.
- Registre publié (v2.31 attendu à la pose) ; plancher NonReg au commit ; budgets mesurés par brique (triplets, persisté/RAM, durée) au §4.bis du Phase_Content.

## 📊 4. Matrice des Exigences & Critères d'Acceptation (EXG-)
<!-- GENERATED:TABLE_EXG ne pas éditer -->


## 🚫 5. Hors périmètre
Intégration applicative (rapport évolutionné, vues front, bilan NL des enjeux : P11 — héritage écrit) ; veille des connaissances externes (carnet, portée P11) ; renommages physiques restants (fichiers DKG_ABox_CTI_External*.ttl, namespace dkg-cti, variables DIR_CTI_* : chantier de consolidation P10, geste séparé).