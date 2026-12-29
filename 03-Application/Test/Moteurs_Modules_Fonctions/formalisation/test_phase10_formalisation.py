# 03-Application/Test/Moteurs_Modules_Fonctions/formalisation/test_phase10_formalisation.py
"""
3-TEST — chaîne P10, brique LKG_2 (formalisation des implicites moteur) —
Recette : EXG-FWK-P10-LKG_2
Pour tout finding linkage=implicite_litteral, le moteur produit une
proposition de delta (littéral source, record matché, TTL candidat,
confiance) soumise au sas hitm_gateway — jamais d'écriture directe.
Homonymie => contexte différenciateur, jamais de fusion aveugle. Rejet
journalisé => finding inchangé. Approbation => fusion WORKING SET
uniquement ; après approbation le pass SPARQL formel prime.
Terrain : seed P9 so2_terrain_v0 SEUL (l'implicite y est genu : aucun
dkg:Service première classe) + fonds EOL de recette (TLP:CLEAR). Lecture
pure : seeds jamais modifiés, workset jetable (tmp_path) au plus.
"""
from rdflib import Graph

from core.audit_engine import (_generate_risk_analysis,
                               LINKAGE_CHEMIN_GRAPHE,
                               LINKAGE_IMPLICITE_LITTERAL)
from core.hitm_gateway import approve_and_merge, reject, validate_delta
from core.linkage_formaliser import construire_propositions, soumettre_au_sas
from core.local_volumes import _read
import core.config as settings

_CTI_BULLETIN_SO2 = (
    "# Bulletin CTI local (recette LKG_2 — TLP:CLEAR simulé)\n"
    "# SMBv1 : protocole hérité en fin de support, CVE-2017-0144 "
    "(EternalBlue) y est associé.\n"
)

# Témoin homonymie : même littéral, DEUX composants candidats sur l'actif —
# le contexte différenciateur doit embarquer, aucun TTL unique (BQ5 : préfixes).
_TERRAIN_HOMONYMIE = """@prefix dkg: <http://dkg.cybersec.org/tbox#> .
@prefix dkg-data: <http://dkg.cybersec.org/data#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

dkg-data:Asset-Test-LKG2 a dkg:Asset ;
    rdfs:label "Actif test homonymie (LKG_2)"@fr ;
    dkg:exposesService "SMB (Port 445, SMBv1)" ;
    dkg:hasInstalledComponent dkg-data:Comp-X-LKG2 , dkg-data:Comp-Y-LKG2 .

dkg-data:Comp-X-LKG2 a dkg:SoftwareComponent ;
    rdfs:label "ComposantX"@fr ; dkg:version "1.0" ;
    dkg:isComponentOf dkg-data:Asset-Test-LKG2 .

dkg-data:Comp-Y-LKG2 a dkg:SoftwareComponent ;
    rdfs:label "ComposantY"@fr ; dkg:version "2.0" ;
    dkg:isComponentOf dkg-data:Asset-Test-LKG2 .
"""

# Témoin palier strict : littéral == productName du record ("SMBv1") -> 1.0.
_TERRAIN_STRICT = """@prefix dkg: <http://dkg.cybersec.org/tbox#> .
@prefix dkg-data: <http://dkg.cybersec.org/data#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

dkg-data:Asset-Strict-LKG2 a dkg:Asset ;
    rdfs:label "Actif test strict (LKG_2)"@fr ;
    dkg:exposesService "SMBv1" ;
    dkg:hasInstalledComponent dkg-data:Comp-Z-LKG2 .

dkg-data:Comp-Z-LKG2 a dkg:SoftwareComponent ;
    rdfs:label "ComposantZ"@fr ; dkg:version "3.0" ;
    dkg:isComponentOf dkg-data:Asset-Strict-LKG2 .
"""


def _terrain_v0() -> str:
    """Seed P9 so2 SEUL : le littéral exposesService y est un vrai implicite."""
    return _read(settings.ABOX_INT_FONC_03_PATH)


def _fonds_eol() -> str:
    return _read(settings.ABOX_EXT_EOL_RECETTE_PATH)


def _bilan(terrain: str):
    bilan, _ = _generate_risk_analysis(terrain, _CTI_BULLETIN_SO2,
                                       eol=_fonds_eol())
    return bilan


def test_exg_lkg2_proposition_smbv1_soumise_au_sas(monkeypatch, tmp_path):
    """Recette : EXG-FWK-P10-LKG_2 (D1)
    Finding SMBv1 implicite_litteral -> proposition de raccord
    Service/SoftwareComponent (ABL_1/EOL_4) : littéral source, record matché
    eol-smbv1, confiance 0.5 (palier mot-clé), TTL candidat parsable
    raccordant asset->Service->Comp-Win7. Le finding n'est JAMAIS muté."""
    terrain, fonds = _terrain_v0(), _fonds_eol()
    bilan = _bilan(terrain)
    props = construire_propositions(bilan, terrain, fonds)
    assert len(props) == 1, "une seule proposition attendue (littéral SMBv1)"
    p = props[0]
    assert p["litteral_source"] == "SMB (Port 445, SMBv1)"
    assert p["record_matche"].endswith("eol-smbv1")
    assert p["confiance"] == 0.5, "palier mot-clé (littéral != productName strict)"
    assert p["ambiguite"] is False and p["deja_formalise"] is False
    assert "dkg:providedBy dkg-data:Comp-Win7-so2" in p["ttl_candidat"]
    assert "dkg:exposes dkg-data:SVC-PROP-smbv1" in p["ttl_candidat"]
    assert validate_delta(p["ttl_candidat"]) is True, "TTL candidat parsable rdflib"
    # le finding reste implicite_litteral, jamais muté (A2/LKG_1 intacts)
    smb = [f for f in bilan
           if "Service SMBv1 / Port 445" in f.get("component", "")]
    assert smb and smb[0]["linkage"] == LINKAGE_IMPLICITE_LITTERAL
    # soumission au sas : trace LKG2_PROPOSE au journal unique (workset jetable)
    monkeypatch.setattr(settings, "WORKSET_HITL_AUDIT_LOG_PATH",
                        tmp_path / "audit_hitl.log")
    res = soumettre_au_sas(p)
    assert res["statut"] == "SOUMIS"
    log = (tmp_path / "audit_hitl.log").read_text(encoding="utf-8")
    assert "LKG2_PROPOSE" in log and "regime='HITL'" in log


def test_exg_lkg2_rejet_journalise_finding_inchange(monkeypatch, tmp_path):
    """Recette : EXG-FWK-P10-LKG_2 (D2)
    Rejet au sas -> ligne HITL_REJECT à l'audit trail (SHA-256 + UTC) ;
    le finding reste inchangé (implicite_litteral), la proposition est
    rejouable à l'identique ; aucun seed modifié."""
    terrain, fonds = _terrain_v0(), _fonds_eol()
    props = construire_propositions(_bilan(terrain), terrain, fonds)
    assert props, "matière première : au moins une proposition"
    monkeypatch.setattr(settings, "WORKSET_HITL_AUDIT_LOG_PATH",
                        tmp_path / "audit_hitl.log")
    res = reject(props[0]["ttl_candidat"])
    assert res["status"] == "REJECTED"
    log = (tmp_path / "audit_hitl.log").read_text(encoding="utf-8")
    assert "HITL_REJECT" in log and "REJECT(by-operator)" in log
    # rejet != perte : proposition rejouable à l'identique, finding inchangé
    props2 = construire_propositions(_bilan(terrain), terrain, fonds)
    assert props2[0]["ttl_candidat"] == props[0]["ttl_candidat"]
    smb = [f for f in _bilan(terrain)
           if "Service SMBv1 / Port 445" in f.get("component", "")]
    assert smb[0]["linkage"] == LINKAGE_IMPLICITE_LITTERAL
    assert "SVC-PROP" not in terrain, "le seed P9 reste INTACT"


def test_exg_lkg2_homonymie_contexte_pas_de_fusion_aveugle():
    """Recette : EXG-FWK-P10-LKG_2 (D3)
    Deux composants candidats sur l'actif (même terme, sens divergent selon
    un contexte absent de la TBox) -> ambiguité : contexte différenciateur
    embarqué, AUCUN TTL unique (jamais de fusion aveugle)."""
    terrain = _TERRAIN_HOMONYMIE
    props = construire_propositions(_bilan(terrain), terrain, _fonds_eol())
    assert len(props) == 1
    p = props[0]
    assert p["ambiguite"] is True
    assert p["ttl_candidat"] == "", "pas de TTL unique en cas d'homonymie"
    assert len(p["candidats_composants"]) == 2
    assert any("ComposantX" in c for c in p["candidats_composants"])
    assert any("ComposantY" in c for c in p["candidats_composants"])


def test_exg_lkg2_palier_strict_confiance_1():
    """Recette : EXG-FWK-P10-LKG_2 (D3b)
    Égalité stricte littéral/productName -> confiance 1.0 (palier haut de
    l'arbitrage 20/12) ; le TTL candidat raccorde l'unique composant."""
    terrain = _TERRAIN_STRICT
    props = construire_propositions(_bilan(terrain), terrain, _fonds_eol())
    assert len(props) == 1
    p = props[0]
    assert p["confiance"] == 1.0
    assert p["litteral_source"] == "SMBv1"
    assert "dkg:providedBy dkg-data:Comp-Z-LKG2" in p["ttl_candidat"]


def test_exg_lkg2_approbation_formel_prime_au_reaudit(monkeypatch, tmp_path):
    """Recette : EXG-FWK-P10-LKG_2 (D4)
    Approbation au sas -> fusion WORKING SET uniquement (seeds intacts) ;
    terrain + delta en mémoire : le pass SPARQL formel prime après
    approbation — le finding Windows 7 passe à chemin_graphe et la
    proposition SMBv1 devient vide (deja_formalise, plus rien à écrire)."""
    terrain, fonds = _terrain_v0(), _fonds_eol()
    props = construire_propositions(_bilan(terrain), terrain, fonds)
    ttl = props[0]["ttl_candidat"]
    # sas : workset jetable ; contrôle SHACL déjà receté (GTW_2) -> garde
    # parse GOU_22 seule sur ce passage (shapes absents du bac à sable).
    monkeypatch.setattr(settings, "WORKSET_TBOX_PATH",
                        tmp_path / "workset_tbox.ttl")
    monkeypatch.setattr(settings, "WORKSET_HITL_AUDIT_LOG_PATH",
                        tmp_path / "audit_hitl.log")
    monkeypatch.setattr(settings, "SHACL_REF_SOCLE_PATH",
                        tmp_path / "absent_shacl.ttl")
    res = approve_and_merge(ttl)
    assert res["status"] == "SUCCESS", res["message"]
    ws = (tmp_path / "workset_tbox.ttl").read_text(encoding="utf-8")
    assert "SVC-PROP-smbv1" in ws, "fusion dans le WORKING SET"
    assert "SVC-PROP" not in terrain, "le seed P9 reste INTACT"
    # re-audit sur terrain + delta (état après approbation, en mémoire) :
    terrain2 = terrain + "\n" + ttl
    bilan2 = _bilan(terrain2)
    win7 = [f for f in bilan2 if "Windows 7" in f.get("component", "")
            and "CVE-2017-0144" in f.get("component", "")]
    assert win7[0]["linkage"] == LINKAGE_CHEMIN_GRAPHE, \
        "le formel prime après approbation"
    props2 = construire_propositions(bilan2, terrain2, fonds)
    smb2 = [p2 for p2 in props2
            if p2["litteral_source"] == "SMB (Port 445, SMBv1)"]
    assert smb2 and smb2[0]["deja_formalise"] is True
    assert smb2[0]["ttl_candidat"] == "", "plus rien à écrire"
    # le raccord formel est lisible en SPARQL pur (chaîne OPT-1 complète)
    g2 = Graph()
    g2.parse(data=terrain2, format="turtle")
    chaines = list(g2.query(
        "PREFIX dkg: <http://dkg.cybersec.org/tbox#> "
        "SELECT ?a ?s ?c WHERE { ?a dkg:exposes ?s . "
        "?s dkg:providedBy ?c . }"))
    assert any("SVC-PROP-smbv1" in str(s) for _a, s, _c in chaines)

