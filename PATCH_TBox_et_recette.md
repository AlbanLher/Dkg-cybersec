# --- PATCH TBox (DKG_TBox_DemoRef.ttl) : 2 propriétés de confrontation -------
# À ajouter dans la section « Propriétés de données » :
#
# dkg:affectsComponentId a owl:DatatypeProperty ;
#     rdfs:domain dkg:Vulnerability ; rdfs:range xsd:string ;
#     skos:prefLabel "affecte le produit (id)"@fr, "affects component id"@en ;
#     skos:definition "Identifiant de produit affecté par la CVE (côté fonds CTI, TLP:CLEAR)."@fr .
# dkg:affectsVersion a owl:DatatypeProperty ;
#     rdfs:domain dkg:Vulnerability ; rdfs:range xsd:string ;
#     skos:prefLabel "affecte la version"@fr, "affects version"@en ;
#     skos:definition "Version exacte affectée par la CVE (matching exact en P9 ; fourchettes en P9-c)."@fr .
# dkg:providedBy a owl:DatatypeProperty ;
#     rdfs:domain dkg:Vulnerability ; rdfs:range xsd:string ;
#     skos:prefLabel "fournie par"@fr, "provided by"@en ;
#     skos:definition "Provenance de la connaissance CTI (id d'une source du catalogue P7). Le filtre de confrontation (EXG-MET-P8-DEM_2) n'utilise que les CVE dont la provenance intersecte les sources cochées."@fr .
#
# --- GARDE ANTI-RÉGRESSION (à ajouter à la recette) ---------------------------
# 1. Au reset (ABox Master seul, CTI décoché) :
#      SELECT ?c WHERE { ?c a dkg:Vulnerability }  => 0 résultat
# 2. Après CTI coché :
#      la règle CONFRONTATION_1 produit exactement les 2 findings attendus
#      (Log4Shell 10.0 sur Comp-Log4j, Path Traversal 7.5 sur Comp-Apache)
#      chacun relié par skos:exactMatch au fonds dkg-cti:.
# 2b. Filtre de provenance (R6 / EXG-MET-P8-DEM_2) :
#      - NVD (nvd_cve_feed) cochée seule  -> 2 findings (couvre les 2 CVE)
#      - CISA (cisa_kev_2025) cochée seule -> Log4Shell uniquement
#      - ANSSI (anssi_2024) cochée seule   -> Path Traversal uniquement
#      - MITRE (mitre_attck_2026) cochée seule -> 0 finding (source
#        technique ATT&CK : aucune CVE du fonds n'en provient)
#      - tout coché -> 2 findings (union des provenances)
# 3. Le fonds CTI est marqué TLP:CLEAR et ne référence AUCUNE instance locale
#      (aucun dkg-data: dans DKG_CTI_Funds_Demo.ttl).
