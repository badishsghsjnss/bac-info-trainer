# Taki Academy — Algo — Les algorithmes de tri

> Texte extrait automatiquement des PDF Taki (usage personnel). Mise en page approximative : les formules et figures exactes sont dans le PDF.

> 2 PDF scannés ou manuscrits ne sont pas transcrits (à transcrire si besoin) :

> - Cours\tri_shell_algo.pdf
> - Magazines\magazine _tri_matrice_con_4SI-youssef_énoncé+.pdf

---

## [Cours] 1_introduction aux algorithmes de tri

```text
Algorithme de tri

                   Introduction

                   C’est quoi un algorithme de tri ?

C’est un algorithme qui permet d'organiser une
 collection d'objets selon un ordre déterminée

             (croissant ou décroissant)

Exemple ?

         Trier un tableau d’entiers

T  5  10  3                  20      4   10

          Ordre croissant

T  3  4   5                  10      10  20

          Ordre décroissant

T 20  10  10                 5       4   3

                 Trier un tableau de chaines
T ZYED RAJA ANIS NADIA IMEN
T ANIS IMEN NADIA RAJA ZYED

 Trier une chaine

CH"INFO"
CH"FINO"

   Trier une chaine

CH"460721"
CH"760421"

Comment ?

Tri stupide

             Tri rapide

                    Tri shell

                              Tri à bulles

            Tri par sélection

Tri par insertion
```

## [Cours] 2_principe et algorithme de tri à bulle

```text
Algorithme de tri

                      Tri à bulle

             Quel est le principe de la tri à bulle ?

1. Comparer tous paires successives d'éléments du
tableau et les permuter deux à deux s'ils ne sont pas
ordonnés.
2. Répéter l'étape précédente jusqu'à ne faire
aucune permutation

Comment ?

                    Trier à bulle

T 10             5  3            20   15

              0  1  2              3  4

T[0]>T[1]           Permutation

10 > 5 ?                                  Ordre croissant

                  Trier à bulle

T  5          10  3            20   15

   0          1   2              3  4

   T[1]>T[2]      Permutation

   10 > 3 ?                             Ordre croissant

                 Trier à bulle

T  5          3  10  20              15

   0          1  2              3    4

   T[2]>T[3]     PAS de permutation

   10 > 20 ?                             Ordre croissant

                 Trier à bulle

T  5          3  10           20   15

   0          1  2              3  4

   T[3]>T[4]     Permutation

   20 > 15 ?                           Ordre croissant

         Trier à bulle

T  5  3  10       15       20

   0  1  2              3  4

         Répéter

                               Ordre croissant

                 Trier à bulle

T  5          3  10           15   20

   0          1  2              3  4

   T[0]>T[1]     Permutation

   5>3 ?                               Ordre croissant

                 Trier à bulle

T  3          5  10  15              20

   0          1  2              3    4

   T[1]>T[2]     PAS de permutation

   5 > 10 ?                              Ordre croissant

                 Trier à bulle

T  3          5  10  15              20

   0          1  2              3    4

   T[2]>T[3]     PAS de permutation

   10 > 15 ?                             Ordre croissant

                 Trier à bulle

T  3          5  10  15              20

   0          1  2              3    4

   T[3]>T[4]     PAS de permutation

   15 > 20 ?                             Ordre croissant

         Trier à bulle

T  3  5  10       15       20

   0  1  2              3  4

         Répéter

                               Ordre croissant

         Trier à bulle

T  3  5  10          15    20

   0  1  2              3  4

         T est trié

                               Ordre croissant

Algorithme

Procédure tri_bulle (@ T:tab ; n:entier)  T 10 5  3 20 15
Début
                                          0  1    2  3  4
    permut Faux
    Pour i de 0 à n-2 faire

Algorithme

Procédure tri_bulle (@ T:tab ; n:entier)  T 10 5                      3 20 15
Début
                                          0                        1  2  3  4
    permut Faux
    Pour i de 0 à n-2 faire

        Si T[i]>T[i+1] alors

                                          Permuter T[i] et T[i+1]

      Permutation

                   AuxT[i]
                   T[i]T[i+1]
                   T[i+1]Aux

eau   huile   Aux

T[i]  T[i+1]

                                          Algorithme

Procédure tri_bulle (@ T:tab ; n:entier)

Début                                                  T5  3 10 15 20
Répéter

     permut Faux                                      0   1  2  3  4

     Pour i de 0 à n-2 faire

     Si T[i]>T[i+1] alors

     Aux T[i]

     T[i]T[i+1]              Permuter T[i] et T[i+1]

     T[i+1]  Aux

     permut Vrai

     Fin si

     Fin Pour

Fin

                                          Algorithme

Procédure tri_bulle (@ T:tab ; n:entier)  T3           5 10 15 20
Début
 Répéter                                            0  1  2  3  4

    permut Faux
    Pour i de 0 à n-2 faire

        Si T[i]>T[i+1] alors
           Aux T[i]
           T[i]T[i+1]
           T[i+1]  Aux
           permut Vrai

        Fin si
    Fin Pour
  Jusqu’à (permut=Faux)
Fin

Algorithme

Procédure tri_bulle (@ T:tab ; n:entier)          TDOL
Début
 Répéter                                   Objet        Type/Nature

    permut Faux                              i            Entier
    Pour i de 0 à n-2 faire                 Aux            Entier
                                          permut          booléen
        Si T[i]>T[i+1] alors
           Aux T[i]
           T[i]T[i+1]
           T[i+1]  Aux
           permut Vrai

        Fin si
    Fin Pour
  Jusqu’à (permut=Faux)
Fin
```

## [Cours] 3_principe et algorithme de tri par selection

```text
Tri par sélection

                     Algorithme

               Quel est le principe du tri par sélection ?

1. Sélectionner le plus petit (ou plus grand) élément
du tableau.
2. Le ranger dans sa position adéquate
3. Avancer d'un élément
4. Répéter les trois étapes précédentes jusqu’à ce
que le tableau soit trié

Exemple ?

      Trier par séléction

T  4  1  3                 2

   0  1  2                 3

                           Ordre croissant

      Trier par sélection

               AUX

T  4  1  3                 2

   0  1  2                 3

                           Ordre croissant

      Trier par sélection

               AUX

             4

T  1     3                 2

   0  1  2                   3

                             Ordre croissant

      Trier par sélection

               AUX

T  1  4  3                 2

   0  1  2                 3

                           Ordre croissant

      Trier par sélection

               AUX

             4

T  1  2  3

   0  1  2                 3

                           Ordre croissant

      Trier par sélection

               AUX

T  1  2  3                 4

   0  1  2                 3

                           Ordre croissant

                                             Algorithme

          T 15 17 10 25 7 77 3 45

                           0  1              2  3        4  5  6  7
Procédure tri_selection (@ t:tab; n:entier)

Début

Pour i de 0 à n-2 faire

pMini

Pour j de i+1 à n-1 faire

Si (t[j] < t[pMin]) alors                                         pMin
  alors PMin  j

fin si

Fin pour

                                                                  Ordre croissant

                                             Algorithme

          T 15 17 10 25 7 77 3 45

                           0  1              2  3        4  5  6  7
Procédure tri_selection (@ t:tab; n:entier)

Début

Pour i de 0 à n-2 faire

pMini

Pour j de i+1 à n-1 faire

Si (t[j] < t[pMin]) alors                                         pMin
  alors PMin  j

fin si

Fin pour

                                                                  Ordre croissant

                                             Algorithme

                  T 15 17 10 25 7                           77 3 45

                           0  1              2  3        4  5  6  7
Procedure tri_selection (@ t:tab; n:entier)

Début

Pour i de 0 à n-2 faire

pMini                                                               6

Pour j de i+1 à n-1 faire

Si (t[j] < t[pMin]) alors

alors PMin  j                                                    pMin             aux

fin si

Fin pour

Si (i≠pMin) alors

       aux t[i]

       t[i] t[pMin]

       t[pMin]aux

Fin si

                                                                  Ordre croissant

                                             Algorithme

                  T 3 17 10 25 7 77                               45

                           0  1              2  3        4  5  6  7
Procedure tri_selection (@ t:tab; n:entier)

Début

Pour i de 0 à n-2 faire

pMini                                                               6 15
Pour j de i+1 à n-1 faire

Si (t[j] < t[pMin]) alors                                         pMin             aux
  alors PMin  j

fin si

Fin pour

Si (i≠pMin) alors

       aux t[i]

       t[i] t[pMin]

       t[pMin]aux

Fin si

Fin pour                                                          Ordre croissant
Fin

                                             Algorithme

                  T 3 17 10 25 7                            77 15 45

                           0  1              2  3        4  5  6  7
Procedure tri_selection (@ t:tab; n:entier)

Début

Pour i de 0 à n-2 faire

pMini

Pour j de i+1 à n-1 faire

Si (t[j] < t[pMin]) alors

     alors PMin  j                                               pMin             aux

fin si

Fin pour

     Si (i≠pMin) alors

       aux t[i]

       t[i] t[pMin]

       t[pMin]aux

     Fin si

Fin pour                                                          Ordre croissant

Fin

                                             Algorithme

                  T3                         10 25 7        77 15 45

                           0  1              2  3        4  5  6  7
Procedure tri_selection (@ t:tab; n:entier)

Début

Pour i de 0 à n-2 faire

pMini                                                            4     17

Pour j de i+1 à n-1 faire

Si (t[j] < t[pMin]) alors

     alors PMin  j                                               pMin             aux

fin si

Fin pour

     Si (i≠pMin) alors

       aux t[i]

       t[i] t[pMin]

       t[pMin]aux

     Fin si

Fin pour                                                          Ordre croissant

Fin

                                             Algorithme

                  T 3 7 10 25 17                            77 15 45

                           0  1              2  3        4  5  6  7
Procedure tri_selection (@ t:tab; n:entier)

Début

Pour i de 0 à n-2 faire

pMini

Pour j de i+1 à n-1 faire

Si (t[j] < t[pMin]) alors

     alors PMin  j                                               pMin             aux

fin si

Fin pour

     Si (i≠pMin) alors

       aux t[i]

       t[i] t[pMin]

       t[pMin]aux

     Fin si

Fin pour                                                          Ordre croissant

Fin

                                             Algorithme

                  T 5 7 10                      20 25 30 45 50

                           0  1              2  3        4  5  6  7
Procedure tri_selection (@ t:tab; n:entier)

Début

Pour i de 0 à n-2 faire

pMini                                                      TDOL

Pour j de i+1 à n-1 faire

Si (t[j] < t[pMin]) alors                          Objet       Type/Nature

     alors PMin  j

fin si                                             i,aux,pMin,j entier

Fin pour

     Si (i≠pMin) alors

       aux t[i]

       t[i] t[pMin]

       t[pMin]aux

     Fin si

Fin pour                                                          Ordre croissant

Fin
```

## [Cours] 4_principe et algorithme de tri par insertion

```text
Tri par insertion

                     Algorithme

               Quel est le principe du tri par insertion ?

1. Prendre le deuxième élément du tableau et l’insérer
    à sa place parmi les éléments triés qui le précède

2. Prendre le troisième élément du tableau et l’insérer à
    sa place parmi les éléments triés qui le précède

3. Continuer de cette façon jusqu'à ce que le tableau
    soit entièrement trié

Exemple ?

      Trier par insertion

T  4  1  3                 2

   0  1  2                 3

                           Ordre croissant

      Trier par insertion

               AUX

T  4  1  3                 2

   0  1  2                   3

                             Ordre croissant

      Trier par insertion

              AUX

             3

T  1  4                    2

   0  1  2                   3

                             Ordre croissant

      Trier par insertion

              AUX

            2

T  1  3  4

   0  1  2                 3

                           Ordre croissant

                             Algorithme

            T5            7 20 25 30 10 50 45

                       0  1  2                3  4  5  6  7

Procédure tri_insertion (@ T:tab ; n:entier)              Aux j

Début
  Pour i de 1 à n-1 faire
   Aux  t[i]
   ji

  Fin Pour                                                Ordre croissant
Fin

      Algorithme

T 5 7 20 25 30                                             50 45

0  1  2                                       3  4      5  6  7

Procédure tri_insertion (@ T:tab ; n:entier)  Décalage          10 5423
                                                                Aux j
Début
  Pour i de 1 à n-1 faire                                     Ordre croissant
   Aux  t[i]
   ji
   Tant que t[j-1]> Aux et j>0 faire

          T[j]t[j-1]
           jj-1
   Fin Tant que
   T[j]Aux
  Fin Pour
Fin

                 Algorithme

T5            7 10                            20 25 30 45 50

           0  1  2                            3  4        5  6  7

Procédure tri_insertion (@ T:tab ; n:entier)              TDOL

Début                                            Objet       Type/Nature
  Pour i de 1 à n-1 faire
   Aux  t[i]                                    i,Aux,j        entier
   ji
   Tant que t[j-1]> Aux et j>0 faire                            Ordre croissant

          T[j]t[j-1]
           jj-1
   Fin Tant que
   T[j]Aux
  Fin Pour
Fin
```

## [Cours] 5_Python de tri à bulle

```text
1 Informatique

                                                                                                                      1

2  Algorithme                                Python

   Procédure tri_bulle (@ T:tab ; n:entier)
    Début
     Répéter

        permut Faux
        Pour i de 0 à n-2 faire

           Si T[i]>T[i+1] alors
                    Aux T[i]
                   T[i]T[i+1]
                   T[i+1]  Aux
                    permut Vrai

           Fin si
        Fin Pour
      Jusqu’à (permut=Faux)
   Fin

                                                     2
```

## [Cours] 6_Python de tri par sélection

```text
1 Informatique

                                                                                                                      1

2 Algorithme                                 Python

Procédure tri_selection (@ t:tab; n:entier)

Début

Pour i de 0 à n-2 faire

pMini

Pour j de i+1 à n-1 faire

Si (t[j] < t[pMin]) alors

PMin  j

fin si

Fin pour

Si (i≠pMin) alors

       aux t[i]

       t[i] t[pMin]

       t[pMin]aux

Fin si

Fin pour

Fin
                                                                                                            2
```

## [Cours] 7_Python de tri par insertion

```text
Tri par insertion

²                  Python

       Algorithme                             Python

Procédure tri_insertion (@ T:tab ; n:entier)
Début
  Pour i de 1 à n-1 faire

   Aux  t[i]
   ji
   Tant que t[j-1]> Aux et j>0 faire

          T[j]t[j-1]
           jj-1
   Fin Tant que
   T[j]Aux
  Fin Pour
Fin
```

## [Cours] tri_shell_principe

```text
Présentation et principe :
  • Le tri par insertion est efficace si la liste est presque triée.
  • Le tri par insertion est inefficace car il ne déplace les valeurs que d’une seule position.

Exemple :
  Tester pour pas=1 et pour pas=4

20  16  17                         90  15  50                                                    51  18  93

  • Le tri par shell est une amélioration de tri par insertion proposée par Donald Shell en 1959.
  • Le pas (gap) dans le tri par insertion est fixe et égal à 1 (il ne déplace les valeurs que d'une position par instruction ), alors que dans le tri shell le

     pas est variable.

Question : Mais qu’est-ce que le pas et comment le calculer ?
Réponse : Donald Shell a proposé la formule (suite) suivante pour calculer le pas :

            (avec N est la taille du tableau)

                                     U0 = 1
                                      Un+1 = 3*Un + 1

Exemple de calcul de pas (gap) :
Soit un tableau contenant 100 éléments.
Quelles sont les valeurs de pas selon la formule de Donald shell ?
Solution :
Pour calculer le pas d’un tableau de taille N=100 on procède comme suit :
Etape1 : déterminer la valeur maximale de pas

Etape2 : Les valeurs du pas pour trier le tableau sont :
```

## [Exercices] correction1

```text
Correction : le plus grand nombre

Algorithme GrandNombre                 TDNT
Début
                                        Nouveaux types
   Saisir(N)                            Tab=tableau de 5 entiers
   Remplir(T,N)
   Tri_bulle(T)                        TDOG
   Afficher(T,N)
Fin                                     Objet
                                        N
                                        T                         Type/Nature
                                        Saisir                    entier
                                        Remplir                   Tab
                                        Tri_bulle                 Procédure
                                        Afficher                  Procédure
                                                                  Procédure
                                                                  Procédure

Procédure Saisir (@N :entier)                      TDOL           Type/Nature
Début                                                             entier
                                                    Objet         chaine
   Répéter                                          i
         Ecrire ("Entrez le nombre ")               ch
         Lire(N)

   Jusqu’à (10000 ≤ N≤ 99999)
Fin

Procédure Remplir (@T:Tab,N :entier)
Début

   ch←convch(N)
   Pour i de 0 à 4 faire

      T[i]←valeur(ch[i])
   Fin pour
Fin

Procédure Tri_bulle (@ T:tab)  TDOL                               Type/Nature
Début                                                             entier
  Répéter                       Objet                             booléen
                                i,Aux
   permut← Faux                 permut
   Pour i de 0 à 3 faire

      Si T[i]<T[i+1] alors
        Aux ←T[i]
         T[i] ←T[i+1]
         T[i+1] ← Aux
         permut← Vrai

      Fin si
     Fin Pour
  Jusqu’à (permut=Faux)
Fin

Procédure Afficher (T :Tab,N :entier)                             TDOL         Type/Nature
Début                                                                          entier
                                                                   Objet       chaine
   ch←""                                                           i
   Pour i de 0 à 4 faire                                           ch

      ch ←ch+ convch(T[i])
   Fin pour
   Ecrire ("N= ",N," donc le plus grand nombre sera égal à ",ch)
Fin
```

## [Exercices] ex1-tri

```text
Exercice : le plus grand nombre

Ecrire un algorithme qui permet de saisir un entier
naturel N de cinq chiffres puis déterminer et afficher le
plus grand nombre qu’on pourra former, en utilisant la
méthode de tri à bulle

Exemple :

N =12957 donc le plus grand nombre sera égal à 97521.
```

## [Magazines] les algorithmes de tri

```text
Algorithmique
  et Programmation

4ème Sciences de l’informatique
Résumé : Les algorithmes de tri

                  TakiAcademy

Tri à Bulles

Procédure Tri_Bulles (@T: TAB , N : entier)  TDOL          Type / nature

DEBUT                                          Objet               Booléen
  Répéter                                                           Entier
    echange ← Faux                             echange
    Pour i de 0 a N-2 faire                      i, aux
      Si T[i]>T[i+1] Alors
         aux ←T[i]
         T[i] ← T[i+1]
         T[i+1] ← aux
          echange ← Vrai
       Fin Si
    Fin Pour
    N← N-1
   Jusqu’à (echange=Faux) ou (N=1)

FIN

Procédure Tri_Bulles (@T: TAB , N : entier)  TDOL          Type / nature

DEBUT                                          Objet                Entier
  Pour i de 0 à N-1 Faire
    Pour j de 0 à N-i-2 faire                    i,j, aux
      Si T[i]>T[i+1] Alors
         aux ←T[i]
         T[i] ← T[i+1]
         T[i+1] ← aux
       Fin Si
    Fin Pour
  Fin Pour

FIN

                                                                            1

Tri par sélection

Procédure Tri_Selection (@T: TAB , N : entier)

DEBUT

Pour i de 0 à N-2 faire

#on commence par chercher la position du minimum (pm)

pm ←i

Pour i de 0 à N-2 faire

Si T[i]<T[pm] Alors

   pm ←j                 TDOL
Fin Si

Fin Pour                 Objet                               Type / nature

                                                i,j,pm, aux  Entier

      Si (pm≠i) Alors
         aux ←T[i]
         T[i] ← T[pm]
         T[pm] ← aux

      Fin Si
  Fin Pour
FIN

Tri par insertion

Procédure Tri_Insertion (@T: TAB , N : entier)  TDOL         Type / nature

DEBUT                                             Objet               Entier
  Pour i de 0 à N-1 Faire
    V ← T[i]                                        i,j,V
     j←i
    Tant que (T[j-1]>V) et (j>0) faire
         T[j] ←T[j-1]
          j ← j-1
    Fin Tant que
    T[j] ←V
  Fin Pour

FIN

                                                                              2

Tri par shell

Procédure Tri_Shell (@T: TAB , N : entier)

DEBUT                     Calcul de pas maximal
   p←0
  Tant que (p<N) faire

     p← (3*p+1)

Fin tant que

Tant que (p≠0) faire
 p← p div 3
 Pour i de p à N-1 Faire
    V ← T[i]
     j←i

      Tant que (j>p-1) et (T[j-p]>v) faire  TDOL         Type / nature
         T[j] ←T[j-p]
          j ← j-p                             Objet               Entier

      Fin Tant que                              p,i,j,V

      T[j] ←V
   Fin Pour
 Fin Tant que
FIN

                          Le tri par insertion est un cas particulier du tri
                          shell où le pas (gap) = 1

                                                                              3
```

## [Magazines] les algorithmes de tri_4si

```text
Informatique

4ème Sciences de l’informatique

   Résumé : Les algorithmes de Tri
       Bulles / Sélection / insertion
                 TakiAcademy

                             Les algorithmes de Tri

L’opération de tri consiste à ordonner les valeurs d’une séquence d’éléments (chaine ou tableau , … )
dans un ordre prédéfini, c’est à dire croissant ou décroissant.

Il existe plusieurs méthodes de tri : par sélection, par insertion, à bulles, par fusion, shell, rapide, ….

Dans ce magazine, on va s’intéresser au tri par sélection, le tri par insertion et le tri à bulles qu’on va
appliquer sur un tableau de n entiers pour le trier de façon croissante.

I- Le tri par sélection

1-Principe :

Le principe du tri par sélection consiste à chercher le plus petit élément du tableau (ordre
croissant) pour le mettre dans la 1ère case, puis de repartir du second élément et d'aller
chercher le plus petit élément du tableau pour le mettre en second, etc..

2-Exemple :

Soit le tableau T suivant :

0            1               2  3  4                 5  6

5            3               1  7  6                 4  2

Etape1 :Min=5, Parcours du tableau de la 2ème case à la dernière case, on obtient Min=1 qui
se trouve dans la case 3, donc permuter le contenu de la case 1 et la case 3

0            1               2  3  4                 5  6

1            3               5  7  6                 4  2

Etape2 :Min=3, Parcours du tableau de la 3ème case à la dernière case, on obtient Min=2 qui
se trouve dans la case 7, donc permuter le contenu de la case 2 et la case 7

0            1               2  3  4                 5  6

1            2               5  7  6                 4  3

Etape3 :Min=5 Parcours du tableau de la 4ème case à la dernière case, on obtient Min=3 qui
se trouve dans la case 7, donc permuter le contenu de la case 3 et la case 7

0            1               2  3  4                 5  6

1            2               3  7  6                 4  5

Etape4 :Min=7 Parcours du tableau de la 5ème case à la dernière case, on obtient Min=4 qui
se trouve dans la case 6, donc permuter le contenu de la case 4 et la case 6

     0              1           2              3  4  5                          6

     1              2           3              4  6  7                          5

Etape5 :Min=6 Parcours du tableau de la 6ème case à la dernière case, on obtient Min=5 qui
se trouve dans la case 7, donc permuter le contenu de la case 5 et la case 7

     0              1           2              3  4  5                          6

     1              2           3              4  5  7                          6

Etape6 :Min=7 comparer avec la dernière case du tableau, on obtient Min=6 qui se trouve
dans la case 7, donc permuter le contenu de la case 6 et la case 7

     0              1           2              3  4  5                          6

     1              2           3              4  5  6                          7

             Fin du traitement : Notre tableau est trié dans l’ordre croissant

3-Algorithme :                                                       4-Implémentation python :
                                                                   def triselection(t,n):
Procédure Triselection (@ T :Tab ; n :entier)
Début                                                                 for i in range (0,n-1):
                                                                         ind=i
  Pour i de 0 à n-2 faire                                                for j in range (i+1,n):
                                                                            if (t[j]<t[ind]):
     ind i                                                                    ind=j
                                                                         if (ind != i):
     Pour j de i+1 à n-1 faire                                              aux=t[ind]
                                                                            t[ind]=t[i]
             Si (T[j]<T[ind]) alors                                         t[i]=aux

                       indj                      Type/Nature
                                                  entier
             FinSi

     FinPour

     Si (ind ≠ i) alors

             auxT[ind]

             T[ind]T[i]

             T[i]aux           TDOL

      FinSi                          Objets
FinPour                          i, ind, aux

Fin

II – Le Tri à Bulles

1-Principe :

Le principe du tri à bulles consiste à comparer deux à deux les éléments consécutifs d'un tableau et
d'effecteur une permutation si le contenu de la case i est supérieur au contenu de la case i+1. On
continue de trier jusqu'à ce qu'il n'y ait plus de permutations possibles

2-Exemple :

Soit le tableau T suivant :

0             1               2               3                    4  5          6

5             3               1               7                    6  4          2

Parcours 1 : Permuter 5 et 3, permuter 7 et 6, permuter 7 et 4, permuter 7 et 2

0             1               2               3                    4  5          6

3             1               5               6                    4  2          7

Parcours2 : Permuter 3 et 1, permuter 6 et 4, permuter 6 et 2

0             1               2               3                    4  5          6

1             3               5               4                    2  6          7

Parcours 3 : Permuter 5 et 4, permuter 5et 2

0             1               2               3                    4  5          6

1             3               4               2                    5  6          7

Parcours 4 : Permuter 4 et 2

0             1               2               3                    4  5          6

1             3               2               4                    5  6          7

Parcours5 :Permuter 3 et 2

0             1               2               3                    4  5          6

1             2               3               4                    5  6          7

Plus de permutations possibles
Fin du traitement : Notre tableau est trié dans l’ordre croissant

3-Algorithme :                              TDOL         Type/Nature
Procédure Tribulles (@ T :Tab ; n :entier)               booléen
Début                                            Objets  entier
                                             permut
 permutvrai                                 i , aux
 Tant que( permut=Vrai) faire

         permutFaux
         Pour i de 0 à n-2 faire

                   Si (T[i]>T[i+1]) alors
                             auxT[i+1]
                             T[i+1]T[i]
                             T[i]aux
                             permutvrai

                   FinSi
         FinPour
         nn-1
  Fin tant que
Fin

4-Implémentation python :
def tribulles(t,n):

  permut=True
  while (permut==True) :

     permut=False
     for i in range(0,n-1):

        if(t[i]>t[i+1]):
          aux=t[i+1]
          t[i+1]=t[i]
          t[i]=aux
          permut=True

      n=n-1

III-Le Tri par insertion

1-Principe :

Le tri par insertion insère chaque élément du tableau à la bonne place parmi les éléments déjà
triés. Ainsi, au moment où on considère un élément t[i], les éléments qui le précèdent sont
déjà triés, tandis que les éléments qui le suivent ne sont pas encore triés. Le principe consiste
à rechercher la case correspondante de t[i] dans le tableau t, de réaliser un décalage à droite,
des contenus des i-1 cases, puis insérer t[i] à sa bonne position. L’algorithme commence à
partir de la 2ème case

2-Exemple :

Soit le tableau T suivant :

0             1              2  3  4  5                                                 6

5             3              1  7  6  4                                                 2

Etape1 Recherche de la case correcte pour t[1]=3, insérer t[1] dans la 1ère position après avoir
décaler t[0]=5 à droite

0             1              2  3  4  5                                                 6

3             5              1  7  6  4                                                 2

Etape2 : Recherche de la case correcte pour t[2]=1, insérer t[2] dans la 1ère position après avoir
décaler t[1]=5 et t[0]=3 à droite

0             1              2  3  4  5                                                 6

1             3              5  7  6  4                                                 2

Etape3 : Recherche de la case correcte pour t[3]=7, pour l’instant t[3] est à sa bonne position

si on la compare avec les éléments précédents (1,3 et 5). Aucun décalage n’est réalisé

0             1              2  3  4  5                                                 6

1             3              5  7  6  4                                                 2

Etape4 : Recherche de la case correcte pour t[4]=6, insérer t[4] dans la 4ème position après
avoir décaler t[3]=7 à droite

0             1              2  3  4  5                                                 6

1             3              5  6  7  4                                                 2

Etape5 : Recherche de la case correcte pour t[5]=4, insérer t[5] dans la 3ème position après
avoir décaler t[4]=7, t[3]=6 et t[2]=5 à droite

0             1              2  3  4  5                                                 6

1             3              4  5  6  7                                                 2

Etape6 : Recherche de la case correcte pour t[6]=2, insérer t[6] dans la 2ème position après
avoir décaler t[5]=7, t[4]=6, t[3]=5, t[2]=4 et t[1]=3 à droite

On obtient le tableau ci-dessous

0  1                                 2  3        4            5       6

1  2                                 3  4        5            6       7

   Fin du traitement : Notre tableau est trié dans l’ordre croissant

3-Algorithme                                     TDOL            Type/Nature
                                                                 entier
Procédure Tri_insertion (@T : Tab , n : entier)       Objets
Début                                             i , j , V

    Pour i de 1 à n-1 faire
         V  T[i]
         ji

         Tant que (j>0) et (T[j-1]>V) Faire
               T[j] T[j-1]
                j j-1

         Fin tant que
         T[j] V
     Fin pour
Fin

4-Implémentation python :
def tri_insertion(t,n):

   for i in range (1,n):
      V=t[i]
      j=i
      while (j>0) and (t[j-1] > V):
          t[j]=t[j-1]
          j=j-1

   t[j] =V
```
