# 03-Application/Test/Moteurs_Modules_Fonctions/formalisation/test_phase10_linkage.py
"""
3-TEST — chaîne P10, brique LKG_1 (statut de jointure des findings) —
Recette : EXG-FWK-P10-LKG_1
Tout finding enrichi porte son mode de jointure dans un champ linkage à
vocabulaire FERME (chemin_graphe | implicite_litteral), jusqu'à la sortie
audit — y compris les enrichissements eol_* de P9 (amendement du contrat
findings figé, SPC-FWK-P9 rév. 6). Le formel prime (chemin OPT-1) ; la
jointure par littéral (mot-clé exposesService ou match label EOL) porte
implicite_litteral. Un finding NON enrichi ne porte AUCUN champ (témoin).
Terrain : seed P9 (so2_terrain_v0, INTACT) + seed P10 (so2_exposition_v1),
fonds EOL de recette (ABOX_EXT_EOL_RECETTE_PATH, TLP:CLEAR). Lecture pure :
aucun seed modifié, aucune écriture graphe.
"""
from fastapi import FastAPI
from fastapi.testclient import TestClient
from rdflib import Graph

from api.routes_phase8 import router
from core.audit_engine import (_generate_risk_analysis,
                               LINKAGE_CHEMIN_GRAPHE,
                               LINKAGE_IMPLICITE_LITTERAL)
from core.local_volumes import _read
import core.config as settings

# Bulletin CTI de recette (déterministe, offline) : contient le mot-clé
# déclencheur de la branche littérale SMBv1 — aucun réseau, aucun buffer.
_CTI_BULLETIN_SO2 = (
    "# Bulletin CTI local (recette LKG_1 — TLP:CLEAR simulé)\n"
    "# SMBv1 : protocole hérité en fin de support, CVE-2017-0144 "
    "(EternalBlue) y est associé.\n"
)

# Témoin synthétique minimal : un actif + un composant AUCUN record EOL,
# AUCUNE exposition — le finding non enrichi ne doit PAS porter de linkage.
_TEMOIN_ABOX = """@prefix dkg: <http://dkg.cybersec.org/tbox#> .
@prefix dkg-data: <http://dkg.cybersec.org/data#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

dkg-data:Asset-Temoin a dkg:Asset ;
    rdfs:label "Actif témoin (LKG_1)"@fr ;
    dkg:hasInstalledComponent dkg-data:Comp-Temoin .

dkg-data:Comp-Temoin a dkg:SoftwareComponent ;
    rdfs:label "LogicielTemoin"@fr ;
    dkg:componentId "comp-temoin" ;
    dkg:version "1.0" ;
    dkg:isComponentOf dkg-data:Asset-Temoin ;
    dkg:hasVulnerability dkg-data:Local-CVE-TEMoin .

dkg-data:Local-CVE-TEMoin a dkg:Vulnerability ;
    rdfs:label "Vulnérabilité témoin (LKG_1)"@en ;
    dkg:cveId "CVE-TEMoin-0001" ;
    dkg:cvssScore "5.0"^^xsd:float ;
    dkg:isVulnerabilityOf dkg-data:Comp-Temoin .
"""

_FERMÉ = {LINKAGE_CHEMIN_GRAPHE, LINKAGE_IMPLICITE_LITTERAL}


def _terrain_so2() -> str:
    """Union P9 v0 + P10 exposition v1, textes SSOT concaténés (lecture pure)."""
    return (_read(settings.ABOX_INT_FONC_03_PATH) + "\n"
            + _read(settings.ABOX_INT_FONC_03_EXPOSITION_PATH))


def _fonds_eol() -> str:
    return _read(settings.ABOX_EXT_EOL_RECETTE_PATH)


def _audit_so2():
    """Sortie audit sur le terrain so2 complet (moteur, déterministe)."""
    bilan, _ = _generate_risk_analysis(_terrain_so2(), _CTI_BULLETIN_SO2,
                                       eol=_fonds_eol())
    return bilan


def test_exg_lkg1_so2_windows7_chemin_graphe():
    """Recette : EXG-FWK-P10-LKG_1 (D1)
    Le finding Windows 7 (composant sur le chemin formel OPT-1 du seed
    exposition, enrichi eol_* par le greffon P9) porte linkage=chemin_graphe
    et sa date EOL sourcée voyage avec lui."""
    bilan = _audit_so2()
    win7 = [f for f in bilan if "Windows 7" in f.get("component", "")
            and "CVE-2017-0144" in f.get("component", "")]
    assert len(win7) == 1, "un seul finding Windows 7 attendu sur so2"
    f = win7[0]
    assert f.get("linkage") == LINKAGE_CHEMIN_GRAPHE, (
        f"le formel prime : finding raccordé par exposes/providedBy — "
        f"linkage={f.get('linkage')!r}")
    assert f.get("eol_date") == "2020-01-14", "enrichissement eol_* P9 conservé"
    assert f.get("eol_source_note"), "la source EOL voyage avec le finding"


def test_exg_lkg1_so2_smbv1_implicite_litteral():
    """Recette : EXG-FWK-P10-LKG_1 (D2)
    Le finding SMBv1 (joint par le littéral exposesService, branche mot-clé)
    porte linkage=implicite_litteral — l'implicite devient visible,
    matière première de la formalisation LKG_2."""
    bilan = _audit_so2()
    smb = [f for f in bilan if "Service SMBv1 / Port 445" in f.get("component", "")]
    assert smb, "le finding SMBv1 (branche littérale) doit exister sur so2"
    for f in smb:
        assert f.get("linkage") == LINKAGE_IMPLICITE_LITTERAL, (
            f"jointure par littéral exposesService attendue — "
            f"linkage={f.get('linkage')!r}")


def test_exg_lkg1_vocabulaire_ferme_partout():
    """Recette : EXG-FWK-P10-LKG_1 (D3)
    Aucune valeur hors vocabulaire fermé dans la sortie audit (les valeurs
    historiques 'formel'/'implicite' sont abrogées par l'amendement)."""
    for abox, cti, label in ((_terrain_so2(), _CTI_BULLETIN_SO2, "so2"),
                             (_read(settings.ABOX_INT_FONC_01_PATH), "", "foyer")):
        bilan, _ = _generate_risk_analysis(abox, cti, eol=_fonds_eol())
        for f in bilan:
            assert f.get("linkage") in _FERMÉ | {None}, (
                f"[{label}] vocabulaire fermé violé : linkage={f.get('linkage')!r} "
                f"sur {f.get('component')!r}")


def test_exg_lkg1_temoin_sans_jointure_sans_champ():
    """Recette : EXG-FWK-P10-LKG_1 (D4)
    Témoin : un finding NON enrichi (ni chemin formel, ni match EOL, ni
    mot-clé) ne porte AUCUN champ linkage — le champ signifie quelque chose,
    il n'est pas décoratif."""
    bilan, _ = _generate_risk_analysis(_TEMOIN_ABOX, "", eol=_fonds_eol())
    findings = [f for f in bilan if "LogicielTemoin" in f.get("component", "")]
    assert findings, "le témoin doit produire un finding"
    for f in findings:
        assert "linkage" not in f, (
            f"finding non enrichi sans champ linkage — trouvé {f.get('linkage')!r}")


def test_exg_lkg1_route_audit_mode_so2():
    """Recette : EXG-FWK-P10-LKG_1 (D5)
    POST /audit mode so2 : l'union P9+P10 est servie par la route (mode so2
    étendu), le finding Windows 7 ressort linkage=chemin_graphe — sans
    dépendre du buffer CTI ni du volume EOL du SSOT (robuste offline)."""
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)
    response = client.post("/api/phase8/audit",
                           json={"mode": "so2", "enabled_network_sources": []})
    assert response.status_code == 200
    bilan = response.json()["nl_bilan"]
    win7 = [f for f in bilan if "Windows 7" in f.get("component", "")
            and "CVE-2017-0144" in f.get("component", "")]
    assert win7, "mode so2 doit servir l'union P9+P10 (chemin formel visible)"
    assert win7[0].get("linkage") == LINKAGE_CHEMIN_GRAPHE
