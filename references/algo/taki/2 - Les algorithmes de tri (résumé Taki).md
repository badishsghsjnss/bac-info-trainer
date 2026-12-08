# Les algorithmes de tri — résumé Taki
> Source : 2 - Les algorithmes de tri - Résumé Les algorithmes de tri.pdf (Taki Academy)

*Page de garde : « Magazines — Algorithmique et Programmation — 4ème Sciences de l'informatique — Résumé : Les algorithmes de tri — TakiAcademy ». Auteur indiqué en haut de la page 1 : Anis ELBAHI (Informatique). La page 5 est la couverture arrière (liste des locaux), sans contenu de cours.*

> **Rappel**
> Un algorithme de tri est une suite logique d'instructions permettant d'**ordonner** (ranger) une séquence d'éléments de façon croissante ou décroissante.

## Tri à Bulles

### Version 1 :

```text
Procédure Tri_Bulles (@T: TAB , N : entier)
DEBUT
   Répéter
      echange ← Faux
      Pour i de 0 a N-2 faire
         Si T[i]>T[i+1] Alors
            aux ←T[i]
            T[i] ← T[i+1]
            T[i+1] ← aux
            echange ← Vrai
         Fin Si
      Fin Pour
      N← N-1
   Jusqu'à (echange=Faux) ou (N=1)
FIN
```

TDOL

| Objet | Type / nature |
|---|---|
| echange | Booléen |
| i, aux | Entier |

### Version 2 :

```text
Procédure Tri_Bulles (@T: TAB , N : entier)
DEBUT
   Pour i de 0 à N-1 Faire
      Pour j de 0 à N-i-2 faire
         Si T[i]>T[i+1] Alors
            aux ←T[i]
            T[i] ← T[i+1]
            T[i+1] ← aux
         Fin Si
      Fin Pour
   Fin Pour
FIN
```

(coquille ? la boucle interne utilise `j`, mais la comparaison et l'échange portent sur `T[i]` et `T[i+1]` ; on attend `T[j]` et `T[j+1]`)

TDOL

| Objet | Type / nature |
|---|---|
| i,j, aux | Entier |

## Tri par sélection

```text
Procédure Tri_Selection (@T: TAB , N : entier)
DEBUT
   Pour i de 0 à N-2 faire
      #on commence par chercher la position du minimum (pm)
      pm ←i
      Pour i de 0 à N-2 faire
         Si T[i]<T[pm] Alors
            pm ←j
         Fin Si
      Fin Pour

      Si (pm≠i) Alors
         aux ←T[i]
         T[i] ← T[pm]
         T[pm] ← aux
      Fin Si
   Fin Pour
FIN
```

(coquille ? la boucle interne est écrite « Pour i de 0 à N-2 » avec le test `T[i]<T[pm]`, alors qu'elle affecte `pm ←j` ; on attend « Pour j de i+1 à N-1 » et `T[j]<T[pm]`)

TDOL

| Objet | Type / nature |
|---|---|
| i,j,pm, aux | Entier |

## Tri par insertion

```text
Procédure Tri_Insertion (@T: TAB , N : entier)
DEBUT
   Pour i de 0 à N-1 Faire
      V ← T[i]
      j←i
      Tant que (T[j-1]>V) et (j>0) faire
         T[j] ←T[j-1]
         j ← j-1
      Fin Tant que
      T[j] ←V
   Fin Pour
FIN
```

TDOL

| Objet | Type / nature |
|---|---|
| i,j,V | Entier |

## Tri par shell

```text
Procédure Tri_Shell (@T: TAB , N : entier)
DEBUT
   p←0
   Tant que (p<N) faire          ← Calcul de pas maximal
      p← (3*p+1)
   Fin tant que

   Tant que (p≠0) faire
      p← p div 3
      Pour i de p à N-1 Faire
         V ← T[i]
         j←i

         Tant que (j>p-1) et (T[j-p]>v) faire
            T[j] ←T[j-p]
            j ← j-p
         Fin Tant que

         T[j] ←V
      Fin Pour
   Fin Tant que
FIN
```

TDOL

| Objet | Type / nature |
|---|---|
| p,i,j,V | Entier |

> **Remarque**
> Le tri par insertion est un cas particulier du tri shell où le pas (gap) = 1
