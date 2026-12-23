---
type: vue
titre_court: vue_domaines
source: registres
generated: true
---

# Vue par domaine (générée)

> `04-Scripts/build_vue_domaines.py`. Ne pas éditer.

| Domaine | EXG | Ancrées | Dette (auto sans test) | Phases |
| :--- | :--: | :--: | :--: | :--- |
| **Cyber Threat Intelligence** | 4 | 3 | 1 | PP3, PP5 |
| **Cyber Threat Intelligence** | 4 | 4 | 0 | PP10, PP9 |
| **Hardware & Infrastructures** | 6 | 3 | 3 | PP11, PP5, PP9 |
| **Inférence & Graph Analytics** | 7 | 4 | 3 | PP3, PP5, PP9 |
| **Pertinence métier SOC_1** | 13 | 9 | 1 | PP10, PP5, PP7, PP8, PP9 |
| **OR** | 27 | 6 | 13 | PP1, PP11, PP8 |
| **Qualité & Conformité** | 14 | 7 | 7 | PP1, PP10, PP11, PP12, PP2, PP5, PP8 |
| **Sécurité & Isolation** | 26 | 17 | 7 | PP1, PP10, PP11, PP2, PP3, PP5, PP6, PP8, PP9 |
| **SHACL Shapes** | 1 | 1 | 0 | PP1 |
| **TBox & Ontologies Master** | 8 | 7 | 1 | PP1, PP2, PP5 |
| **Sobriété & Local-First** | 24 | 16 | 6 | PP10, PP11, PP2, PP6, PP7, PP8 |
| **UI** | 1 | 0 | 0 | PP10 |

## Carte didactique : domaines → dettes de recette

```mermaid
flowchart LR
  DCT["Cyber Threat Intelligence<br/>4 EXG · 3 ancrées"]
  DCT --> XEXG_TEC_P5_NER_1
  DDAT["Cyber Threat Intelligence<br/>4 EXG · 4 ancrées"]
  DHW["Hardware & Infrastructures<br/>6 EXG · 3 ancrées"]
  DHW --> XEXG_TEC_P11_ABA_1
  DHW --> XEXG_TEC_P11_ABA_2
  DHW --> XEXG_TEC_P11_BEN_1
  DIN["Inférence & Graph Analytics<br/>7 EXG · 4 ancrées"]
  DIN --> XEXG_FWK_P5_RUL_1
  DIN --> XEXG_FWK_P5_RUL_2
  DIN --> XEXG_MET_P3_SIL_1
  DMET["Pertinence métier SOC_1<br/>13 EXG · 9 ancrées"]
  DMET --> XEXG_MET_P8_DEM_4A
  DOR["OR<br/>27 EXG · 6 ancrées"]
  DOR --> XEXG_FWK_P1_GOU_27
  DOR --> XEXG_FWK_P1_GOU_28
  DOR --> XEXG_FWK_P1_GOU_30
  DOR --> XEXG_FWK_P1_GOU_31
  DOR --> XEXG_FWK_P1_GOU_32
  DOR --> XEXG_FWK_P1_GOU_33
  DOR --> XEXG_FWK_P1_GOU_34
  DOR --> XEXG_FWK_P1_GOU_35
  DOR --> XEXG_FWK_P1_GOU_36
  DOR --> XEXG_FWK_P1_GOU_6
  DOR --> XEXG_FWK_P1_GOU_7
  DOR --> XEXG_FWK_P1_GOU_9
  DOR --> XEXG_FWK_P11_REF_1
  DQU["Qualité & Conformité<br/>14 EXG · 7 ancrées"]
  DQU --> XEXG_FWK_P1_GOU_20
  DQU --> XEXG_FWK_P11_AMO_1
  DQU --> XEXG_MET_P12_COM_1
  DQU --> XEXG_MET_P8_INC_2
  DQU --> XEXG_TEC_P2_ABO_5
  DQU --> XEXG_TEC_P5_DAT_3
  DQU --> XEXG_TEC_P5_NER_3
  DSE["Sécurité & Isolation<br/>26 EXG · 17 ancrées"]
  DSE --> XEXG_FWK_P11_GAR_1
  DSE --> XEXG_FWK_P11_GAR_2
  DSE --> XEXG_FWK_P11_GAR_3
  DSE --> XEXG_MET_P3_SIL_2
  DSE --> XEXG_MET_P5_CTI_2
  DSE --> XEXG_MET_P8_DEM_4C
  DSE --> XEXG_MET_P8_DEM_6
  DSH["SHACL Shapes<br/>1 EXG · 1 ancrées"]
  DTB["TBox & Ontologies Master<br/>8 EXG · 7 ancrées"]
  DTB --> XEXG_FWK_P1_T_R_5
  DTEC["Sobriété & Local-First<br/>24 EXG · 16 ancrées"]
  DTEC --> XEXG_TEC_P07_MI_3
  DTEC --> XEXG_TEC_P08_GR_1
  DTEC --> XEXG_TEC_P08_GR_2
  DTEC --> XEXG_TEC_P11_SIM_2
  DTEC --> XEXG_TEC_P2_ABO_2
  DTEC --> XEXG_TEC_P8_SIM_2
  DUI["UI<br/>1 EXG · 0 ancrées"]
```
