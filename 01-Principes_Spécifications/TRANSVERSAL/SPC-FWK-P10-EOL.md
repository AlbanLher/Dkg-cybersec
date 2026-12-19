---
type: spec
reference: SPC-FWK-P10-EOL_01
revision: 2
titre: SPC-FWK-P10-EOL_01__Fond_Structure_EOL_Imbrication_Adaptateur_Front
titre_court: p10_eol_fond_front_01
description: "Vague P10-EOL arbitrée (rév. 2, 19/12) : record EOL SMBv1 comme contrat de contenu du jeu de données de recette EOL (clause de séparation EOL/menace), imbrication composants/actifs absorbée par la TBox exposition BQ4 (reliquat agent résidentel porté par la vague LKG), adaptateur front EOL reporté à P11/INTÉGRATION (loi de séparation brique)."
phase_code: P10
phase_nom: Modélisation Exposition & Métrique — vague EOL
statut: 🟡 ACTIVE
portee: USECASE_TECHNIQUE
public_vise:
  - Architectes Ontologues
  - Développeurs DevSecOps
exigences:
  - id: EXG-FWK-P10-FOND_1
    domaine: DAT
    core: false
    titre: Contrat de contenu du jeu de données EOL (record SMBv1)
    critere: "Le jeu de données EOL de recette (TLP:CLEAR, faits publics uniquement) porte les records EndOfLife requis par les recettes en vigueur, dont le record protocole SMBv1 issu du scénario EternalBlue, au format canonique dkg-eol:EndOfLife complet (productName, componentVersion, supportStatus, eolDate, successorVersion, sourceNote, hasTLPMarking, providedBy), dates sourcées et sources tracées dans sourceNote (convention EXG-FWK-P9-EOL_3). CLAUSE DE SÉPARATION : le record EOL est un fait de cycle de vie, il ne porte jamais d instance de vulnérabilité ; toute donnée de menace collectée auprès d une source EOL entre exclusivement par la porte confrontation (EXG-FWK-P8-AGE_1) et enrichit l ABox des vulnérabilités ; les références CVE/KEV dans sourceNote sont de la provenance, pas des données de menace."
    test: Pytest EOL (rejeu moteur eol_engine idempotent sur le jeu enrichi) + SHACL du jeu de données.
    recette: prevue
  - id: EXG-FWK-P10-ABL_1
    domaine: TEC
    core: false
    titre: Imbrication Composants/Actifs (absorbée par BQ4)
    critere: "Absorbée par la TBox exposition BQ4 (arbitrage 19/12) : les relations formelles dkg:exposes / dkg:providedBy / dkg:runsOn sont posées et recettées (EXG-FWK-P10-TBX_1/TBX_2). Le reliquat — l émission de ces liens par l agent ABox résidentiel lors de la matérialisation du scan réel — est porté par la vague LKG sur le terrain réel. Règle inchangée : aucune greffe manuelle ad hoc dans les .ttl, toute ABox validée SHACL."
    test: Couvert par test_phase10_exposition.py (BQ4) ; le reliquat agent sera recetté avec la vague LKG.
    recette: absorbee_par_BQ4
  - id: EXG-FWK-P10-EOL_4
    domaine: UI
    core: false
    titre: Adaptateur Front EOL Pur (reporté P11)
    critere: "Reporté à P11/INTÉGRATION (arbitrage 19/12, style EXG-MET-P12-COM_1) : le besoin est réel — le front exposera une case à cocher « source EOL » activant le rendu des champs eol_date, sourceNote et successorVersion depuis le contrat findings figé de la brique BQ2, zéro logique métier front, échec sonore sur champ manquant — mais il est hors phase brique P10 (loi de séparation : aucune route, aucun IHM). Le contrat findings BQ2 est figé et l attendra."
    test: Recette front (P11/INTÉGRATION).
    recette: reportee_P11
---

# 📜 Vague P10-EOL : Fond Structuré, Imbrication, Adaptateur Front (rév. 2, arbitée 19/12)

## 📖 1. Résumé & Glossaire

### 1.1 Historique de la vague
Rév. 1 (statut DRAFT) : trois enjeux issus de la fermeture de l étape 3 — record SMBv1, imbrication composant/actif, adaptateur front. Rév. 2 (19/12, session consolidation P10) : arbitrages rendus — FOND_1 conservée et durcie (contrat de contenu + clause de séparation EOL/menace), ABL_1 absorbée par BQ4, EOL_4 reportée à P11. Références mises à jour : registre v2.34, plancher NonReg 158.

### 1.2 Glossaire
| Concept | Définition |
| :-- | :-- |
| **Jeu de données EOL de recette** (« fonds ») | `02-Donnees/Input_Phases/Phase8_Compliance/eol_fonds_recette.ttl`, TLP:CLEAR, faits publics uniquement, jamais le scan réel. Renommage « fonds » → « jeu de données de recette » : candidat du chantier renommages G3. |
| **Record SMBv1** | Fait de cycle de vie du protocole SMBv1 : désinstallation par défaut Windows 10 1709 (2017-10-17) tracée dans sourceNote ; présence au catalogue KEV (CVE-2017-0144) citée comme provenance. |
| **Séparation EOL/menace** | EOL (cycle de vie) et Vulnérabilité (menace) sont des notions distinctes rattachées au composant ; portes d entrée distinctes (eol_engine / confrontation) ; elles ne se rencontrent que dans la convention de métrique (EXG-FWK-P10-MET_1). |

## 🏗️ 2. Périmètre & Architecture

- La métrique d exploitabilité (BQ5) lit les deux dimensions — sévérité de menace (CVSS/KEV) et statut de cycle de vie (EOL=0.7) — sans les confondre dans le graphe : `max(CVSS/10, KEV=1.0, EOL=0.7)` est une convention de lecture, pas une fusion ontologique.
- Le plan de mitigation est la jointure des deux : la priorité vient du composite BQ6 (atteignabilité × sévérité × contrôles), l action vient de l EOL (`successorVersion` = la réponse au « quoi faire »).

```mermaid
flowchart LR
    F["Jeu de données EOL (TLP:CLEAR)"] --> E["eol_engine (BQ2, figé)"]
    C["Sources CTI (menaces)"] --> X["confrontation — porte unique des vulnérabilités"]
    X --> A["ABox vulnérabilités"]
    E --> S["supportStatus / eolDate / successorVersion"]
    A --> M["Métrique BQ5 : max(CVSS/10, KEV 1.0, EOL 0.7)"]
    S --> M
    M --> P["Composite BQ6 : priorité de mitigation"]
    S --> P2["successorVersion : action de mitigation"]


## 📊 3. Matrice des Exigences & Critères d'Acceptation (EXG-)
<!-- GENERATED:TABLE_EXG ne pas éditer -->
