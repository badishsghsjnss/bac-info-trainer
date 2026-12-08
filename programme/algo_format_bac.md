# Format de l'épreuve écrite — Algorithmique et programmation (bac SI)

Vérifié sur les sujets bacweb 2023–2026 (voir `references/algo/index_bac_algo.md`).

## En-tête

« Épreuve : Algorithmique et Programmation — Section : Sciences de l'informatique — Session principale 20XX — Durée : 3h — Coefficient de l'épreuve : 2 ». « Le sujet comporte N pages numérotées de 1/N à N/N. »

## Structure (sur 20)

| Bloc | Points | Contenu |
|---|---|---|
| Exercice 1 | 3 à 4 | Algorithme donné (souvent récursif) : type du résultat, trace pour des valeurs, rôle, QCM ou V/F, erreur à corriger. Parfois à rendre sur la page 1. |
| Exercices 2 et 3 | 2,5 à 6 chacun | Un thème court : suite / approximation, matrice, enregistrements, arithmétique. Questions de calcul à la main (« Calculer U6 », « Quel est l'ordre de récurrence ? justifier ») puis algorithmes de modules. |
| Dernier exercice (problème) | 7,5 à 10 | Contexte concret (pistolet, invités, image, appréciations…) : fichier texte → traitement → fichier d'enregistrements. « Écrire les instructions d'ouverture … », puis l'algorithme d'une procédure qui fait tout, en appelant des modules. |

3 à 5 exercices. Barème au quart de point.

## Rédaction attendue (convention du Ministère 2022)

```
Fonction Nom (a : Entier, ch : Chaîne de caractères) : Booléen
DEBUT
    …
    Retourner resultat
FIN

Procédure Nom (@T : Tab, n : Entier)
DEBUT
    …
FIN
```

- Affectation `←`, indentation obligatoire, noms significatifs.
- Tableau de déclaration des objets (TDO) **pour chaque module** : `Objet | Type / Nature`. Tableau de déclaration des nouveaux types (TDNT) quand l'énoncé le demande (« Le candidat est appelé à déclarer les nouveaux types nécessaires … ») ; sinon l'énoncé précise « Le candidat n'est pas appelé à dresser le tableau de déclaration pour définir les types Tab et Mat ».
- Fichiers : `Ouvrir("C:\Depart.txt", Fd, "r")`, `Ouvrir("C:\Amplitude.dat", Fa, "wb")`.

## Barème type d'un algorithme (corrigés officiels jusqu'en 2018 et pratique des correcteurs)

- Entête correct (nom, paramètres, mode de passage, type du résultat) : 0,25 à 0,5.
- Chaque partie du traitement (parcours, test, mise à jour, condition d'arrêt) : 0,25 à 0,75.
- Retour / résultat : 0,25.
- TDO correct : 0,25 à 0,5 (perdu si absent ou faux).
- Un algorithme différent mais correct reçoit tous les points. Une erreur de syntaxe isolée : −0,25.

## Seulement ce que les conventions autorisent (règle officielle)

Le document du Ministère *Implémentation en Python des conventions algorithmiques* (2022/2023, page 12) dit : « il est **fortement interdit** d'utiliser autres fonctions ne figurant pas dans la liste des fonctions énumérées dans le présent document ». Il précise aussi : « L'affichage d'un tableau T en python, doit se faire **élément par élément** et non pas avec l'instruction print(T) », et « Ne pas utiliser l'instruction **break** ». Source : `references/algo/taki/Conventions algorithmiques (Taki).md`.

**Fonctions autorisées, et rien d'autre** (algorithme → Python) : `Arrondi` → `round`, `RacineCarré` → `sqrt`, `Aléa` → `randint`, `Ent` → `int`, `Abs` → `abs`, `Ord` → `ord`, `Chr` → `chr`, `Long` → `len`, `Pos` → `find`, `Convch` → `str`, `Estnum` → `isdecimal`, `Valeur` → `int`/`float`, `Sous_chaine` → `ch[d:f]`, `Effacer` → `ch[:d] + ch[f:]`, `Majus` → `upper`, fichiers `Ouvrir`/`Lire`/`Lire_ligne`/`Ecrire`/`Ecrire_nl`/`Fin_fichier`/`Fermer` (`open`, `readline`, `write`, `load`, `dump`, `close`), tableaux `array` de numpy, enregistrements `dict(champ = type, …)`.

**Raccourcis interdits → ce qu'il faut écrire à la place** (dans les sujets, les corrigés et quand on corrige ma copie) :

| Interdit | À écrire |
|---|---|
| `Écrire(M)` / `print(M)` / `print(T)` | deux boucles `Pour` imbriquées (ou une pour T), affichage case par case `Écrire(M[i, j], " ")`, `Écrire_nl("")` en fin de ligne |
| `Lire(T)` / saisie d'un tableau d'un coup | une boucle `Pour`, `Lire(T[i])` case par case, avec contrôle de saisie si demandé |
| `max(T)`, `min(T)`, `sum(T)`, `T.count(x)` | parcours avec une variable `max ← T[0]` / `s ← 0` / compteur |
| `x in T`, `T.index(x)` | recherche séquentielle (ou dichotomique) avec `Tant que` / `Répéter` |
| `T.sort()`, `sorted(T)`, `reverse()` | un tri du programme (bulles, sélection, insertion, Shell) écrit en entier |
| `ch.split(";")`, `ch.replace`, `ch.count`, `ch.strip`, `ch.lower`, `ch[::-1]`, `join` | `Pos`, `Sous_chaine`, `Effacer`, `Long` et une boucle sur les caractères |
| `bin(n)`, `hex(n)`, `int(ch, 2)` | divisions successives (`Mod`, `Div`) et puissances de la base |
| `math.gcd`, `factorial`, `pow`, `**` sur réels | l'algorithme (Euclide, boucle de produit) |
| `break`, `return` au milieu d'une boucle, `continue` | une condition d'arrêt dans `Tant que` / `Répéter … Jusqu'à` |
| fonction qui retourne un tableau ou deux valeurs | procédure avec paramètres `@` (une fonction retourne **un seul** résultat de type simple) |
| listes Python (`append`, `del`), `for x in T`, dictionnaire utilisé autrement que comme enregistrement | `array` de taille fixe, `Pour i de 0 à n − 1` ; un enregistrement s'implémente bien en `dict` (convention officielle) |

Si un énoncé de bac introduit une nouvelle fonction, il en donne le rôle et la syntaxe : seule celle-là s'ajoute à la liste.

## Ce qu'il ne faut pas faire

- Pas de Python dans le sujet ni dans le corrigé principal (Python seulement en annexe de vérification).
- Pas l'ancien format `0) DEF FN … 1) …` ni « Analyser le problème » (antérieur à 2022).
- Pas de structures hors conventions (`Pointer`, listes Python, `break` ; le `dict` sert seulement à implémenter un enregistrement).
