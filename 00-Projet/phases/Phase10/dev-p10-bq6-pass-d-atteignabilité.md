# DEV P10 — Brique BQ6 : pass d'atteignabilité (session V4-P10-BQ6-Seq2, DEV_REQ)

> Contrat `[CONTEXT: DEV]` : bibliothèque + tests + recette, aucune intégration applicative.
> Arbitrages figés (Seq1, commit `b1a7618`) : **A1 module dédié `core/reachability.py`** ; **A2 composite contextuel inclus** (formule canonique `atteignable ? × (sévérité × facteurs)`). Sémantique BQ4 : une `FilteringRule` existante bloque le service ciblé depuis `inZone` dans `direction`.
> Attendus de recette : plancher **158** (154+4), ancrage **74/125** (REQ_1 ancrée), « auto sans test » **35**, registre v2.33 idempotent, `[RATIO-P10-BQ6]` dans la sortie.
> Leçons BQ5 appliquées : préfixes déclarés en tête de tout patch ; `STR()` sur les jointures de littéraux ; `list()` sur les résultats SPARQL ; vérifier `git diff --cached` avant commit (git add sur fichier non modifié = no-op silencieux).

## 📄 Livrable 1 — `core/reachability.py` (NOUVEAU)

```python
"""
MOTEUR — pass d atteignabilité lecture seule (brique BQ6, OPT-1) —
recette/EXG tracés : EXG-FWK-P10-REQ_1 (atteignable(service, zone, direction)
booléen déterministe : une FilteringRule existante filtrant le service depuis
inZone dans direction bloque la voie ; chemin zone × règle × service ×
composant × vulnérabilité lisible en SPARQL pur, deux lectures — voies
bloquées, voies ouvertes ; composite contextuel = formule canonique
atteignable ? × (sévérité × facteurs de contrôle), 0.0 sur voie bloquée).
Aucune écriture graphe ; what-if par recompute en mémoire (arbitrage A3).
"""
from rdflib import Graph, URIRef

from core.config import DKG_TBOX  # SSOT — namespace centralisé
from core.exploitability import exploitabilite  # pont core → core (BQ5)

# [EXG-FWK-P10-REQ_1] Une règle existante filtrant le service depuis la zone
# dans la direction bloque la voie — ASK déterministe, close-world.
_Q_BLOQUEE = f"""
PREFIX dkg: <{DKG_TBOX}>
ASK WHERE {{
    ?r dkg:filters ?svc ;
       dkg:inZone ?zone ;
       dkg:direction ?direction .
}}
"""

# [EXG-FWK-P10-REQ_1] Lecture 1 — voies BLOQUÉES : règle jointe, chaîne complète.
_Q_CHEMIN_BLOQUE = f"""
PREFIX dkg: <{DKG_TBOX}>
SELECT ?regle ?actif ?svc ?comp ?vuln WHERE {{
    ?regle dkg:filters ?svc ;
           dkg:inZone ?zone ;
           dkg:direction ?direction .
    ?actif dkg:exposes ?svc .
    ?svc dkg:providedBy ?comp .
    ?comp dkg:hasVulnerability ?vuln .
}}
"""

# [EXG-FWK-P10-REQ_1] Lecture 2 — voies OUVERTES : aucune règle sur la voie.
_Q_CHEMIN_OUVERT = f"""
PREFIX dkg: <{DKG_TBOX}>
SELECT ?actif ?svc ?comp ?vuln WHERE {{
    ?actif dkg:exposes ?svc .
    ?svc dkg:providedBy ?comp .
    ?comp dkg:hasVulnerability ?vuln .
    FILTER NOT EXISTS {{
        ?r dkg:filters ?svc ;
           dkg:inZone ?zone ;
           dkg:direction ?direction .
    }}
}}
"""


def atteignable(g: Graph, svc: URIRef, zone: str, direction: str) -> bool:
    """# [EXG-FWK-P10-REQ_1] Booléen déterministe ; service inconnu -> False observable."""
    if (svc, None, None) not in g:
        return False  # jamais de silence : l inconnu n est pas ouvert
    lie = bool(
        list(g.query(_Q_BLOQUEE, initBindings={"svc": svc, "zone": Literal(zone), "direction": Literal(direction)}))
    )
    return not lie


def chemin_bloque(g: Graph, zone: str, direction: str) -> list:
    """# [EXG-FWK-P10-REQ_1] Lecture 1 : chaînes complètes des voies fermées."""
    return list(
        g.query(
            _Q_CHEMIN_BLOQUE,
            initBindings={"zone": Literal(zone), "direction": Literal(direction)},
        )
    )


def chemin_ouvert(g: Graph, zone: str, direction: str) -> list:
    """# [EXG-FWK-P10-REQ_1] Lecture 2 : chaînes complètes des voies exposées."""
    return list(
        g.query(
            _Q_CHEMIN_OUVERT,
            initBindings={"zone": Literal(zone), "direction": Literal(direction)},
        )
    )


def exploitabilite_contextuelle(g: Graph, svc: URIRef, zone: str, direction: str) -> float:
    """# [EXG-FWK-P10-REQ_1] Composite canonique : atteignable ? x (sévérité x facteurs)."""
    if not atteignable(g, svc, zone, direction):
        return 0.0
    return exploitabilite(g, svc).score
```

> ⚠️ À la pose : ajouter l'import `from rdflib import Literal` en tête avec `Graph, URIRef` (oubli possible à la copie). Le test `(svc, None, None) not in g` vérifie que le service existe dans le graphe avant tout verdict — un service absent n'est « ouvert » par défaut (close-world, échec observable).

## 📄 Livrable 2 — `test_phase10_reachability.py` (NOUVEAU)

```python
"""
3-TEST — pass d atteignabilité BQ6 — recette/EXG :
  EXG-FWK-P10-REQ_1 (booléen déterministe, chemin 2 lectures, composite
  contextuel, what-if en mémoire, lecture pure).
Terrain : seed P9 (so2_terrain_v0, INTACT) + seed P10 (TBox/SHACL exposition,
so2_exposition_v1 avec R1-SMBv1-WAN). SPARQL, jamais regex sur .ttl ; échec
sonore.
"""
import pytest
from rdflib import Graph, Literal, URIRef

from core.config import (
    DKG_DATA,
    DKG_TBOX,
    SEED_ABOX_SO2_PATH,
    SEED_TBOX_DEMO_PATH,
    SEED_TBOX_EXPOSITION_PATH,
    SEED_SO2_EXPOSITION_PATH,
)
from core.reachability import (
    atteignable,
    chemin_bloque,
    chemin_ouvert,
    exploitabilite_contextuelle,
)

SVC_SMBV1 = DKG_DATA["SVC-SMBv1-so2"]
COMP_WIN7 = DKG_DATA["Comp-Win7-so2"]
CVE_2017 = DKG_DATA["Local-CVE-2017-0144"]


def _graphe() -> Graph:
    """Terrain complet en mémoire : TBox P8+P10, ABox so2 P9+P10 (lecture pure)."""
    g = Graph()
    for p in (
        SEED_TBOX_DEMO_PATH,
        SEED_TBOX_EXPOSITION_PATH,
        SEED_ABOX_SO2_PATH,
        SEED_SO2_EXPOSITION_PATH,
    ):
        g.parse(p, format="turtle")
    return g


def test_exg_req1_booleen_deterministe():
    """Recette : EXG-FWK-P10-REQ_1
    D1 : R1-SMBv1-WAN bloque la voie WAN/entrant ; LAN/entrant est ouverte
    (aucune règle, matière what-if) ; un service inconnu n est jamais ouvert."""
    g = _graphe()
    assert atteignable(g, SVC_SMBV1, "WAN", "entrant") is False
    assert atteignable(g, SVC_SMBV1, "LAN", "entrant") is True
    assert atteignable(g, DKG_DATA["SVC-Fictif-Inconnu-so2"], "WAN", "entrant") is False


def test_exg_req1_chemin_deux_lectures():
    """Recette : EXG-FWK-P10-REQ_1
    D2 : le chemin zone x règle x service x composant x vulnérabilité est
    lisible en SPARQL pur dans les deux lectures (bloquées / ouvertes)."""
    g = _graphe()
    # Lecture 1 (bloquées) : 1 chaîne WAN — R1 -> SVC -> Comp-Win7 -> CVE.
    bloquees = chemin_bloque(g, "WAN", "entrant")
    assert len(bloquees) == 1
    regle, actif, svc, comp, vuln = bloquees[0]
    assert "R1-SMBv1-WAN" in str(regle)
    assert "Asset-PC-Individuel-so2" in str(actif)
    assert svc == SVC_SMBV1 and comp == COMP_WIN7 and vuln == CVE_2017
    # Symétrique LAN : aucune voie bloquée.
    assert chemin_bloque(g, "LAN", "entrant") == []
    # Lecture 2 (ouvertes) : WAN -> 0 ligne (tout est filtré) ; LAN -> la chaîne complète.
    assert chemin_ouvert(g, "WAN", "entrant") == []
    ouvertes = chemin_ouvert(g, "LAN", "entrant")
    assert len(ouvertes) == 1
    assert ouvertes[0][2] == COMP_WIN7  # (actif, svc, comp, vuln) : index 2 = composant


def test_exg_req1_composite_contextuel():
    """Recette : EXG-FWK-P10-REQ_1
    D3 : composite canonique — 0.0 sur voie bloquée (WAN), 0.81 sur voie
    ouverte (LAN, métrique BQ5 sur facteur 1.0)."""
    g = _graphe()
    assert exploitabilite_contextuelle(g, SVC_SMBV1, "WAN", "entrant") == 0.0
    assert exploitabilite_contextuelle(g, SVC_SMBV1, "LAN", "entrant") == pytest.approx(0.81)


def test_exg_req1_whatif_et_lecture_pure():
    """Recette : EXG-FWK-P10-REQ_1
    D4 : what-if en mémoire — pose de R2-SMBv1-LAN ferme la voie LAN, le
    composite passe à 0.0 ; lecture pure vérifiée (graphe de base intact)."""
    g_wi = _graphe()
    r2 = DKG_DATA["R2-SMBv1-LAN"]
    g_wi.add((r2, DKG_TBOX.filters, SVC_SMBV1))
    g_wi.add((r2, DKG_TBOX.inZone, Literal("LAN")))
    g_wi.add((r2, DKG_TBOX.direction, Literal("entrant")))
    assert atteignable(g_wi, SVC_SMBV1, "LAN", "entrant") is False
    assert len(chemin_ouvert(g_wi, "LAN", "entrant")) == 0
    assert exploitabilite_contextuelle(g_wi, SVC_SMBV1, "LAN", "entrant") == 0.0

    # Le graphe de base n a pas bougé (lecture pure : ce qui est posé en
    # mémoire ne fuit jamais vers les autres instances).
    assert atteignable(_graphe(), SVC_SMBV1, "LAN", "entrant") is True

    # Budget frugalité : coûts mesurés, jamais subis.
    g_tbox = Graph(); g_tbox.parse(SEED_TBOX_EXPOSITION_PATH, format="turtle")
    g_p10 = Graph(); g_p10.parse(SEED_SO2_EXPOSITION_PATH, format="turtle")
    print(f"\n[RATIO-P10-BQ6] exposition P10={len(g_p10)} | TBox exposition={len(g_tbox)} triplets | what-if=3 triplets en mémoire")
```

> ⚠️ Vérifs à la pose : (1) l'IRI de la règle (`R1-SMBv1-WAN`) et le littéral de direction (`entrant`) doivent matcher le seed — `grep -n "R1-SMBv1\|direction\|inZone" 02-Donnees/Input_Phases/Phase10/seed/TLP_RED_Instances_ABox/so2_exposition_v1.ttl` ; (2) l'ordre des colonnes du `chemin_ouvert` est (actif, svc, comp, vuln) sans la règle — index 2 = composant ; (3) ajouter l'import `Literal` dans `reachability.py` si non copié.

## ⚙️ Recette (commandes + attendus)

```bash
python -m pytest 03-Application/Test/test_phase10_reachability.py -v
# attendu : 4 passed, [RATIO-P10-BQ6], zéro ⚠️ conftest (mapping posé AVANT)
python -m pytest -q
# attendu : 158 passed
python 04-Scripts/build_registry.py --version 2.33 --compare 01-Principes_Spécifications/registry_exigences.json
# attendu : 0/0/0
```

## 📦 Commit Seq2 (un geste = un commit, chemins explicites)

1. Mapping conftest **d'abord** : `"test_phase10_reachability.py": "TEC",` (même famille moteurs) ;
2. Vérifier le staging : `git diff --cached --stat` doit montrer **5 fichiers** (conftest inclus) ;
3. Commit :

```bash
git add 03-Application/core/reachability.py
git add 03-Application/Test/test_phase10_reachability.py
git add 03-Application/conftest.py
git commit -m "V4-P10-BQ6-Seq2 (DEV_REQ) : pass atteignabilité REQ_1 — booléen ASK, chemin 2 lectures, composite contextuel ; what-if LAN ferme la voie ; 4 tests, plancher 158"
git push
```

4. Les vues/registres régénérés par le hook partent au **Seq2b** (même mécanique que BQ5) :
   `git add` des vues/registres régénérés + commit `V4-P10-BQ6-Seq2b : …`.

> Hook attendu au Seq2 : plancher **158**, ancrage **74/125**, ancres ~161, « auto sans test » **35** (reste P10 : LKG_1, LKG_2, LLM_1M), registre idempotent.
> À la clôture BQ6, le trio P10 exposition est complet : TBox (BQ4) + métrique (BQ5) + atteignabilité (BQ6). Restent LKG_1/LKG_2/LLM_1M, la consolidation (dettes + arbitrage SPC-FWK-P10-EOL) et le chantier 5S.