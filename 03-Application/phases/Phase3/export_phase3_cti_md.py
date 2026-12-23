#!/usr/bin/env python3
"""
export_phase3_cti_md.py
Génération de la documentation Markdown synthétique de l'ABox CTI Externe (TLP:CLEAR).
Aligné avec le schéma TBox centralisé (tbox#), incluant la table d'acronymes et les diagrammes Mermaid.
Rév. 2026-11-25 (étape 3, vague 3) : ancrage core.config (l ancien acces
top-level visait un module disparu lors du découpage v2) + écriture
DIRECTE du MD Master (GOU_2 v2.3 — plus de relais snapshot ni copie
miroir), démarrage depuis n importe où. Le prédicat dkg:exploitsWeakness
est conservé : c'est celui de la zone CTI Externe (signature « CTI coché »
du greffon audit), pas de réconciliation hasWeakness ici.
"""

import sys
from pathlib import Path
from rdflib import Graph

# Ancrage SSOT vers 03-Application/ pour importer core.config
APP_DIR = Path(__file__).resolve().parent.parent.parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from core.config import (
    ABOX_EXT_CTI_PATH,
    ABOX_CTI_MD_PATH,
    DIR_COFFRE_ABOX_EXT
)


def generate_cti_markdown():
    if not ABOX_EXT_CTI_PATH.exists():
        raise FileNotFoundError(f"Fichier ABox CTI introuvable : {ABOX_EXT_CTI_PATH}")

    g = Graph()
    g.parse(str(ABOX_EXT_CTI_PATH), format="turtle")

    master_md_path = ABOX_CTI_MD_PATH

    lines = [
        "# 📑 Livrable Phase 3 - ABox CTI Externe & Référentiels Menaces",
        "",
        "**Classification :** `TLP:CLEAR` (Public / Partageable)  ",
        f"**Source Turtle :** `{ABOX_EXT_CTI_PATH.name}`  ",
        f"**Nombre total de triples RDF :** {len(g)}  ",
        "",
        "---",
        "",
        "## 📖 Glossaire & Acronymes",
        "",
        "| Acronyme | Définition Complète | Contextualisation DKG |",
        "| :--- | :--- | :--- |",
        "| **APT** | Advanced Persistent Threat | Groupe d'attaquants hautement qualifiés menant des attaques ciblées et prolongées. |",
        "| **CISA KEV** | Known Exploited Vulnerabilities Catalogue | Registre des vulnérabilités exploitées activement. |",
        "| **CTI** | Cyber Threat Intelligence | Renseignement structuré sur les menaces informatiques. |",
        "| **CVE** | Common Vulnerabilities and Exposures | Dictionnaire public des vulnérabilités de sécurité connues. |",
        "| **CWE** | Common Weakness Enumeration | Système de classification des faiblesses logicielles et matérielles. |",
        "| **CAPEC** | Common Attack Pattern Enumeration and Classification | Référentiel des schémas et patterns d'attaque. |",
        "| **CVSS** | Common Vulnerability Scoring System | Système standardisé d'évaluation de la sévérité des vulnérabilités. |",
        "| **TLP** | Traffic Light Protocol | Norme de classification du niveau de partage de l'information. |",
        "| **RDF** | Resource Description Framework | Modèle de données en graphe sous forme de triplets (Sujet-Prédicat-Objet). |",
        "",
        "---",
        "",
        "## 🔄 Flux d'Ingestion Structuré (Pipeline Phase 3)",
        "",
        "```mermaid",
        "flowchart LR",
        "    A[Sources CTI Structurées: NVD / MITRE] -->|Parsing JSON| B(Ingesteur Phase 3)",
        "    B -->|Mappage Ontologique| C[Génération Triplets RDF]",
        "    C -->|Validation SHACL| D{Conforme?}",
        "    D -->|Non| E[Rejet / Error Log]",
        "    D -->|Oui| F[Écriture Directe Master CTI TLP:CLEAR]",
        "```",
        "",
        "---",
        "",
        "## 📊 Synthèse des Entités CTI Ingestées",
        "",
        "| Classe Schéma (`dkg:`) | Nombre d'Instances |",
        "| :--- | :--- |"
    ]
    
    # Requête de comptage des entités CTI
    query_count = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    SELECT ?type (COUNT(?s) AS ?count) WHERE {
        ?s a ?type .
        FILTER(STRSTARTS(STR(?type), "http://dkg.cybersec.org/tbox#"))
    }
    GROUP BY ?type
    ORDER BY DESC(?count)
    """
    for row in g.query(query_count):
        type_name = str(row[0]).split("#")[-1]
        lines.append(f"| `dkg:{type_name}` | **{row[1]}** |")
        
    lines.extend([
        "",
        "---",
        "",
        "## 🔗 Cartographie du Référentiel CTI Externe",
        "",
        "```mermaid",
        "graph TD",
        "    subgraph TLP:CLEAR [Chainage CTI Structuré]",
        "        CVE[dkg:Vulnerability / CVE] -->|dkg:cvssScore| SCORE[Score CVSS]",
        "        CVE -->|dkg:isCisaKev| KEV[Drapeau CISA KEV]",
        "        CVE -->|dkg:exploitsWeakness| CWE[dkg:Weakness / CWE]",
        "        CWE -->|dkg:hasThreatPattern| CAPEC[dkg:ThreatPattern / CAPEC]",
        "    end",
        "```",
        "",
        "---",
        "",
        "## 🔗 Détail des Dépendances Multi-Hop (CVE -> CWE -> CAPEC)",
        "",
        "| Vulnérabilité (CVE) | Score CVSS | CISA KEV | Faiblesse (CWE) | Pattern d'Attaque (CAPEC) |",
        "| :--- | :--- | :--- | :--- | :--- |"
    ])
    
    # Requête de parcours CTI
    query_chain = """
    PREFIX dkg: <http://dkg.cybersec.org/tbox#>
    
    SELECT ?cve ?score ?isKev ?cwe ?capec WHERE {
        ?cve a dkg:Vulnerability .
        OPTIONAL { ?cve dkg:cvssScore ?score . }
        OPTIONAL { ?cve dkg:isCisaKev ?isKev . }
        OPTIONAL { ?cve dkg:exploitsWeakness ?cwe . }
        OPTIONAL { ?cwe dkg:hasThreatPattern ?capec . }
    }
    """
    
    for row in g.query(query_chain):
        cve = str(row.cve).split("#")[-1] if "#" in str(row.cve) else str(row.cve).split("/")[-1]
        score = str(row.score) if row.score is not None else "N/A"
        is_kev = "✅ Oui" if row.isKev and str(row.isKev).lower() == "true" else "❌ Non"
        cwe = str(row.cwe).split("#")[-1] if row.cwe and "#" in str(row.cwe) else (str(row.cwe).split("/")[-1] if row.cwe else "N/A")
        capec = str(row.capec).split("#")[-1] if row.capec and "#" in str(row.capec) else (str(row.capec).split("/")[-1] if row.capec else "N/A")
        lines.append(f"| `{cve}` | `{score}` | {is_kev} | `{cwe}` | `{capec}` |")

    lines.extend(["", "---", "*Document généré automatiquement conformément aux exigences de livrables TLP:CLEAR.*"])

    # Écriture DIRECTE du MD Master TLP:CLEAR (GOU_2 v2.3)
    DIR_COFFRE_ABOX_EXT.mkdir(parents=True, exist_ok=True)
    with open(master_md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"✅ Documentation Master TLP:CLEAR générée en direct : {master_md_path}")


if __name__ == "__main__":
    generate_cti_markdown()
