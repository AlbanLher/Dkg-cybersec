# video_p8/ — Kit de production de la vidéo tuto Phase 8

Storyboard §43 + guide §44 du canvas. Pipeline acté : **captures statiques +
rendus Mermaid + assemblage ffmpeg** — la vidéo est régénérable, jamais
enregistrée en dur. Musique libre + overlays porteurs (usage conférence
Air-Gapped : visionnage muet doit rester compréhensible).

## Structure

```
video_p8/
├── plans.tsv              # manifest : id <TAB> durée <TAB> overlay (ÉDITER ICI)
├── build_video.sh         # assemblage ffmpeg (zoompan + xfade + drawtext)
├── capture_assets.sh      # assets non-navigateur (curl/mmdc/terminal/recadrages)
├── slides_src/make_slides.py  # 12 slides PIL de principe (1 idée par slide)
├── assets/                # 1920×1080 PNG uniquement — sortie finale
├── clips/                 # plans animés intermédiaires (générés)
└── out/tuto_p8.mp4        # rendu final
```

## Guide de production — étape par étape

### Étape 0 — Prérequis (état verrouillé version 3) ✅
- [x] Reset démo frais, lint `--keyset --vocab` à 0, CI 61/61
- [x] `pip install pillow` · `ffmpeg` ≥ 5 · `mmdc` (mermaid-cli) · `jq`
- [x] Police TTF locale (adapter `FONT_PATH` dans `make_slides.py`,
      `FONT` dans `build_video.sh`)
- [x] Démonstrateur démarré : `python main.py` → http://127.0.0.1:8000

### Étape 1 — Slides PIL (indépendants, ~2 min)
```bash
cd slides_src && python make_slides.py
```
→ 12 slides `p00_*`, `p01_principle`, `p02_principle`, `p04_principle`,
`p05_principle`, `p06_layers`, `p06_benchmark`, `p07_horizon*`, `p07_final`.

### Étape 2 — Assets endpoint + terminal
```bash
bash capture_assets.sh
```
→ superposition hôte/foyer, abaque frugalité, zooms dérivés PIL.
Ajuster les boîtes de recadrage (coordonnées indicatives) après 1er run.
→ `tree` et `tail` : copier la sortie terminal en PNG 1920×1080
(`p01_tree.png`, `p05_audit_log.png`).

### Étape 3 — Captures navigateur (une session, ordre chronologique)
Règles : même fenêtre jamais retaillée, zoom 100 %, thème sombre,
AVANT/APRÈS au même endroit du viewport (l'œil perçoit le delta).
Capturer AVANT toute action : `p02_dashboard.png`.

| Ordre | Asset | Action |
|---|---|---|
| 1 | `p02_dashboard.png` | dashboard au chargement (3 boîtes + bandeau) |
| 2 | `p02_airgap.png` | zoom/recadrage badge Air-Gapped |
| 3 | `p02_cti_before.png` | volet CTI replié (aucune source cochée) |
| 4 | `p02_cti_after.png` | après 1 coche (ex. MITRE ATT&CK) |
| 5 | `p03_bilan.png` | Audit → Bilan pleine largeur (mode Hôte) |
| 6 | `p03_log4j.png` `p03_didactic.png` | recadrages PIL de p03_bilan |
| 7 | `p03_bulletin.png` | bulletin brut déplié |
| 8 | `p05_hitl_card.png` | carte Gardien avec delta proposé |
| 9 | `p05_buttons.png` | zoom boutons Approuver/Rejeter |
| 10 | `p05_tbox_after.png` | APRÈS Approuver & Fusionner → volet TBox |
| 11 | `p07_reset.png` | APRÈS Réinitialiser → dashboard vierge |

### Étape 4 — Assemblage
```bash
bash build_video.sh                # version muette
bash build_video.sh musique.wav    # avec musique libre (mix -18 dB)
```
Le script échoue avec un message clair si un asset manque.

### Étape 5 — Revue pédagogique
- [ ] Visionnage MUET : chaque overlay porte seul son propos ?
- [ ] Chaque plan = 1 idée ? Rythme ok (~5 min 30) ?
- [ ] Le nœud vert CVE + lien skos:exactMatch est visible au plan 4.3 ?

## Maintenance (storyboard = spec)
Une évolution du dashboard ⇒ mise à jour du plan concerné (§43/§44 du
canvas) ⇒ re-capture du seul asset ⇒ `build_video.sh`. Ne jamais éditer
`build_video.sh` pour changer l'ordre/durées : **`plans.tsv` only**.
