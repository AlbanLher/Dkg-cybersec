**Scope (Roadmap)** : phase brique — TBox exposition + requêtes + métrique + recettes `SPC-*`. **Aucune intégration applicative** (le rapport évolutionné et les vues front relèvent de P11, loi de séparation brique/application).
**Positionnement** : `V4-P10` (CADRAGE-SPEC, 2026-12-18). Statut : 🟢 **PASSED** (clôture de scope, 2026-12-20).
Spec : `SPC-FWK-P10-Exposition_01` (rév. 1) + vague EOL existante (`SPC-FWK-P10-EOL`, 3 EXG posées le 25/11). Scénario illustrateur : **so2** enrichi des règles et postures du parc.

## 1. Vision — le « D » de DKG

Le projet démontre que le **Dynamique** du DKG est rendu possible par les assistants : l'évolution d'une base de connaissances aux standards W3C est fastidieuse pour un humain seul (c'est pourquoi l'adhérence aux standards restait partielle avant les assistants). P10 en est la première incarnation systématique : le moteur signale ses implicites, l'assistant propose la formalisation, l'humain arbitre au sas — le graphe devient maintenable, donc vivant.
Horizon tracé (non exigible en P10, à revendiquer) : les **conflits d'homonymie contextuelle** — un même terme au sens divergent selon un contexte absent de la TBox. La chaîne de formalisation devra intégrer le contexte différenciateur plutôt que fusionner aveuglément.

## 2. Objectifs — les trois briques + la chaîne de formalisation

- **Brique 1 — TBox de l'exposition** : règles de filtrage (zone, service, port, direction) et postures de durcissement (profil, contrôles benchmark frugaux) dans l'ABox Interne (TLP:RED) ; source de l'import = arbitrage export vs re-saisie opérateur M1 via `hitm_gateway` (PASSED).
- **Brique 2 — Métrique d'exploitabilité** : convention de pondération **atteignable ? × (sévérité × facteurs de contrôle)** (ARCHITECTURE § Conventions de calcul), calculable dans le graphe, comparable entre contextes, reproductible par recette, sensible aux mitigations. Pas de score probabiliste invérifiable.
- **Brique 3 — Requêtes d'atteignabilité** : pass SPARQL lecture seule (what-if, AB3 s'initie), exploitable dès P11.
- **Chaîne de formalisation (généralisation AA2 aux implicites du moteur)** : finding portant `linkage: implicite_litteral` → proposition de delta (preuve + confiance : littéral, record matché, TTL proposé) → sas `hitm_gateway` → écriture validée ; le pass SPARQL formel prime ensuite. Le moulage `LLM_1` est le formateur de ces propositions (amendement P9 rév. 5 exécuté).

## 3. Arbitrages actés du cadrage (18/12, à tracer en `arbitrages.json`)

1. **Périmètre complet en une phase** (opérateur, 18/12) : compatible GOU_4 sous discipline « 1 brique = 1-2 EXG » — 3 EXG vague EOL + 7 nouvelles = 10 EXG P10. Si le compteur dépasse 10 en cours de route, split obligatoire (la loi prime).
2. **Trois couches pour la QO n°1** (statut visible / plancher de jointure / formalisation) — le statut généralisé **amende le contrat findings figé** de la spec P9 rév. 5 (tracé en `mise_a_niveau`, jamais silencieux).
3. **Capitalisation NL des enjeux + vue front dédiée : héritage écrit P10 → P11** (revendication explicite, rien ne se perd).
4. **`EXG-CONF_1` portée au registre** : déclaration dans `SPC-MET-P8-demonstrateur_phase8_01.md` (rév. 4) — résilience de la confrontation locale (fonds absent → inventaire pur + marqueur visible, jamais de crash ; fonds présent → confrontation en mémoire, seeds intacts, `skos:exactMatch`).
5. **Renommage canonique ABox Externe (18/12, fait)** : dossier `TLP_CLEAR_Instances_ABox`, SSOT `dir_abox_externe` ; fichiers `DKG_ABox_CTI_External*.ttl`, namespace `dkg-cti`, variables `DIR_CTI_*` restent arbitrés en P10 (chantier de consolidation).
6. **Homonymie contextuelle** : exigence intégrée comme critère de la chaîne de formalisation (EXG-LKG_2) — détection du conflit, proposition du contexte différenciateur, jamais de fusion aveugle.

## 4. Modélisation cible (TBox/ABox, marquage TLP)

| Élément | Type | Domicile / TLP | Notes de cadrage |
|---|---|---|---|
| `dkg:Service` (entité exposée) | owl:Class | TBox Master (TLP:AMBER) | le littéral `exposesService` devient rattachable (raccord ABL_1/EOL_4) ; le littéral reste toléré (plancher de jointure, dépréciation progressive) |
| `dkg:providedBy` / `dkg:runsOn` | owl:ObjectProperty | TBox Master | relie Service ↔ SoftwareComponent ↔ Asset ; domaines/ranges à figer en REVUE_ARCHI |
| Règle de filtrage (zone, service, port, direction) | instances ABox Interne | TLP:RED | saisie M1 via `hitm_gateway` ; cardinalités à figer |
| Posture de durcissement (profil, contrôles) | instances ABox Interne | TLP:RED | granularité frugale des contrôles benchmark — arbitrage de clôture |
| Contexte d'exposition CTXT1/2/3 | convention de lecture | SCENARIO §6 (domicile de la déclaration) | la métrique se calcule **par contexte**, jamais en absolu |

**Plancher de jointure** (pré-requis, témoin observable) : sans `SoftwareComponent` (productName/version) ni littéral `exposesService`, l'import EOL ne raccroche rien — et c'est **visible** (zéro lien implicite signalé, pas un silence).

## 4.bis Gouvernance de la croissance des connaissances (garde-fou de frugalité)

L'exposition et le durcissement attirent du savoir public (guides durcissement ANSSI/CIS, enjeux de journalisation Microsoft/Linux, configurations Box) et privé. Règle de cadrage : **ce qui ne joint pas ne reste pas**.
- Le graphe est un **index jointeur**, pas une bibliothèque : ce qui joint (règles, statuts, liens — petites cardinalités) vit dans le graphe ; ce qui documente vit dans la **source** (cataloguée M2, TLP:CLEAR, renvoi `sourceNote` + provenance), jamais copié en bloc ;
- Toute ingestion d'un référentiel doit servir une **jointure déclarée** par une EXG ; ingérer sans jointure consommatrice = écart à tracer, pas un acquis ;
- **Budget mesuré par brique** : chaque recette P10 rapporte triplets ajoutés, empreinte persistée/RAM et durée aux ratios existants (distant sondé / téléchargé / persisté / RAM) — la frugalité se prouve en chiffres au canon du projet, l'abaque 4 couches (P11) dira où ça casse ;
- Granularité benchmark frugale = critère de clôture TBX_2 ; la métrique reste booléenne/pondérée (aucun graphe d'attaque probabiliste croissant avec la connaissance).

## 5. EXG candidates (frontmatter à rédiger, `recette` par EXG)

| ID | Intitulé | Formule (condensée) | Recette | Brique |
|---|---|---|---|---|
| `EXG-FWK-P10-LKG_1` | Statut de jointure | Tout finding enrichi porte son mode de jointure (`chemin_graphe` \| `implicite_litteral`), jusqu'à la sortie audit ; amendement du contrat findings figé P9 | auto | chaîne |
| `EXG-FWK-P10-LKG_2` | Formalisation des implicites | Le moteur propose un delta formalisant l'implicite (preuve + confiance), via sas HITL ; détecte les conflits d'homonymie et propose le contexte différenciateur, jamais de fusion aveugle | auto | chaîne |
| `EXG-FWK-P10-TBX_1` | TBox filtrage | Règles de filtrage modélisées dans l'ABox Interne, saisie M1 validée SHACL ; plancher de jointure garanti avec témoin observable | auto | B1 |
| `EXG-FWK-P10-TBX_2` | Postures de durcissement | Posture par actif modélisée, granularité frugale des contrôles benchmark (sous-ensemble arbitré) | auto | B1 |
| `EXG-FWK-P10-MET_1` | Métrique d'exploitabilité | `atteignable ? × (sévérité × facteurs de contrôle)` calculable dans le graphe ; comparable entre contextes, reproductible, sensible aux mitigations | auto | B2 |
| `EXG-FWK-P10-REQ_1` | Atteignabilité (what-if) | Pass SPARQL lecture seule : chemin (zone × règle × service) vers le composant vulnérable, booléen déterministe | auto | B3 |
| `EXG-FWK-P10-LLM_1M` | Moulage LLM_1 | Candidats TTL/SPARQL pré-contraints moulés sur la TBox exposition, propose-only, dégradé templates figés si runtime absent ; branchement runtime avec mesure RAM (abaque couche 3) | prevue→auto | chaîne/B3 |

**Compte GOU_4 : 7 nouvelles + 3 vague EOL = 10 EXG en P10. Discipline tenue.**
`EXG-CONF_1` se déclare séparément dans la spec P8 rév. 4 (elle ne compte pas dans le budget P10).


## 6. QO n°2 — CLOSE au cadrage (18/12) : moulage « (b) bornée »

**Décision (opérateur, 18/12)** : le modèle **propose aussi des évolutions de vocabulaire** (nouveaux nœuds/propriétés, contextes différenciateurs) **avec preuve**, mais cantonnées à la **chaîne de formalisation** : delta ABox et axiomes candidats uniquement, jamais d'écriture directe, jamais de promotion silencieuse ; le pass SPARQL formel prime ; l'humain reste garant de la TBox (AA1), toute écriture passe par le sas `hitm_gateway` ; l'audit trail des arbitrages (approbations comme rejets) nourrit le détecteur v1 (boucle vertueuse). **Frontière actée** : le savoir métier peut être *suggéré* par le modèle sur preuve du graphe ; la *décision d'enrichir le canon* est un acte humain journalisé. Convention à répercuter : critère de `EXG-FWK-P10-LLM_1M` + motif daté en `arbitrages.json` (même fenêtre que la pose v2.31).

## 7. Carnet de reprise (mémoire projet)

- **Veille des connaissances externes (ouverte 18/12)** : deux pans non couverts — (1) la **découverte** de sources nouvelles candidates (aucune assistance ne la porte : le catalogue est curaté opérateur), (2) la **confiance continue** d'une source (AB5 mesure la santé opérationnelle fraîcheur/bruit, pas la fiabilité intrinsèque). Arbitrage proposé : assistance candidate à déclarer au SCENARIO, portée par **P11** (finalisation de AB5 — santé et confiance d'un catalogue sont les deux faces d'une même assistance) ; la confiance-source pourra demain nourrir la pondération de la métrique (sévérité sourcée pondérée par confiance). Dépend des acquis P10 (confrontation findings ↔ sources). Hors périmètre P10 (GOU_4 tenu).

- Héritage P9 (frontière §3.7) : findings `eol_*` figés, fonds EOL 6 records au SSOT, moteur + greffon câblés — P10 **consomme**, ne rejoue pas BQ2.
- Dettes P9 re-portées avec fenêtres : Lot rouge B2 (fenêtre B2) ; conftest FILE_DOMAIN_MAPPING (5 fichiers, consolidation) ; résidus lexique « Brique C2 » (fenêtre BQ2) ; renommage routes_phase8 + préfixe `/api/phase8` (candidat P11) ; tutos racine (sort non arbitré) ; `mcp_server` (P11).
- Renommages physiques restants arbitrés en P10 : fichiers `DKG_ABox_CTI_External*.ttl`, namespace `dkg-cti`, variables `DIR_CTI_*` du SSOT (note de migration ARCHITECTURE l.295).
- 
- QO n°1 : **close au cadrage** (trois couches, §3). QO n°2 : à clore (§6). Lexique « modélisation d'exposition » : **vérifié cohérent** (18/12).
- **Chantier « 5S ARCHITECTURE » (ouvert 18/12, arbitré fenêtre fin P10 / avant cadrage P11)** : maintenance documentaire bornée du doc clé, en 3 commits jamais mélangés à un geste fonctionnel. Décisions actées : (1) **abandon des liens aux missions** M1/M2/M3 dans ARCHITECTURE (leur domicile reste SCENARIO) — les modules renvoient uniquement aux **assistances** servies ; (2) **lecture par niveaux d'ingénierie système** : N0 opérationnel (SCENARIO, consommé) · N1 fonctionnel (assistances AA1-AA8 + 4 cohérences structurelles) · N2 logique (natures, régimes d'écriture, canon, conventions) · N3 physique (modules core/, registre généré) · N4 données (pyramide TLP, seeds/workset) — aucune section ne mélange deux niveaux ; (3) **scénarios par assistance** au §7 (gabarit : rendu analyste / statut / séquence nominale / outils mobilisés) — la séquence d'orchestration P8 y est re-domiciliée comme **scénario nominal de AA1** (résout la question de ses références historiques) ; une assistance se documente quand elle se réalise, jamais à l'avance ; (4) **5S** : Seiri (trier : tags missions, doublons prose↔généré) → Seiton (ranger : niveaux, natures au §6, mapping assistance→outils au §7 seul) → Seiso (la prose lit les sources de vérité générées) → Seiketsu (légendes standardisées, gabarit scénarios, règle « nouveau module = nature + assistance au même commit ») → Shitsuke (candidat outillage : builder vérifiant nature+assistance par module, à cadrer). Dry-run 0/0/0 attendu à chaque commit (aucune EXG). Matière : table remappage modules→assistances et gabarit AA1 disponibles (session du 18/12, canvas de reprise).

- **Dettes P10 ouvertes à la clôture (20/12)** : D-1 docstring `hitm_gateway` « M1/M2/HITL » à renommer en régimes (P11, geste docstring) ; D-2 registre
  des assistances généré depuis le store (idée SCENARIO du 20/12 écartée :
  pas de TSV dans SCENARIO, condensé LLM en ARCHITECTURE §7 uniquement) ;
  D-3 cascade Mis sur les specs au fil des rév. (renvois SCENARIO ↔  ARCHITECTURE citent la rév. de destination — à intégrer au protocole de
  relecture) ; D-4 harnais RAM `empreinte_ram_branchement` : la mesure réelle (runtime branché) doit être inscrite à l'abaque couche 3 (P11/INTEGRATION) ; 
  D-5 régularisation du zoom algorithmique aux autres assistances (§5.bis).
- **Leçons de carnet (20/12)** : n°8 — fermer les voies de l'ambiguïté plutôt que se souvenir de la convention (identifiant M→Mis) ; n°9 — un attendu s'écrit comme une somme calculée (163+5=168), jamais un total de tête (écart canvas LKG_2, rattrapé au hook) ; n°10 — accès nommé aux résultats SPARQL systématique (`row.var`, jamais itération de ligne — le faux positif LLM_1M l'a prouvé : le moulage sonore a rendu le défaut visible, mais seul le témoin conforme détectait le faux négatif de l'extracteur).
- **Localisation des TTL (doute levé 20/12, lecture SSOT config.py)** :
  Master_Transversal = vivants consolidés (croissance par deltas idempotents) ; Input_Phases/PhaseX/seed = matériel de recette **figé** (doctrine TO_seeds, lecture seule, rejeu garanti) ; worksets hors snapshots. Arbitrage ouvert : **promotion éventuelle de la TBox exposition (seed P10) au Master TBox TLP:AMBER** — les seeds restent le terrain de recette, le canon consolide ; décision GO/NO-GO à inscrire à la Synthèse de Clôture.

## 8. Journal de travail

- **2026-12-18** : état des lieux + réconciliations (commits `6928a80` clôture P9, `54d04ba`+`56f854b` renommage canonique ABox Externe). Gatekeeper vert (146 passed, v2.30, 0/0/0). Arbitrages §3 actés. Cadrage : périmètre complet, 10 EXG, GOU_4 tenu. Garde-fou croissance des connaissances (§4.bis) ; veille des connaissances externes ouverte au carnet (§7, portée P11). **QO n°1 close (trois couches, §3) ; QO n°2 close (moulage « (b) bornée », §6).** Cadrage complet — pose des specs et publication v2.31 en attente du geste opérateur.
  - **2026-12-19/20 (briques)** : BQ4 TBox exposition posée et recetée (TBX_1/TBX_2 : DKG_TBox_Exposition.ttl + SHACL, seed so2_exposition_v1 — R1 filtrage SMBv1 WAN, posture foyer-frugal) ; BQ5 métrique d'exploitabilité (MET_1, `core/exploitability.py` : formule canonique `atteignable ? × (sévérité × facteurs)`, convention {1.0/0.5/0.1},
  plancher 0.1) ; BQ6 pass d'atteignabilité (REQ_1, `core/reachability.py`,  booléen déterministe close-world, composite contextuel, what-if en mémoire ; arbitrages Seq1 commit `b1a7618`). Plancher : 146 → 154 → 158.
- **2026-12-20 (chaîne + clôture)** : découpage SCENARIO rationalisé (Mis1..Mis5, traçabilité ABn→mission) + ARCHITECTURE alignée (référentiel assistances uniquement, zéro Mis fonctionnel) — commit `0073441`. LKG_1 statut de jointure (`linkage` à vocabulaire fermé, amendement rétro-compatible du contrat findings) — commit `1e65ecd`, plancher 163, ancrage 75/125. LKG_2 formalisation des implicites (`core/linkage_formaliser.py` : paliers 1.0/0.5, homonymie → contexte différenciateur, sas HITL, rejet journalisé) — commit `13c4074`, plancher 168, ancrage 76/125. LLM_1M moulage « (b) bornée » (greffon `llm_bridge.py` : vocabulaire déclaré uniquement, échec sonore +  évolution via sas, dégradé maintenu 0 token, harnais RAM) — commit  `e971495`, plancher **172**, ancrage **77/125**, 175 ancres, 33 auto,  registre v2.35 idempotent. **Clôture de scope 20/12** : arbitrage documenté en Synthèse (§9).



## 9. Synthèse de Clôture (2026-12-20)

**Statut : 🟢 PASSED — clôture de scope P10.** Les 10 EXG P10 sont recettées (preuve : commits ci-dessus ; ancrage 77/125, plancher 172, registre v2.35, dry-run 0/0/0).

**Arbitrages de clôture documentés (Definition of Done tenue)** :
1. **Convention de pondération figée (MET_1)** : Exploitabilité =   `atteignable ? × (sévérité × facteurs de contrôle)` — facteurs de  contrôle en convention fermée {1.0, 0.5, 0.1} (plancher 0.1), jointure contrôle→vecteur par `dkg:ControlCoverage` (controlId / coversPort /  controlFactor). Aucun score probabiliste.
2. **Granularité benchmark retenue (TBX_2)** : sous-ensemble frugal de contrôles actifs par posture (`dkg:control`, littéraux clés joints par controlId) ; les référentiels publics (CIS, ANSSI) restent des sources cataloguées M2, jamais ingérés en bloc — « ce qui ne joint pas ne reste  pas ».
3. **Confiance de la chaîne LKG par paliers** : 1.0 strict / 0.5 mot-clé /  aucune proposition en dessous ; homonymie → contexte différenciateur,  jamais de fusion aveugle (horizon du cadrage §1 tenu et receté). 
4. **Moulage « (b) bornée »** : vocabulaire `dkg:` contraint au déclaré,  échec sonore, évolution proposée sur preuve via le sas uniquement —  frontière actée au cadrage (§6) exécutée telle quelle. 
5. **Promotion TBox exposition seed → Master TBox** : [À TRANCHER PAR L'OPÉRATEUR AU GESTE — GO = geste promotion + rejeu témoin ; NO-GO =
   motif tracé : les seeds restent le matériel de recette figé (TO_seeds),  la consolidation canon est un geste dédié P11 si besoin de jointure Master l'exige].

**Héritage écrit P10 → P11** (revendication du cadrage, rien ne se perd) : métrique consommable par le rapport évolutionné ; propositions LKG_2 disponibles pour le Gardien ABox (l'audit trail des arbitrages nourrit le détecteur v1) ; harnais RAM prêt pour l'inscription à l'abaque couche 3 ; veille des connaissances externes (carnet §7) portée P11.

**Rejeu témoin zones Master (preuve de non-pollution)** : les gestes P10 postérieurs à la clôture P9 sont **lecture pure** (aucune écriture vivant — workset jetable au plus) ; le delta attendu sur les vivants est **nul**, prouvé au rejeu et joint, pas asserté. [JOINDRE LA SORTIE DU REJEU + grep de sûreté ICI.]

---

## §2. Extrait SCENARIO §6 (retouches ciblées, à intégrer)

Dans la table « assistances visées / scénario illustrateur » : ligne P10 inchangée (AA1, AB7/AB8 initiées, AB3 initiée, so2 enrichi) — elle est déjà juste.
Dans « Le fil en étapes — récit condensé », l'étape 1 (P10 en cours) se précise :

> **Étape 1 (P10, en cours)** : les briques arment le démonstrateur (P9 ✔), puis la TBox exposition : règles de filtrage et postures deviennent des données du parc (M1), l'implicite du moteur devient visible (`linkage`) et formalisable par proposition au sas — le D de DKG à l'œuvre : l'assistant propose l'évolution, l'humain arbitre, le graphe devient maintenable. *(Détail vivant : `Phase_Content` P10.)*

## §3. Spec rédigée 1/3 — `SPC-FWK-P10-Exposition_01.md` (nouveauté, `TRANSVERSAL/`)

```markdown
---
type: spec
reference: SPC-FWK-P10-Exposition_01
revision: 1
titre: Modélisation Exposition & Métrique d'Exploitabilité (TBox · Métrique · Atteignabilité · Moulage)
titre_court: exposition_exploitabilite
description: "Cadrage P10 rév. 1 (18/12) : phase brique — TBox de l'exposition (filtrage AB7, postures AB8), métrique d'exploitabilité conventionnelle, requêtes d'atteignabilité (what-if AB3), chaîne de formalisation des implicites moteur (généralisation AA2), moulage LLM_1 « (b) bornée » (amendement P9 rév. 5 exécuté). Aucune intégration applicative (loi de séparation). 7 EXG nouvelles + 3 vague EOL = 10 EXG en P10, GOU_4 tenu."
phase_code: P10
phase_nom: SOC_1 — Modélisation Exposition & Exploitabilité (vague V4)
statut: 🟡 ACTIVE
portee: TRANSVERSAL
public_vise:
  - Architectes Ontologues
  - Développeurs DevSecOps
  - Analystes CTI / SOC
fichier_source: "ARCHITECTURE.md (§ Conventions de calcul P10, § 3 Vocabulaire canonique) ; SCENARIO.md §6 (contextes CTXT1-3, fil directeur étape 1) ; Phase9_content.md §3.7 (frontière P9/P10)"
mise_a_niveau:
  - "2026-12-18 — rév. 1 : cadrage. Étape 0 close (gatekeeper vert : P9 PASSED, plancher 146, registre v2.30 ; QO n°1 close en trois couches ; QO n°2 close : moulage « (b) bornée » ; garde-fou croissance §4.bis du Phase_Content). Périmètre complet en une phase (arbitrage opérateur 18/12), 10 EXG P10, GOU_4 tenu."
exigences:
  - id: EXG-FWK-P10-LKG_1
    domaine: QU
    domaine_nom: Qualité & Explicabilité
    core: true
    phase: P10
    titre: Statut de jointure des findings
    critere: "Tout finding enrichi porte son mode de jointure dans un champ `linkage` à vocabulaire fermé (`chemin_graphe` | `implicite_litteral`), propagé jusqu'à la sortie audit — y compris les enrichissements `eol_*` de P9 (amendement du contrat findings figé : ajout de champ rétro-compatible, aucun champ existant modifié)."
    test: "Recette : POST /audit mode so2 → finding Windows 7 `linkage: chemin_graphe` ET finding SMBv1 `linkage: implicite_litteral` ; témoin foyer : findings non enrichis sans champ `linkage`."
    recette: auto
  - id: EXG-FWK-P10-LKG_2
    domaine: QU
    domaine_nom: Qualité & Explicabilité
    core: true
    phase: P10
    titre: Formalisation des implicites moteur (généralisation AA2)
    critere: "Pour tout `linkage: implicite_litteral`, le moteur produit une proposition de delta formalisant l'implicite (littéral source, record matché, TTL candidat, confiance), soumise au sas hitm_gateway — jamais d'écriture directe ; en cas de conflit d'homonymie (même terme, sens divergent selon un contexte absent de la TBox), la proposition intègre le contexte différenciateur, jamais de fusion aveugle ; le pass SPARQL formel prime après approbation."
    test: "Recette : finding SMBv1 → proposition de raccord Service/SoftwareComponent (ABL_1/EOL_4) soumise au sas ; rejet journalisé → finding inchangé, proposition retraçable à l'audit trail."
    recette: auto
  - id: EXG-FWK-P10-TBX_1
    domaine: SE
    domaine_nom: Sécurité & Isolation
    core: true
    phase: P10
    titre: TBox de l'exposition — règles de filtrage (AB7)
    critere: "Les règles de filtrage (zone, service, port, direction) sont modélisées dans l'ABox Interne (TLP:RED) via le vocabulaire TBox uniquement, saisie M1 validée SHACL via hitm_gateway ; le plancher de jointure est garanti avec témoin observable : parc sous le plancher (aucun SoftwareComponent, aucun littéral exposesService) → zéro jointure, signalée, jamais silencieuse."
    test: "Recette : saisie M1 d'une règle isolant SMBv1 du WAN → SHACL vert, règle lisible en SPARQL ; parc sous le plancher → témoin 'zéro jointure' visible dans le bilan."
    recette: auto
  - id: EXG-FWK-P10-TBX_2
    domaine: SE
    domaine_nom: Sécurité & Isolation
    core: true
    phase: P10
    titre: Postures de durcissement OS (AB8)
    critere: "La posture de durcissement de chaque actif (profil, sous-ensemble frugal de contrôles benchmark) est une donnée du parc (TLP:RED), saisie M1 ; les référentiels publics (CIS, ANSSI) restent des sources cataloguées M2 (TLP:CLEAR), jamais ingérés en bloc — « ce qui ne joint pas ne reste pas » ; la granularité retenue est l'arbitrage de clôture documenté."
    test: "Recette : posture Windows 7 saisie M1 → contrôles actifs/inactifs lisibles en SPARQL ; ratios frugalité mesurés au canon (triplets ajoutés, persisté/RAM)."
    recette: auto
  - id: EXG-FWK-P10-MET_1
    domaine: MET
    domaine_nom: Pertinence métier SOC_1
    core: true
    phase: P10
    titre: Métrique d'exploitabilité conventionnelle
    critere: "Exploitabilité(finding, contexte) = atteignable ? × (sévérité × facteurs de contrôle) : calculable dans le graphe par convention de pondération figée par arbitrage ; comparable entre contextes (CTXT1/CTXT2/CTXT3), reproductible par recette, sensible aux mitigations ; jamais de score probabiliste invérifiable ; la surface d'un contexte s'agrège en findings exploitables pondérés."
    test: "Recette : même CVE sur CTXT1/2/3 → priorités différenciées conformes à la table SCENARIO §6 (CTXT1 en tête) ; what-if (bascule CTXT1→CTXT2) → métrique change de façon visible et explicable."
    recette: auto
  - id: EXG-FWK-P10-REQ_1
    domaine: TEC
    domaine_nom: Sobriété & Local-First
    core: true
    phase: P10
    titre: Requêtes d'atteignabilité (what-if, AB3)
    critere: "Pass SPARQL lecture seule : existence d'un chemin (zone × règle de filtrage × service exposé) vers le composant vulnérable — booléen déterministe, langue-neutre, exploitable en what-if sans aucune écriture graphe."
    test: "Recette : terrain so2 — SMBv1 filtré → atteignable = false ; SMBv1 exposé WAN → atteignable = true ; zéro écriture (grep preuve lecture seule)."
    recette: auto
  - id: EXG-FWK-P10-LLM_1M
    domaine: TEC
    domaine_nom: Sobriété & Local-First
    core: true
    phase: P10
    titre: Moulage du propositionneur — « (b) bornée » (exécution de l'amendement P9 rév. 5)
    critere: "Les candidats TTL/SPARQL pré-contraints sont moulés sur la TBox exposition (vocabulaire déclaré uniquement) ; moulage « (b) bornée » (arbitrage 18/12) : le modèle peut proposer des évolutions de vocabulaire sur preuve du graphe, cantonnées à la chaîne de formalisation, jamais d'écriture directe, l'humain garant de la TBox (AA1) ; dégradé templates figés si runtime absent (0 token) ; branchement runtime avec mesure RAM reportée à l'abaque couche 3."
    test: "Recette : recommend moulé → candidat TTL pré-contraint conforme au vocabulaire TBox ; runtime absent → degrade/tpl_durcissement, service maintenu ; RAM mesurée au branchement."
    recette: auto
renvois:  # exigences déclarées canoniquement ailleurs — non dupliquées ici
  - EXG-FWK-P10-FOND_1
  - EXG-FWK-P10-ABL_1
  - EXG-FWK-P10-EOL_4
---

# 📜 Modélisation Exposition & Métrique d'Exploitabilité (P10)

## 📖 1. Résumé
Phase brique de la vague 4 : le terrain so2 gagne sa TBox d'exposition (règles de filtrage, postures de durcissement), sa métrique d'exploitabilité conventionnelle et son pass d'atteignabilité lecture seule. Le fil : l'implicite du moteur devient visible (`linkage`), formalisable par proposition au sas — le « D » de DKG à l'œuvre.

## 🏗️ 2. Critères d'entrée (gatekeeper)
- P9 🟢 PASSED (clôture 17/12, réconciliation 18/12) ; plancher NonReg 146 passed ; registre v2.30, dry-run 0/0/0.
- Frontière §3.7 héritée : findings `eol_*` figés (amendés par LKG_1, ajout rétro-compatible), fonds EOL 6 records au SSOT, moteur + greffon câblés dans /audit.

## 🎯 3. Critères de sortie (Definition of Done)
- Les 7 EXG ci-dessus recettées (`auto`, preuve de commits) + vague EOL (FOND_1, ABL_1, EOL_4) close.
- **Clôture = arbitrage documenté** : convention de pondération figée + granularité benchmark retenue.
- Registre publié (v2.31 attendu à la pose) ; plancher NonReg au commit ; budgets mesurés par brique (triplets, persisté/RAM, durée) au §4.bis du Phase_Content.

## 🚫 4. Hors périmètre
Intégration applicative (rapport évolutionné, vues front, bilan NL des enjeux : P11 — héritage écrit) ; veille des connaissances externes (carnet, portée P11) ; renommages physiques restants (fichiers DKG_ABox_CTI_External*.ttl, namespace dkg-cti, variables DIR_CTI_* : chantier de consolidation P10, geste séparé).
```

## §3.bis. Rétouches des specs existantes (2/3 et 3/3)

**`SPC-MET-P8-demonstrateur_phase8_01.md` — rév. 4** : `revision: 3` → `4` ; la ligne `mise_a_niveau` (chaîne unique historique) devient une liste, on ajoute :
`"2026-12-18 — rév. 4 : déclaration de EXG-CONF_1 (cité dans local_volumes.py depuis P8, absente du registre — anomalie hook ; arbitrée 18/12 : portée au registre ; test D7 existant = preuve d'ancrage)"` ;
puis dans le bloc `exigences:` du frontmatter, ajouter :

```yaml
  - id: EXG-CONF_1
    domaine: SE
    domaine_nom: Sécurité & Isolation
    phase: P8
    titre: Confrontation locale résiliente
    critere: "Le chargement des volumes locaux est tolérant aux absences : fonds CTI (TLP:CLEAR) introuvable → inventaire pur restitué avec marqueur visible, jamais de crash ; fonds présent → CONFRONTATION_1 s'exécute en mémoire sur le capital local accumulé (seeds intacts, jamais le réseau), findings reliés par skos:exactMatch."
    test: "Pytest (test_phase8_local_volumes.py, D7 : lecture sans volume CTI actif → inventaire pur, seed intact ; marqueur ⚠️ EXG-CONF_1 visible)"
    recette: auto
```

**`SPC-FWK-P9-Briques_Coeur_01.md` — rév. 6** : `revision: 5` → `6` ; ajouter à `mise_a_niveau` (liste existante) :
`"2026-12-18 — rév. 6 : fenêtre P10 (cadrage 18/12). Amendement du contrat findings figé (rév. 4/5) : le champ linkage (mode de jointure, vocabulaire fermé) est ajouté aux findings enrichis par EXG-FWK-P10-LKG_1 (SPC-FWK-P10-Exposition_01) — extension rétro-compatible, aucun champ existant modifié, motif daté arbitrages.json 18/12. LLM_1 (recette prevue, rév. 5) est exécutée par EXG-FWK-P10-LLM_1M dans la spec P10. Aucune EXG de la présente spec n'est modifiée."`
→ **aucun texte d'EXG P9 ne change** : l'amendement se trace en métadonnée, la déclaration vivante est LKG_1 dans la spec P10.

## §4. Plan de pose (dry-run d'abord, toujours)

```bash
mkdir -p 00-Projet/phases/Phase10
# poser : Phase_Content.md (§1 du pack), SCENARIO retouché (§2),
#         SPC-FWK-P10-Exposition_01.md (§3), rév. 4 du démonstrateur P8 (§3.bis), rév. 6 de la spec P9 (§3.bis)
# entrée arbitrages.json : QO n°2 « (b) bornée » (motif daté 18/12)
python 04-Scripts/build_registry.py --version v2.31   # DRY-RUN : attendu 8 NOUVELLES (7 P10 + EXG-CONF_1) / 0 disparues / 0 modifiées
python -m pytest -q                                    # attendu : 146 passed (le plancher ne bouge pas au cadrage)
python 04-Scripts/build_registry.py --version v2.31 --output 01-Principes_Spécifications/registry_exigences.json   # PUBLICATION v2.31 (118 → 126 EXG)
git add <fichiers nommés> ; git commit ; git push     # hook : dry-run 0/0/0 vs v2.31, 146 passed, vues régénérées
```

**Interdits du step** (rappel loi de séparation) : aucun code applicatif, aucune écriture graphe. La REVUE_ARCHI vient après la pose de la spec ; les domaines/ranges/cardinalités exacts s'y figent.