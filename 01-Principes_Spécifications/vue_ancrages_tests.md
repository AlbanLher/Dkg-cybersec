---
type: vue
titre_court: vue_ancrages_tests
source: 03-Application/Test (docstrings) x registry_exigences.json
angle: couverture recettes <-> EXG
zoom: toutes les EXG du registre
generated: true
---

# Ancrages de recette (vue générée)

> Générée par `scripts/build_vue_ancrages.py`. Ne pas éditer.
> Règle : tout test exécuté ancre au moins une EXG présente au registre.

## EXG recetées par au moins un test

| EXG | Tests |
| :--- | :--- |
| `EXG-FWK-P1-GOU_11` | test_agent_local_host_abox.py::test_exg_gou11_marquage_tlp_present |
| `EXG-FWK-P1-GOU_18` | test_phase1_quality.py::test_exg_tb_05_skos_completeness |
| `EXG-FWK-P1-GOU_2` | test_phase1_quality.py::test_exg_fwk_p1_gou_2_figeage_par_tag_rejeu_par_checkout |
| `EXG-FWK-P1-GOU_22` | test_phase8_demonstrateur.py::test_abox_tbox_vocabulary_coherence_exg_fwk_p1_gou_22, test_phase8_demonstrateur.py::test_superposition_flags_undeclared_cti_vocab_exg_fwk_p1_gou_22 |
| `EXG-FWK-P1-GOU_3` | test_phase1_quality.py::test_markdown_documentation_structure |
| `EXG-FWK-P1-GOU_5` | test_dette_gouvernance.py::test_exg_gou_5_ssot_config_contrat, test_dette_gouvernance.py::test_exg_gou_5_ssot_env_override |
| `EXG-FWK-P1-GOU_8` | test_dette_gouvernance.py::test_exg_gou_8_domaines_registre_conformes, test_dette_gouvernance.py::test_exg_gou_8_taxonomie_domaines_unique |
| `EXG-FWK-P1-T-R_1` | test_phase1_quality.py::test_exg_tb_01_uri_delimiter |
| `EXG-FWK-P1-T-R_2` | test_phase1_quality.py::test_exg_tb_02_owl_typing |
| `EXG-FWK-P1-T-R_3` | test_phase1_quality.py::test_exg_tb_03_domain_and_range |
| `EXG-FWK-P1-T-R_4` | test_phase1_quality.py::test_exg_tb_04_rbox_inverses |
| `EXG-FWK-P1-T-R_6` | test_phase1_quality.py::test_exg_qu_01_shacl_coverage |
| `EXG-FWK-P1-T-R_7` | test_phase2_abox.py::test_exg_qual_02_03_shacl_validation |
| `EXG-FWK-P10-FOND_1` | test_dette_gouvernance.py::test_exg_fond1_record_smbv1_structure_complete |
| `EXG-FWK-P2-ABO_1` | test_phase2_abox.py::test_exg_fwk_02_01_referential_integrity, test_phase2_abox.py::test_exg_org_02_phase2_figeage_par_tag_master_vivant |
| `EXG-FWK-P2-ABO_2` | test_phase2_abox.py::test_exg_qual_02_03_shacl_validation |
| `EXG-FWK-P2-ABO_3` | test_agent_local_host_abox.py::test_exg_abo3_paires_inverses_completes |
| `EXG-FWK-P3-CTI_1` | test_phase3_cti_validation.py::test_cti_entities_exist, test_phase3_cti_validation.py::test_shacl_conformance_phase3 |
| `EXG-FWK-P3-CTI_3` | test_phase3_cti_validation.py::test_cross_tlp_chain_link |
| `EXG-FWK-P5-RUL_3` | test_phase5_inference.py::test_exg_se_01_tlp_segregation |
| `EXG-FWK-P5-RUL_4` | test_phase5_inference.py::test_exg_hw_01_performance |
| `EXG-FWK-P8-AGE_1` | test_dkg_pipeline.py::test_frugal_engine_execution, test_dkg_pipeline.py::test_tbox_guardian_pipeline, test_phase8_demonstrateur.py::test_bilan_computed_from_abox_exg_fwk_p8_age_1, test_phase8_demonstrateur.py::test_cti_lazy_select_and_buffer_exg_fwk_p8_age_1, test_phase8_demonstrateur.py::test_get_external_sources_catalog_exg_fwk_p8_age_1 |
| `EXG-FWK-P8-SOC_2` | test_dkg_pipeline.py::test_soc_audit_pipeline |
| `EXG-FWK-P9-EOL_1` | test_eol_engine.py::test_eol1_ingestion_offline_ecrit_le_volume |
| `EXG-FWK-P9-EOL_2` | test_eol_engine.py::test_eol2_namespace_et_marquage_tlp_par_sparql |
| `EXG-FWK-P9-EOL_3` | test_eol_engine.py::test_eol3_dates_sourcenote_et_successeur |
| `EXG-FWK-P9-FRG_1` | test_eol_engine.py::test_frg1_cumul_idempotent_double_ingestion |
| `EXG-FWK-P9-GTW_2` | test_eol_engine.py::test_gtw2_sas_trace_m2_eol_ingest_unique |
| `EXG-MET-P2-CAR_1` | test_phase2_abox.py::test_exg_uc_abox_tlp_marking |
| `EXG-MET-P5-CTI_1` | test_phase3_cti_validation.py::test_cti_multi_hop_chain |
| `EXG-MET-P7-01` | test_phase7_residential.py::test_local_inventory_loading |
| `EXG-MET-P7-02` | test_phase7_residential.py::test_family_inventory_loading |
| `EXG-MET-P7-03` | test_phase7_residential.py::test_advisor_agent_risk_evaluation |
| `EXG-MET-P8-DEM_1` | test_phase8_demonstrateur.py::test_audit_tri_boxes_render_exg_met_p8_dem_1, test_phase8_demonstrateur.py::test_rbox_served_on_trigger_exg_met_p8_dem_1, test_phase8_demonstrateur.py::test_tbox_loaded_on_start_exg_met_p8_dem_1 |
| `EXG-MET-P8-DEM_2` | test_phase8_confrontation.py::test_r6_source_filter_selects_findings, test_phase8_demonstrateur.py::test_audit_air_gapped_zero_network_exg_met_p8_dem_2, test_phase8_demonstrateur.py::test_audit_with_network_toggle_exg_met_p8_dem_2 |
| `EXG-MET-P8-DEM_3` | test_hitm_gateway.py::test_exg_gtw_04_merge_idempotent_noop, test_phase8_demonstrateur.py::test_tbox_merge_hitl_gatekeeper_exg_met_p8_dem_3, test_phase8_demonstrateur.py::test_tbox_merge_idempotent_noop_exg_met_p8_dem_3, test_phase8_demonstrateur.py::test_tbox_merge_never_automatic_exg_met_p8_dem_3, test_phase8_demonstrateur.py::test_tbox_reject_journalized_exg_met_p8_dem_3 |
| `EXG-MET-P8-DEM_4B` | test_phase8_demonstrateur.py::test_superposition_graph_vertical_tlp_colors_exg_met_p8_dem_4b |
| `EXG-MET-P8-INC_1` | test_architecture_separation.py::test_exg_inc1_api_ne_depend_pas_des_phases_ni_tests, test_architecture_separation.py::test_exg_inc1_core_ne_depend_pas_de_lapplicatif, test_architecture_separation.py::test_exg_inc1_exempts_declares_et_minimaux, test_architecture_separation.py::test_exg_inc1_phases_ne_dependent_pas_de_api_ni_tests |
| `EXG-MET-P8-RES_1` | test_eol_engine.py::test_res1_fonds_et_seeds_intacts, test_phase8_demonstrateur.py::test_ensure_workset_initialized_on_first_access_exg_met_p8_res_1, test_phase8_demonstrateur.py::test_reset_restores_workset_seeds_intact_exg_met_p8_res_1 |
| `EXG-TEC-P07-MI_1` | test_agent_local_host_abox.py::test_exg_mi1_extra_ignore, test_agent_local_host_abox.py::test_exg_mi1_modeles_frozen, test_agent_local_host_abox.py::test_exg_mi1_scan_absent_pas_de_crash, test_agent_local_host_abox.py::test_exg_mi1_scan_bourre_extra_champs, test_agent_local_host_abox.py::test_exg_mi1_scan_malforme_pas_de_crash |
| `EXG-TEC-P07-MI_2` | test_phase7_residential.py::test_external_cti_feed |
| `EXG-TEC-P2-ABO_1` | test_agent_local_host_abox.py::test_exg_abo1_namespace_data_dedie, test_phase2_abox.py::test_exg_uc_abox_01_namespace_integrity |
| `EXG-TEC-P2-ABO_3` | test_phase2_abox.py::test_exg_uc_abox_03_cyber_chain_completeness |
| `EXG-TEC-P2-ABO_4` | test_dette_gouvernance.py::test_exg_abo_4_cvss_hors_plage_rejete_cwa, test_dette_gouvernance.py::test_exg_abo_4_plages_cvss_dans_graphe, test_dette_gouvernance.py::test_exg_abo_4_shape_cvss_bornee_declaree |
| `EXG-TEC-P5-CON_1` | test_dkg_pipeline.py::test_mitm_engine_indexing, test_phase5_mitm.py::test_exg_mitm_01_vectorization_and_similarity, test_phase5_mitm.py::test_exg_mitm_02_reconciliation_threshold |
| `EXG-TEC-P5-CON_2` | test_phase5_mitm.py::test_exg_mitm_02_reconciliation_threshold |
| `EXG-TEC-P5-CON_3` | test_phase5_mitm.py::test_exg_skos_01_taxonomic_consolidation |
| `EXG-TEC-P5-CON_4` | test_phase5_mitm.py::test_exg_skos_02_tlp_segregation_mitm |
| `EXG-TEC-P5-CON_5` | test_phase5_mitm.py::test_exg_hw_01_mitm_performance |
| `EXG-TEC-P5-DAT_1` | test_phase5_inference.py::test_exg_inf_01_high_risk_asset |
| `EXG-TEC-P5-DAT_2` | test_phase5_inference.py::test_exg_inf_02_cascade_materialization |
| `EXG-TEC-P5-NER_2` | test_phase4_ner_validation.py::test_ner_confidence_score_threshold, test_phase4_ner_validation.py::test_ner_entities_presence |
| `EXG-TEC-P5-NER_4` | test_phase4_ner_validation.py::test_ner_shacl_conformance |
| `EXG-TEC-P6-GAT_1` | test_phase6_gateway.py::test_pydantic_immutability |
| `EXG-TEC-P6-GAT_2` | test_hitm_gateway.py::test_exg_gat2_horodatage_utc_iso8601 |
| `EXG-TEC-P8-SIM_1` | test_dkg_pipeline.py::test_dkg_simulator_benchmark |
| `EXG-TEC-P8-SOC_1` | test_dette_gouvernance.py::test_exg_soc_1_api_asynchrone_contrat, test_dette_gouvernance.py::test_exg_soc_1_reponse_bornee_30s |
| `EXG-TEC-P8-SOC_2` | test_dette_gouvernance.py::test_exg_soc_2_pipeline_ner_local |
| `EXG-TEC-P8-SOC_3` | test_mcp_server.py::test_mcp_call_simulation_tool, test_mcp_server.py::test_mcp_resources_listing, test_mcp_server.py::test_mcp_tools_listing, test_mcp_server.py::test_mcp_unknown_tool_raises_error |

## Ancres vers des EXG ABSENTES du registre (fantômes) (3)

- test_phase6_gateway.py::test_tlp_access_red -> EXG-FWK-P6-HAB_2 (absente du registre)
- test_phase6_gateway.py::test_tlp_isolation_clear -> EXG-FWK-P6-HAB_1 (absente du registre)
- test_phase8_demonstrateur.py::test_frugality_abaque_green_dev_exg_fwk_p8_age_2 -> EXG-FWK-P8-AGE_2 (absente du registre)

## Ancres non conformes §1.9 (IDs incomplets ou codes nus) (0)

- (aucun) ✅

## Tests sans AUCUNE référence d'exigence (nus) (43)

- test_eol_engine.py::test_fonds_corrompu_marqueur_visible_pas_de_crash | PAS DE DOCSTRING
- test_eol_engine.py::test_greffon_v4_finding_enrichi_eol | PAS DE DOCSTRING
- test_eol_engine.py::test_greffon_v4_findings_non_eol_inchanges | PAS DE DOCSTRING
- test_eol_engine.py::test_intrant_absent_pas_de_crash | PAS DE DOCSTRING
- test_eol_engine.py::test_v5_route_post_eol_ingest | PAS DE DOCSTRING
- test_hitm_gateway.py::test_exg_gtw_01_merge_shacl_accept | GTW_2/M1 : delta conforme (rdflib + SHACL) → SUCCESS + works
- test_hitm_gateway.py::test_exg_gtw_02_merge_shacl_reject | GTW_2/M1 : delta cassant une shape → REJECTED, workset INTAC
- test_hitm_gateway.py::test_exg_gtw_03_validate_delta_shacl_pure | Le contrôle SHACL est une fonction pure : jamais d'écriture.
- test_hitm_gateway.py::test_exg_gtw_05_merge_unparsable_reject | GOU_22 : delta non parsable → REJECT, zéro écriture.
- test_hitm_gateway.py::test_exg_gtw_06_merge_empty_reject | Delta vide → issue explicite REJECTED (pas d'erreur silencie
- test_hitm_gateway.py::test_exg_gtw_07_reject_operator_traced | DEM_3 : le rejet est explicite et journalisé (DEM_5).
- test_hitm_gateway.py::test_exg_gtw_08_record_write_m2 | GTW_2 : preuve M2 au journal unique — format régime + SHA + 
- test_hitm_gateway.py::test_exg_gtw_09_record_write_m1_scan | GTW_2 : la même preuve pour le régime M1 (scan du poste).
- test_hitm_gateway.py::test_exg_gtw_10_reset_seed_intact | RES_1 : le reset restaure le working set et ne JAMAIS touche
- test_hitm_gateway.py::test_exg_gtw_11_ensure_init_auto_reset | Premier accès : working set absent => restauration automatiq
- test_hitm_gateway.py::test_exg_gtw_12_mcp_tools_sas | GTW_1 : les 4 outils hitm_* du registre délèguent au sas (co
- test_hitm_gateway.py::test_exg_gtw_13_mcp_tools_registered | GTW_1 : les outils du sas sont déclarés dans le registre (co
- test_local_volumes.py::test_exg_age1_placeholder_pas_un_volume_actif | AGE_1 : le placeholder '# CTI buffer vide' (état initial/res
- test_local_volumes.py::test_exg_age1_volume_actif_detecte | AGE_1 : des données réellement chargées → volume actif détec
- test_local_volumes.py::test_exg_res1_scan_absent_message_explicite | mode=scan sans scan enregistré : marqueur visible, pas de cr
- test_local_volumes.py::test_exg_res1_scan_reel_lecture_pure | D7 : mode=scan → le fichier .private/ est restitué tel quel,
- test_local_volumes.py::test_exg_res1_seed_foyer_jamais_modifie_lecture_avec_cti | D7 : lecture mode=foyer avec CTI ACTIF (confrontation en mém
- test_local_volumes.py::test_exg_res1_seed_foyer_jamais_modifie_lecture_inventaire_pur | D7 : lecture sans volume CTI actif (inventaire pur) → seed i
- test_phase8_confrontation.py::test_r1_inventory_pure_zero_vulnerability | R1 : l'inventaire (scan/seed P9) ne contient AUCUNE Vulnerab
- test_phase8_confrontation.py::test_r2_confrontation_produces_findings | R2 : CONFRONTATION_1 produit le finding local (version match
- test_phase8_confrontation.py::test_r3_purge_restores_pure_inventory | R3 : purge_findings retire findings + fonds ; le graphe loca
- test_phase8_confrontation.py::test_r4_unaffected_version_zero_finding | R4 : httpd 2.4.68 réel non affecté -> 0 finding sur ce compo
- test_phase8_confrontation.py::test_r5_idempotent_no_duplicate | R5 : rejouer CONFRONTATION_1 ne duplique pas le finding (FIL
- test_phase8_confrontation.py::test_res1_seeds_never_modified | RES_1 : la confrontation travaille en mémoire — le fichier f
- test_routes_phase8.py::test_exg_age1_rbox_locale_zero_reseau | AGE_1 : RBox locale servie — la route ne fait aucune requête
- test_routes_phase8.py::test_exg_age2_frugalite | AGE_2 : abaque frugalité servie (lecture pure).
- test_routes_phase8.py::test_exg_dem1_tbox_lue_depuis_workset | DEM_1 : ouverture → TBox workset servie, reset auto au premi
- test_routes_phase8.py::test_exg_dem2_audit_foyer_bilan_nl | DEM_2 : audit sans source réseau → bilan NL (liste) servie.
- test_routes_phase8.py::test_exg_dem2_audit_scan_terrain_reel | DEM_2 (v-real) : audit mode=scan lit l'ABox .private/ du san
- test_routes_phase8.py::test_exg_dem3_rejet_explicite_trace | DEM_3 : POST /tbox/reject → issue traçable, workset intact.
- test_routes_phase8.py::test_exg_dem4b_graphes_mermaid | DEM_4b : vues Mermaid TBox + superposition — jamais de 500.
- test_routes_phase8.py::test_exg_dem7_scan_echec_500_explicite | DEM_7 : échec du scan → 500 avec message borné (pas de trace
- test_routes_phase8.py::test_exg_dem7_scan_reel_ok_hitl_m1 | DEM_7 : POST /scan → 200, consentement HITL journalisé (régi
- test_routes_phase8.py::test_exg_gtw1_merge_invalide_422 | Contrat : delta non parsable → 422 (REJECTED traduit en HTTP
- test_routes_phase8.py::test_exg_gtw1_merge_via_api | GTW_1 : POST /tbox/merge délègue au sas — SUCCESS + trace jo
- test_routes_phase8.py::test_exg_gtw2_cti_ingest_m2_journalise | GTW_2 : sélection CTI → ingestion buffer + trace M2 au journ
- test_routes_phase8.py::test_exg_res1_reset_via_api | RES_1 : POST /reset → workset restauré, seeds intacts, buffe
- test_routes_phase8.py::test_exg_sources_catalogue_ssqot | Catalogue : registre compliance d'abord, 404 explicite sinon
