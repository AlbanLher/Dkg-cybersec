---
cssclasses: doc-protocolllm
TLP: CLEAR
---
![[NAV_DOCUMENTS]]

**Règles de collaboration avec un assistant IA**

> **Vue déclarée.** Source : registre des exigences (`GOU_*`) · Angle : les règles dont un assistant IA est un destinataire prioritaire · Zoom : nom + formule + domicile. Cette page ne déclare rien : chaque règle vit dans sa spec ; la table ci-dessous renvoie. Curation manuelle en attendant le champ `public_vise` aux EXG, qui permettra de **générer** cette vue par filtrage du registre (même loi que la vue domaines).
>
> TLP:CLEAR · Dernière mise à jour : 2026-12-10 · Pourquoi cette vue : la CARTE (angle « première contribution ») n'a pas vocation à porter ces règles ; elles trouvent ici leur public sans être recopiées.

## 1. Les règles qui gouvernent l'assistant

| Règle : formule                                                                                                                                              | Domicile (EXG)      |
| :----------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| **Ancrage d'un test** : toute fonction `test_*` cite un ID complet du registre dans son docstring                                                            | `EXG-FWK-P1-GOU_9`  |
| **La preuve rejoint la déclaration** : un test sans déclaration derrière lui n'est pas rattachable par complaisance — on déclare d'abord, on ancre ensuite   | `EXG-FWK-P1-GOU_34` |
| **Le frontmatter des SPEC est l'unique déclaration valide** : tables et vues sont générées, jamais éditées à la main                                         | `EXG-FWK-P1-GOU_36` |
| **Historisation des arbitrages** : unique, dans `arbitrages.json` — jamais de motif dupliqué dans une spec                                                   | `EXG-FWK-P1-GOU_31` |
| **Builder fail-fast** : un YAML invalide ou une spec sans exigence interrompt le build ; l'assistant ne contourne jamais un échec de build                   | `EXG-FWK-P1-GOU_32` |
| **Niveaux de test** : chaque test porte `test_niveau` (unit \| integration \| nonreg), cohérent avec ses marqueurs                                           | `EXG-FWK-P1-GOU_28` |
| **Localisation et nommage des tests** : basename unique `test_*.py` sous `03-Application/Test/`, rangé par famille ; phase et EXG portées par les docstrings | `GOU_35` + `GOU_33` |
| **Domicile unique des informations** : on ne recopie jamais une information de référence — on la déclare, on la projette, on y renvoie                       | `EXG-FWK-P1-GOU_23` |

## 2. Implicites en attente de déclaration (matière première de `SPC-FWK-P1-LLM_01`)

Règles observées en pratique mais non encore déclarées. Chacune devient une EXG le jour où elle se stabilise — **une spec LLM ne sera légitime qu'à ce moment-là** (déclarer du neuf, jamais déménager l'existant).

- **Dry-run d'abord** : l'assistant propose toujours un dry-run (builder en vérification) avant d'écrire le registre ou de commit — jamais d'écriture directe sur le canon.
- **IDs complets dans les réponses** : l'assistant cite les IDs d'EXG sous forme complète (`EXG-FWK-P1-GOU_9`, jamais « doctrine 9 ») pour rester vérifiable par grep.
- **Champ `public_vise` aux EXG** : axe destinataire (humain / llm), distinct du `domaine` (axe sujet) ; permettra la génération de cette vue.
- **Marquage SOURCE/VUE par callouts** : convention `[!SOURCE]` (vert) / `[!VUE]` (orange) + snippet CSS pour signaler la nature de chaque chapitre à la lecture.
- **Aucune convention implicite** : toute convention née en session (format, script, vocabulaire) est codifiée dans la même session (fm, CARTE ou protocole) — leçon de vitesse du 2026-12-09.
- **Vues du hook : correction à la source** : les vues posées au commit (tables §4 des  specs, `vue_ancrages_tests`, `vue_domaines`, `registry_tests.json`,  `registry_modules.json/.md`) ne s'éditent jamais — toute correction passe par la  source (frontmatter, docstring, test) ; prolonge `EXG-FWK-P1-GOU_36` aux vues du  hook.
- **Deux familles de générateurs** : le registre des exigences est un registre de  **publication** (versionné à la main, `--version vN` = acte de publication, le  hook n'en fait que le contrôle de fidélité) ; les vues sont **posées au hook** ;  `--no-verify` n'est pas un raccourci, c'est une décision tracée (doctrine :  README_METHODE §3 ; candidate EXG au prochain cadrage).
- **Vérification contre le fichier explicite du jour** : les fichiers joints des sessions précédentes survivent côté assistant (répertoire d'uploads persistant) — toute lecture, comparaison ou diff de contrôle pointe le fichier explicitement fourni dans la session courante, jamais un glob ou le « plus récent trouvé » ; un diff de vérification pointé sur un fichier périmé fabrique de faux écarts (leçon P9, 17/12).

## 3. Maintenance

Vue manuelle tant que `public_vise` n'existe pas : à chaque nouvelle règle marquée « destinataire assistant » dans les arbitrages ou une spec, ajouter la ligne ici. Une fois générée, ce paragraphe est abrogé et remplacé par les marqueurs GENERATED.