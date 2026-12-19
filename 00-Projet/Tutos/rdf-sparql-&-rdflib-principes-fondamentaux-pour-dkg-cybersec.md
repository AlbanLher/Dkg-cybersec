# RDF, SPARQL & rdflib — les principes du DKG

> Document de référence du projet. Tout y est calé sur des vécus du dépôt : chaque principe cite l'incident qui l'a illustré. À compléter à chaque nouvelle pierre d'achoppement.

## 1. Le modèle RDF : le triplet

Toute connaissance du graphe est un **triplet** `(sujet, prédicat, objet)` :

```turtle
dkg-data:Comp-Win7-so2  dkg:hasVulnerability  dkg-data:Local-CVE-2017-0144 .
```

- Un graphe RDF = **un ensemble de triplets** (pas un arbre, pas une table) : aucun ordre, aucune racine, aucun schéma obligatoire ;
- Le **prédicat** est toujours un IRI (l'« arc » du graphe) ; sujet et objet sont des IRIs ou des littéraux (le sujet jamais littéral) ;
- Deux conséquences structurantes pour le projet :
  - **l'appartenance teste l'existence** : `if (svc, None, None) not in g` est le garde-fou « service inconnu » de `atteignable()` — c'est du RDF pur, pas du Python ;
  - **un littéral ne peut pas être sujet** : c'est la raison d'être de `dkg:ControlCoverage` (arbitrage A2 de BQ5) — on ne peut pas écrire `"desactivation-smbv1" couvre 445`, il fallait un objet intermédiaire portant `dkg:controlId` comme clé de jointure.

## 2. Les trois espèces de termes — et leur égalité stricte

| Espèce | Exemple | Peut être |
| :-- | :-- | :-- |
| **IRI** | `dkg-data:SVC-SMBv1-so2` | sujet, prédicat, objet |
| **Littéral typé** | `"445"^^xsd:integer`, `"8.1"^^xsd:float`, `"0.1"^^xsd:decimal`, `true` | objet seulement |
| **Littéral simple / langué** | `"end-of-life"`, `"active control"@en` | objet seulement |
| **Nœud anonyme (BNode)** | `_:b1` | sujet ou objet (jamais prédicat) |

**La règle qui a coûté le plus cher au projet** : deux termes ne sont égaux **que s'ils sont identiques en valeur ET en type**. `"445"` (chaîne), `"445"^^xsd:integer` et `"445"^^xsd:string` sont **trois termes distincts** — un motif SPARQL qui lie l'un ne lie jamais les autres. C'est l'incident de la jointure `coversPort` (BQ5, D4) : la couverture disait `"445"` chaîne, le service disait `"445"` entier, la jointure revenait vide **silencieusement**.

**Le remède canonique** : `FILTER(STR(?a) = STR(?b))` — `STR()` projette la valeur lexicale de n'importe quel littéral. Toute clé de jointure littérale du projet passe par `STR()` des deux côtés.

## 3. Namespaces et préfixes : du sucre, jamais de la substance

```turtle
@prefix dkg: <http://dkg.cybersec.org/tbox#> .
@prefix dkg-data: <http://dkg.cybersec.org/data#> .
```

- Les préfixes n'existent **que dans le fichier** : le graphe ne stocke que des IRI complets. `dkg:Service` dans deux fichiers avec deux déclarations différentes = deux concepts différents — d'où le SSOT namespaces dans `core.config` ;
- **Les préfixes sont déclarés par fichier, pas par projet** : c'est la pierre d'achoppement n°1 de BQ5 (`KeyError: 'dkg-data'`) puis de BQ6 (`KeyError: 'rdf'`) — un patch copié dans un fichier doit déclarer tout préfixe qu'il utilise, en tête, même si « tout le monde le connaît ». Le parser n'a pas de mémoire entre fichiers ;
- En SPARQL, `PREFIX` joue le même rôle, et les namespaces viennent de `core.config` (SSOT), jamais du doigt.

## 4. Les couches : RDF / RDFS-OWL / SHACL

- **RDF** = les faits (ABox : instances, TBox : vocabulaire déclaratif). Aucune sémantique imposée : un graphe n'est jamais « invalide » en soi ;
- **RDFS/OWL** = la sémantique déclarative de la TBox : `rdfs:domain/range` (qui porte quoi), `owl:inverseOf` (la direction inverse est déclarée, pas devinée), `rdfs:subClassOf`. Le projet lit ces déclarations comme contrat : `providedBy` a un sens **défini**, pas suggéré ;
- **SHACL** = la validation close-world (CWA) : les shapes sont des **contrats fermés** sur les données. Règles vécues :
  - `sh:closed true` interdit **toute** propriété non listée, **y compris `rdf:type`** — toujours `sh:ignoredProperties ( rdf:type )` (incident ControlCoverage, BQ6 D2) ;
  - `sh:in ( "0.1"^^xsd:decimal "0.5"^^xsd:decimal )` ferme les valeurs autorisées — la convention {1.0/0.5/0.1} vit dans la shape, pas dans le code ;
  - validation toujours par `pyshacl.validate(data_graph, shacl_graph, inference="none")` — le projet refuse l'inférence automatique : close-world assumé.

## 5. SPARQL : le pattern-matching sur triplets

Une requête est un **motif** : le moteur cherche toutes les combinaisons de triplets qui le satisfont. Leurs verbes :

- **`SELECT`** : projection. **L'ordre des variables du SELECT fixe l'ordre des colonnes du tuple résultat** — `SELECT ?regle ?actif ?svc` → index 0 = règle, 1 = actif, 2 = service. Changer le SELECT change les index, jamais l'inverse ;
- **`ASK`** : booléen (au moins une solution ?). ⚠️ voir §6 : jamais paramétré via `initBindings` avec rdflib ;
- **`CONSTRUCT`** : fabrique des triplets (résultats) — jamais utilisé pour écrire dans le projet (lecture pure) ;
- **Jointure = variable partagée** : `?svc dkg:providedBy ?comp . ?comp dkg:hasVulnerability ?vuln .` — réutiliser `?comp` est le `JOIN`. La chaîne `actif × service × composant × vulnérabilité` de REQ_1 est trois jointures enchaînées. Les **chemins de propriétés** compactent : `?comp dkg:hasVulnerability/dkg:cvssScore ?c` ;
- **`OPTIONAL`** : le gauche externe — la ligne survit si le sous-motif ne colle pas, la variable reste non liée (`None` côté Python : c'est le `if f is None: return 1.0` du facteur de contrôle) ;
- **`FILTER`** : contrainte sur les solutions liées (≠ motif : ne crée jamais de solution) ;
- **`FILTER NOT EXISTS`** : **la négation close-world dans la requête** — « les services pour lesquels AUCUNE règle ne bloque ». C'est l'arme de `chemin_ouvert()` et la lecture « voies exposées » de l'audit SOC. Symétrique : joindre la règle sans `NOT EXISTS` = voies bloquées ;
- **Agrégats** : `MAX(?sev)` (la sévérité dominante — le max, jamais la moyenne : le pire compte en cyber), `MIN(?f)` (le contrôle le plus protecteur), avec `GROUP BY` si partition ;
- **`initBindings`** : injecter des valeurs sans concaténer du texte — propre et sans injection. Honorable sur `SELECT` seulement (§6).

## 6. rdflib : les singularités vécues

- **`Graph()` est en mémoire** ; `g.parse(chemin, format="turtle")` y verse un fichier. Plusieurs `parse` dans le même graphe = fusion (le `_graphe()` des tests assemble TBox + ABox) ;
- **Le résultat d'une requête n'est pas une liste** : c'est un `SPARQLResult`, itérable **une fois**. Toujours `list(g.query(...))` puis indexer. `next()` dessus est fragile (leçon BQ4) ;
- **`initBindings` est ignoré sur `ASK`** (leçon BQ6) : l'`ASK` paramétré répond à une toute autre question que celle posée — et peut tomber **juste pour la mauvaise raison** (WAN bloqué alors que la question était LAN). Le remède : `SELECT ?r WHERE { … }` + `return not bloqueurs`. Un booléen fiable passe par un `SELECT` et un test de vide ;
- **L'existence se teste par triplet** : `(s, p, o) in g`, et le joker `None` est permis ;
- **Le sens d'une propriété se lit dans le graphe, pas dans son nom** (leçon BQ5) : `providedBy` a pour sujet le service. Toujours vérifier un triple d'exemple avant d'écrire la requête : `grep` d'un triplet dans le seed > intuition du nom ;
- **`Literal(True)`** produit `true`^^xsd:boolean ; `Literal(3.0, datatype=XSD.float)` produit le typé exact — pour les témoins en mémoire (what-if A3), le typage du littéral ajouté doit matcher celui du seed, sinon jointure cassée (même règle qu'au §2) ;
- **Un graphe en mémoire ne fuit jamais vers les fichiers** : la preuve de lecture pure du D4 de BQ6 repose dessus — ce qui est `add()`-é n'existe que dans l'instance.

## 7. Le contrat projet au-dessus du standard

1. **SPARQL est l'unique lecture du graphe** — jamais de regex sur `.ttl` (le texte est du transport, pas du sens) ;
2. **Les namespaces viennent de `core.config`** (SSOT), les chemins aussi (`Path(__file__)…`, jamais CWD) ;
3. **Lecture pure par défaut** ; toute écriture passe les shapes SHACL et le sas HITL ;
4. **Échec sonore** : jointure vide, terme absent, graphe incohérent → assertion rouge, jamais de valeur par défaut masquante ;
5. **Close-world assumé** : la négation est `FILTER NOT EXISTS`, l'inconnu est fermé (`atteignable(inconnu) = False`), l'inférence est refusée ;
6. **Toute pierre d'achoppement devient une leçon ci-dessous** — le standard est grand, la bibliothèque a ses angles, et le carnet est la mémoire de l'atelier.

## 8. Bloc carnet « Leçons rdflib » (à coller, chronologique)

> **Leçons rdflib/SPARQL (section récurrente, dernière mise à jour 19/12)**
>
> 1. *(BQ4, 18/12)* Un `SPARQLResult` n'est pas une liste : `list()` avant d'indexer ; `next()` fragile.
> 2. *(BQ5, 18/12)* Les préfixes sont déclarés **par fichier** : tout patch TTL déclare en tête tout préfixe qu'il utilise (`KeyError: dkg-data`, puis `rdf`).
> 3. *(BQ5, 18/12)* Le **sens d'une propriété se lit dans le graphe** : `providedBy` a le service pour sujet. Un triplet d'exemple dans le seed avant d'écrire la requête.
> 4. *(BQ5, 18/12)* Littéraux : `str` vs `xsd:integer` = termes distincts, jointure silencieusement vide. **`STR()` systématique sur les clés de jointure littérales.**
> 5. *(BQ5, 18/12)* `sh:closed true` rejette aussi `rdf:type` : toujours `sh:ignoredProperties ( rdf:type )`.
> 6. *(BQ6, 19/12)* **rdflib ignore `initBindings` sur `ASK`** : le booléen répond à la question non paramétrée (peut tomber juste pour la mauvaise raison). Un booléen paramétré passe par `SELECT` + test de vide.
> 7. *(BQ6, 19/12)* Le mapping conftest est une dette vivante : un renommage de fichier de test sans mise à jour du `FILE_DOMAIN_MAPPING` mute en silence vers TEC (6 clés mortes, dette_gouvernance compris — repéré 19/12, remboursé au Seq2 BQ6). Règle : tout renommage de test touche le conftest **dans le même geste**.