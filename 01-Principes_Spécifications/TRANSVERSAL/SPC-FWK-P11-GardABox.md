---
type: spec
reference: SPC-FWK-P11-Briques_Techniques_01
revision: 2
titre: SPC-FWK-P11 Briques Techniques 01 (Gardien ABox · Simulateur · Abaque · Benchmark · Arbitrage)
titre_court: briques_techniques
description: "Cadrage P11 rév. 2 (22/12, vision 02-Donnees v2 de l'opérateur) : phase brique technique — remise en sens des répertoires de données (D-6, geste dédié d'ouverture, dry-run témoin : Source_Gene_Graph, Coffre{Graph, Non_Graph}, Configuration_init_terrains, Workset ; configs terrain épinglant fichier+version ; passe SHACL au montage du terrain), Gardien ABox en trois actes (détection hybride v0 mot-clé + audit trail, formalisation delta ABox au sas hitm_gateway, modèle local v1 entraîné sur l'audit trail), simulateur ETI aligné SSOT, abaque 4 couches data avec empreinte RAM réelle (D-4), benchmark W3C pur vs Oxigraph (Neo4j en comparatif documentaire, sans brique de traduction), amorçage clone vierge. Clôture = arbitrage GO/NO-GO chiffré. L'intégration applicative relève de P11B (split V4 du 22/12, GOU_4). 10 EXG nouvelles, budget tenu."
phase_code: P11
phase_nom: Mise en œuvre SOC_1 — Briques techniques & Arbitrage
statut: 🔶 RECETTE PREVUE
portee: TRANSVERSAL
public_vise:
  - Architectes Ontologues
  - Développeurs Core
exigences:
  - id: EXG-FWK-P11-REF_1
    domaine: OR
    core: true
    titre: Remise en sens des répertoires de données (D-6)
    critere: "Structure cible posée via le SSOT config.py : Source_Gene_Graph (matière première des générateurs TTL), Coffre avec sous-répertoires Graph (TLP_AMBER_TBox, TLP_RED_ABox_Int, TLP_CLEAR_ABox_Ext) et Non_Graph (catalogues et registres), Configuration_init_terrains, Workset sans suffixe de phase ; .private inchangé à la racine ; inférences non persistées (constante héritée auditée, jamais une zone du Coffre) ; les configurations de terrain épinglent fichier et version (_vN) et le montage du terrain valide la conformité SHACL de la sélection (la TBox sélectionnée impose sa loi, échec sonore sinon) ; refactoring en un seul geste avec dry-run témoin : plancher de tests vert identique, registre idempotent, grep des anciens chemins vide."
    test: "Recette : test_phase11_refacto.py (montage de terrain épinglé, passe SHACL d'init, rejeu des chemins SSOT) + grep de sûreté"
    recette: auto
  - id: EXG-FWK-P11-GAR_1
    domaine: SE
    core: true
    titre: Gardien ABox — détection hybride v0
    critere: "Le détecteur mot-clé v0 (déterministe) reste le repli ; toute décision HITL (approbation comme rejet) est journalisée dans l'audit trail du workset avec sa preuve (littéral ABox, entité CTI, confiance)."
    test: "Recette : test_phase11_gardien_abox.py (journalisation approbation/rejet, repli v0)"
    recette: auto
  - id: EXG-FWK-P11-GAR_2
    domaine: SE
    core: true
    titre: Gardien ABox — formalisation au sas
    critere: "Toute proposition de delta ABox porte du vocabulaire TBox déclaré uniquement, passe par hitm_gateway (workset, jamais les fichiers du Coffre) avec validation HITL obligatoire ; après approbation, le pass SPARQL formel prime et le mot-clé ne s'applique qu'aux expositions sans composant rattaché ; jamais de double chemin de finding."
    test: "Recette : test_phase11_gardien_abox.py (bascule implicite→formel, formel prime)"
    recette: auto
  - id: EXG-FWK-P11-GAR_3
    domaine: SE
    core: false
    titre: Gardien ABox — modèle local v1
    critere: "Détecteur v1 local (Ollama/vLLM 1-8B, LoRA) entraîné sur l'audit trail accumulé (paires approbations ET rejets) ; propose-only sans jamais décider, preuve et confiance portées sur chaque proposition ; rejet en cascade du formel ; mode dégradé 0 token maintenu (EXG-FWK-P10-LLM_1M inchangé)."
    test: "Recette : test_phase11_gardien_v1.py (propose-only, dégradé, pas d'API distante)"
    recette: auto
  - id: EXG-TEC-P11-SIM_2
    domaine: TEC
    core: false
    titre: Simulateur ETI aligné SSOT
    critere: "Personas DemoConfig (foyer→ETI) générés en volumes synthétiques (situation 5 de la doctrine 02-Donnees) ; sorties en workset/simulation jetables ; aucune écriture dans le Coffre ni les configurations de terrain."
    test: "Recette : test_phase11_simulateur.py (génération personas, isolement écritures)"
    recette: auto
  - id: EXG-TEC-P11-ABA_1
    domaine: HW
    core: true
    titre: Abaque 4 couches data
    critere: "L'abaque chiffre les quatre couches (repos distants — volumétrie déclarée par descripteur, jamais téléchargés en Air-Gapped ; fichiers locaux ; RAM ; distribution par extrapolation) et étend GET /frugality ; chaque chiffre porte sa méthode de mesure."
    test: "Recette : test_phase11_abaque.py (cohérence des couches, exposition API)"
    recette: auto
  - id: EXG-TEC-P11-ABA_2
    domaine: HW
    core: false
    titre: Empreinte RAM réelle (D-4)
    critere: "L'empreinte RAM de branchement est mesurée au runtime (RSS réel via le simulateur) et inscrite à la couche 3 de l'abaque, modèles IA locaux inclus (embeddings, NER, détecteur v1) ; l'estimé len(g)×Ko/triplet reste affiché comme ordre de grandeur distinct."
    test: "Recette : test_phase11_abaque.py (mesure RSS inscrite, distincte de l'estimé)"
    recette: auto
  - id: EXG-TEC-P11-BEN_1
    domaine: HW
    core: true
    titre: Benchmark storage W3C pur vs Oxigraph
    critere: "Un même protocole de charge (volumes du simulateur) est rejoué sur rdflib et Oxigraph ; résultats reproductibles par recette ; Neo4j figure en comparatif documentaire (pertes sémantiques formalisées) sans brique de traduction ; le protocole, pas les intuitions, fait foi."
    test: "Recette : test_phase11_benchmark.py (rejeu du protocole, export des mesures)"
    recette: auto
  - id: EXG-FWK-P11-AMO_1
    domaine: QU
    core: false
    titre: Amorçage sur clone vierge (situation 4)
    critere: "La CI s'exécute sur un clone propre : workset gitignoré et .private absents ; tests tolérants aux absences ; l'amorçage (ensure_directories_exist) est testé comme chemin nominal, jamais une dépendance au poste."
    test: "Recette : CI GitHub Actions + test amorçage tmp_path"
    recette: auto
  - id: EXG-FWK-P11-ARB_1
    domaine: OR
    core: true
    titre: Arbitrage GO/NO-GO chiffré (clôture)
    critere: "La Synthèse de Clôture documente la décision avec les chiffres de l'abaque et du benchmark : limites du standard pur, gains du store natif W3C, conditions de la rupture ; la vraie question Neo4j reste conditionnée par la phase dédiée (on ne s'engage qu'avec les chiffres)."
    test: "Inspection : Synthèse de Clôture Phase_Content.md P11 §9 + arbitrages.json"
    recette: inspection
---

# SPC-FWK-P11 Briques Techniques 01

## 1. Objet et positionnement

Phase brique technique de la mise en œuvre SOC_1 (Vague 4). Suite au cadrage du 22/12 : le périmètre initial de P11 est scindé en **P11 (briques techniques & arbitrage)** et **P11B (intégration SOC_1)** au titre de GOU_4 ; l'inventaire comptait ~16 EXG candidates pour un budget ~10. Aucune intégration applicative ici (loi de séparation brique/application) : le rapport évolutionné, la boucle de remédiation et le front relèvent de P11B et consommeront les chiffres produits par P11.

## 2. Fil directeur (SCENARIO §6)

Assistances servies : **AA2** (Gardien ABox — modèle local v1, pass formel premier) ; **AB1** (réévaluation post-mitigation — outillée par la métrique P10, consommée en P11B) ; outillage de **AB3/AB6** (le what-if et la courbe de dette se consommeront en P11B sur les chiffres P11). Terrain : recette et démo sur les terrains de `Configuration_init_terrains` (lecture pure ; workset jetable au plus).

## 3. Doctrine 02-Donnees cible (vision opérateur du 22/12, rév. 2)

```
02-Donnees/
  Source_Gene_Graph/          matière première des générateurs TTL (feeds CTI, scans, payloads)
  Coffre/                     fichiers de référence consommés par l'application
    Graph/                    constituants du graphe, segmentation TLP, format *.ttl
      TLP_AMBER_TBox/         socle terminologique (TBox, Rules, SHACL, SKOS)
      TLP_RED_ABox_Int/       instances internes confidentielles, conformes au socle
      TLP_CLEAR_ABox_Ext/     instances externes (MITRE, ANSSI, NVD... ou générées depuis Source_Gene_Graph)
    Non_Graph/                catalogues et registres non constitutifs du graphe (json)
  Configuration_init_terrains/  configurations de terrain (épinglage fichier+version)
  Workset/                    zone dynamique, initialisée sur une configuration de terrain
    (mêmes trois sous-répertoires TLP que Coffre/Graph)
```

- **Contrat de terrain** : la sélection TBox d'une configuration impose la conformité SHACL de tous les autres fichiers sélectionnés ; la validation CWA passe au montage du workset (échec sonore, `GOU_32`).
- **Épinglage** : chaque configuration épingle fichier **et version** (`_vN`), garantissant le rejeu déterministe pendant que le Coffre évolue par promotions arbitrées ; le témoin de rejeu est joint au commit.
- **Inférences non persistées** : le raisonnement reste en mémoire au runtime ; la constante héritée `TLP_RED_Infered_Graph` est auditée au geste (fossile éventuel, jamais une zone du Coffre).
- **Figeage abrogé en faveur du pinning** : la duplication de seeds (doctrine TO_seeds) est remplacée par la sélection épinglée ; les fichiers de terrain évoluent de façon additive (`_vN`, jamais de mutation d'une version).
- **Nommage des fichiers du graphe** : `DKG_<Structure>_[<Terrain>]_<Complément>[_vN].ttl` avec Structure ∈ {TBox, Rules, SHACL, SKOS, ABox-Int, ABox-Ext}.
- **Nommage des terrains (mapping complet acté 22/12)** : `Ref` est une **exception du nommage réservée aux fichiers `TLP_AMBER`** constituant l'ontologie de référence (pseudo-terrain, jamais un terrain nommé). Terrains nommés : `fonc_01` (résidentiel), `fonc_02` (hôte simulé), `fonc_03` (ex-so2 : recette EOL/exposition, terrain du récit SOC_1 — rapport CTXT1/2/3, boucle de remédiation, régression en P11B) ; famille `fonc` = fonctionnels (tester/valider des fonctions d'assistance) ; famille `Int01, Int02...` = intégration (réservée, à définir au cadrage P11B). Le **terrain scanné** (aspect dynamique construit par l'application) se construit sur l'ontologie de référence : ses fichiers générés portent le pseudo-terrain `Ref`.
- Registres et catalogues → `Coffre/Non_Graph` ; `.private` inchangé à la racine (TLP:RED non versionné).

## 4. Briques et séquences (carnet de session)

| Seq | Brique | EXG | Preuve attendue |
| :--: | :--- | :--- | :--- |
| 0 | Remise en sens des répertoires (D-6) | REF_1 | Dry-run témoin + plancher vert inchangé + montage de terrain épinglé validé |
| 1 | Gardien ABox v0 (détection + sas) | GAR_1, GAR_2 | Audit trail, bascule implicite→formel |
| 2 | Simulateur ETI + abaque (D-4) | SIM_2, ABA_1, ABA_2 | Abaque exposée, RSS réel |
| 3 | Benchmark + GO/NO-GO | BEN_1, ARB_1 | Chiffres reproductibles, décision documentée |
| 4 | Gardien ABox v1 (modèle local) | GAR_3 | Propose-only, dégradé 0 token |
| 5 | Amorçage clone vierge | AMO_1 | CI verte sur clone propre |

## 5. Conventions et garde-fous repris

- Local-First strict : aucune API distante (GOU_13 / DEM_2) ; le modèle v1 tourne local (Ollama/vLLM).
- Le modèle ne décide jamais : détecte/propose ; HITL journalise ; le DKG raisonne. Toute proposition porte sa preuve.
- Workset uniquement (RES_1) ; le Coffre et les configurations de terrain sont intouchés en recette.
- Le formel prime toujours sur le mot-clé ; jamais de double chemin de finding.
- Frontmatter = unique déclaration (GOU_36) ; les tables de couverture sont générées par le hook.

## 6. Couverture — table générée par le hook

*(posée par `build_all.py` au commit opérateur, jamais éditée à la main.)*