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

## Ce qu'il ne faut pas faire

- Pas de Python dans le sujet ni dans le corrigé principal (Python seulement en annexe de vérification).
- Pas l'ancien format `0) DEF FN … 1) …` ni « Analyser le problème » (antérieur à 2022).
- Pas de structures hors conventions (`Pointer`, listes Python, dictionnaires, `break`).
