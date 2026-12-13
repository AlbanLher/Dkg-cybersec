```
# DIFF D'INTÉGRATION APPLICATIVE — Confrontation CTI (P9, anticipé P8)
# Contexte : les seeds sont épurés (Master = inventaire pur ; CTI = fonds
# CLEAR). Le code du démonstrateur doit désormais PRODUIRE les findings par
# raisonnement, plus les lire dans le seed. Ce diff décrit l'attendu en
# termes de comportement (EXG) — l'implémentation reste rdflib/SPARQL pur,
# jamais de logique métier applicative (standard RBox).
#
# Portée : endpoint /api/phase8/superposition + cases IHM liées au CTI.

## A. ENDPOINT /superposition/graph — avant / après

### AVANT (comportement constaté, à supprimer)
- Le générateur mermaid lit l'ABox Master chargée du seed.
- Les CVE y sont PRÉ-MATÉRALISÉES (seed v1) : le graphe mode hôte montre
  Asset → Composant → Vulnérabilité → CWE → CAPEC même CTI décoché.
- Bugs visibles hérités : "v2.14.1 2.14.1" (label + dkg:version doublés),
  "Authentication" (entité mal rendue).

### APRÈS (attendu EXG-CONF_1)
- CTI DÉCOCHÉ (état par défaut, reset) :
    le graphe hôte s'arrête à  Asset → Composant (version, statut EOL).
    AUCUNE Vulnerability/Weakness/ThreatPattern dans le rendu.
    → c'est le « silencieux » honnête (p02_cti_before, p03_bilan).
- CTI COCHÉ :
    1. ingestion du fonds DKG_CTI_Funds_Demo.ttl (TLP:CLEAR) ;
    2. exécution de la règle CONFRONTATION_1 (CONSTRUCT de la RBox,
       requête nommée — le code ne fait qu'APPELER la règle, pas la coder) ;
    3. le graphe rendu montre le finding local NÉ du raisonnement :
       Asset → Composant → Finding local (TLP du contexte)
       → skos:exactMatch → CVE du fonds (TLP:CLEAR) → CWE → CAPEC
       → le maillon vert exactMatch devient VISIBLE à l'écran
       (p04_superpo_hote, p04_exactmatch, p02_cti_after).
- Le marquage des findings suit la règle TLP locale : le finding est
  marqué comme son actif hôte (RED/AMBER), le fonds reste CLEAR.
  Deux couleurs dans le même graphe = le propos didactique du plan p04.

## B. GÉNÉRATEUR MERMAID — correctifs de fidélité
- B1 : ne jamais concaténer label + dkg:version (le label est épuré ;
  afficher "Composant Apache Log4j Core — v" + dkg:version, une fois).
- B2 : rendre rdfs:label tel quel ("Authentification", pas "Authentication").
- B3 : les instances CTI du fonds préfixent dkg-cti: — le générateur doit
  afficher le badge TLP:CLEAR sur les nœuds du fonds et le TLP local
  (RED/AMBER) sur les nœuds de l'ABox (classDef existants intern/extern).

## C. CASES IHM / API liées
- Dashboard (p02_cti_before/after) : les compteurs vulnérabilités passent
  0 (avant) → 2 (après) par exécution de la règle — pas par seed swap.
- HITL KEV (p05) : inchangé en behavior (les prédicats exploitsWeakness /
  isCisaKev restent non déclarés, amenés par le CTI coché), mais la
  chaîne amont dépend désormais de CONFRONTATION_1 : si 0 finding,
  la carte HITL ne doit PAS se déclencher (tester ce cas 0-finding,
  p.ex. avec une version locale non affectée — httpd 2.4.68 réel).
- Reset : décharge le fonds CTI ET les findings produits (le graphe
  retourne à l'inventaire pur — assertion recette n°1).

## D. CRITÈRES DE RECETTE (complètent PATCH_TBox_et_recette.md — supprimé 2026-12-13, suppression sèche)
- R1 : CTI décoché → 0 Vulnerability dans le graphe local (SPARQL + IHM).
- R2 : CTI coché → exactement 2 findings, skos:exactMatch vers dkg-cti:.
- R3 : décocher à nouveau (ou reset) → retour à 0 (les findings produits
      par CONSTRUCT sont retirés avec le fonds — le graphe local n'est
      jamais pollué durablement).
- R4 : httpd 2.4.68 (cas réel non affecté) → 0 finding sur ce composant :
      la négation est démonstrative aussi.
- R5 : rendu mermaid sans doublon de version, labels exacts, badges TLP
      distincts local/fonds.

## E. NON-REGRESSION P8 (ce qui ne doit PAS changer)
- ABox Residential : aucun changement (déjà pur).
- SHACL : 0 écart après ajout des 2 propriétés affects* en TBox.
- Les écrans p05 (HITL/audit) et p06/p07 : comportement inchangé.
- Recette 61/61 : seuls les cas liés aux compteurs CVE avant/après
  connexion CTI changent de valeur attendue (0→2) — à ajuster en bloc.
```