# DEV P10 — Brique 1 : TBox de l'exposition (session V4-P10-B1-Seq1, DEV_DATA)

> Contrat `[CONTEXT: DEV]`. OPT-1 figé (REVUE_ARCHI 18/12, spec rév. 2). Aucune intégration applicative.
> **Domiciles** (doctrine TO_seeds, terrain P9 intact et rejouable) : `02-Donnees/Input_Phases/Phase10/seed/` — `TLP_AMBER_Socle_TBox/` (TBox + SHACL exposition), `TLP_RED_Instances_ABox/` (données so2 exposition).
> Plancher NonReg courant : **146**. Après pose : 146 + N nouveaux tests ; ancrage TBX_1/TBX_2 (liste « auto sans test » 40 → 38).

## 📄 Livrable 1 — `DKG_TBox_Exposition.ttl` (nouveau, seed AMBER P10)

Poser en `02-Donnees/Input_Phases/Phase10/seed/TLP_AMBER_Socle_TBox/DKG_TBox_Exposition.ttl` :

```turtle
# =============================================================================
# DKG_TBox_Exposition.ttl — TLP:AMBER (EXG-FWK-P10-TBX_1, EXG-FWK-P10-TBX_2)
# TBox exposition P10 (OPT-1, REVUE_ARCHI-P10-Exposition 18/12, spec rév. 2) :
# Service première classe + règles de filtrage + postures de durcissement.
# Le littéral dkg:exposesService survit : plancher de jointure toléré,
# dépréciation progressive — le formel prime après approbation.
# Une dkg:FilteringRule EXISTE = elle FILTRE (bloque) le service ciblé,
# depuis la zone inZone, dans la direction donnée — sémantique close-world,
# déterministe pour le pass d'atteignabilité (brique 3, REQ_1).
# =============================================================================
@prefix dkg: <http://dkg.cybersec.org/tbox#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

dkg:TBox_Exposition a owl:Ontology ;
    rdfs:label "DKG TBox Exposition P10 (filtrage, postures)"@fr .

# --- Classes ------------------------------------------------------------------
dkg:Service a owl:Class ;
    rdfs:label "Service"@fr ;
    skos:definition "Service réseau exposé par un actif (entité première classe, OPT-1)."@fr ;
    skos:prefLabel "Service"@fr, "Service"@en .
dkg:FilteringRule a owl:Class ;
    rdfs:label "FilteringRule"@fr ;
    skos:definition "Règle de filtrage du parc (donnée M1) : son existence BLOQUE le service ciblé depuis inZone dans la direction donnée."@fr ;
    skos:prefLabel "Regle de Filtrage"@fr, "Filtering Rule"@en .
dkg:HardeningPosture a owl:Class ;
    rdfs:label "HardeningPosture"@fr ;
    skos:definition "Posture de durcissement d'un actif : profil + sous-ensemble frugal de contrôles actifs (donnée M1)."@fr ;
    skos:prefLabel "Posture de Durcissement"@fr, "Hardening Posture"@en .

# --- Propriétés d'objet -------------------------------------------------------
dkg:exposes a owl:ObjectProperty ;
    rdfs:domain dkg:Asset ; rdfs:range dkg:Service ;
    skos:prefLabel "expose"@fr, "exposes"@en ;
    skos:definition "Raccord formel actif-service (OPT-1) ; coexiste avec le littéral exposesService (plancher de jointure)."@fr .
dkg:providedBy a owl:ObjectProperty ;
    rdfs:domain dkg:Service ; rdfs:range dkg:SoftwareComponent ;
    owl:inverseOf dkg:runsOn ;
    skos:prefLabel "fourni par"@fr, "provided by"@en .
dkg:runsOn a owl:ObjectProperty ;
    rdfs:domain dkg:SoftwareComponent ; rdfs:range dkg:Service ;
    owl:inverseOf dkg:providedBy ;
    skos:prefLabel "tourne sur (service)"@fr, "runs on (service)"@en .
dkg:filters a owl:ObjectProperty ;
    rdfs:domain dkg:FilteringRule ; rdfs:range dkg:Service ;
    skos:prefLabel "filtre"@fr, "filters"@en .
dkg:hasHardeningPosture a owl:ObjectProperty ;
    rdfs:domain dkg:Asset ; rdfs:range dkg:HardeningPosture ;
    skos:prefLabel "a pour posture"@fr, "has hardening posture"@en .

# --- Propriétés de données (vocabulaires fermés bornés par SHACL) -------------
dkg:servicePort a owl:DatatypeProperty ;
    rdfs:domain dkg:Service ; rdfs:range xsd:integer ;
    skos:prefLabel "port du service"@fr, "service port"@en .
dkg:inZone a owl:DatatypeProperty ;
    rdfs:domain dkg:FilteringRule ; rdfs:range xsd:string ;
    skos:definition "Zone depuis laquelle la règle s'applique (LAN, WAN, DMZ — vocabulaire fermé SHACL)."@fr ;
    skos:prefLabel "zone d'application"@fr, "applies from zone"@en .
dkg:direction a owl:DatatypeProperty ;
    rdfs:domain dkg:FilteringRule ; rdfs:range xsd:string ;
    skos:definition "Sens du trafic filtré (entrant, sortant — vocabulaire fermé SHACL)."@fr ;
    skos:prefLabel "direction"@fr, "direction"@en .
dkg:postureProfile a owl:DatatypeProperty ;
    rdfs:domain dkg:HardeningPosture ; rdfs:range xsd:string ;
    skos:prefLabel "profil de posture"@fr, "posture profile"@en .
dkg:control a owl:DatatypeProperty ;
    rdfs:domain dkg:HardeningPosture ; rdfs:range xsd:string ;
    skos:definition "Controle benchmark ACTIF (sous-ensemble frugal, vocabulaire ferme SHACL ; un controle absent = facteur 1.0 — ce qui ne joint pas ne reste pas)."@fr ;
    skos:prefLabel "controle actif"@fr, "active control"@en .
```

## 📄 Livrable 2 — `DKG_SHACL_Exposition.ttl` (nouveau, seed AMBER P10)

Poser en `02-Donnees/Input_Phases/Phase10/seed/TLP_AMBER_Socle_TBox/DKG_SHACL_Exposition.ttl` :

```turtle
# =============================================================================
# DKG_SHACL_Exposition.ttl — TLP:AMBER (EXG-FWK-P10-TBX_1, EXG-FWK-P10-TBX_2)
# Shapes CWA de la TBox exposition P10 (validation M1 via hitm_gateway, OPT-1).
# =============================================================================
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix dkg: <http://dkg.cybersec.org/tbox#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<http://dkg.cybersec.org/shacl#SHACL_Exposition_P10> a owl:Ontology ;
    rdfs:label "Shapes SHACL Exposition P10"@fr .

<http://dkg.cybersec.org/shacl#ServiceShape> a sh:NodeShape ;
    sh:targetClass dkg:Service ;
    sh:property [
        sh:path dkg:servicePort ;
        sh:datatype xsd:integer ; sh:minCount 1 ; sh:maxCount 1 ;
        sh:name "port du service obligatoire" ;
        sh:message "Service sans port (dkg:servicePort)." ;
    ] ;
    sh:property [
        sh:path dkg:providedBy ;
        sh:class dkg:SoftwareComponent ; sh:minCount 1 ;
        sh:name "fourni par au moins un composant (OPT-1)" ;
        sh:message "Service sans providedBy — un service tourne sur au moins un composant." ;
    ] ;
    sh:property [
        sh:path dkg:hasTLPMarking ;
        sh:class dkg:TLPMarking ; sh:minCount 1 ;
        sh:message "Tout service du parc porte son marquage TLP (EXG-FWK-P1-GOU_11)." ;
    ] .

<http://dkg.cybersec.org/shacl#FilteringRuleShape> a sh:NodeShape ;
    sh:targetClass dkg:FilteringRule ;
    sh:property [
        sh:path dkg:filters ;
        sh:class dkg:Service ; sh:minCount 1 ;
        sh:name "cible au moins un service" ;
        sh:message "FilteringRule sans service cible (dkg:filters)." ;
    ] ;
    sh:property [
        sh:path dkg:inZone ;
        sh:datatype xsd:string ; sh:minCount 1 ; sh:maxCount 1 ;
        sh:in ("LAN" "WAN" "DMZ") ;
        sh:message "inZone dans le vocabulaire ferme (LAN, WAN, DMZ)." ;
    ] ;
    sh:property [
        sh:path dkg:direction ;
        sh:datatype xsd:string ; sh:minCount 1 ; sh:maxCount 1 ;
        sh:in ("entrant" "sortant") ;
        sh:message "direction dans le vocabulaire ferme (entrant, sortant)." ;
    ] ;
    sh:property [
        sh:path dkg:hasTLPMarking ;
        sh:class dkg:TLPMarking ; sh:minCount 1 ;
        sh:message "Toute regle du parc porte son marquage TLP (EXG-FWK-P1-GOU_11)." ;
    ] .

<http://dkg.cybersec.org/shacl#HardeningPostureShape> a sh:NodeShape ;
    sh:targetClass dkg:HardeningPosture ;
    sh:property [
        sh:path dkg:postureProfile ;
        sh:datatype xsd:string ; sh:minCount 1 ; sh:maxCount 1 ;
        sh:name "profil de posture obligatoire" ;
        sh:message "HardeningPosture sans profil (dkg:postureProfile)." ;
    ] ;
    sh:property [
        sh:path dkg:control ;
        sh:datatype xsd:string ;
        sh:in ("desactivation-smbv1" "filtrage-port-445" "compte-invite-desactive"
              "mises-a-jour-automatiques" "pare-feu-local") ;
        sh:message "Controle hors vocabulaire ferme du sous-ensemble frugal (TBX_2 : granularite arbitree 18/12)." ;
    ] ;
    sh:property [
        sh:path dkg:hasTLPMarking ;
        sh:class dkg:TLPMarking ; sh:minCount 1 ;
        sh:message "Toute posture du parc porte son marquage TLP (EXG-FWK-P1-GOU_11)." ;
    ] .

<http://dkg.cybersec.org/shacl#AssetExpositionShape> a sh:NodeShape ;
    sh:targetClass dkg:Asset ;
    sh:property [
        sh:path dkg:exposes ;
        sh:class dkg:Service ;
        sh:name "raccord formel actif-service (OPT-1)" ;
    ] ;
    sh:property [
        sh:path dkg:hasHardeningPosture ;
        sh:class dkg:HardeningPosture ; sh:maxCount 1 ;
        sh:name "au plus une posture par actif (TBX_2)" ;
        sh:message "Un actif porte au plus une posture de durcissement." ;
    ] .
```

## 📄 Livrable 3 — `so2_exposition_v1.ttl` (nouveau, seed RED P10)

Poser en `02-Donnees/Input_Phases/Phase10/seed/TLP_RED_Instances_ABox/so2_exposition_v1.ttl` :

```turtle
# =============================================================================
# so2_exposition_v1.ttl — TLP:RED (EXG-FWK-P10-TBX_1, EXG-FWK-P10-TBX_2)
# Terrain so2 (SCENARIO §4) enrichi de son exposition P10 (OPT-1) :
# service SMBv1 premiere classe, regle de filtrage WAN, posture Windows 7.
# Donnees synthetiques de recette, saisie M1 simulee (provenance + timestamp).
# Le terrain P9 (so2_terrain_v0.ttl) reste INTACT — rejeu BQ2 garanti.
# Recette : V4-P10-B1-Seq1 (DEV_DATA) — SHACL vert + lectures SPARQL.
# =============================================================================
@prefix dkg: <http://dkg.cybersec.org/tbox#> .
@prefix dkg-data: <http://dkg.cybersec.org/data#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

dkg-data:ABox_so2_exposition_v1 a owl:Ontology ;
    rdfs:label "DKG ABox exposition terrain so2 - v1 (P10)"@fr ;
    dkg:hasTLPMarking dkg-data:TLP-RED .

# --- Service premiere classe (raccord OPT-1 au composant P9) ------------------
dkg-data:SVC-SMBv1-so2 a dkg:Service ;
    rdfs:label "Service SMBv1 (so2, port 445)"@fr ;
    dkg:servicePort 445 ;
    dkg:providedBy dkg-data:Comp-Win7-so2 ;
    dkg:hasTLPMarking dkg-data:TLP-RED .

dkg-data:Asset-PC-Individuel-so2 dkg:exposes dkg-data:SVC-SMBv1-so2 .

# --- Regle de filtrage du parc (donnee M1) -------------------------------------
dkg-data:R1-SMBv1-WAN-so2 a dkg:FilteringRule ;
    rdfs:label "Regle R1 : SMBv1 isole du WAN (so2)"@fr ;
    dkg:filters dkg-data:SVC-SMBv1-so2 ;
    dkg:inZone "WAN" ;
    dkg:direction "entrant" ;
    dkg:hasTLPMarking dkg-data:TLP-RED .

# --- Posture de durcissement (donnee M1, sous-ensemble frugal) ---------------
dkg-data:Posture-PC-so2 a dkg:HardeningPosture ;
    rdfs:label "Posture PC individuel so2 (profil foyer-frugal)"@fr ;
    dkg:postureProfile "foyer-frugal" ;
    dkg:control "compte-invite-desactive" ;
    dkg:hasTLPMarking dkg-data:TLP-RED .

dkg-data:Asset-PC-Individuel-so2 dkg:hasHardeningPosture dkg-data:Posture-PC-so2 .
```

**Note what-if (matière B2)** : la posture ne porte **pas** `filtrage-port-445` ni `desactivation-smbv1` — le vecteur SMBv1 n'est fermé par aucun contrôle actif (facteur 1.0) : la métrique disposera d'un mouvement visible et explicable au what-if (bascule de contrôle, règle retirée).

## 📄 Livrable 4 — `test_phase10_exposition.py` (nouveau, `03-Application/Test/`)

```python
"""
3-TEST — exposition P10 (TBox filtrage + postures, OPT-1) —
recette/EXG :
  EXG-FWK-P10-TBX_1 (regles de filtrage modélisees ABox Interne, saisie M1
  validee SHACL ; plancher de jointure garanti avec temoin observable),
  EXG-FWK-P10-TBX_2 (posture par actif modélisee, granularité frugale des
  contrôles benchmark — sous-ensemble arbitré 18/12),
  EXG-FWK-P1-GOU_11 (marquage TLP porte par toute instance du parc).
Terrain : seed P9 (so2_terrain_v0, INTACT) + seed P10 (so2_exposition_v1).
Lecture pure : aucun fichier modifie ; analyses par SPARQL, jamais regex sur .ttl.
"""
from rdflib import Graph

from core.config import (  # SSOT — constantes de module (get_config() n'existe pas dans ce projet)
    SEED_ABOX_FOYER_PATH,
    SEED_ABOX_SO2_PATH,
    SEED_SHACL_DEMO_PATH,
    SEED_SHACL_EXPOSITION_PATH,
    SEED_SO2_EXPOSITION_PATH,
    SEED_TBOX_DEMO_PATH,
    SEED_TBOX_EXPOSITION_PATH,
)


def _graphe_exposition() -> Graph:
    """Terrain so2 complet : P9 (v0) + P10 (exposition v1), lecture pure."""
    g = Graph()
    g.parse(SEED_ABOX_SO2_PATH, format="turtle")
    g.parse(SEED_SO2_EXPOSITION_PATH, format="turtle")
    return g


def _graphe_tbox_shacl() -> Graph:
    """TBox + shapes : DemoRef P8 + exposition P10."""
    g = Graph()
    g.parse(SEED_TBOX_DEMO_PATH, format="turtle")
    g.parse(SEED_TBOX_EXPOSITION_PATH, format="turtle")
    g.parse(SEED_SHACL_DEMO_PATH, format="turtle")
    g.parse(SEED_SHACL_EXPOSITION_PATH, format="turtle")
    return g


def test_exg_tbx1_regles_filtrage_shacl_et_sparql():
    """Recette : EXG-FWK-P10-TBX_1
    D1 : la regle R1 (SMBv1 isole du WAN) est une donnee du parc, SHACL-validee,
    lisible en SPARQL (zone, direction, service cible, port)."""
    from pyshacl import validate

    data = _graphe_exposition() + _graphe_tbox_shacl()
    conforme, _, texte = validate(data_graph=data, inference="none")
    assert conforme, f"SHACL ROUGE — le graphe exposition viole les shapes :\n{texte}"

    q = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    SELECT ?regle ?zone ?direction ?port WHERE {
        ?regle a dkg:FilteringRule ;
               dkg:filters ?svc ;
               dkg:inZone ?zone ;
               dkg:direction ?direction .
        ?svc dkg:servicePort ?port .
    }"""
    rows = list(_graphe_exposition().query(q))
    assert len(rows) == 1, "la regle R1 doit etre unique et lisible en SPARQL"
    regle, zone, direction, port = rows[0]
    assert str(zone) == "WAN" and str(direction) == "entrant" and int(port) == 445
    assert "R1-SMBv1-WAN" in str(regle)


def test_exg_tbx1_raccord_formel_et_plancher():
    """Recette : EXG-FWK-P10-TBX_1
    D2 : le raccord formel Asset->Service->SoftwareComponent existe (OPT-1) ;
    temoin plancher de jointure : sur un parc SANS service/exposes, le chemin
    renvoie ZERO jointure, jamais un resultat silencieux."""
    q_chemin = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    SELECT ?asset ?svc ?comp WHERE {
        ?asset dkg:exposes ?svc .
        ?svc dkg:providedBy ?comp .
        ?comp dkg:hasVulnerability ?vuln .
    }"""
    g = _graphe_exposition()
    rows = list(g.query(q_chemin))
    assert len(rows) == 1, "un seul chemin formel attendu sur so2 (PC->SMBv1->Win7->CVE)"
    asset, svc, comp = rows[0]
    assert "Asset-PC-Individuel" in str(asset)
    assert "SVC-SMBv1" in str(svc)
    assert "Comp-Win7" in str(comp)

    # Témoin plancher : ABox vide d'exposition -> zero jointure, temoin observable.
    g_plancher = Graph()
    g_plancher.parse(SEED_ABOX_FOYER_PATH, format="turtle")
    n = len(list(g_plancher.query(q_chemin)))
    assert n == 0, f"plancher viole : {n} jointures sur un parc sans exposition"


def test_exg_tbx2_posture_durcissement():
    """Recette : EXG-FWK-P10-TBX_2
    D3 : la posture Windows 7 est une donnee du parc (profil frugal, controles
    du sous-ensemble arbitre), au plus une posture par actif, lisible en SPARQL ;
    le vecteur SMBv1 n'est ferme par AUCUN controle actif (matiere what-if B2)."""
    q_posture = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    SELECT ?posture ?profil (COUNT(DISTINCT ?c) AS ?controles) WHERE {
        ?asset dkg:hasHardeningPosture ?posture .
        ?posture dkg:postureProfile ?profil .
        OPTIONAL { ?posture dkg:control ?c }
    } GROUP BY ?posture ?profil"""
    rows = list(_graphe_exposition().query(q_posture))
    assert len(rows) == 1, "au plus une posture par actif (shape TBX_2)"
    posture, profil, controles = rows[0]
    assert str(profil) == "foyer-frugal"
    assert int(controles) >= 1, "au moins un controle actif du sous-ensemble frugal"

    q_smb_ferme = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    SELECT (COUNT(DISTINCT ?c) AS ?n) WHERE {
        ?p dkg:control ?c .
        FILTER(?c IN ("desactivation-smbv1", "filtrage-port-445"))
    }"""
    n_ferme = int(next(_graphe_exposition().query(q_smb_ferme))[0])
    assert n_ferme == 0, (
        f"le vecteur SMBv1 doit rester OUVERT au cadrage (matiere what-if B2) — {n_ferme} controle(s) fermant(s)"
    )


def test_exg_tbx1_budget_frugalite():
    """Recette : EXG-FWK-P10-TBX_1 (§4.bis du Phase_Content : budget par brique)
    D4 : le cout d'exposition est borne et MESURE : triplets du seed P10 et
    du terrain P9, rapportes a la recette (jamais subis)."""
    g_p9 = Graph(); g_p9.parse(SEED_ABOX_SO2_PATH, format="turtle")
    g_p10 = Graph(); g_p10.parse(SEED_SO2_EXPOSITION_PATH, format="turtle")
    cout = len(g_p10)
    assert cout <= 25, f"exposition au-dela du budget OPT-1 annonce (~15-25 triplets) : {cout}"
    # Temoins pour le rapport de recette (§4.bis) :
    assert len(g_p9) > 0
    print(f"\n[RATIO-P10-B1] terrain P9={len(g_p9)} triplets | exposition P10={cout} triplets")
```

> ✅ Test corrigé (18/12, seq. 2) : import des **constantes de module** `core.config` (pas de `get_config()`), et l'ASK remplacé par un `SELECT COUNT` déterministe (rdflib n'a pas de `.ask()`). Dépendance SSOT : `SEED_SHACL_DEMO_PATH` doit exister dans `config.py` — voir Livrable 5, ligne à ajouter.

## 📄 Livrable 5 — `config.py` (bloc additionnel, SSOT)

> ✅ **Déjà posé et vérifié (18/12, seq. 2)** sur l'upload d'Alban : socle `dir_inputs_p10` via `dir_data`, bloc 1.quater sans doublon, `ensure_directories_exist` complété, exports `DIR_INPUTS_P10`/`DIR_SEED_*`/`SEED_TBOX_EXPOSITION_PATH`/`SEED_SHACL_EXPOSITION_PATH`/`SEED_SO2_EXPOSITION_PATH` tous présents. Le bloc historique ci-dessous reste pour mémoire (il contenait `dir_root / "02-Donnees"` : **ne pas reprendre**, la version posée via `dir_data` fait foi).

> ➕ **Une seule ligne manque encore** — l'export du SHACL DemoRef P8 (dette SSOT, consommé par le test) ; à ajouter dans la section exports, juste après `SEED_RULES_DEMO_PATH` :

```python
SEED_SHACL_DEMO_PATH = _settings.dir_seed_tbox_amber / "DKG_SHACL_DemoRef.ttl"
```

*(Vérifier le nom exact du fichier dans `02-Donnees/Input_Phases/Phase8_Compliance/seed/TLP_AMBER_Socle_TBox/` — s'il diffère, aligner la constante, jamais le test.)*

À inscrire dans `DKGConfig` après le bloc `dir_inputs_p9` (mêmes conventions, Pydantic V2) :

```python
    # ==========================================================================
    # 1.quater SEED P10 — EXPOSITION (TLP-segmenté, EXG-FWK-P10-TBX_1/TBX_2, TO_seeds)
    # ==========================================================================
    @property
    def dir_inputs_p10(self) -> Path:
        return self.dir_root / "02-Donnees" / "Input_Phases" / "Phase10"

    @property
    def dir_seed_p10(self) -> Path:
        return self.dir_inputs_p10 / "seed"

    @property
    def dir_seed_tbox_p10_amber(self) -> Path:
        return self.dir_seed_p10 / "TLP_AMBER_Socle_TBox"

    @property
    def dir_seed_abox_p10_red(self) -> Path:
        return self.dir_seed_p10 / "TLP_RED_Instances_ABox"

    @property
    def seed_tbox_exposition_path(self) -> Path:
        # OPT-1 (REVUE_ARCHI 18/12) : axiomes exposition
        return self.dir_seed_tbox_p10_amber / "DKG_TBox_Exposition.ttl"

    @property
    def seed_shacl_exposition_path(self) -> Path:
        # Shapes CWA de la TBox exposition (validation M1)
        return self.dir_seed_tbox_p10_amber / "DKG_SHACL_Exposition.ttl"

    @property
    def seed_so2_exposition_path(self) -> Path:
        # Terrain so2 enrichi exposition v1 (le terrain P9 v0 reste intact)
        return self.dir_seed_abox_p10_red / "so2_exposition_v1.ttl"
```

*(Vérifier la forme exacte de `dir_inputs_p9` dans ton fichier pour caler l'écriture de `dir_inputs_p10` — le pattern ci-dessus suit les propriétés existantes vues au state of the works ; si `dir_inputs_p9` utilise un autre parent que `dir_root`/"02-Donnees", aligner.)*

## ✅ Recettes (une par livrable, échec SONORE)

```bash
# 1. SHACL + lectures SPARQL (B1 complet) :
python -m pytest 03-Application/Test/test_phase10_exposition.py -v
# attendu : 4 passed (test_exg_tbx1_regles_filtrage_shacl_et_sparql,
#  test_exg_tbx1_raccord_formel_et_plancher, test_exg_tbx2_posture_durcissement,
#  test_exg_tbx1_budget_frugalite) — RATIO-P10-B1 affiché

# 2. Plancher NonReg AVANT commit :
python -m pytest -q
# attendu : 150 passed (146 + 4) — jamais en dessous de 146

# 3. Fidélité registre :
python 04-Scripts/build_registry.py --version 2.31 --compare 01-Principes_Spécifications/registry_exigences.json
# attendu : 0/0/0 — et au hook : EXG ancrées 70 -> 72, liste auto-sans-test 40 -> 38 (TBX_1, TBX_2 sortent)

# 4. Commit (geste borné, chemins explicites) :
git add 03-Application/config.py 03-Application/Test/test_phase10_exposition.py \
        02-Donnees/Input_Phases/Phase10/seed/TLP_AMBER_Socle_TBox/DKG_TBox_Exposition.ttl \
        02-Donnees/Input_Phases/Phase10/seed/TLP_AMBER_Socle_TBox/DKG_SHACL_Exposition.ttl \
        02-Donnees/Input_Phases/Phase10/seed/TLP_RED_Instances_ABox/so2_exposition_v1.ttl
git commit -m "V4-P10-B1-Seq1 (DEV_DATA) : TBox exposition OPT-1 — axiomes+shapes AMBER, seed so2 exposition v1 (regle R1 WAN, posture foyer-frugal), recettes TBX_1/TBX_2 (4 tests, plancher 146->150)"
git push
```

## 📌 Hors périmètre de la session (rappel loi de séparation)

Métrique d'exploitabilité (B2, MET_1) ; requête d'atteignabilité (B3, REQ_1 — la sémantique « une règle existante = bloque » la rend déterministe en SPARQL pur) ; moulage LLM_1M ; branchement du seed P10 dans /audit (RECETTE_BACKEND) ; promotion des axiomes vers le Master TBox (flux gardien, fenêtre consolidation).