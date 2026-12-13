# Phase5_Fusion_Historique (archivé étape 3, vague 3 — GOU_2 v2.3)
generate_phase5_inference.py : générateur HISTORIQUE, abrogé.
Il persistait la FUSION complète (TBox+ABox RED+CTI) dans DKG_ABox_Infered.ttl,
dupliquant tout le graphe de lecture TLP:RED (TLP_RED_READ_GRAPH empile déjà
CTI+CTI-U+TBox+ABox Master). La vérité P5 v2.3 = reasoning_engine.py :
DELTA des faits déduits (SPC-TEC-P5-DATA_01, SPC-FWK-P5-RULES_01).
NE PAS RÉGÉNÉRER : un rejeu écraserait le Master Infered v2.3.
Récupération : git log --diff-filter=D -- 03-Application/phases/Phase5/
puis git show <commit>~1:03-Application/phases/Phase5/generate_phase5_inference.py
