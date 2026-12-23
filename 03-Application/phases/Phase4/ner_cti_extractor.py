#!/usr/bin/env python3
"""
ner_cti_extractor.py
Pipeline d'extraction CTI Non-Structurée & Génération RDF - Phase 4.
Parse les bulletins textuels bruts, applique le filtrage de confiance (>= 0.85)
et génère l'ABox CTI Unstructured (TLP:CLEAR) alignée sur la TBox Master.

Correctifs P8 (keyset §49.11) :
- les préfixes canoniques sont bindés sur le graphe SÉRIALISÉ (output_graph),
  avec replace=True pour purger les alias hérités des anciens runs ;
- dkg:exploitsVulnerability est le prédicat normé ThreatActor→Vulnerability
  (à déclarer en TBox Master — voie A, sens métier STIX 'exploits').

Rév. 2026-11-25 (étape 3, vague 3) : ECRITURE DIRECTE dans le CTI-U Master
(GOU_2 v2.3 — plus de relais Snapshot P4 ni copie miroir) ; le graphe
existant est mergé en mémoire puis sérialisé une seule fois au Master.
"""

import re
import sys
from pathlib import Path
from rdflib import Graph, Literal, RDF, RDFS, SKOS, XSD

BASE_DIR = Path(__file__).resolve().parent.parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from core.config import (
    TBOX_REF_SOCLE_PATH,
    DIR_GENE_CTI_TEXTUELLE,
    DIR_COFFRE_ABOX_EXT,
    ABOX_EXT_CTI_U_PATH,
    DKG_TBOX,
    DKG_CTI
)


class CTIUnstructuredExtractor:
    def __init__(self, confidence_threshold: float = 0.85):
        self.threshold = confidence_threshold
        self.graph = Graph()
        self.tbox = Graph()
        self._load_tbox_semantics()
        self._bind_namespaces(self.graph)

    def _load_tbox_semantics(self) -> None:
        """Charge la sémantique et les concepts définis dans le Socle TBox."""
        if TBOX_REF_SOCLE_PATH.exists():
            self.tbox.parse(str(TBOX_REF_SOCLE_PATH), format="turtle")

    def _bind_namespaces(self, graph: Graph) -> None:
        """Déclaration explicite des préfixes RDF canoniques sur le graphe cible.

        replace=True : un alias hérité d'un run précédent (ex. dkg_tbox:)
        est écrasé au profit de la forme canonique.
        """
        graph.bind("dkg", DKG_TBOX, replace=True)
        graph.bind("dkg-cti", DKG_CTI, replace=True)
        graph.bind("rdfs", RDFS)
        graph.bind("skos", SKOS)
        graph.bind("xsd", XSD)
        graph.bind("rdf", RDF)

    def extract_from_text(self, text_content: str, source_name: str) -> None:
        """Extraction déterministe par regex/règles avec ancrage TBox."""

        # 1. ThreatActor (APT / Identity)
        actor_match = re.search(r"(APT29|Cozy Bear|Lazarus|Fancy Bear)", text_content, re.IGNORECASE)
        actor_uri = None
        if actor_match:
            actor_name = actor_match.group(1).upper()
            actor_score = 0.98
            if actor_score >= self.threshold:
                actor_uri = DKG_CTI[f"ThreatActor-{actor_name}"]
                self.graph.add((actor_uri, RDF.type, DKG_TBOX.ThreatActor))
                self.graph.add((actor_uri, RDFS.label, Literal(actor_name, lang="en")))
                self.graph.add((actor_uri, SKOS.altLabel, Literal("APT", lang="en")))
                self.graph.add((actor_uri, DKG_TBOX.nerConfidenceScore, Literal(actor_score, datatype=XSD.float)))

        # 2. Vulnerability (CVE)
        cve_matches = re.findall(r"(CVE-\d{4}-\d{4,7})", text_content, re.IGNORECASE)
        cve_uris = []
        for cve_id in set(cve_matches):
            cve_id_upper = cve_id.upper()
            cve_score = 0.99
            if cve_score >= self.threshold:
                cve_uri = DKG_CTI[cve_id_upper]
                cve_uris.append(cve_uri)
                self.graph.add((cve_uri, RDF.type, DKG_TBOX.Vulnerability))
                self.graph.add((cve_uri, RDFS.label, Literal(cve_id_upper, lang="en")))
                self.graph.add((cve_uri, DKG_TBOX.nerConfidenceScore, Literal(cve_score, datatype=XSD.float)))

        # 3. ThreatPattern (ATT&CK Technique)
        pattern_match = re.search(r"Spearphishing Link \((T\d{4}\.\d{3})\)", text_content)
        pattern_uri = None
        if pattern_match:
            tech_id = pattern_match.group(1)
            pattern_score = 0.92
            if pattern_score >= self.threshold:
                pattern_uri = DKG_CTI[f"Pattern-SpearphishingLink-{tech_id.replace('.', '_')}"]
                self.graph.add((pattern_uri, RDF.type, DKG_TBOX.ThreatPattern))
                self.graph.add((pattern_uri, RDFS.label, Literal(f"Spearphishing Link ({tech_id})", lang="en")))
                self.graph.add((pattern_uri, DKG_TBOX.nerConfidenceScore, Literal(pattern_score, datatype=XSD.float)))

        # 4. Relations RBox Canoniques
        if actor_uri and pattern_uri:
            self.graph.add((actor_uri, DKG_TBOX.hasThreatPattern, pattern_uri))

        if actor_uri:
            for cve_uri in cve_uris:
                # Prédicat normé ThreatActor→Vulnerability (déclaré TBox, cf. STIX 'exploits')
                self.graph.add((actor_uri, DKG_TBOX.exploitsVulnerability, cve_uri))

    def process_all_sources(self) -> None:
        """Scan et traitement des sources textuelles brutes."""
        if not DIR_GENE_CTI_TEXTUELLE.exists():
            print(f"⚠️ Répertoire source introuvable : {DIR_GENE_CTI_TEXTUELLE}")
            return

        txt_files = list(DIR_GENE_CTI_TEXTUELLE.glob("*.txt"))
        print(f"🔍 [{len(txt_files)}] fichier(s) texte trouvé(s) dans {DIR_GENE_CTI_TEXTUELLE}")

        for file_path in txt_files:
            content = file_path.read_text(encoding="utf-8")
            self.extract_from_text(content, source_name=file_path.name)

    def merge_and_sync(self) -> None:
        """Écriture DIRECTE au Master CTI-U (GOU_2 v2.3), keyset conforme."""
        output_graph = Graph()

        # Récupération de l'existant s'il existe
        if ABOX_EXT_CTI_U_PATH.exists():
            output_graph.parse(str(ABOX_EXT_CTI_U_PATH), format="turtle")

        # Bind canonique sur le graphe sérialisé, APRÈS le parse de l'existant
        # (replace=True purge les alias hérités des runs précédents)
        self._bind_namespaces(output_graph)

        # Compteurs frugalité (l'idempotence déduplique : re-run = +0)
        initial_len = len(output_graph)
        output_graph += self.graph
        final_len = len(output_graph)

        # Sérialisation DIRECTE au Master Transversal TLP:CLEAR (une seule écriture)
        DIR_COFFRE_ABOX_EXT.mkdir(parents=True, exist_ok=True)
        output_graph.serialize(destination=str(ABOX_EXT_CTI_U_PATH), format="turtle")
        print(f"✅ ABox CTI-U Master mise à jour en direct ({initial_len} -> {final_len} triplets, "
              f"+{final_len - initial_len} ajouts).")


if __name__ == "__main__":
    extractor = CTIUnstructuredExtractor(confidence_threshold=0.85)
    extractor.process_all_sources()
    extractor.merge_and_sync()
