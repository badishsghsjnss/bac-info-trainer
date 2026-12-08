# Programme — Algorithmique et programmation, 4ème Sciences de l'informatique

Construit à partir des sujets officiels 2023–2026 (voir `references/algo/index_bac_algo.md`), des *Conventions algorithmiques* du Ministère (2022, dans `references/algo/taki/Conventions algorithmiques (Taki).md`) et des cours Taki. ⚠️ = point à confirmer avec le programme officiel ou le professeur.

Un exercice généré ne sort pas de cette liste.

## Notions de base (révision 3ème, utilisées partout)

- Types simples : Entier, Réel, Booléen, Caractère, Chaîne de caractères. Opérateurs `+ − * /`, `Div`, `Mod`, `= ≠ < ≤ > ≥`, `Non Et Ou`, `∈`.
- Fonctions prédéfinies : `Arrondi`, `RacineCarré`, `Aléa(vi, vf)`, `Ent`, `Abs`, `Ord`, `Chr`, `Long`, `Pos(ch1, ch2)` (−1 si absent), `Convch`, `Estnum`, `Valeur`, `Sous_chaine(ch, d, f)` et `Effacer(ch, d, f)` (f exclu), `Majus`. Concaténation avec `+`. Premier indice d'une chaîne : 0.
- Structures de contrôle : `Si … Alors … Sinon Si … Sinon … FinSi`, `Selon … Fin Selon`, `Pour i de d à f [Pas = p] Faire … Fin Pour`, `Tant que … Faire … Fin Tant que`, `Répéter … Jusqu'à …`.
- Tableaux à une dimension, recherche séquentielle et dichotomique.

## Chapitres de 4ème

1. **Modules** : fonctions (`Fonction Nom(p : type) : type_résultat`, `Retourner`), procédures, paramètres formels et effectifs, passage par valeur et par adresse (`@`). Une fonction retourne un seul résultat de type simple. Décomposition en modules (« En faisant appel à … »).
2. **Tableaux à deux dimensions (matrices)** : `Tableau de N lignes * M colonnes Type`, accès `M[i, j]`, indices à partir de 0 ; parcours ligne/colonne, diagonales, voisins, remplissage aléatoire (`Aléa`) ou par règle, transformations (symétrie, réplication, segmentation).
3. **Enregistrements** : déclaration dans le TDNT, accès `E.champ`, tableau d'enregistrements, saisie et affichage, tri d'un tableau d'enregistrements selon un champ.
4. **Fichiers** :
   - Fichier de données (binaire) : `Nom_type = Fichier de Type_élément`, `Ouvrir("C:\Nom.dat", F, "rb"|"wb"|"ab")`, `Lire(F, e)`, `Ecrire(F, e)`, `Fin_fichier(F)`, `Fermer(F)`.
   - Fichier texte : `Fichier Texte`, `Ouvrir("C:\Nom.txt", F, "r"|"w"|"a")`, `Lire(F, ch)`, `Lire_ligne(F, ch)`, `Ecrire(F, ch)`, `Ecrire_nl(F, ch)`, `Fin_fichier`, `Fermer`.
   - Typique au bac : fichier texte → contrôle → fichier d'enregistrements ; création d'un fichier à partir d'une matrice ; recopie filtrée.
   - ⚠️ L'accès direct (`Pointer`, `Taille_fichier`) apparaît dans les sujets jusqu'en 2020 mais pas dans les conventions 2022 : ne pas l'utiliser.
5. **Récursivité** : fonction ou procédure récursive, condition d'arrêt, trace des appels (pile), récursivité sur entiers, chaînes et tableaux (recherche dichotomique, PGCD, puissance, conversion de base, Hanoï).
6. **Algorithmes de tri** : tri à bulles, tri par sélection, tri par insertion, tri Shell. ⚠️ Le tri rapide et le tri par fusion apparaissent dans les cours Taki ; aucun sujet 2023–2026 ne les demande.
7. **Algorithmes arithmétiques** : divisibilité, nombres premiers, PGCD/PPCM, facteurs premiers, conversions entre bases 2, 8, 10, 16 et base b quelconque (≤ 16), nombres particuliers (parfait, triangulaire, Keith, « fort »…), opérations sur les chiffres.
8. **Algorithmes d'approximation** : suites récurrentes (ordre de récurrence, terme U_n itératif ou récursif), limite d'un rapport, valeur approchée de π, e, ln 2, √a, point fixe (`Répéter … Jusqu'à Abs(x2 − x1) ≤ epsilon`), recherche d'une solution par balayage avec un pas, aire par les rectangles (gauche, droite, point milieu) et par les trapèzes.

## Épreuve pratique (pour mémoire)

Implémentation en **Python** des conventions (document Ministère « Implémentation en Python des conventions algorithmiques ») et interfaces graphiques avec **Qt Designer + PyQt5** ⚠️ (à confirmer). Elle n'est pas couverte par ce dépôt : les sujets générés sont ceux de l'écrit. Une implémentation Python peut être donnée en annexe du corrigé pour vérifier l'algorithme, jamais à la place de l'algorithme.
