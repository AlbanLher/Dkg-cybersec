# Transclusions & Linter — blocs prêts à coller

## 1. README.md racine : remplacer la table des vagues recopiée

Repérer la section `## 🚦 État d'Avancement Macro (Roadmap par Vagues)` et son tableau V1…V8. Remplacer **tout le tableau** par :

```markdown
## 🚦 État d'Avancement Macro (Roadmap par Vagues)

> Source unique : `00-Projet/Roadmap.md`. Toute mise à jour des statuts de vagues se fait là-bas, jamais ici.

![[Roadmap#Table des vagues]]
```

**Conditions pour que ça marche** : le fichier `00-Projet/Roadmap.md` doit contenir un titre de section nommé exactement « Table des vagues » (ex. `## Table des vagues`). Si sa table vit sous un autre titre, soit renommer le titre dans la Roadmap (recommandé, c'est le canon), soit adapter l'ancre `#…` (Obsidian propose l'auto-complétion des ancres en tapant `![[Roadmap#`).

Faire pareil pour les prompts de la §2.2 : remplacer les prompts recopiés par un renvoi simple (la vue LLM canonique reste 01.2 §8, on ne la transclude pas dans la vitrine pour ne pas l'alourdir) :

```markdown
### 2.2 Vues LLM
> Vue LLM canonique : `01.2 - Architecture.md` §8 (unique). Les prompts de cadrage vivent dans `00-Projet/AssistanceLLM/Prompts/`.
```

## 2. 01.3 - Scenario_Fil_Directeur : embarquer le canon au lieu de le re-raconter

Deux endroits connus pour duplication :

**a) Les définitions d'architecture** (vocabulaire canonique, assistances) — remplacer chaque paragraphe de résumé par :

```markdown
> Définitions canoniques : embarquées depuis l'Architecture, ne pas éditer ici.

![[01.2 - Architecture#Vocabulaire canonique]]
```

(adapter l'ancre au vrai titre de la section du 01.2 ; auto-complétion : taper `![[01.2 - Architecture#` dans Obsidian).

**b) Le §6 « candidats EXG »** — les candidats sont arbitrés, la vérité vit au registre. Remplacer par :

```markdown
## 6. Exigences mobilisées par le scénario

> Tous les candidats EXG de ce scénario ont été arbitrés. La liste vitante (IDs, statuts `recette`) est lue dans le registre généré : `01-Principes_Spécifications/registry_exigences.json` (v2.12) et la vue couverture de l'Atelier 01.1 §4.
```

Et corriger au passage : un seul titre de document (reliquat 01.3.3 + 01.3.4 empilés), et « registre v2.5 » → « v2.12 ».

## 3. Règles de doctrine associées (à acter dans l'Atelier §7 ou la CARTE_DOCUMENTS)

- La transclusion `![[]]` est le mécanisme officiel des vues : une vue qui affiche du contenu canonique utilise l'embed, pas la copie.
- Une vue qui a besoin de **filtrer** (et pas seulement d'afficher) reste un renvoi ou une vue Dataview — la transclusion ne filtre pas.
- Toute note de pilotage porte `type:` dans son frontmatter (`methode`, `carte`, `vue`, `spec`, `scenario`) et un lien `Source: [[canon]]` quand c'est une vue : le graphe Obsidian rend les vues orphelines visibles.

## 4. Plugin Linter : éradiquer les tabulations YAML (incident P10)

Installer le plugin communautaire **Linter**, puis dans ses réglages activer dans la catégorie **YAML** :

- **Convert YAML arrays to multiline?** : off (ne pas toucher au style existant)
- **YAML Timestamp** : off (le suivi de date vit dans les commits)
- Surtout, dans **General Settings** :
  - **Lint on save** : ON (normalisation à chaque sauvegarde)
  - **Display message on lint** : ON (tout ce que le Linter change doit être vu)

Et la règle clé, dans **Custom Regex Replacement** (ou via les règles « Whitespace ») :

```yaml
customRegexes:
  - regex: '^( {4}|\t)+(\w+:)'
    replacement: '$1$2'
    flags: 'm'
    label: "YAML : tabs interdits dans l'indentation"
```

(En interface : ajouter une règle « Custom Regex », regex `^( {4}|\t)+(\w+)`, flags `m`, déclenchement au save sur les dossiers `01-Principes_Spécifications` — configurer **Folders to Ignore** pour exclure `03-Application`, `06-Archives` et les fichiers `.json`.)

Alternative minimale si tu ne veux pas du Linter : un pré-commit git, mais le Linter agit **avant** la sauvegarde, donc avant même le dry-run du builder — c'est le bon étage.

## 5. Garde-fou symétrique dans build_registry.py (étage machine)

Dans la boucle de lecture des specs, avant `yaml.safe_load`, ajouter :

```python
head = text.split("---", 2)
if len(head) >= 2 and "\t" in head[1]:
    raise ValueError(
        f"FRONTMATTER INVALIDE (tabulation détectée) : {path.name}. "
        "Remplacer les tabulations d'indentation par des espaces (règle Linter / incident P10 du 2026-12-03)."
    )
```

Ainsi le défaut ne peut plus jamais passer silencieusement : soit le Linter le corrige à la sauvegarde, soit le builder le fait échouer avec un message explicite, **jamais** une collecte à 86 EXG sans crier.