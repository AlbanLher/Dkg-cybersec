# 03-Application/Test/Moteurs_Modules_Fonctions/formalisation/test_phase10_moulage.py
"""
3-TEST — chaîne P10, brique LLM_1M (moulage du propositionneur « (b) bornée ») —
Recette : EXG-FWK-P10-LLM_1M
Candidats TTL pré-contraints moulés sur la TBox exposition (vocabulaire
déclaré uniquement) ; terme hors TBox => NON conforme sonore + proposition
d'évolution sur preuve, journalisée au sas (jamais d'écriture directe,
AA1) ; runtime absent => dégradé templates figés maintenu (0 token,
déterministe bit-à-bit) ; RAM au branchement => rapport structuré, jamais
de valeur inventée.
Terrain : seed P9 so2_terrain_v0 SEUL (matière LKG_2) + TBox exposition
(TLP:AMBER) + fonds EOL de recette. Lecture pure : seeds jamais modifiés,
workset jetable (tmp_path) au plus.
"""
from core.audit_engine import _generate_risk_analysis
from core.linkage_formaliser import construire_propositions
from core.llm_bridge import (detect_local_runtime, empreinte_ram_branchement,
                              mouler_candidat_ttl, recommend, recommend_moule)
from core.local_volumes import _read
import core.config as settings

_CTI_BULLETIN_SO2 = (
    "# Bulletin CTI local (recette LLM_1M — TLP:CLEAR simulé)\n"
    "# SMBv1 : protocole hérité en fin de support, CVE-2017-0144 "
    "(EternalBlue) y est associé.\n"
)

# Candidat hors vocabulaire : classe et propriété dkg: JAMAIS déclarées dans
# la TBox exposition — le moulage doit l'échec sonore (préfixes déclarés, BQ5).
_CANDIDAT_HORS_VOCAB = """@prefix dkg: <http://dkg.cybersec.org/tbox#> .
@prefix dkg-data: <http://dkg.cybersec.org/data#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

dkg-data:SVC-Test-LKG a dkg:Microservice ;
    rdfs:label "Service test (LLM_1M)"@fr ;
    dkg:exposesViaVPN dkg-data:Asset-Test-LKG .
"""


def _terrain_v0() -> str:
    return _read(settings.ABOX_INT_FONC_03_PATH)


def _tbox_exposition() -> str:
    return _read(settings.TBOX_REF_EXPOSITION_PATH)


def _proposition_smbv1():
    """Matière première : la proposition LKG_2 du littéral SMBv1 (terrain v0
    seul, l'implicite y est genu) + le finding correspondant."""
    terrain = _terrain_v0()
    fonds = _read(settings.ABOX_EXT_EOL_RECETTE_PATH)
    bilan, _ = _generate_risk_analysis(terrain, _CTI_BULLETIN_SO2, eol=fonds)
    props = construire_propositions(bilan, terrain, fonds)
    smb = [f for f in bilan
           if "Service SMBv1 / Port 445" in f.get("component", "")]
    return props[0], smb[0]


def test_exg_llm1m_recommend_moule_candidat_conforme():
    """Recette : EXG-FWK-P10-LLM_1M (D1)
    recommend moulé sur le candidat TTL pré-contraint de la chaîne LKG
    (proposition SMBv1) : conforme au vocabulaire DÉCLARÉ de la TBox
    exposition ; le service dégradé est maintenu, run=None (0 token)."""
    prop, finding = _proposition_smbv1()
    res = recommend_moule(finding, prop["ttl_candidat"], _tbox_exposition())
    assert res["mode"] == "degrade", "runtime absent => dégradé maintenu"
    assert res["run"] is None, "0 token en régime de croisière"
    assert res["proposition"]["regime"] == "HITL"
    m = res["moulage"]
    assert m["conforme"] is True
    assert m["mode"] == "moule"
    assert m["termes_hors_vocabulaire"] == []
    assert m["proposition_evolution"] is None
    assert m["triplets"] == 5, "type + label + port + providedBy + exposes"


def test_exg_llm1m_terme_hors_vocab_echec_sonore_evolution_via_sas(
        monkeypatch, tmp_path):
    """Recette : EXG-FWK-P10-LLM_1M (D2)
    Termes dkg: hors TBox (classe Microservice, propriété exposesViaVPN)
    => NON conforme SONORE + proposition d'évolution de vocabulaire sur
    preuve du graphe, journalisée au sas (régime HITL) — jamais d'écriture
    directe, l'humain garant de la TBox (AA1)."""
    monkeypatch.setattr(settings, "WORKSET_HITL_AUDIT_LOG_PATH",
                        tmp_path / "audit_hitl.log")
    res = mouler_candidat_ttl(
        _CANDIDAT_HORS_VOCAB, _tbox_exposition(),
        preuve_graphe=("littéral exposesVPN récurrent sur 3 actifs "
                       "(lecture SPARQL du terrain)"))
    assert res["conforme"] is False
    assert res["mode"] == "non_conforme"
    assert "dkg:Microservice" in res["termes_hors_vocabulaire"]
    assert "dkg:exposesViaVPN" in res["termes_hors_vocabulaire"]
    ev = res["proposition_evolution"]
    assert ev is not None, "évolution PROPOSÉE (b) bornée, pas un rejet sec"
    assert any("Microservice" in t for t in ev["termes"])
    assert "3 actifs" in ev["preuve_graphe"]
    assert "sas" in ev["voie"] and "LKG" in ev["portee"]
    log = (tmp_path / "audit_hitl.log").read_text(encoding="utf-8")
    assert "LLM1M_EVOCAB_PROPOSE" in log and "regime='HITL'" in log


def test_exg_llm1m_runtime_absent_degrade_maintenu_deterministe():
    """Recette : EXG-FWK-P10-LLM_1M (D3)
    Runtime absent => mode dégradé templates figés : service MAINTENU,
    run=None (0 token), reproductible bit-à-bit (LLM_3 inchangé) ; le
    moulage ne dépend PAS du runtime (il contraint le vocabulaire)."""
    prop, finding = _proposition_smbv1()
    r1 = recommend(finding, runtime=None)
    r2 = recommend(finding, runtime=None)
    assert r1["mode"] == "degrade" and r1["run"] is None
    assert r1 == r2, "déterminisme bit-à-bit (EXG-FWK-P9-LLM_3 inchangé)"
    m = mouler_candidat_ttl(prop["ttl_candidat"], _tbox_exposition())
    assert m["conforme"] is True
    # la sonde locale ne lève JAMAIS d'exception (air-gapped strict)
    runtime = detect_local_runtime()
    assert runtime is None or runtime["backend"] in ("ollama", "llama.cpp")


def test_exg_llm1m_ram_branchement_rapport_structure():
    """Recette : EXG-FWK-P10-LLM_1M (D4)
    Harnais RAM au branchement : runtime absent => mesure NON fabriquée —
    ram_kb None, cause tracée, report à l'abaque couche 3 ; jamais de
    valeur inventée. Le harnais est prêt pour le branchement réel."""
    rep = empreinte_ram_branchement(runtime=None)
    assert rep["branche"] is False
    assert rep["ram_kb"] is None, "aucune mesure inventée sans runtime"
    assert rep["abaque"] == "couche 3"
    assert "absent" in rep["cause"] and "abaque" in rep["cause"]
