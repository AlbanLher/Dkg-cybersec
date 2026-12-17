"""
Recettes NonReg du socle BQ3 llm_bridge (V4-P9-BQ3, fenêtre étape 5, 2026-12-17) :
  EXG-FWK-P9-LLM_2 — autodétection runtime local : sans runtime, démarrage en
    mode dégradé sans erreur (jamais d'exception, jamais d'appel externe) ;
  EXG-FWK-P9-LLM_3 — mode dégradé templates figés : recommandation identique
    bit-à-bit sur deux exécutions (déterminisme, zéro coût d'inférence) ;
  EXG-FWK-P9-LLM_1 (preuve de vie socle) : propose-only — aucun import
    fastapi/api/phases dans llm_bridge, aucune dépendance réseau d'écriture.
Le moulage LLM_1 (candidats TTL/SPARQL pré-contraints) est recette `prevue` :
renvoyé au cadrage P10 avec la TBox exposition (spec rév. 5, OPT-2 16/12).
"""
import json
from pathlib import Path

from core import llm_bridge


def test_llm2_sans_runtime_mode_degrade_sans_erreur():
    """EXG-FWK-P9-LLM_2 : dégradation silencieuse — la sonde ne lève jamais,
    et sans runtime la recommandation bascule en dégradé sans crash."""
    runtime = llm_bridge.detect_local_runtime(timeout=0.05)
    assert runtime is None or isinstance(runtime, dict)
    out = llm_bridge.recommend({"component": "Windows 7",
                                "eol_date": "2020-01-14"},
                               runtime=None)
    assert out["mode"] == "degrade"
    assert out["run"] is None


def test_llm2_runtime_simule_candidats_descriptifs():
    """EXG-FWK-P9-LLM_2 (SIDEBAR, présence runtime simulée) : la sonde des
    candidats ne touche que la boucle locale (127.0.0.1), air-gapped strict."""
    for cand in llm_bridge.CANDIDATS_RUNTIME:
        assert cand["host"] == "127.0.0.1"
        assert cand["port"] in (11434, 8080)
    # socle OPT-2 : runtime détecté ou non, le moulage LLM_1 est P10
    out = llm_bridge.recommend({"component": "x"},
                               runtime={"backend": "ollama",
                                        "base_url": "http://127.0.0.1:11434"})
    assert out["mode"] == "degrade" and out["run"] is None


def test_llm3_mode_degrade_deterministe_bit_a_bit():
    """EXG-FWK-P9-LLM_3 : deux exécutions => sorties identiques bit-à-bit."""
    finding = {"component": "Windows 7", "eol_date": "2020-01-14",
               "eol_source_note": "Support étendu terminé — Microsoft Lifecycle"}
    a = llm_bridge.recommend(finding, runtime=None)
    b = llm_bridge.recommend(finding, runtime=None)
    assert json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)
    assert a["template"] in llm_bridge.TEMPLATES_FIGES


def test_llm3_selection_de_template_figee_et_stable():
    """EXG-FWK-P9-LLM_3 : le choix du template est figé — finding EOL =>
    durcissement ; finding exposition/filtrage => filtrage."""
    t_eol = llm_bridge.recommend({"component": "Windows 7",
                                  "eol_date": "2020-01-14"})
    t_exp = llm_bridge.recommend({"component": "SMB (Port 445, SMBv1)",
                                  "status": "service exposé"})
    assert t_eol["template"] == "tpl_durcissement"
    assert t_exp["template"] == "tpl_filtrage"


def test_llm1_propose_only_aucune_ecriture_ni_import_fastapi():
    """EXG-FWK-P9-LLM_1 (preuve de vie, grep d'imports) : le module ne porte
    aucune route d'écriture, aucun import fastapi/requests/urllib — les
    propositions transitent par hitm_gateway (GTW_2)."""
    src = Path(llm_bridge.__file__).read_text(encoding="utf-8")
    assert "fastapi" not in src
    assert "requests" not in src
    assert "urllib" not in src
    out = llm_bridge.recommend({"component": "Windows 7"})
    assert out["proposition"]["regime"] == "HITL"
