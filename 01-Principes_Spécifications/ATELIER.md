---
cssclasses: doc-atelier
TLP: CLEAR
---
![[NAV_DOCUMENTS]]

## Tableau Humain

> **Pilotage Spec-Driven — rév. 2026-11-26 (v3)** : toutes les vues dynamiques de cette page lisent le **registre canonique `01-Principes_Spécifications/registry_exigences.json`** (index machine unique, Règle 2 du §7) et normalisent les UIDs **sans casse**. Les frontmatters des specs restent la déclaration humaine ; le registre fait foi.
> **Vue d'ensemble du cycle (artefacts, pipeline, qui remplit quoi)** : `README_Gestion des Spécifications et Traçabilité_Spec-Driven-VModel.md` — la présente page en est le poste de pilotage opérationnel ; ses règles vivent au §7 et s'imposent au corpus entier, README compris.

### À quoi sert cette page — le superviseur du cycle en V

Dans le cycle en V, chaque exigence descend (spécification → conception → code) puis doit remonter prouvée (recette → validation → clôture arbitrée). Cette page est le **poste de pilotage de cette traçabilité bilatérale** : elle ne produit rien, elle répond aux questions que seul un humain peut trancher.

| Question de pilotage (V)                               | Vue qui répond                   | Action attendue du superviseur                                                                                                         |
| :----------------------------------------------------- | :------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------- |
| « Peut-on committer / clôturer l'étape ? »             | Dashboard                        | Si couverture en baisse ou orphelins en hausse : geste correctif AVANT clôture ; clôture = 100% recetté ou arbitrage documenté (GOU_4) |
| « Le budget d'exigences de la vague est-il tenu ? »    | §2 Table + répartition           | Compter les EXG par phase/lot avant d'ouvrir ; split au cadrage si > ~10                                                               |
| « La vague avance-t-elle à spécification constante ? » | §4 + §4.bis Couverture           | Traiter les « non couverts » (hors visuelle/inspection/prevue légitimes) ou les ré-porter avec motif                                   |
| « Le front reste-t-il un adaptateur pur ? »            | §4.bis Ventilation backend/front | Toute exigence métier ancrée dans le front = dérive de la loi brique/application : à corriger côté back                                |
| « Le dette de traçabilité grossit-elle ? »             | §5 Orphelins                     | Relier chaque orphelin au registre (UID en docstring) ou l'abroger                                                                     |
| « Le design dérive-t-il de la spec ? »                 | §6 Canvas                        | Sections fantômes → recalage ; exigences sans section → conception à produire                                                          |
| « Quels invariants gouvernent le corpus ? »            | §7 Règles                        | Contrat : ces règles s'imposent, y compris à cette page                                                                                |

## Dashboard

> **Objet :** photographie instantanée du pilotage — volume d'exigences du registre, couverture par test, orphelins de traçabilité, répartition par recette (auto/visuelle/inspection/prevue) et ventilation backend/frontend.
> **Impact superviseur :** 30 secondes pour répondre « l'étape est-elle recettable, le front reste-t-il pur, la dette grossit-elle ? ». Toute dérive (couverture en baisse, orphelin nouveau, exigence qualifiée *prevue* qui traîne) déclenche un geste correctif avant tout commit de clôture.

```dataviewjs
(async () => {
    // SSOT : le registre canonique (Règle 2 du §7) — jamais le frontmatter des specs
    const REG_PATH = "01-Principes_Spécifications/registry_exigences.json";
    const norm = s => String(s || "").trim().toUpperCase();
    const regFile = app.vault.getAbstractFileByPath(REG_PATH);
    if (!regFile) { dv.paragraph("⚠️ Registre canonique introuvable : " + REG_PATH); return; }
    const reg = JSON.parse(await app.vault.read(regFile));
    const exigences = reg.exigences || [];
    const byId = new Map(exigences.map(e => [norm(e.id), e]));
    const totalExgs = exigences.length;

    // Répartition par recette (gouvernance : auto / visuelle / inspection / prevue)
    const parRecette = {};
    for (const e of exigences) {
        const r = (e.recette || "-").split(" ")[0].toLowerCase();
        parRecette[r] = (parRecette[r] || 0) + 1;
    }

    // Scan des tests — matching INSENSIBLE À LA CASSE (leçon reprise : AGE_1 vs age_1)
    let coveredExgs = new Set();
    let orphanFunctionsCount = 0;
    const pyFiles = app.vault.getFiles().filter(f =>
        f.path.includes("03-Application/Test/") && f.path.endsWith(".py"));
    for (const file of pyFiles) {
        const content = await app.vault.read(file);
        (content.match(/EXG-[\w-]+/gi) || []).forEach(id => {
            if (byId.has(norm(id))) coveredExgs.add(norm(id));
        });
        for (const blk of content.split(/(?=def test_)/)) {
            if (!blk.trim().startsWith("def test_")) continue;
            const hits = (blk.match(/EXG-[\w-]+/gi) || []).map(norm).filter(id => byId.has(id));
            if (hits.length === 0) orphanFunctionsCount++;
        }
    }

    const coverageRate = totalExgs > 0 ? ((coveredExgs.size / totalExgs) * 100).toFixed(1) : 0;
    const recetteTxt = Object.entries(parRecette).sort()
        .map(([k, v]) => `${k}: ${v}`).join(" · ");

    // Ventilation backend / frontend : ancres EXG par nature de fichier (loi brique/application)
    // FIX v3.1 : ne lire QUE des fichiers texte (py/js/html/css) — app.vault.read sur un
    // binaire (modele du cache, image) leve une exception qui tuait tout le bloc.
    const frontIds = new Set(), backIds = new Set();
    const codeFiles = app.vault.getFiles().filter(f =>
        f.path.startsWith("03-Application/") && !f.path.includes("__pycache__") &&
        /\.(py|js|html|css)$/.test(f.path));
    for (const f of codeFiles) {
        let content;
        try { content = await app.vault.read(f); }
        catch (e) { continue; }
        const ids = (content.match(/EXG-[\w-]+/gi) || []).map(norm).filter(id => byId.has(id));
        for (const id of ids) {
            if (/\.(js|html|css)$/.test(f.path)) frontIds.add(id);
            else if (f.path.endsWith(".py") && !f.path.includes("/Test/")) backIds.add(id);
        }
    }
    let BACK = 0, FRONT = 0, FULL = 0, QUALIF = 0;
    let backCovered = 0, backEquipables = 0;
    for (const e of exigences) {
        const id = norm(e.id);
        const rec = (e.recette || "-").split(" ")[0].toLowerCase();
        if (backIds.has(id) && frontIds.has(id)) FULL++;
        else if (backIds.has(id)) BACK++;
        else if (frontIds.has(id)) FRONT++;
        else QUALIF++;
        if (backIds.has(id) || rec === "auto") {
            backEquipables++;
            if (coveredExgs.has(id)) backCovered++;
        }
    }

    dv.paragraph(
`> [!info] **Tableau de Bord Exigences & Traçabilité — source : registre canonique v${(reg.metadata && reg.metadata.spec_driven_version) || "?"}**
> - 📋 **Total Exigences (registre) :** \`${totalExgs}\` — par recette : ${recetteTxt}
> - 🎯 **Couvertes par un test :** \`${coveredExgs.size} (${coverageRate}%)\`
> - ⚠️ **Non couvertes** (visuelle/inspection/prevue incluses) : \`${totalExgs - coveredExgs.size}\`
> - 🧩 **Fonctions de test sans UID registre :** \`${orphanFunctionsCount}\`
> - 🧮 **Ventilation cible (ancrages code) :** \`BACK ${BACK} · FRONT ${FRONT} · FULL ${FULL} · à qualifier ${QUALIF}\`
> - ⚙️ **Couverture backend (tests pytest) :** \`${backCovered}/${backEquipables}\`
> *(Un FRONT > 0 sur une exigence métier = dérive loi brique/application — cf. §4.bis. Les « à qualifier » sont majoritairement des recettes visuelles/inspection sans ancrage code scannable. Le plancher NonReg fait foi dans les messages de commit et le journal — jamais en cache ici.)*`);
})();
```


### 0. Definition des Domaines

> **Objet :** la grille de lecture transverse — chaque exigence porte un domaine (CT à TEC) qui dit *de quelle nature* est la contrainte.
> **Impact superviseur :** lire l'équilibre du corpus (pas de monoculture sécurité/qualité, pas de domaine absent) et qualifier immédiatement toute EXG nouvelle dès le cadrage.

| **Code Domaine** | **Nom Complet**             | **Description & Périmètre**                                                      | **Exemples de Périmètre**                                        |
| ---------------- | --------------------------- | -------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| **`CT`**         | Cyber Threat Intelligence   | Modélisation des données CTI externes, vulnérabilités et menaces.                | CVE, CWE, CAPEC, CISA KEV, scores CVSS.                          |
| **`FWK`**        | Framework & Cœur Générique  | Règles transverses du framework lui-même (gouvernance générique, contraintes structurelles). | GOU_* : SSOT, prédicats hors-TBox interdits, Local-First. *(officialisé 2026-11-17)* |
| **`HW`**         | Hardware & Infrastructures  | Contraintes matérielles, d'exécution locale et de performance système.           | Limites RAM 16 Go, absence de GPU, mode Air-Gapped.              |
| **`IN`**         | Inférence & Graph Analytics | Règles de raisonnement sémantique, déduction de liens et calculs de propagation. | Détection de cascade de risque, classe `HighRiskAsset`.          |
| **`MET`**        | Méthodologie & Démonstrateur | Exigences propres aux instruments didactiques et démonstrateurs de phase. *(officialisé 2026-11-17)* | `EXG-MET-P8-DEM_*` : seed/reset, profils, vue LLM.              |
| **`OR`**         | Organisation & Processus    | Gouvernance du projet, méthodologie Spec-Driven et standards de livraison.       | Traçabilité des phases, conventions Git, parité Master/Snapshot. |
| **`QU`**         | Qualité & Conformité        | Règles de validation de la qualité des données et métriques d'intégrité.         | Contrôles pySHACL, fermetures CWA, 0 violation SHACL.            |
| **`SE`**         | Sécurité & Isolation        | Étanchéité, marquage TLP et politiques de contrôle d'accès aux graphes.          | Ségrégation TLP:CLEAR vs TLP:RED, isolation des snapshots.       |
| **`SH`**         | SHACL Shapes                | Modélisation abstraite et concrète des formes de validation de structures.       | `sh:NodeShape`, `sh:PropertyShape`, méta-shapes.                 |
| **`TB`**         | TBox & Ontologies Master    | Définition formelle des classes, propriétés, relations inverses et SKOS.         | Classes OWL, `rdfs:domain`/`range`, `owl:inverseOf`, SKOS.       |
| **`TEC`**        | Technique & Core Framework  | Socle applicatif, gestion des types de données, immutabilité et bas niveau.      | Schemas Pydantic V2, horodatage UTC, immutabilité payloads.      |
| **`UI`**         | Interface & Restitution | Exigences d'affichage et adaptateurs front purs (loi brique/application : la logique vit au back). *(officialisé 2026-11-26)* | `EXG-FWK-P10-EOL_4` : adaptateur front EOL. |
| **`DAT`**        | Données & Fonds structurés | Contenu des fonds de recette et jeux de données d'ingestion. *(officialisé 2026-11-26)* | `EXG-FWK-P10-FOND_1` : record EOL SMBv1 du fonds. |


### 1. Cartographie des Spécifications

> **Objet :** vérifier que les spécifications écrites dans chaque phase sont bien **présentes** (une phase = ses specs), et livrer une **synthèse compréhensible par l'humain**. Le statut affiché est un **lookup dans la Roadmap** (la Roadmap fait foi) : le frontmatter `statut` des specs est secondaire, il ne doit plus jamais être la source affichée. Le tableau détaillé n'affiche plus les colonnes Phase/Statut (lisibilité) : elles restent vérifiées et alimentent la synthèse par phase et les anomalies.
> **Impact superviseur :** repérer avant cadrage les phases actives sans spec, les specs orphelines (phase absente de la Roadmap, ex. génération abrogée non archivée), et lire d'un coup d'œil l'état réel écrit-par-phase.

```dataviewjs
(async () => {
    // Statut par phase : LOOKUP dans la Roadmap (la roadmap fait foi) — jamais le frontmatter des specs
    const ROADMAP = app.vault.getAbstractFileByPath("00-Projet/Roadmap.md");
    if (!ROADMAP) { dv.paragraph("⚠️ 00-Projet/Roadmap.md introuvable : lookup impossible."); return; }
    const txt = await app.vault.read(ROADMAP);
    // Lignes de table "| **P8** | … | 🟢 **PASSED** |" (phases) — le statut est la cellule à badge
    const phaseStatut = {};
    for (const line of txt.split("\n")) {
        if (!/^\|\s*\*\*P\d+\*\*/.test(line)) continue;
        // statut = DERNIERE cellule du la ligne de phase (robuste aux accents et qualifycatifs)
        const ph = line.match(/\*\*(P\d+)\*\*/);
        const cell = line.match(/\|\s*(🟢|🟡|⚪|📝|🔴|🔵)([^\|]*)\|\s*$/);
        if (ph && cell) phaseStatut[ph[1].toUpperCase()] = {
            badge: cell[1],
            statut: cell[2].replace(/\*\*/g, "").trim().toUpperCase()
        };
    }
    const lookup = p => phaseStatut[String(p || "").toUpperCase()] || null;

    // Specs vivantes (declaration humaine) : reference, phase, titre, description
    const specPages = dv.pages().where(p => p.type === "spec");
    const rows = [], anomalies = [];
    const parPhase = {};
    for (const page of specPages) {
        const ref = page.reference || page.file.name;
        const ph = String(page.phase_code || "").toUpperCase();
        const st = lookup(ph);
        let statutTxt;
        if (!ph) { statutTxt = "⚠️ sans phase_code"; anomalies.push(`${ref} : sans phase_code`); }
        else if (!st) { statutTxt = "🔴 phase absente de la Roadmap"; anomalies.push(`${ref} : phase ${ph} absente de la Roadmap`); }
        else statutTxt = `${st.badge} ${st.statut}`;
        (parPhase[ph || "—"] = parPhase[ph || "—"] || []).push(ref);
        let desc = String(page.description || "").replace(/\r?\n/g, " ").slice(0, 120);
        // Gardien metadonnees (Regle 8 §7) : titre fonctionnel present et court, description pourvue
        const titreRaw = String(page.titre || page.file.name).trim();
        if (!page.titre || titreRaw.length < 8)
            anomalies.push(`${ref} : titre fonctionnel absent/trop court (Regle 8)`);
        if (titreRaw.length > 60)
            anomalies.push(`${ref} : titre > 60 caracteres (Regle 8)`);
        const descLen = String(page.description || "").replace(/\r?\n/g, " ").trim().length;
        if (descLen < 20)
            anomalies.push(`${ref} : description trop courte (Regle 8)`);
        rows.push([`[[${page.file.path}|${ref}]]`, ph || "-", statutTxt,
                   titreRaw.slice(0, 70), desc + (desc.length >= 120 ? "…" : "")]);
    }
    rows.sort((a, b) => String(a[1]).localeCompare(String(b[1]), "fr", { numeric: true }) || a[0].localeCompare(b[0]));

    // Synthese humaine : une ligne par phase — nb de specs + statut Roadmap
    const phases = Object.keys(parPhase).sort((a, b) => a.localeCompare(b, "fr", { numeric: true }));
    const lignes = phases.map(ph => {
        const st = lookup(ph);
        const n = parPhase[ph].length;
        const base = `**${ph}** : ${n} spec${n > 1 ? "s" : ""}` +
            (st ? ` — statut Roadmap ${st.badge} ${st.statut}` : " — ⚠️ statut Roadmap introuvable");
        return base;
    });
    dv.paragraph("> [!abstract] Synthèse — specs écrites par phase (statuts dérivés de la Roadmap)<br>" + lignes.join("<br>"));

    // Affichage epure : les colonnes Phase/Statut ne sont PAS affichees (lecture allegee),
    // mais toutes les verifications ci-dessus (lookup Roadmap, phase_code, anomalies) restent actives.
    dv.table(["Spécification", "Titre", "Description"], rows.map(r => [r[0], r[3], r[4]]));

    if (anomalies.length)
        dv.paragraph(`> [!warning] **Anomalies (${anomalies.length}) :** ${anomalies.join("<br>")} — à règler avant tout cadrage (gatekeeper étape 0).`);
    else
        dv.paragraph("✅ Chaque spec a une phase connue de la Roadmap ; chaque phase a sa population de specs.");
})();
```

### 2. Inventaire, ventilation & couverture des exigences

> **Objet :** le registre rendu lisible ET confronté au réel — une ligne par exigence, avec sa cible d'implémentation (BACK/FRONT/FULL), son recettage backend (pytest) et sa Non-Reg.
> **Impact superviseur :** la matière du budget et la couverture en un seul regard — compter les EXG par phase avant d'ouvrir une vague, repérer les `prevue` qui s'éternisent, et distinguer la non-couverture **légitime** (recette `visuelle`/`inspection`, EXG `prevue`) de la **dette** (recette auto sans test). En cas d'écart frontmatter/registre, le registre fait foi.
> **Versions v3.6 :** fusion des anciennes tables §2 (inventaire), §4 (couverture) et §4.bis (ventilation) — colonnes Spec source et Phase retirées de l'affichage (l'ID EXG porte la phase, la spec reste vérifiée par gardien) ; **bug corrigé** : seuls les fichiers de `Test/` décident de la couverture, un UID cité dans le code d'implémentation ne compte plus comme test (faux vert §4 antérieur).

```dataviewjs
(async () => {
    const REG_PATH = "01-Principes_Spécifications/registry_exigences.json";
    const norm = s => String(s || "").trim().toUpperCase();
    const regFile = app.vault.getAbstractFileByPath(REG_PATH);
    if (!regFile) { dv.paragraph("⚠️ Registre canonique introuvable : " + REG_PATH); return; }
    const reg = JSON.parse(await app.vault.read(regFile));
    const exigences = reg.exigences || [];

    // Ancrages code pour la cible BACK/FRONT/FULL — extensions TEXTE uniquement (fix v3.1)
    const frontFiles = [], backFiles = [];
    for (const f of app.vault.getFiles()) {
        if (!f.path.startsWith("03-Application/") || f.path.includes("__pycache__")) continue;
        if (/\.(js|html|css)$/.test(f.path)) frontFiles.push(f);
        else if (f.path.endsWith(".py") && !f.path.includes("/Test/")) backFiles.push(f);
    }
    const scanUids = async files => {
        const s = new Set();
        for (const f of files) {
            let c;
            try { c = await app.vault.read(f); }
            catch (e) { continue; }   // binaire illisible : ignore
            for (const m of c.matchAll(/EXG-[\w-]+/gi)) s.add(norm(m[0]));
        }
        return s;
    };
    const FRONT_IDS = await scanUids(frontFiles);
    const BACK_IDS = await scanUids(backFiles);

    // Fichiers de TEST uniquement : couverture et NonReg decides par les tests,
    // jamais par les fichiers d implementation (fix bug faux vert)
    const testMapping = {};
    const nonRegMapping = {};
    for (const file of app.vault.getFiles().filter(f =>
        f.path.startsWith("03-Application/Test/") && f.path.endsWith(".py"))) {
        let content;
        try { content = await app.vault.read(file); } catch (e) { continue; }
        const hasNonRegMark = /non_regression/i.test(content);
        for (const id of new Set((content.match(/EXG-[\w-]+/gi) || []).map(norm))) {
            (testMapping[id] = testMapping[id] || []).push(file.name);
            if (hasNonRegMark) nonRegMapping[id] = true;
        }
    }

    const anomalies = [];
    const kpi = { BACK: 0, FULL: 0, FRONT: 0, "—": 0 };
    let totBack = 0, backTested = 0, frontSuspects = 0;
    const rows = [];
    for (const e of exigences) {
        const id = norm(e.id);
        const rec = (e.recette || "-").split(" ")[0];
        const legitime = ["visuelle", "inspection", "prevue"].includes(rec);
        const inF = FRONT_IDS.has(id), inB = BACK_IDS.has(id);
        const cible = inB && inF ? "FULL" : inB ? "BACK" : inF ? "FRONT" : "—";
        const testedBy = testMapping[id];

        // Gardiens (verifications conservees, sans colonnes dediees)
        if (!e.spec_source) anomalies.push(`${e.id} : sans spec_source au registre`);
        const phId = (id.match(/-P(\d+)/) || [])[1];
        const phReg = String(e.phase || "").match(/P0*(\d+)/i);
        if (phId && (!phReg || parseInt(phReg[1], 10) !== parseInt(phId, 10)))
            anomalies.push(`${e.id} : phase registre (${e.phase || "?"}) != phase de l ID (P${phId})`);
        if (!testedBy && !legitime)
            anomalies.push(`${e.id} : non couverte (recette ${rec}, aucun fichier de test)`);
        if (inF && !inB && String(e.domaine || "") !== "UI" && !legitime) {
            anomalies.push(`${e.id} : exigence metier au front (loi brique/application)`);
            frontSuspects++;
        }

        kpi[cible] = (kpi[cible] || 0) + 1;
        if (inB) { totBack++; if (testedBy) backTested++; }
        rows.push([
            e.id,
            cible,
            rec,
            testedBy ? "✅ pytest" : (legitime ? "— hors pytest attendu" : "❌ à recetter"),
            nonRegMapping[id] ? "✅" : "❌",
            testedBy ? testedBy.join(", ") : (legitime ? `— (recette ${rec})` : "⚠️ aucun"),
            String(e.titre || "-").replace(/(\r\n|\n|\r)/gm, " ").slice(0, 50)
        ]);
    }
    if (rows.length === 0) { dv.paragraph("⚠️ Registre vide."); return; }
    rows.sort((a, b) => a[0].localeCompare(b[0], "fr"));
    dv.table(["ID Exigence", "Cible", "Recette", "Test backend", "NonReg",
              "Fichier(s) de Test", "Intitulé"], rows);
    dv.paragraph(
`> [!info] KPI — backend : \`${totBack}\` EXG ancrées backend (BACK+FULL), \`${backTested}\` testées pytest ; front pur : \`${kpi.FRONT}\` (dont \`${frontSuspects}\` suspectes métier-au-front) ; ventilation : BACK \`${kpi.BACK}\` · FULL \`${kpi.FULL}\` · FRONT \`${kpi.FRONT}\` · sans ancrage code \`${kpi["—"]}\`
> *Lecture : une EXG recette auto doit tendre vers ✅ pytest ; aucun 🔴 rouge ne survit à une clôture de vague. Une ligne « — sans ancrage code » est licite seulement pour les recettes visuelle/inspection/prevue.*`);
    if (anomalies.length)
        dv.paragraph(`> [!warning] **Anomalies (${anomalies.length}) :** ${anomalies.join("<br>")} — à régler avant tout cadrage (gatekeeper étape 0).`);
    else
        dv.paragraph("✅ registre cohérent : chaque EXG a sa spec source, sa phase, et une couverture conforme à son régime de recette.");
})();
```


### 3. Table Spec_Exigence_TSV

> **Objet :** le même inventaire en format copier-coller tableur.
> **Impact superviseur :** extraire vers tableur ou gestionnaire externe pour préparer un comité/revue, sans re-saisie ni divergence. 

```dataviewjs
(async () => {
    const REG_PATH = "01-Principes_Spécifications/registry_exigences.json";
    const regFile = app.vault.getAbstractFileByPath(REG_PATH);
    if (!regFile) { dv.paragraph("⚠️ Registre canonique introuvable : " + REG_PATH); return; }
    const reg = JSON.parse(await app.vault.read(regFile));
    const norm = s => String(s || "").trim().toUpperCase();
    // Cible BACK/FRONT/FULL (meme logique que la vue 2, pour coherence export)
    const frontFiles = [], backFiles = [];
    for (const f of app.vault.getFiles()) {
        if (!f.path.startsWith("03-Application/") || f.path.includes("__pycache__")) continue;
        if (/\.(js|html|css)$/.test(f.path)) frontFiles.push(f);
        else if (f.path.endsWith(".py") && !f.path.includes("/Test/")) backFiles.push(f);
    }
    const scanUids = async files => {
        const s = new Set();
        for (const f of files) {
            let c;
            try { c = await app.vault.read(f); }
            catch (e) { continue; }
            for (const m of c.matchAll(/EXG-[\w-]+/gi)) s.add(norm(m[0]));
        }
        return s;
    };
    const FRONT_IDS = await scanUids(frontFiles);
    const BACK_IDS = await scanUids(backFiles);
    // L export TSV reste COMPLET (spec source et phase incluses) : c est la copie de reference
    const header = "Spécification\tID Exigence\tCible\tDomaine\tCore\tPhase\tIntitulé\tRecette";
    const rows = (reg.exigences || []).map(e => {
        let titre = String(e.titre || "-").replace(/(\r\n|\n|\r)/gm, " ");
        const id = norm(e.id), inF = FRONT_IDS.has(id), inB = BACK_IDS.has(id);
        const cible = inB && inF ? "FULL" : inB ? "BACK" : inF ? "FRONT" : "—";
        return `${e.spec_source || "-"}\t${e.id}\t${cible}\t${e.domaine || "-"}\t` +
               `${e.core ? "Core" : "Non-Core"}\t${e.phase || "-"}\t${titre}\t` +
               `${(e.recette || "-").split(" ")[0]}`;
    }).sort((a, b) => a.localeCompare(b));
    rows.unshift(header);
    dv.paragraph("```tsv\n" + rows.join("\n") + "\n```");
})();
```

---
---
### 4. Vérification de couverture & arbitrages (v3.8, 2026-11-28)

> **Objet :** la vérification de couverture (registre × tests) et les décisions qui la façonnent. La couverture détaillée par exigence vit au §2 (registre fait foi × scan des tests) ; les orphelins vus du code au §5. Cette section rend lisible **`arbitrages.json`** : chaque divergence specs ↔ registre (abrogation, requalification, conservation/portage) avec sa date et son motif.
> **Impact superviseur :** une décision non écrite ici n'existe pas ; une ligne sans motif est une alerte. Le registre étant **généré** (`04-Scripts/build_registry.py` : specs frontmatter + arbitrages.json → registre versionné), cette table est le seul endroit où une divergence est déclarée — jamais d'édition manuelle du JSON.

```dataviewjs
(async () => {
    const ARB_PATH = "01-Principes_Spécifications/arbitrages.json";
    const arbFile = app.vault.getAbstractFileByPath(ARB_PATH);
    if (!arbFile) { dv.paragraph("⚠️ arbitrages.json introuvable : " + ARB_PATH); return; }
    const data = JSON.parse(await app.vault.read(arbFile));
    if (!data.length) { dv.paragraph("🎉 Aucun arbitrage actif : registre = specs, sans divergence."); return; }
    const rows = data.map(a => {
        const nature = a.decision
            ? (a.decision === "abrogee" ? "⚖️ Abrogée" : "📌 Conservée (portage)")
            : ("✏️ Override " + (a.champ || "?"));
        const detail = a.decision ? "—" : String(a.valeur_registre ?? "—");
        return [a.uid, nature, detail, a.date || "—", a.motif || "⚠️ sans motif"];
    });
    dv.table(["Exigence", "Décision", "Valeur registre", "Date", "Motif"], rows);
})();
```

> Pipeline complet : `specs (frontmatter) → build_registry.py ← arbitrages.json → registry_exigences.json (fait foi) → vues §2/§4/§5/dashboard`. Chaque montée de version du registre est un geste explicite, relu et commité.

### 4.bis Ventilation Backend / Frontend & Purity Front

> **Fusionné dans §2 depuis la v3.6** : la colonne **Cible** (BACK/FRONT/FULL) et le KPI ventilation vivent dans la vue §2, gardien « métier au front » (loi brique/application) compris. Les fonctions pytest sans UID restent tracées au §5 Tests Orphelins.


### 5. Tests Orphelins

> **Objet :** la dette de traçabilité vue du code — fonctions de test sans UID registre dans leur docstring.
> **Impact superviseur :** un orphelin = une exigence implicite non gouvernée : la relier au registre (l'ancrage canonique est le docstring de la fonction ; le nom du test est un aide-mémoire non normatif) ou l'abroger. Un lot d'orphelins qui grossit à chaque brique signale que le geste DEV écrit ses tests hors gouvernance.


![[vue_ancrages_tests]]



```dataviewjs
(async () => {
    const REG_PATH = "01-Principes_Spécifications/registry_exigences.json";
    const norm = s => String(s || "").trim().toUpperCase();
    const regFile = app.vault.getAbstractFileByPath(REG_PATH);
    if (!regFile) { dv.paragraph("⚠️ Registre canonique introuvable : " + REG_PATH); return; }
    const reg = JSON.parse(await app.vault.read(regFile));
    const validExgs = new Set((reg.exigences || []).map(e => norm(e.id)));

    const pyFiles = app.vault.getFiles().filter(f =>
        f.path.includes("03-Application/Test/") && f.path.endsWith(".py"));
    const rows = [];
    for (const file of pyFiles) {
        const content = await app.vault.read(file);
        const fileHasValidExg = (content.match(/EXG-[\w-]+/gi) || [])
            .some(id => validExgs.has(norm(id)));
        for (const funcBlock of content.split(/(?=def test_)/)) {
            if (!funcBlock.trim().startsWith("def test_")) continue;
            const funcNameMatch = funcBlock.match(/def\s+(test_[a-zA-Z0-9_]+)\s*\(/);
            const funcName = funcNameMatch ? funcNameMatch[1] : "test_inconnu";
            const attached = (funcBlock.match(/EXG-[\w-]+/gi) || [])
                .filter(id => validExgs.has(norm(id)));
            if (attached.length === 0) {
                rows.push([
                    `[[${file.path}|${file.name}]]`,
                    funcName,
                    fileHasValidExg
                        ? "⚠️ UID registre présent au niveau fichier mais pas dans la docstring de la fonction"
                        : "❌ Aucun UID registre dans le fichier (Orphelin Total — à relier au registre via le docstring de la fonction)"
                ]);
            }
        }
    }
    if (rows.length === 0) {
        dv.paragraph("🎉 **Parfait !** Tous les tests sont rattachés à une exigence du registre.");
    } else {
        dv.paragraph(`⚠️ **${rows.length} alerte(s) de traçabilité détectée(s) :**`);
        dv.table(["Fichier de Test", "Fonction de Test", "Statut de Traçabilité"], rows);
    }
})();
```




---
---
### 5.bis Traçabilité consolidée P8 — ABROGÉE (5S, 2026-11-27)

> **Rendue obsolète par la vue §2** (inventaire, ventilation & couverture, registre entier) : le bloc P8-only dupliquait l ancrage impl/test et les KPI de couverture (sans spec / sans test) avec une table manuelle `CANVAS_SECTIONS` à maintenir. P8 étant clos, il ne servait plus qu un audit ponctuel. L audit ligne-à-ligne reste disponible : réactiver par copie depuis l historique git (candidate : clôture P11) au moment où il est utile, pas en permanence.

---
---

### 6. Cartographie des Canvas de Conception (lecture humaine)

> **Objet :** relier chaque exigence à sa (ses) section(s) de conception dans les canvas de design, et inversement — la charnière entre la branche gauche du V (spec) et l'implémentation.
> **Impact superviseur :** les « sections citées en spec mais introuvables » signalent un design non tenu ; les exigences sans section de conception sont implémentées sans design validé — deux dérives à corriger avant recette.


```dataviewjs
(async () => {
    // ── 0. Configuration : dossiers des canvas de design (à ajuster)
    const CANVAS_FOLDERS = ["00-Projet/phases/", "00-Projet/canvases/"];

    // ── 1. Registre : uid -> {titre, spec, design, domaine}
    const specPages = dv.pages().where(p => p.type === "spec" && p.exigences);
    const reg = {};
    for (const page of specPages)
        for (const ex of page.exigences || []) {
            const id = (ex.uid || ex.id || "").trim().toUpperCase();
            if (id) reg[id] = {
                titre: ex.titre || ex.intitule || "—",
                spec: `[[${page.file.path}|${page.reference || page.file.name}]]`,
                design: (ex.design || "").trim(),
                domaine: ex.domaine || "—"
            };
        }

    // ── 2. Scan CODE et TESTS (pour la colonne couverture) — version corrigée
    const scan = async (pred) => {
        const map = {};  // uid -> Set(files)
        const files = app.vault.getFiles().filter(pred);
        for (const f of files) {
            const content = await app.vault.read(f);
            for (const m of content.matchAll(/EXG-[\w]+(?:-[\w]+)*/g)) {
                (map[m[0].toUpperCase()] = map[m[0].toUpperCase()] || new Set()).add(f.name);
            }
        }
        return map;
    };
    const impl = await scan(f => f.path.startsWith("03-Application/") &&
        /\.(py|js|html|css)$/.test(f.path) &&
        !f.path.includes("/Test/") && !f.path.includes("__pycache__"));
    const tests = await scan(f => f.path.startsWith("03-Application/Test/"));

    // ── 3. Index inverse : section (§xx) -> [uid]
    const sections = {};
    for (const [uid, info] of Object.entries(reg)) {
        if (!info.design) continue;
        for (const sec of info.design.match(/§[\d.]+/g) || []) {
            (sections[sec] = sections[sec] || []).push(uid);
        }
    }

    // ── 4. Lecture des canvas : titres de sections réels
    const canvasFiles = app.vault.getFiles().filter(f =>
        CANVAS_FOLDERS.some(d => f.path.startsWith(d)) && f.extension === "md");
    const sectionTitles = {};  // "§34.2" -> {titre, canvas}
    for (const f of canvasFiles) {
        const lines = (await app.vault.read(f)).split("\n");
        for (let i = 0; i < lines.length; i++) {
            const m = lines[i].match(/^#{1,4}\s*(?:§)?\s*(\d+(?:\.\d+)*)\s*[—–-]?\s*(.*)/);
            if (m) {
                const sec = `§${m[1]}`;
                if (!sectionTitles[sec])
                    sectionTitles[sec] = {
                        titre: m[2].trim() || "(sans titre)",
                        canvas: `[[${f.path}|${f.name}]]`
                    };
            }
        }
    }

    // ── 5. Rendu : un tableau par canvas
    const byCanvas = {};
    const allSecs = new Set([...Object.keys(sections), ...Object.keys(sectionTitles)]);
    for (const sec of allSecs) {
        const info = sectionTitles[sec] ||
            { titre: "⚠️ citée en spec mais introuvable dans les canvas", canvas: "—" };
        (byCanvas[info.canvas] = byCanvas[info.canvas] || []).push({ sec, info });
    }

    for (const [canvas, secs] of Object.entries(byCanvas)) {
        dv.header(3, canvas.replace(/\[\[|\]\]|.*\|/g, ""));
        const rows = secs
            .sort((a, b) => a.sec.localeCompare(b.sec, "fr", { numeric: true }))
            .map(({ sec, info }) => {
                const uids = sections[sec] || [];
                const exgCell = uids.length
                    ? uids.map(u => reg[u]
                        ? `${u} — ${reg[u].titre}`
                        : `${u} ⚠️ (hors registre)`).join("<br>")
                    : "—";
                const specCell = [...new Set(
                    uids.map(u => reg[u] && reg[u].spec).filter(Boolean))].join("<br>") || "—";
                const codeOk = uids.some(u => impl[u]);
                const testOk = uids.length > 0 && uids.every(u => tests[u]);
                return [sec, info.titre, exgCell, specCell,
                        codeOk ? "✅" : "—",
                        testOk ? "✅" : "❌"];
            });
        dv.table(["Section", "Titre", "Exigences ancrées", "Spec", "Code", "Test"], rows);
    }

    // ── 6. KPI d'alerte
    const ghostSecs = Object.keys(sections).filter(s => !sectionTitles[s]);
    if (ghostSecs.length)
        dv.paragraph(`⚠️ **Sections citées en spec mais introuvables :** ${ghostSecs.join(", ")} — à recalage (C6).`);
    const orphanSecs = Object.keys(sectionTitles).filter(s => !sections[s]);
    if (orphanSecs.length)
        dv.paragraph(`ℹ️ **Sections sans exigence ancrée :** ${orphanSecs.length} (design sans contrainte — normal pour les sections méthodo).`);
})();
```


```dataviewjs
(async () => {
    const f = app.vault.getAbstractFileByPath("00-Projet/phases/Phase8/Phase8_content.md");
    if (!f) { dv.paragraph("❌ fichier introuvable"); return; }
    const lines = (await app.vault.read(f)).split("\n");
    const hits = [];
    lines.forEach((line, i) => {
        if (/^#{1,4}\s/.test(line)) {           // tous les headings
            const m = line.match(/^#{1,4}\s*(?:§)?\s*(\d+(?:\.\d+)*)\s*[—–-]?\s*(.*)/);
            hits.push(`${m ? "✅" : "❌"} L${i+1} : ${line.slice(0, 80)}`);
        }
    });
    dv.paragraph(hits.length
        ? `<br>${hits.join("<br>")}`
        : "❌ Aucun heading trouvé dans ce fichier.");
})();
```


---

---

### 7. Règles de Sobriété Documentaire (5S, acté 19/11/2026)

> **Objet :** les invariants du corpus — sept règles qui codifient ce que le 5S a arbitré (une vérité = un fichier, une exigence = une déclaration, jamais de copie phases↔core…).
> **Impact superviseur :** le contrat de la page — ces règles s'imposent à toute nouvelle phase ET aux vues dynamiques ci-dessus ; un chiffre du dashboard qui les contredit (doublon, double lecture) est une alerte prioritaire sur la donnée, jamais un bruit à ignorer.

Les règles ci-dessous codifient l'aboutissement du 5S sur le corpus documentaire (Atelier, specs, données). Elles s'imposent à toute nouvelle phase (P9 et
suivantes) ; les nettoyages du corpus ont été exécutés lors de l'étape de reprise (close le 2026-11-25, CI vert) avec la non-régression portée au
plancher de **130 tests**, jamais à chaud.

**Règle 1 — Une vérité = un fichier.**
- Chaque donnée (`.ttl`, shapes SHACL, requêtes SPARQL) vit en un seul exemplaire : c'est la source de vérité, manuscrite, jamais dupliquée. 
- Les miroirs `.md` et `.json` des graphes (`DKG_TBox_Master.md`, `.json`, `DKG_ABox_*.md`, etc.) sont **abrogés** (arbitrage 19/11, exécuté à la reprise ; chemins SSOT supprimés lors de la régularisation des constantes). 
- Une vue graphique est **générée à la demande** par `core/mermaid_views.py` (le moteur de vue, marqué « généré, ne pas éditer ») — jamais manuscrite. 
- Les exportateurs manuels (`export_phase*_md.py`) sont archivés.

**Règle 2 — Une génération canonique de spécifications.** 
- Les **`SPC-*`** de **`01-Principes_Spécifications/`** sont la génération canonique vivante ; 
- **`registry_exigences.json`** est l'index machine unique. 
- Les générations antérieures (`05-Bin/SPEC-*`, `06-Archives/Specifications_*`) rejoignent les archives — pas de maintien parallèle. 
- Une exigence formalisée dans une génération antérieure qui n'existe pas en SPC-* est soit portée, soit explicitement abrogée ; jamais laissée en double lecture.

**Discipline de commit (acté 27/11).** 
- Aucun commit ne part sans **`python -m pytest -q`** entièrement vert au-dessus du plancher courant ; 
- le plancher déclaré dans le message de commit est le plancher **observé**, jamais le plancher espéré. 
- Toute montée de plancher (130 → 135 → 137 → 140) est actée dans le même commit que le test qui la provoque.

**Registre versionné.** 
- Toute publication du registre est une version finale unique (v2.5 → v2.8), jamais un brouillon écrasé ; le registre fait foi, les frontmatter des specs sont la déclaration humaine.

**Registre généré (acté 28/11).** 
- **`registry_exigences.json`** est un artefact généré par **`04-Scripts/build_registry.py`** (specs frontmatter + `arbitrages.json` → registre versionné) : jamais édité à la main. 
- L'ancrage canonique d'un test est le **docstring** de la fonction (UID registre en tête) ; le nom du test est un aide-mémoire non normatif, jamais porteur du sens officiel — symétrie exacte avec le slug de la Règle 8. Les arbitrages (divergences specs ↔ registre : abrogations, requalifications, portages) sont écrits dans `arbitrages.json`, visibles au §4, appliqués par le builder.

**Règle 3 — Rejeu vs moteurs : jamais de copie.** 
- **`phases/PhaseN`** = SSOT du rejeu par phase ; `core/` = SSOT des moteurs partagés ; ni l'un ni l'autre ne copie l'autre — l'`import` fait le pont (aucun module de `core` n'importe `phases`, les phases et les tests importent `core` et `phases` in situ). 
- Une « ventilation par duplication » est une dérive : elle crée des exemplaires divergents (cas `local_host_scanner.py`, dupliqué core/Phase7).

**Règle 4 — Le tri se recette, il ne se improvise pas.** 
- Tout fichier mort, redondant ou hors-sol identifié par 5S est traité en phase (spec + NonReg), classé `06-Archives` plutôt que supprimé quand il porte une valeur de rejeu ou d'histoire. 
- Le grep d'imports réel (`grep -rn "from core\.\|import core\|from phases\|import phases" --include="*.py"`) est la preuve canonique de vie d'un module ; le `__pycache__` n'est preuve que du passé. En fin de phase, aucun module mort ne survit au tree (Sustain).

**Lot de nettoyage exécuté** 
- (arbitrage Alban 19/11, réalisé à l'étape de reprise 17-25/11 ; Snapshots_Phases abrogé physiquement a015a37 → 06-Archives/Snapshots_Phases_Historique ; 
- Kits_Amorçage abrogé au geste P10-1b) : miroirs `.md`/`.json` des graphes (Master_Transversal + Snapshots_Phases), exportateurs `export_phase*_md.py`, génération `SPEC-*` de 05-Bin (→ archives), bundles `Kits_Amorçage/CONTEXT_BUNDLE_*` (→ archives), fichiers errants de racine (`Sans titre*`, `MEMEO CONTETE.md`, `config_bkup.py`, etc.), `.html` hors-sol de `core/`, `audit_engine_arch_261018A.py` (→ archives), `core/models/` (doublon), `__pycache__` (purge + `.gitignore`). 
- Condamnés sous condition (lecture `scan_terrain.py`) : `core/local_host_scanner.py`, `core/local_host_abox_agent.py`.

**Règle 8 — Métadonnées de spec (acté 26/11).** 
- Une spec porte trois champs, chacun son métier ; aucun ne remplace l'autre : `reference` = **identifiant mécanique immuable** (format   `SPC-MET|TEC|FWK-P{phase}[-slug-court]_{yy}`). 
- Le slug est un   aide-mémoire non normatif, **jamais porteur du sens officiel**.   
- Renommer une référence est interdit : on abroge la spec (06-Archives)   et on en pose une nouvelle (cf. arbitrage RGPD du 26/11). 
- `titre` = **libellé fonctionnel officiel**, court (≤ 60 caractères),  unique au sein de la phase ; c'est lui qui s'affiche dans toutes les vues de pilotage (synthèses, cartographie, dashboard). 
- `description` =  **l'objet** de la spec : une à deux phrases  (pourquoi, périmètre), jamais le comment (qui vit dans le corps).

Gardien : la vue Cartographie (§1) signale automatiquement toute spec sans titre fonctionnel, avec titre trop long ou description trop courte — la dette de métadonnées devient visible sans audit manuel.

> **Règle 9 — Déclencheurs de régénération des registres (acté 2026-12-03).**
> Le registre des exigences est régénéré **à chaque commit qui touche** : (a) une spec `SPC-*` ou une note `type: spec` (frontmatter ou corps d'une exigence), (b) `arbitrages.json`, (c) le builder lui-même. Le registre des tests est régénéré à chaque commit qui touche un fichier de test (docstring `Recette :` ou marqueurs).
> **Par qui** : l'auteur du commit, dans le même geste que sa modification. **Le registre voyage dans le même commit que ce qui l'a déclenché** — jamais de « je régénérerai au prochain ».
> **Deux barrières** : le hook `pre-commit` local empêche de *créer* un commit dont les sources et le registre divergent (aide, contournable) ; la CI GitHub Actions interdit d'en *pousser* un (loi, incontournable). Un registre non fidèle à ses sources ne peut plus atteindre `main`.

