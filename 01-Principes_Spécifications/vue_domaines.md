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
| **Cyber Threat Intelligence** | 10 | 8 | 2 | PP2, PP3, PP5, PP9 |
| **DAT** | 1 | 1 | 0 | PP10 |
| **Hardware & Infrastructures** | 3 | 3 | 0 | PP5, PP9 |
| **Inférence & Graph Analytics** | 7 | 4 | 3 | PP3, PP5, PP9 |
| **Pertinence métier SOC_1** | 13 | 8 | 2 | PP10, PP5, PP7, PP8, PP9 |
| **OR** | 25 | 6 | 12 | PP1, PP8 |
| **Qualité & Conformité** | 13 | 5 | 8 | PP1, PP10, PP12, PP2, PP5, PP8 |
| **Sécurité & Isolation** | 23 | 15 | 6 | PP1, PP10, PP2, PP3, PP5, PP6, PP8, PP9 |
| **SHACL Shapes** | 1 | 1 | 0 | PP1 |
| **TBox & Ontologies Master** | 8 | 7 | 1 | PP1, PP2, PP5 |
| **Sobriété & Local-First** | 20 | 12 | 6 | PP10, PP6, PP7, PP8 |
| **UI** | 1 | 0 | 0 | PP10 |

## Carte didactique : domaines → dettes de recette

```mermaid
flowchart LR
  DCT["Cyber Threat Intelligence<br/>10 EXG · 8 ancrées"]
  DCT --> XEXG_TEC_P2_ABO_2
  DCT --> XEXG_TEC_P5_NER_1
  DDAT["DAT<br/>1 EXG · 1 ancrées"]
  DHW["Hardware & Infrastructures<br/>3 EXG · 3 ancrées"]
  DIN["Inférence & Graph Analytics<br/>7 EXG · 4 ancrées"]
  DIN --> XEXG_FWK_P5_RUL_1
  DIN --> XEXG_FWK_P5_RUL_2
  DIN --> XEXG_MET_P3_SIL_1
  DMET["Pertinence métier SOC_1<br/>13 EXG · 8 ancrées"]
  DMET --> XEXG_FWK_P10_MET_1
  DMET --> XEXG_MET_P8_DEM_4A
  DOR["OR<br/>25 EXG · 6 ancrées"]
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
  DQU["Qualité & Conformité<br/>13 EXG · 5 ancrées"]
  DQU --> XEXG_FWK_P1_GOU_20
  DQU --> XEXG_FWK_P10_LKG_1
  DQU --> XEXG_FWK_P10_LKG_2
  DQU --> XEXG_MET_P12_COM_1
  DQU --> XEXG_MET_P8_INC_2
  DQU --> XEXG_TEC_P2_ABO_5
  DQU --> XEXG_TEC_P5_DAT_3
  DQU --> XEXG_TEC_P5_NER_3
  DSE["Sécurité & Isolation<br/>23 EXG · 15 ancrées"]
  DSE --> XEXG_FWK_P10_TBX_1
  DSE --> XEXG_FWK_P10_TBX_2
  DSE --> XEXG_MET_P3_SIL_2
  DSE --> XEXG_MET_P5_CTI_2
  DSE --> XEXG_MET_P8_DEM_4C
  DSE --> XEXG_MET_P8_DEM_6
  DSH["SHACL Shapes<br/>1 EXG · 1 ancrées"]
  DTB["TBox & Ontologies Master<br/>8 EXG · 7 ancrées"]
  DTB --> XEXG_FWK_P1_T_R_5
  DTEC["Sobriété & Local-First<br/>20 EXG · 12 ancrées"]
  DTEC --> XEXG_FWK_P10_LLM_1M
  DTEC --> XEXG_FWK_P10_REQ_1
  DTEC --> XEXG_TEC_P07_MI_3
  DTEC --> XEXG_TEC_P08_GR_1
  DTEC --> XEXG_TEC_P08_GR_2
  DTEC --> XEXG_TEC_P8_SIM_2
  DUI["UI<br/>1 EXG · 0 ancrées"]
```
