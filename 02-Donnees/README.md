Quatre zones, une règle : **la nature d'un fichier se lit depuis l'arborescence**.

## Les quatre zones

- **`Source_Gene_Graph/`**
  La matière première des générateurs TTL, par nature :  `CTI_structuree/`, `CTI_textuelle/`, `Scan_poste/`, `Gateway_payloads/`, `Residentiel/`.  
    Lecture seule pour l'application ; les générateurs y puisent, ils n'y écrivent pas.
- **`Coffre/`**
  Les références épinglées consommées par l'application :
    - `Graph/TLP_AMBER_TBox/` — l'ontologie de référence (pseudo-terrain `Ref`, réservé TLP:AMBER) ;
    - `Graph/TLP_RED_ABox_Int/` — les ABox internes par terrain (`fonc_01`, `fonc_02`, `fonc_03`) ;
    - `Graph/TLP_CLEAR_ABox_Ext/` — les ABox externes (CTI, EOL, compliance) ;
    - `Graph/TLP_GREEN_Com_Interne/` — les produits runtime de la passerelle ;
    - `Non_Graph/` — catalogues et registres (ex. registre des sources externes).  
        Le Coffre n'évolue que par **promotions arbitrées** (trace dans `arbitrages.json`).
- **`Configuration_init_terrains/`**
  Les manifestes de terrain (`fonc_01.json`, …) :   le **pinning** fichier + `_vN`, la description du terrain et les fonctions d'assistance recettées. Un terrain s'ajoute en données, sans code (A-5).
- **`Workset/`**
  Le runtime, gitignoré : seul espace écrit par l'application, réinitialisable sur une configuration épinglée. Mêmes sous-répertoires TLP que le Coffre.

## Contrats

- **Contrat de terrain** : la sélection TBox impose la conformité SHACL de la sélection, validée au montage (fail-fast GOU_32).
- **Inférences non persistées** (A-1) : le delta déduit vit en mémoire ; le fossile   `DKG_ABox_Infered.ttl` est archivé en `06-Archives/`.
- **Nommage fichiers** : `DKG_<Structure>_[<Terrain>]_<Complément>[_vN].ttl`,  
    Structure ∈ {TBox, Rules, SHACL, SKOS, ABox-Int, ABox-Ext}.  
    
    Terrains nommés : 
     -  `fonc_#` = fonctionnels :   `fonc_01` (résidentiel), `fonc_02` (hôte), `fonc_03` (ex-so2) ;  
     - `int_#` = intégration : famille `Int` réservée (cadrage P11B) ; 
     - `Ref` =  pseudo-terrain réservé  à l'ontologie TLP:AMBER.

## Abrogé par cette doctrine (D-6)

`Master_Transversal/`, les seeds `Input_Phases/PhaseX/seed/` (doctrine TO_seeds),  
`Workset_P8/`, `Registres/`. Le figeage par copie est abrogé au profit du **pinning**  
fichier + version avec témoin de rejeu au commit. L'historique reste dans les tags git.

