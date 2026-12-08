# Taki Academy — Maths — Limites et continuité

> Texte extrait automatiquement des PDF Taki (usage personnel). Mise en page approximative : les formules et figures exactes sont dans le PDF.

> 6 PDF scannés ou manuscrits ne sont pas transcrits (à transcrire si besoin) :

> - Cours\1 - introduction.pdf
> - Exercices\67c6eecf9b98a_Exercice N°3 ( Lecture graphique ).pdf
> - Exercices\Exercice N°1 ( Lecture graphique ).pdf
> - Exercices\Exercice N°1 calcul limite ( Forme indéterminée ).pdf
> - Exercices\Exercice N°2 ( Lecture graphique ).pdf
> - Exercices\Exercice N°4 ( Lecture graphique ).pdf

---

## [Cours] 10 - Opérations sur les limites

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                                        Opérations sur les limites

  Les opérations sur les limites qui vont suivre sont valables dans les cas suivants :
                    x → a, a  ; x → a− ; x → a+ ; x → − ; x → +

Théorème :

                        Opérations sur les limites

Théorème :
     lim f =  lim f =

lim f = + ou lim f = −  lim f = +

lim f =           lim f =

 f est positive

lim f = +        lim f = +

 f est positive
```

## [Cours] 11 - Continuité en un réel

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                       Continuité en un réel

Théorème :

Soit f une fonction définie sur un intervalle ouvert I et a  I

f est continue en a    lim f = f (a)
                         a

                                                                    x +1
                                                        f (x) =  2        si x   \ −1,1
Exemple : Soit f la fonction définie sur  \ 1 par :               x −1
                                                       

                                                         f  ( −1)  =  1
                                                       

Question : Montrer que f est continue en 4

Réponse : On a :     f (4) = 4+1 = 1

                             16 −1 3

                  lim f ( x) = lim 2 x +1 = 4 +1 = 1 = f (4)
                  x→4  x→4 x −1 16 −1 3

                             Continuité en un réel

Donc f est continue en 4

Question : f est-elle continue en -1?

Réponse : On a : f (−1) = 1

lim f ( x) = lim 2 x +1 = lim x +1 = lim 1 = − 1  f (−1)
x→−1                         x→−1 x −1 x→−1 ( x −1) ( x +1) x→−1 x −1 2

Donc f n’est pas continue en -1
```

## [Cours] 12 - Continuité à gauche - Continuité à droite (vf)

```text
Mathématiques

  Limites et continuité

            Classe : Bac

            Continuité à gauche – continuité à droite

Théorème :

Soit f une fonction définie sur un intervalle ouvert I et a  I

f est continue à gauche en a         lim− f = f (a)
f est continue à droite en a             a

                                     lim+ f = f (a)
                                      a

Exemple : La courbe ci-contre est celle d’une fonction f définie sur

Question : f est-elle continue à gauche en 1 ? à droite en 1 ?

Réponse : lim− f ( x) = 2  f (1)    f n’est pas continue à gauche en 1
                          x→1        f est continue à droite en 1
            lim+ f ( x) = 3 = f (1)
                           x→1

            Continuité à gauche – continuité à droite

Question : f est-elle continue en 1 ?

Réponse : f n’est pas continue à gauche en 1 donc f n’est pas continue en 1

Théorème :

Soit f une fonction définie sur un intervalle ouvert I et a  I

f est continue en a  f est continue à gauche et à droite en a

Exemple : Soit f la fonction définie sur                        x2 +3  si x  1
                                                                       si x  1

                                          \ 2 par : f ( x) =  x + 3

                                                                
                                                                2− x

Question : Etudier la continuité de f à gauche et droite en 1

                  Continuité à gauche – continuité à droite

Réponse : On a :  lim− f ( x) = lim− x2 + 3 = 4 = f (1) donc f est continue à gauche en 1
                  x→1  x→1

                  lim+ f ( x) = lim+ x + 3 = 4 = f (1) donc f est continue à droite en 1
                  x→1  x→1 2 − x

Question : f est-elle continue en 1 ?

Réponse : On a : lim− f ( x) = lim+ f ( x) = f (1) donc f est continue en 1
                  x→1  x→1

                         Continuité à gauche – continuité à droite

Théorème :

 Si f et g sont deux fonctions continues en a, alors :

     f + g, f  g,  f (  ), f et f n (n  * ) sont continues en a

     Si de plus g (a)  0 alors 1 et n 1 sont continues en a

                                        gg

     Si de plus g (a)  0 alors f est continues en a

                                        g

      Si de plus f est positive en a, alors f est continue en a
```

## [Cours] 13 - Prolongement par continuité (vf)

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                                Prolongement par continuité

Théorème :

Soit f une fonction définie sur un intervalle ouvert I \ a

Si lim f = (  ), alors f est prolongeable par continuité en a et la fonction g
       a

             f ( x) si x  I \ a
définie sur I par : g ( x) =         est continue en a et est appelée
            g (a) =

prolongement par continuité en a de la fonction f

Exemple : Soit f la fonction définie sur \ −1 par : f ( x) = x2 −1

                                                                                x +1

Question : f est-elle prolongeable par continuité en -1 ?

                         Prolongement par continuité

Réponse : On a :  lim f ( x) = lim x2 −1 = lim ( x +1)( x −1) = lim x −1 = −2 
                  x→−1       x→−1 x +1 x→−1 ( x +1)   x→−1

Donc f est prolongeable par continuité en -1 et son prolongement est la fonction g définie par :

 x2 −1           si x  −1

g(x) =  x+1

  g  (  −1)      =  −2

```

## [Cours] 14 - Continuité sur un intervalle (vf)

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                                   Continuité sur un intervalle

Théorème :

       Une fonction est continue sur un intervalle ouvert I si elle est continue en tout réel de I

     Une fonction f est continue sur un intervalle a,b si elle est continue sur a,b , à droite

       en a et à gauche en b. De façon analogue, on définit la continuité de f sur les intervalles

    a,b , a,b, a, + et −,b

       Toute fonction polynôme est continue en tout réel
       Toute fonction rationnelle est continue en tout réel de son domaine de définition

               Continuité sur un intervalle

Les fonctions x cos x et x sin x sont continues sur

La fonction x  tan x est continue en tout point de              
La fonction x  cot x est continue en tout point de  \  + k , k  
                                                    2            

                                                    \  + k , k  

Si f et g sont deux fonctions continues sur I, alors

f + g, f  g,  f (  ), f et f n (n  * ) sont continues sur I

                        Continuité sur un intervalle

       g est continue sur I  alors 1 et 1 sont continues sur I
Si                                   g gn

     g ( x)  0, x  I

       f est continue sur I

Si g est continue sur I alors f est continue sur I
                                             g

     g ( x)  0, x  I

    f est continue sur I

Si                           alors f est continue sur I

    f ( x)  0, x  I

                Continuité sur un intervalle

                                                     2x − 4 si x  2
                                                    
Exemple 1 : Soit f la fonction définie sur  par : f ( x) =  2x −1
Question : Etudier la continuité de f en 2          2              si x  2
                                                    x +4

Réponse :  lim− f ( x) = lim− 2 2x −1 = 3  f (2)
           x→2  x→2 x + 4 8

                f n’est pas continue à gauche en 2

           lim+ f ( x) = lim+ 2x − 4 = 0 = f (2)
           x→2  x→2

                f est continue à droite en 2

Ainsi f n’est pas continue en 2

                          Continuité sur un intervalle

Question : Etudier la continuité de f sur chacun des intervalles 2, + et −, 2

Réponse :  La fonction x 2x − 4 est continue et positive sur 2, +

           La fonction x 2x − 4 est continue sur 2, +

           La fonction x  2x −1 est une fonction rationnelle définie sur  donc continue
                          x2 + 4

           sur en particulier sur −, 2

Ainsi f est continue sur chacun des intervalles 2, + et −, 2

           Continuité sur un intervalle

Question : Etudier la continuité de f sur son domaine de définition

Réponse :  f est continue sur −, 2 et 2, +

           f n’est pas continue en 2

Ainsi f est continue sur −, 2 et 2, +
```

## [Cours] 15 - Fonction composée - Définition

```text
Mathématiques

  Limites et continuité

            Classe : Bac

           x          Fonction composée                  v(u(x)) = u(x)

(Résultat du devoir)        u(x)                                         2
                      (note brute sur 40)
                                                        (note finale sur 20)

La composée de deux fonctions c’est l’enchaînement de deux relations pour passer

 directement de la première donnée (le devoir) au résultat final (note sur 20 du devoir).

Définition :

Soit u et v deux fonctions définies respectivement sur les ensembles Du et Dv

On appelle fonction composée des fonctions u et v la fonction notée v u

(se lit v rond u) et définie par v u ( x) = v (u ( x))

                                         Fonction composée

Exemple : Soit u et v les fonctions définies par u ( x) = x +1 et v ( x) = x

                                                                     x −1

                   v u(x) = v(u(x)) = u(x) = x +1

                                                                    x −1

                  u v(x) = u(v(x)) = v(x)+1 = x +1

                                        v(x)−1 x −1

       En général v u  u v
```

## [Cours] 16 - Fonction composée - Domaine de définition

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                       Fonction composée – Domaine de définition

 Définition :
   Soit u et v deux fonctions définies respectivement sur les ensembles Du et Dv

     L’ensemble de définition de la fonction v u est D = x  Du tel que u ( x)  Dv

                            v u(x) = v(u(x))

Exemple : Soit u et v les fonctions définies par u ( x) = x +1 et v ( x) = x

                                                                     x −1
Question : Déterminer Dv u l’ensemble de définition de v u

Fonction composée – Domaine de définition

Réponse : Dv u = x  Du , u ( x)  Dv

          x +1 
= x  1,   0
          x −1 

= −, −1 1, +

Du v = ?

                Fonction composée – Domaine de définition

Du v = x  Dv , v ( x)  Du 

   = x  0, v ( x)  1

  = x  0, x  1

    = x  0, x  1
    = 0, + \ 1
```

## [Cours] 17 - Limite d'une fonction composée

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                Limite d’une fonction composée

                          lim v u ( x) = ?

                                       x→a

Théorème :

Soit u et v deux fonctions. Soit a, b et c finis ou infinis

lim u ( x) = b                                                   v u(x) = v(u(x))

Si x→a          alors lim v u ( x) = c
lim v ( x) = c x→a
x→b

Application : Calculer les limites suivantes : lim  sin ( x −1)  et lim  1− cos ( x2 )

                         x→1                        x −1         x→0     x  2

lim x −1 = 0        lim  sin ( x −1)                         =1

x→1                 x→1  x −1

lim sin x = 1
x→0 x

                      Limite d’une fonction composée

lim x2 = 0                    lim  1− cos ( x2 )
                                             2 =0
x→0

lim 1− cos ( x) = 0           x→0  x

x→0              x

Application 2 :

Dans la figure ci-dessous est représentée une fonction f définie sur

                 2   x−4
Déterminer lim f  , lim f   et lim f (sin x − 2)
x→+  x  x→4  x  x→0

lim 2 = 0                            2
x→+ x                        lim f   = 2
                              x→+  x 
lim f ( x) = 2

x→0

Limite d’une fonction composée

lim x − 4 = 0              x−4
x→4 x               lim f   = 2
                    x→4  x 
lim f ( x) = 2
                     lim f (sin x − 2) = −5
x→0
                        x→0
lim sin x − 2 = −2

x→0

lim f ( x) = −5

x→−2
```

## [Cours] 18 - Fonction composée - Continuité

```text
Mathématiques

  Limites et continuité

            Classe : Bac

    Continuité d’une fonction composée

Théorème :

  Soit u une fonction définie sur un intervalle ouvert I contenant un réel a et v une fonction

  définie sur un intervalle ouvert J contenant le réel u (a)

    u est continue en a

Si  v est continue en u (a)  alors v u est continue en a

    u est continue sur I

Si v est continue sur J                       alors v u est continue sur I

    u ( I )  J (c.à.d. x  I, u ( x)  J )

                              Continuité d’une fonction composée
                                                                 x +1

Exemple : Soit f la fonction définie par f ( x) = cos  

                                                                 x −1

Question : Etudier la continuité de f sur 1, +

Réponse :  La fonction u : x  x +1 est continue en tout point de \ 1 en particulier sur 1, +

                              x −1

           La fonction v : x cos x est continue sur

              x  1, + , x +1         c.à.d. u (1, +) 

                                     x −1

Alors f est continue sur 1, +
```

## [Cours] 19 - Limites et ordre 1

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                                   Limites et ordre

  Les opérations sur les limites qui vont suivre sont valables dans les cas suivants :
                    x → a, a  ; x → a− ; x → a+ ; x → − ; x → +

Théorème :

Soit f et g deux fonctions définies sur un intervalle I sauf peut être en a  I

    f ( x)  g ( x), x  I \ a

Si lim f ( x) =                    alors  
              x→a

    lim g ( x) = 

    x→a

Si  h ( x)  f ( x)  g ( x), x  I \ a  alors lim f ( x) =

    lim h ( x) = lim g ( x) =               x→a

    x→a  x→a

                               Limites et ordre

Si x  I \ a, f ( x) −  g ( x) alors lim f ( x) =
lim g ( x) = 0                            x→a

x→a

Application : Soit f la fonction définie sur par f ( x) = x2 +1 − x

Question : Montrer que pour tout x  +* , 0  f ( x)  1

                                                                        2x

( ) Réponse : x  +* , f ( x) = x2 +1 − x =                                x2 +1 + x = x2 +1− x2 =     1
                               x2 +1 − x                                   x2 +1 + x x2 +1 + x      x2 +1 + x

or 0  x2  x2 +1  x2  x2 +1  x  x2 +1                                    0  x  x2 +1  0  2x  x2 +1 + x

                                                    Limites et ordre

Ainsi x  +* , 0  f ( x)  1

                                  2x

Question : Déduire lim f ( x)
                                              x→+

Réponse :  x  +* , 0  f ( x)  1                 lim f ( x) = 0

                                     2x             x→+

           lim 1 = 0
           x→+ 2x
```

## [Cours] 2 - Limite à gauche - Limite à droite (vf)

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                 Limite à gauche – Limite à droite – Limite en un réel

lim− f ( x) = 1                                lim+ f ( x) = 2

x→2                                            x→2

                 f admet-elle une limite en 2

            Limite à gauche – Limite à droite – Limite en un réel

Théorème :

Soit f une fonction définie sur un intervalle ouvert I et soit a  I

 f admet une limite en a                       lim− f = lim+ f =  ( peut être fini ou infini )

Et on a, dans ce cas : lim f =                 a  a

                                            a

Si lim− f  lim+ f , alors f n’admet pas de limite en a
a           a

Application : Soit f la fonction définie sur                          12        si x  2
                                                                      − x + 3   si x  2

                                                     par : f ( x) =  2

                                                                      x − 2 −1
                                                                  

Question : Déterminer graphiquement puis par le calcul lim+ f ( x) et lim− f ( x)
                                                                  x→2            x→2

                 Limite à gauche – Limite à droite – Limite en un réel

Réponse :

 Graphiquement :

     lim− f ( x) = 1

           x→2

     lim+ f ( x) = −1

           x→2

Par le calcul :

lim− f ( x) = lim− − 1 x2 + 3 = − 1  22 + 3 = 1
x→2              x→2 2  2

lim+ f ( x) = lim+ x − 2 −1 = 2 − 2 −1 = −1
x→2              x→2

Limite à gauche – Limite à droite – Limite en un réel

Question : f admet-elle une limite en 2 ?

Réponse : On a : lim− f ( x)  lim+ f ( x)
x→2  x→2

Donc f n’admet pas de limite en 2
```

## [Cours] 20 - Limites et ordre 2

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                                               Limites et ordre

  Les opérations sur les limites qui vont suivre sont valables dans les cas suivants :
                    x → a, a  ; x → a− ; x → a+ ; x → − ; x → +

Théorème :

  Soit f et g deux fonctions définies sur un intervalle I sauf peut être en a  I

f Si ( x)  g ( x), x  I \ a alors lim f ( x) = −
lim g ( x) = −  x→a

x→a

g Si ( x)  f ( x), x  I \ a alors lim f ( x) = +
lim g ( x) = +  x→a

x→a

                                                      Limites et ordre

                                                                     1     21
Application : Soit f la fonction définie sur par f ( x) = 2 + cos   + x*

                                                                     x     x

Question : Montrer que pour tout x  +* , f ( x)  2 1

                                                                  x

           *                   21                      1           21  1
Réponse : x  + , cos   + x  0                          2 + cos   + x  2
                               x                       x           x   x

Ainsi x  +* , f ( x)  2 1

                            x

Question : En déduire lim+ f ( x)
                                                 x→0

Réponse :  x  +* , f ( x)  2 1                        lim+ f ( x) = +

                                x                        x→0
                 1
           lim+ 2 = +
           x→0 x
```

## [Cours] 22 - Branches infinies - Asymptote horizontale

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                  Asymptote horizontale

Théorème :

Soit f une fonction et C f sa courbe représentative dans un repère orthogonal (O, i , j )

lim f ( x) = a   C f admet une asymptote horizontale d’équation y = a au voisinage de 

x→

      Asymptote horizontale

Application : Soit f la fonction définie sur 0, + par f ( x) = x

                                                                               x +1

Question : Calculer lim f ( x) et interpréter le résultat graphiquement
                                              x→+

Réponse : On a : lim f ( x) = lim x = lim x = lim 1  1 = 0
x→+  x→+ x + 1 x→+  1  x→+ x                                                       1
      x1+                                                                          1+
       x                                                                               x

Donc la droite d’équation y = 0 est une asymptote à la courbe de f au voisinage de +
```

## [Cours] 23 - Branches infinies - Asymptote verticale

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                 Asymptote verticale

Théorème :

Soit f une fonction et C f sa courbe représentative dans un repère orthogonal (O, i , j )

lim f ( x) =    C f admet une asymptote verticale d’équation x = a

x→a

     ou

lim− f ( x) = 

x→a

     ou

lim+ f ( x) = 

x→a

Asymptote verticale

                                            Asymptote verticale

Application : Soit f la fonction définie sur 1, + \ 2 par f ( x) = x −1

                                                                                      x−2

Question : Calculer lim f ( x) et interpréter le résultat graphiquement
                                               x→2

                     li  m      f  (x)  =  lim+    x −1 = +
                              +                    x−2
                                                   x −1 = −
                   x→2                     x→2    x−2
Réponse :  On a :
                   

                    lim x→2− f ( x) = lim x→2−

Donc la droite d’équation x = 2 est une asymptote verticale à la courbe de f
```

## [Cours] 24 - Branches infinies - Branche parabolique de direction celle de l'axe des abscisses

```text
Mathématiques

  Limites et continuité

            Classe : Bac

Branche parabolique de direction celle de l’axe des abscisses

Théorème :

Soit f une fonction et C f sa courbe représentative dans un repère orthogonal (O, i , j )

lim f ( x) =   C f admet une branche parabolique de direction celle de l’axe des
                abscisses au voisinage de 
x→

lim f ( x) = 0

x→ x

Branche parabolique de direction celle de l’axe des abscisses

Branche parabolique de direction celle de l’axe des abscisses

Application : Soit f la fonction définie sur 0, + par f ( x) = x + 1

                                                                                      x

Question : Déterminer le type de branche infinie à la courbe de f au voisinage de +

                  lim f ( x) = lim x + 1 = +
                  x→+    x→+  x
Réponse : On a :
                  lim f ( x) = lim x + 2 1 = lim  11
                  x→+ x  x→+ x x x→+              + 2 =0

                                                   xx

Donc la courbe de f admet une branche parabolique de direction celle de l’axe des

abscisses au voisinage de +

Branche parabolique de direction celle de l’axe des abscisses
```

## [Cours] 25 - Branches infinies - Branche parabolique de direction celle de l'axe des ordonnées

```text
Mathématiques

  Limites et continuité

            Classe : Bac

Branche parabolique de direction celle de l’axe des ordonnées

Théorème :

Soit f une fonction et C f sa courbe représentative dans un repère orthogonal (O, i , j )

lim f ( x) =   C f admet une branche parabolique de direction celle de l’axe des
                ordonnées au voisinage de 
x→

lim f ( x) = 

x→ x

Branche parabolique de direction celle de l’axe des ordonnées

        Branche parabolique de direction celle de l’axe des ordonnées

Application : Soit f la fonction définie sur par f ( x) = x4 +1

Question : Déterminer le type de branche infinie à la courbe de f au voisinage de +

Réponse : On a :

lim f ( x) = lim x4 +1 = +
x→+         x→+

      f (x)         x4 +1         x2 x2 + 2 1         x x2 + 2 1                      21
lim          = lim         = lim            x  = lim            x   = lim x + 2 = +

x→+ x       x→+ x        x→+   x            x→+              x  x→+                    x

Donc la courbe de f admet une branche parabolique de direction celle de l’axe ordonnées au

voisinage de +

Branche parabolique de direction celle de l’axe des ordonnées
```

## [Cours] 26 - Branches infinies - Asymptote oblique (équation donnée)

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                           Asymptote oblique

Soit f une fonction définie sur un ensemble I de  et soit C f sa courbe représentative dans

un repère orthogonal (O, i , j )

1er cas : équation donnée

Question : Montrer que la droite  : y = ax + b est une asymptote à C f au voisinage de 

Réponse : Il suffit de montrer que lim f ( x) − (ax + b) = 0
                                                                            x→

Théorème :

lim f ( x) − (ax + b) = 0  C f admet une asymptote oblique d’équation y = ax + b au voisinage de 

x→

Asymptote oblique

Asymptote oblique

      Asymptote oblique

Application : Soit f la fonction définie sur  \ 1 par f ( x) = 2x − 3 + 3

                                                                             x −1

Question : Montrer que la droite  : y = 2x − 3 est une asymptote à C f au voisinage de +

Réponse : On a : lim f ( x) − (2x − 3) = lim 3 = 0
x→+  x→+ x −1

Donc la droite  : y = 2x − 3 est une asymptote à C f au voisinage de +

Asymptote oblique
```

## [Cours] 27 - Branches infinies - Asymptote oblique (équation non donée)

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                                Asymptote oblique

Soit f une fonction définie sur un ensemble I de  et soit C f sa courbe représentative dans

un repère orthogonal (O, i , j )

2ème cas : équation non donnée

Question : Montrer que C f admet une asymptote oblique au voisinage de  que l’on précisera

Théorème :

lim f ( x) =        C f admet une asymptote oblique d’équation y = ax + b au voisinage de 

x→

lim f ( x) = a  *

x→ x

lim f ( x) − ax = b

x→

                             Asymptote oblique

Application : Soit f la fonction définie sur par f ( x) = x2 +1

Question : Montrer que C f admet une asymptote oblique au voisinage de − que l’on précisera

Réponse : On a :

lim f ( x) = lim x2 +1 = +
x→−    x→−

lim f ( x) = lim     x2 +1 x   1+ 2 1        −x 1+ 2 1                  1
                                  x = lim                x = lim −  1+ 2 = −1
x→− x               x  = lim  x       x→−     x        x→−
        x→−            x→−                                            x

lim f (x) + x = lim  x2 +1 + x = lim x2 +1− x2 = lim        1 =0
x→−    x→−                       x→− x2 + 1 − x x→−  x2 +1 − x

                                         Asymptote oblique

Donc la droite  : y = −x est une asymptote à C f au voisinage de −
```

## [Cours] 29 - Image d'un intervalle par une fonction continue

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                     Image d’un intervalle par une fonction continue

Image d’un intervalle par une fonction

Définition :

  Soit f une fonction définie sur un intervalle I de

    L’image de I par f est l’ensemble f ( I ) =  f ( x), x  I

 Exemple : La courbe ci-contre est celle d’une fonction f

 définie sur

    f (−2,3) = 0,3
    f (0,3) = 1,3−1

                     Image d’un intervalle par une fonction continue

Image d’un intervalle par une fonction continue

Théorème :

      L’image d’un intervalle par une fonction continue est un intervalle

    L’image d’un intervalle fermé borné a,b par une
    fonction continue f est un intervalle fermé borné m, M 

      où m et M sont respectivement le minimum

    et le maximum de f sur a,b

                   Image d’un intervalle par une fonction continue

Exemple : La courbe ci-contre est celle d’une fonction f

définie sur

    f (−2,1) = −1, 2
    f (−,0) = −, 2
```

## [Cours] 3 - Calcul de limite - Formes indéterminées (vf)

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                            Calcul de limite - Formes indéterminées

+ −  ou bien − +                                     
                                                          x2 + 4
 Exemple : lim x2 − x +1
                                               Exemple : lim 2
                          x→+                               x→+ x −1

                                     Formes               0
                                indéterminées             0 x2 − x − 2

         0         x2 −1                     Exemple : lim
                                                             x→2 x − 4
Exemple : lim 1
             x→+ x
```

## [Cours] 30 - Théorème des valeurs intermédiaires

```text
Mathématiques

  Limites et continuité

            Classe : Bac

          Théorème des valeurs intermédiaires (T.V.I.)

       L’équation f ( x) = k admet-elle des solutions dans a,b
Sous quelles conditions l’équation f ( x) = k admet-elle des solutions dans a,b

            Théorème des valeurs intermédiaires (T.V.I.)

Théorème :

  Soit f une fonction continue sur un intervalle a, b

Alors pour tout réel k compris entre f (a) et f (b) ,

l’équation f ( x) = k admet au moins une solution dans l’intervalle a,b
  Si de plus f est strictement monotone sur a,b,

alors l’équation f ( x) = k admet une unique solution dans a,b

              Théorème des valeurs intermédiaires (T.V.I.)

Corollaire :

 Si f une fonction continue sur un intervalle a,b et f (a)  f (b)  0 ,
alors il existe au moins un réel c  a,b tel que f (c) = 0
 Si de plus f est strictement monotone sur a,b,
alors il existe un unique un réel c  a,b tel que f (c) = 0

                      Théorème des valeurs intermédiaires (T.V.I.)
Corollaire 2 :

 Si f une fonction continue sur un intervalle et ne s’annule en aucun réel de cet intervalle,
 alors elle garde un signe constant sur cet intervalle

Théorème des valeurs intermédiaires (T.V.I)

Application : Soit f la fonction définie sur par f ( x) = 9x3 − x

Question : Montrer que l’équation f ( x) = 0 admet au moins une solution dans − 12 , 2  1 

Réponse : On a :

f est continue sur − 12 , 2  1 

 1 9 1 5
f − =− + =− 
 2 8 2 8                             1 1
              f −  f   0
1 9 1 5                              2 2
f  = − =
 2  8 2 8 

donc l’équation f ( x) = 0 admet au moins une solution dans − 12 , 2  1 
```

## [Cours] 31 - Bijection

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                                    Bijection

Définition :

Soit f une fonction définie sur un intervalle I de

f est une bijection de I sur J      y  J , il existe un unique x  I tel que f ( x) = y

                                I                   J

                                x1                  f ( x1 )

                                x2                  f ( x2 )

                                x3                  f ( x3 )

              f est une bijection de I sur J = f ( I )

                                                Bijection
Théorème :

 Soit f une fonction définie sur un intervalle I de

   Si f est une fonction strictement monotone sur I, alors f réalise une bijection de I sur f ( I )

Exemple : Soit f : →
                           x x3 − 2x2 + x +1

Question : Montrer que f réalise une bijection de 1, + sur un intervalle J que l’on précisera
Réponse : f est dérivable sur en particulier sur 1, + et on a :

                                   Bijection

x  1, f ( x) = 3x2 − 4x +1  0                                   x              −  1      1 +
        f ( x)  0,x  1                                                            3

On a :                                                       3x2 − 4x +1 +                −  +

        f ( x) = 0  x = 1

donc f est strictement croissante sur 1, +

alors f réalise une bijection de 1, + sur J = f (1, +)

et comme f est continue sur 1, + alors f (1, +) =  f (1),lim f  = 1, +
                                                              + 

Conclusion : f réalise une bijection de 1, + sur 1, +
```

## [Cours] 32 - Fonction réciproque

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                                        Fonction réciproque

Définition :

 Soit f une bijection d’un intervalle I sur f ( I )
    On appelle fonction réciproque de f et on note f −1 la fonction définie sur f ( I )
    qui à tout y de f ( I ) associe l’unique solution dans I de l’équation f ( x) = y

f : I bijection f ( I )  f −1 : f ( I ) bijection I

x  f (x)                 y  f −1 ( y)

                                         Fonction réciproque
Conséquences :

 Soit f une bijection d’un intervalle I sur f ( I ) et soit f −1 sa fonction réciproque

x  I , f −1 f ( x) = x
y  f ( I ), f f −1 ( y) = y

 f ( x) = y   f −1 ( y) = x

              
x  I
                y  f ( I )

                       Fonction réciproque

Exemple :

f :0, +  bijection  0, +  f −1 :0, +  bijection 0, +

           x x2                         x                    x
```

## [Cours] 33 - Fonction réciproque - Application

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                                   Fonction réciproque

Application : Soit f la fonction définie sur 0, + par f ( x) = 4x2 −1
1) Montrer que f réalise une bijection de 0, + sur un intervalle J que l’on précisera

f est dérivable sur en particulier sur 0, +
et x  0, f ( x) = 8x

        f  (x)    0,  x    0
      
On a 
       f ( x) = 0  x = 0

donc f est strictement croissante sur 0, +

alors f réalise une bijection de 0, + sur J = f (0, +)

                            Fonction réciproque

et comme f est continue sur 0, +

alors f (0, +) =  f (0), lim f  = −1, +
                            + 

puisque f (0) = 4 02 −1 = −1 et lim f = lim 4x2 −1 = lim 4x2 = +
                                            +   x→+           x→+

ainsi f réalise une bijection de 0, + sur −1, +

2) Déterminer f −1 (15)      f ( ) = 15      4 2 −1 = 15         2 = 16 = 4  4   =2
       f −1 (15) =                                                     0
                                               

                              0               0

Ainsi f −1 (15) = 2

                                  Fonction réciproque

3) Expliciter f −1 ( x)    f  (  y)  =  x
        f −1 ( x) = y   
                         
                         y 0, +
          
                         4y2 −1= x
       x −1, +

       f (y) = x

                         4y2 = x +1

                         y2 = 1 ( x +1)

                               4

                         y = 1 x +1 ou y = − 1 x +1
                         2                  2

                               Fonction réciproque

or y  0

donc y = 1 x +1
             2

Ainsi x −1, + , f −1 ( x) = 1 x +1

                                     2
```

## [Cours] 34 - Représentation graphique d'une fonction réciproque

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                 Représentation graphique d’une fonction réciproque
 Théorème :

 Soit f une bijection d’un intervalle I sur f ( I ) et soit f −1 sa fonction réciproque

  Soit C f la courbe représentative de f et C f −1 celle de f −1

        C f −1 = S (C f ) où  : y = x

Conséquence 1 :

     Si f est continue sur I alors f −1 est continue sur f ( I )

                 Représentation graphique d’une fonction réciproque

Conséquence 1 :
       f et f −1 ont le même sens de variation

  En effet : Si f est strictement croissante sur I, alors f −1 est strictement croissante sur f ( I )
             Si f est strictement décroissante sur I, alors f −1 est strictement décroissante sur f ( I )

                 Représentation graphique d’une fonction réciproque
Exemple :

     C f −1 = S (C f ) où  : y = x

     S ( A(a,b)) = A(b, a)

                 Représentation graphique d’une fonction réciproque
Exemple 2 :

  C f −1 = S (C f ) où  : y = x
```

## [Cours] 4 - Calcul de limite - Formes déterminées (vf)

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                            Calcul de limite - Formes déterminées

c = 0 en particulier 0 = 0                       =  ( + règle de signe)
                   
                                                c
Exemple : lim 1 = 0                  Formes
             x→+ x + 1           déterminées  Exemple : lim x2 +1 = +
                                                            x→+ 2

c = , c  0 ( + règle de signe)                =  ( + règle de signe)

0                                              0

                −1                             Exemple : lim+      tan x        = −

Exemple : lim+      = −                                           x→ 2 x − 
   x→2 x − 2
                                                                   2
```

## [Cours] 5 - Calcul de limite - Limite à l'infini d'une fonction polynôme

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                 Limite d’une fonction polynôme à l’infini

Théorème :

 La limite d’une fonction polynôme à l’infini est égale à celle de son terme de plus haut degré

Exemple :  lim x4 − x2 − 2x +1 = lim x4 = +
           x→+        x→+

           lim − 3x2 + 2x −1 = lim − 3x2 = −
           x→+  x→+

           lim x3 − 2x + 5 = lim x3 = −
           x→−  x→−
```

## [Cours] 6 - Calcul de limite - Limite à l'infini d'une fonction rationnelle

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                Limite d’une fonction rationnelle à l’infini

Théorème :

 La limite d’une fonction rationnelle à l’infini est égale à celle du quotient des termes de plus haut degré

Exemple :       x4 − x2 − 2x +1 x4 1 2
           lim                = lim 2 = lim x = +
           x→+ 2x − x +12    x→+ 2x x→+ 2

               1− x3 −x3
           lim 2 = lim 2 = lim − x = −
           x→+ 1 + x x→+ x         x→+

                x3 − 2x + 5   x3
           lim 2             = lim 2 = lim x = −
           x→− x − 2        x→− x  x→−
```

## [Cours] 7 - Calcul de limite - Limite à l'infini d'une fonction qui n'est pas rationnelle (vf)

```text
Mathématiques

  Limites et continuité

            Classe : Bac

Limite d’une fonction qui n’est pas rationnelle à l’infini

                                lim f ( x) = "+  − "

                                x→

1er cas: On peut multiplier et diviser par l’expression conjuguée          Le conjugué de  + ()
                                                                               est  − ()
Exemple : lim                   x2 +1 + x = lim x2 +1 + x      x2 +1 − x
                                                                x2 +1 − x
                          x→−                            x→−

                                = lim x2 +1− x2
                                  x→− x2 +1 − x

                                = lim        1
                                          x2 +1 − x
                                    x→−

                                =0

Limite d’une fonction qui n’est pas rationnelle à l’infini

2ème cas : On peut mettre x2 en facteur

      2                                  2 3        2
Exemple : lim 2x + 3x = lim x  2 + 
         x→−  x                                 x =x

x→−

                                                            x si x  0
                                                            
         = lim x2 2 + 3                            x = x = −x si x  02

         x→−                                   x           0 si x = 0

         = lim x                         2+ 3
                                             x
             x→−

         = lim − x 2 + 3
         x→−                            x

         = +

      Limite d’une fonction qui n’est pas rationnelle à l’infini

      2              2 1 
Exemple : lim x +1 − 2x = lim x 1+ 2  − 2x
x→+     x→+  x                            ax2 + bx + c + ( x2 +  x +  )

                          1                   2 =a               2  a
         = lim x 1+ 2 − 2x
         x→+        x

                         1                    conjuguée factorisation
         = lim x 1+ 2 − 2x
         x→+        x

                        1
         = lim x    1+ 2 − 2 

           x→+         x
                  

         = −
```

## [Cours] 8 - Calcul de limite - Limite en un réel qui annule le dénominateur

```text
Mathématiques

  Limites et continuité

            Classe : Bac

Limite en un réel qui annule le dénominateur

              " lim f ( x) = 0"
              x→a                         0

1er cas : Si f est rationnelle, on peut factoriser le numérateur et le dénominateur par ( x − a) puis simplifier

Exemple : lim x2 −1 = lim ( x −1)( x +1)
x→1 x −1 x→1  x −1

= lim x +1

    x→1

=2

                                Limite en un réel qui annule le dénominateur

2ème cas : Si f contient une racine carrée, on peut multiplier et diviser par l’expression conjuguée

Exemple : lim                   x +1−1     ( x +1 −1)( x +1 +1)
                                  x
                           x→0          = lim

                                         x→0 x ( x +1 +1)

                                        = lim x +1−1

                                         x→0 x ( x +1 +1)

                                        = lim x

                                         x→0 x ( x +1 +1)

                                        = lim 1
                                          x→0 x +1 +1

                                        =1
                                          2

                          Limite en un réel qui annule le dénominateur
3ème cas : Si f est une fonction trigonométrique , on peut utiliser une limite usuelle
```

## [Cours] 9 - Calcul de limite - Limite d'une fonction trigonométrique 1 (vf) (vf)

```text
Mathématiques

  Limites et continuité

            Classe : Bac

                    Limite des fonctions trigonométriques

Limites usuelles :

lim sin x = 1       lim tan x = 1                   1− cos x 1      lim 1− cos x = 0
x→0 x               x→0 x                       lim 2 =             x→0 x
                                                x→0 x      2

                                      1− cos x         1− cos x

Exemple :          1− cos x  = lim      x2      = lim  x2   2=   1
               lim 2                  sin2 x
               x→0 sin x         x→0            x→0  sin x  2
                                        x2
                                                       
                                                       x

                             sin x

               lim sin x = lim x = 1
               x→0 tan x x→0 tan x

                             x

        Limite des fonctions trigonométriques

lim 2 x − x cos x = lim 2 x (1− cos x) = lim 1− cos x = 0
x→0  x  x→0  x  x→0 x
```

## [Exercices] 0sur 0 FI

```text
Mathématiques

Théme : Continuité et limites
     Formes indéterminées

4éme Année      ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
                ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
  Exercice N°2  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
                ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
                ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
                ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
                ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
                ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
                ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
                ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
                ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
                ………………………………………………………………………………………………………………………………………………………………………………………………………………………………

4éme Année

………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………

4éme Année

………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………

4éme Année

………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………

4éme Année

………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
………………………………………………………………………………………………………………………………………………………………………………………………………………………………  ………………………………………………………………………………………………………………………………………………………………………………………………………………………………
```

## [Magazines] Magasines Résumé du cours Fonctions réciproques bac Info

```text
Mathématiques

                    Bac Info

 Résumé du cours : Fonctions réciproques
                      TakiAcademy

 Fonction réciproque d’une fonction continue et strictement
monotone

Définition                                                                                                          Taki Academy
                                                                                                                        www.takiacademy.com
Soit f une fonction définie sur un intervalle I de IR . On dit que f réalise une bijection de I sur
J = f (I) si pour tout réel y de J , l’équation f (x) = y admet une unique solution dans I

Théorème

Si f est une fonction strictement monotone sur un intervalle I , alors f réalise une bijection
de I sur f (I) = J

Définitions

Soit f une bijection d’un intervalle I sur f (I) = J.On appelle fonction réciproque de f et on note
f −1 la fonction définie sur J qui à tout réel y de J associe l’unique solution dans I de l’équation
f (x) = y

Conséquence

Soit f une bijection d’un intervalle I sur f (I) = J et f −1 sa fonction réciproque .Pour tout x de
I et tout y de J = f (I), f (x) = y , si et seulement si , f −1(y) = x
f −1 ◦ f (x) = x , pour tout x de I et f ◦ f −1(y) = y , pour tout y de f (I) = J

Théorème

Si f est une fonction strictement monotone sur un intervalle I

, alors on a :                                                        y

1) La fonction réciproque f −1 , de f , est strictement monotone  4

sur f (I) = J et plus précisément elle a le même sens de 3                                       (Cf )       ∆:y=x
                                                                                              M (y, x)     (Cf−1 )
variation que f .                                                 2
                                                                    x

2) Si f est continue sur I alors f −1 est continue sur J = f (I)  1y                              . M (x, y)

                                                                  0                               x           x
                                                                                                  2
3) Les courbes Cf et Cf−1 , dans un repère orthonormé du−2 −1 0                               1y        3  4
                                                                                          −1
plan , sont symétrique par rapport à la première bissectrice
                                                                  −2
∆ : y = x du repère .

                Takwiww.Atakiaccadaemdy.coem my

MAGAZINES

                                                               1

Théorème                                                                                              Taki Academy
                                                                                                          www.takiacademy.com
Soit f une bijection d’un intervalle I sur f (I) = J , a ∈ I et f (a) = b
 1) Si f est dérivable en a et si f (a) = 0 alors f −1 est dérivable en b et

      (f −1) (b) = f (f −1 1 (b)) = 1 f (a)

 2) Si f est dérivable sur l’intervalle I et f (x) = 0 pour tout x de I , alors f −1 est dérivable

     sur f (I) = J et (f −1) (y) = f (f −1 1 (y)) , pour tout y de f (I) = J

Fonction racine neme

Définition

Soit n un entier supérieur ou égal à 2. la fonction f : x → xn réalise une bijection de
IR+ sur IR+ . Elle admet une fonction réciproque strictement croissante de IR+ sur IR+ ,

                      1
f −1(x) = √n x = xn

                           ( −→ −→)
Dans un repère ortnonormé O ; i , j du y
                                                                      Cf )
plan , les courbes de f et f −1 sont symétriques                  5

par rapport à la première bissectrice : ∆ : y = x

f −1 est dérivable sur ]0, +∞[ et                                 4

(f −1) (x) = √1                                                   3
               n( n xn−1)
lim √n x = +∞
                                                                  2                 (Cf−1 )

x→+∞ √
     nx
lim        =0                                                     1
x→+∞ x

                                                                  0                          x

                                                                  −1 0 1 2 3 4 5

                                                                  −1

Conséquence

Soit deux entiers n et p tels que n ≥ 2 et p ≥ 2 et deux√réels strictement positifs a et b . Alors :
√n an = a  ( √n a)n = a  √n ab = √n a × √n b       n√ a n a           √√ √
                                                        = √n          n p a = np a
                                                                  bb

               Takwiww.Atakiaccadaemdy.coem my

MAGAZINES

                                                               2

Etude de fonction                                                                       y                   Taki Academy
                                                                           ∆ : x=-2                             www.takiacademy.com
 Axe de symétrie                                                      (Cf )

  Soit f une fonction définie sur Df et (Cf ) sa                                                 x
  cour(be représen)tative dans un repère orthogo-

               −→ −→
  nal O ; i , j . Soit a un réel et ∆ la droite
  d’équation x = a
  La droite ∆ est un axe de symétrie de la courbe
  (Cf ) si et seulement si pour tout x de Df

   (2a − x) ∈ Df et f (2a − x) = f (x)

Centre de symétrie                                                           y
                                                                             (Cf )
Soit f une fonction définie sur Df et (Cf )
s(a courbe )représentative dans un repère                                                        x

       −→ −→                                                             A
 O ; i , j . Soit A(a, b) un point du plan
Le point A est un centre de symétrie de la
courbe (Cf ) si et seulement si pour tout x de
Df

(2a − x) ∈ Df et f (2a − x) = 2b − f (x)

Fonction périodique

Soit f une fonction définie sur IR et T un                            y
réel strictement positif . La fonction f est                                          T
périodique de période T si pour tout réel x

, f (x + T ) = f (x)                                              Cf

Si g est la restriction de f à un intervalle                             (Cg )

[a, a + T ] ou a est un réel , alors sa courbe

r(eprésentativ)e dans un repère orthonormé                            a                                  x
       −→ −→
                                                                                                    a+T
 O ; i , j se déduit de la courbe représen-

tative de g par des translations de vecteurs kT⃗i

Taki Academy , k ∈ ZZ il suﬀit donc d’étudier f sur [a,a+T]
                           www.takiacademy.com

MAGAZINES

                                                               3
```

## [Magazines] Magasines Résumé du cours Limites et continuité BAC INFO 

```text
Mathématiques

                    Bac Info

   Résumé du cours : Limites et continuité
                      TakiAcademy

      Limites d’une fonction                                              Continuité en un point

Soit n ∈ IN∗                                                      • f est continue en x0 ⇐⇒ lim f (x) =

                                                                                                                         x→x0

             1                           1                        f (x0)                                                       Taki Academy
• lim = 0                  • lim n = 0                            • f est continue en x+0 ⇐⇒ lim f (x) =                           www.takiacademy.com

     x→±∞ x                     x→±∞ x                                                                                  x→x+0
            1                            1
                                                                  f (x0)                     x−
• x→0 lim+ x = +∞          • lim √ = 0
• lim x2n =                     x→+∞ x                            •  f    est  continue  en    0  ⇐⇒  lim f (x) =

      x→−∞                            1                                                               x→x−0
                           • lim √        =
     +∞                           x→0+ x                          f (x0)

                                  +∞                              • f est continue en x0 ⇐⇒ lim f (x) =

                                                                                                                        x→x+0

       Limite d’une somme                                          lim f (x) = f (x0)

                                                                  x→x−0

lim f (x) =           L L L +∞               −∞
                                             −∞
x→a
                                             F.I.*
lim g(x) =       L +∞ −∞ +∞                                          Continuité sur un intervalle

x→a                                                               • f est continue sur un intervalle ouvert
                                                                  ]a, b[, si f est continue en tout point de cet
lim (f + g)(x) = L + +∞ −∞ +∞                                     intervalle.
x→a              L

       Limite d’un produit                                        • f est continue sur un intervalle [a, b], si f
                                                                  est continue en tout point de l’intervalle ou-
lim f =          L L∞0                                            vert ]a, b[ et f est continue à droite en a et à
                                                                  gauche en b.
 a

lim g =         L ∞∞∞

 a

lim f × g = LL ∞ ∞ F.I.

 a

                                               Opérations sur les fonctions continues

       Limite d’un quotient                                       Soient f et g deux fonctions continues sur
                                                                  un intervalle I et k ∈ IR, on a :
             L L= L
lim f                0            ∞∞ 0                            • les fonctions f + g, f × g, kf , et f n avec
                                  L∞0
 a                                ∞ F.I. F.I.

lim g L = 0 ∞                                                     n ∈ IN sont continues sur I.
                                                                  • Si g = 0 sur I, les fonctions 1 et f sont
a            0

liam g L f L ∞ 0                                                  continues sur I.                    gg

                                                                                                  √
                                                                  • Si f ≥ 0 sur I, la fonction f est continue

                Propriétés                                        sur I.

Les formes indéterminées sont, ”+∞ − ∞”,

Taki Academy ”0×∞”, ”∞ ∞” et ”00”.sin xtan x                                   Conséquences

• lim           = 1; lim          =1                              • Les fonctions polynômes sont continues
     x→0 x            x→0 x
lim 1 − cos x = 0 , lim 1 − cos x 1
                                                                  sur IR.

x→0 x                 x→0              2                          • Les fonctions rationnelles sont continues
• Si g(x) ≤ f (x) et lim (2 ) = =+∞ alors
                      x ax                                        sur leur domaine de déf√inition.
lim f (x) = +∞.           → gx
                                                                  • La fonction : x → x est continue sur
x→a
• Si f (x) ≤ g(x) et lim g(x) = −∞ alors
                                                                  [0; +∞[.
                                      x→a
lim f (x) = −∞.                       www.takiac•adeLems fyo.nccotiomns : x → sinx et x → cosx
x→a
                                                                  sont continues sur IR.
• Si g ≤ f ≤ h et lim g(x) = lim h(x) = l
                      x→a         x→a                             • La fonction : x → tan x est continue sur
alors lim f (x) = l.                                              son domaine de définition.
       x→a

MAGAZINES

                                                               1

Composé de deux fonctions continues Théorème des valeurs intermédiaires

• Si f une fonction continue sur un                     • Cas Général :                                                 Taki Academy
intervalle I et g une fonction continue sur             □ Si f est continue sur un intervalle [a, b],                       www.takiacademy.com
l’intervalle f (I), Alors : la fonction g ◦ f est       alors pour tout réel c compris entre f (a) et
continue sur I.                                         f (b) il existe au moins un réel α de l’inter-
• Si lim f = a et g est continue en a ; alors           valle [a, b] tel que : f (α) = c.
                                                        • Cas particulier 1 :
           x0                                           □ Si f est continue sur un intervalle [a, b],
                                                        tel que : f (a) × f (b) < 0 alors l’équation
lim g ◦ f = g(a).                                       f (x) = 0 admet au moins une solution α
                                                        dans l’intervalle ]a, b[.
 x0                                                     • Cas particulier 2 :
                                                        □ Si f est continue et strictement mo-
       Image d’un intervalle                            notone sur un intervalle [a, b], tel que :
                                                        f (a) × f (b) < 0 alors l’équation f (x) = 0 ad-
• L’image d’un segment par une fonction                 met une solution unique α dans l’intervalle
continue est un segment.                                ]a, b[.
• L’image d’un intervalle par une fonction
continue est un intervalle.

                                                                   Fonction paire

                théorème                                Soit f une fonction, Df et (Cf ) sa courbe
                                                        représentative dans un repère orthogonal
Soit f est continue et strictement
                                                            −→ −→
                                                        (O, i , j ).

monotone sur   un intervalle I. Le ta-                  • f est paire ⇐⇒ ∀x ∈ Df :            (Cf )
bleau suivant    illustre les différents                −x ∈ Df                                              → −
cas possibles                                           f (−x) = f (x)                                        j
               de l’intervalle f (I) :
         I                                              • Si f est paire alors (Cf ) pré-
                   L’intervalle f (I)                   sente une symétrie par rapport à       O                   → −
      [a, b]                                                                                                       i
                                                                   −→
                   f                  f                 l’axe (O, j ).

               [f (a); f (b)] [f (b); f (a)]

[a, b[     [f (a); lim f (x)[ ] lim f ; f (a)]          • Si f est paire , le do-
                      b−          b−
                                                        maine d’étude est réduit à : Df ∩
]a, b]         ] lim f ; f (b)] [f (b); lim f [         [0, +∞[.
               a+                        a+

]a, b[         ] lim f ; lim f [  ] lim f ; lim f [

                 a+ b−             xb− a+

[a, +∞[        [f (a); lim f [    ] lim f ; f (a)]

                         +∞        +∞

]a, +∞[        ] lim f ; lim f [  ] lim f ; lim f [                Fonction impaire

                 a+ +∞             +∞ a+

] − ∞, a]      ] lim f ; f (a)] [f (a); lim f [         Soit f une fonction, Df et (Cf ) sa courbe
               ∞                         −∞

                                                        représentative dans un repère          orthogonal
                                                            −→ −→

                                                        (O, i , j ).
                                                        • f est impaire ⇐⇒ ∀x ∈ Df :
                                                        −x ∈ Df
Taki Academy ]−∞,a[] lim f ; lim f [] lim f ; lim f [                                                   (Cf )

] − ∞, +∞[      −∞ a−               a− −∞                                                      → −
                                                                                                j
               ] lim f ; lim f [  ] lim f ; lim f [

                 ∞ +∞              +∞ −∞

                                                                                               O                   −→
                                                                                                                   i

                                                        f (−x) = −f (x)

           Cas général :                                • Si f est impaire alors (Cf )
Soit I = [a,b] ; Si f est continue surwI.wAwlor.stakiacparédseenmte yu.nceosmymétrie par rap-
                                                        port à O.
il existent m, M ∈ IR tel que : f (I) = [m; M ] ;
                                                        • Si f est impaire, le do-
Avec m = infI (f ) et M = maxI (f ).
                                                        maine d’étude est réduit à : Df ∩

                                                        [0, +∞[.

MAGAZINES

                                                     2

              Périodicité                                                 Asymptote verticale

Soit f une fonction, Df et (Cf ) sa courbe                        Soit f une fonction, Df et (Cf ) sa courbe                                                             Taki Academy
représentative dans un repère orthogonal                          représentative dans un repère orthogonal                                                                   www.takiacademy.com

    −→ −→                                                             −→ −→
(O, i , j ).                                                      (O, i , j ).

                                                       T

• f est périodique de période                                     Si lim f (x) = ∞ alors ∆ : x =                                                                  (Cf )
                                                                                                                                                          ∆:x=a
T                                           O                         x→a

                                                                 a est une asymptote verticale
                                                                  à (Cf ).
                  x + T ∈ Df
⇐⇒ ∀x ∈ Df :                                                                                                                                           O

                      

                     f (x + T ) = f (x)

• Si f est de période T,                                                                                                                                             ∆
le domaine d’étude est réduit
à un intervalle d’amplitude T                                           Asymptote horizontale
contenu dans Df .
                                                                  Soit f une fonction, Df et (Cf ) sa courbe
                                                                  représentative dans un repère orthogonal

                                                                      −→ −→
                                                                  (O, i , j ).

                                                                                               (Cf )

          Axe de symétrie                                         Si lim f (x) = a alors ∆ :

Soit f une fonction, Df et (Cf ) sa courbe                             x→∞                                                                                ∆:y=a

                                                                  y = a est une asymptote a
                                                                  horizontale à (Cf ) au voi-

représentative dans un repère orthogonal                          sinage de ∞.  O
   −→ −→ −→
(O, i , j ).                                j                                                                            −→
                                                                  Branche parabolique de direction (O, i )

∆ : x = a est un axe de symé-                          (Cf )         Soit f une fonction, Df et (Cf ) sa courbe
trie pour (Cf ) ⇐⇒ ∀x ∈ Df :                  O ∆:x=a               représentative dans un repère orthogonal
2a − x ∈ Df
f (2a − x) = f (x)                                                      −→ −→
                                                                  −→ (O, i , j ).

                                                                   i

   Centre de symétrie                                                                                                                                                                   (Cf )

Soit f une fonction, Df et (Cf ) sa courbe                           • Si lim f (x) = ∞ et

représentative dans un repère orthogonal                                             x→∞
   −→ −→
(O, i , j ).                    −→                                    lim x f(x) = 0 alors (Cf )
                                j
                                                                       x→∞
A(a, b) est un centre
                                                                     admet une branche para- O
de symétrie pour (Cf)                                                bolique de direction celle

(Cf ) ⇐⇒ ∀x ∈ Df : b                          A                              −→
                                                                     de (O, i ) au voisinage de
2a − x ∈ Df                                                         ∞.

f (2a − x) + f (x) = 2b           O                a                                                                    −→
                                                                  Branche parabolique de direction (O, j )

                                                                     Soit f une fonction, Df et (Cf ) sa courbe
                                                                     représentative dans un repère orthogonal

                                                                          −→ −→
                                                                     (O, i , j ).

                                                                  Si lim f (x) = ∞ et

                                                                           x→∞

                                                                  lim x f(x) = ∞ alors (Cf ) (Cf)

                                                                  x→∞

                                                                  admet une branche parabo-

                                                                  lique de direction celle de O
                                                                      −→

                                                                  (O, j ) au voisinage de ∞.
          Taki Academy Points d’inflexion
Soit f une fonction, et

(Cf ) sa courbe repréDsefnta-                       A (Cf )   T
tive dans un repère orthogo- j
   −→ −→
nal (O, i , j ).                    O

                                       → −     i

f deux fois dérivable sur I et                 → −

a ∈ I. Si f (x) s’annule en a                  www.takiacademy.com
en changeant de signe alors

A(a, f (a)) est un point d’in-

flexion pour (Cf ).

MAGAZINES

                                                               3

              Asymptote oblique

                                                                                                     −→ −→
Soit f une fonction, Df et (Cf ) sa courbe représentative dans un repère orthogonal (O, i , j ).
• Si lim f (x) = ∞ et lim x f(x) = a = 0 et lim [f (x) − ax] =
    x→∞  x→∞       x→∞                                                              ax  +b

b alors ∆ : y = ax + b est une asymptote oblique à (Cf ) au            (Cf ) : y =                                                            Taki Academy
                                                                                                                                                  www.takiacademy.com

voisinage de ∞. ∆

                                                                                                                                           O

• ∆ : y = ax + b est asymptote à (Cf ) au voisinage de ∞ ⇐⇒ lim [f (x) − (ax + b)] = 0.

                                                                                                               x→∞

              Direction asymptotique

                                                                                                                  −→ −→
Soit f une fonction, Df et (Cf ) sa courbe représentative dans un repère orthogonal (O, i , j ).

Si lim f (x) = ∞ et lim x f(x) = a = 0 et lim [f (x)−ax] = ∞ alors                               ax
x→∞      x→∞  x→∞                                                      (Cf ) : y =
∆ : y = ax est une direction asymptotique à (Cf ) au voisinage de
                                                                                          ∆

∞.

                                                                    O

       Takwiww.Atakiaccadaemdy.coem my

MAGAZINES

                                                               4
```

## [Magazines] Magazine N°1 ( continuité ) vf C

```text
Mathématiques

           Bac Informatique

Magazine N°1 : Continuité
                  TakiAcademy

Exercice 1 25 min 5 pts

                                                  x 2    4x        1          si x  0
                                                    
Soit f la fonction définie sur  par : f x    x  1                                       .
                                                  x  x  1 si x  0
                                                                                                 
On désigne par f sa courbe représentative dans un repère orthonormé O,i , j .

1. a) Étudier la continuité de f en 0 .

b) Montrer que f est continue sur  .

2. a) Calculer : lim f x ; lim f x  et lim f x   x . Interpréter graphiquement
                x       x  x       x 

les résultats.

b) Prouver que la droite Δ : y  x  5 est une asymptote oblique à f f au

voisinage de  .

3. Soient a et b deux réels de l'intervalle 0,   tel que a  b .
                                                                                   
a) Montrer que f a  f b  a b1                           1                 .

                                              a  1  b  1

b) En déduire que f est strictement croissante sur ] 0,  [ puis déterminer f 0,  .

4. a) Montrer que l'équation f x   0 admet dans 0,   une unique solution 

    et que 1, 5    1,7 .

b) Justifier alors que  est une solution de l'équation x 2  x  1  0 .

c)  Déterminer  le  signe  de  f x,  pour  tout          x       0,       .
                                                                           

Exercice 2 25 min 5 pts

                                                x 3      2x        3          si x  1
                                                  

Soit f la fonction définie sur  par : f x     1  x                          si  1  x  1.
                                                   1  x
                                                   x 2  3  2x si x  1
                                                                                                 
On désigne par f sa courbe représentative dans un repère orthonormé O,i , j .

1. a) Vérifier que pour tout x ]1,  , on a : f x   x  3 x 2  3  x .

    b) Déduire que la courbe f admet une asymptote oblique que l'on précisera.

2. Calculer : lim f x  et lim f x  . Interpréter graphiquement les résultats obtenus.
                    x         x x

3. a) Étudier la continuité de f en 1 et en 1 .

b) Déterminer les intervalles où f est continue .

4. Montrer que l'équation f x   3 admet au moins une solution  dans 2,1 .

Exercice 3 25 min 5 pts

                                               x              4x 2  x  x  si x  0
                                                          
Soit f la fonction  définie sur     par  :  f                                                .
                                                         2  x  11             si x  0

                                                           x                                    
On désigne par f sa courbe représentative dans un repère orthonormé O,i , j .

1. a) Étudier la continuité de f en 0 .

b) Montrer que f est continue sur * .

2. a) Calculer lim f x .
                                   x 

    b) Prouver que la droite Δ : y  x  14 est une asymptote oblique à f au
    voisinage de  .

3. Calculer : lim f x  et lim f x  . Interpréter graphiquement le résultat obtenu.
                    x            x x

4. a) Montrer que l'équation f x   0 admet dans ] 0,  [ une unique solution

 et que 0, 75    1 .

b) En déduire que 5  4  1  0 .

Exercice 4 25 min 5 pts

                                                                 x2  4 x  2  si x  0
                                                               
Soit f la fonction définie sur  par : f x    2
                                                                  x 4 2                      .
                                                               
                                                                x                 si x  0

                                                                                                   
On désigne par f sa courbe représentative dans un repère orthonormé O,i , j .

1. a) Étudier la continuité de f en 0 .
    b) Montrer que f est continue sur * .

2. a) Montrer que pour tout x ] , 0  , on a : f x                     4  4.
                                                                                            2
                                                                   1 x2 1 x
b) En déduire lim f x  puis interpréter graphiquement le résultat.
x 

3. Calculer lim f x  puis interpréter graphiquement le résultat.
                             x 

   Exercice 5 25 min 5 pts

Le tableau de variation ci-dessous est celui d'une fonction f définie et continue sur   2 .

1. Interpréter graphiquement chacune des limites de f en : ; et 2 .

2. Montrer que l'équation f x   12 admet dans   2 une unique solution  .

         2x  3             x    2 ; lim f   x  2022                2022   .
                                                                             
3. Déterminer : lim f  3                                        et limf 
x        x 1                  x          x   x1  x  1
                                             

4. Dresser le tableau de signe de f .

5. Soit g la fonction définie par : g x   1 f x  .

    a) Déterminer l'ensemble de définition de g .
    b) La fonction g est-elle prolongeable par continuité en 2 ? justifier la réponse.
```

## [Magazines] Magazine N°1 ( limites de fonctions ) C

```text
Mathématiques

           Bac Informatique

Magazine N°5 :Limites de fonctions
                  TakiAcademy

Exercice 1 25 min 4 pts

Calculer les limites suivantes :

1°) lim x 2      7x     10       2°) lim  2      x3 8                      3°)  l  i  m         2x  10     
                                                                                                            
x 5  2x  10                         x 2 x  7x  10                                           
                                                                                                 x 3 x  8x  152

4°) lim  2       2x  10           5°) lim  2  x    3    2                 6°) lim           x 3       x       3
                                                                                                                                   

x 3 x  8x  15 x 1 x  5x  4                                                         x 1             x 12              
                                                                                                     

7°) lim        x    5    3       8°) lim      x 5       x  1          
                                                  

x 4            8  x  2             x 4           x 2 6                    
                                             

Exercice 2 25 min 5 pts

Déterminer dans chacun des cas suivants le domaine de définition de la fonction f puis

étudier ses limites en  et .

1°) f (x )  x 2  2x  3                 2°) f (x )  2 2  x                                    2x 2  3x  5
                 2x  1                                   x  2x  3                 3°) f (x )  2
                                                                                                                 x  3x

4°) f (x)  x 2  2x  3 5°) f (x)  x 2  2x  3x 6°) f (x)  x 2  4x  x
                 2x  1

          7°) f (x)  x2  4x  3x 2  x  2                                                8°) f (x)  x 2  4x  x 2  3x  2

Exercice 3 25 min 5 pts

Soient les fonctions f, g, h et k définies par :

f (x)  3x 7  x 5  x  1 ; g(x)  x  1 ; h(x)  2x ²  x  x ; k(x)  x 3  4x 2
                                                             x²  3                                                                          x 4

a) Donner l’ensemble de définition de chacune de ces fonctions.

b) Pour chacune de ces fonctions donner les limites aux bornes de l’ensemble de
définition.

            Exercice 4 25 min 5 pts

            On considère la fonction fm de IR dans IR définie par :

               fm(x )   (m  2)x 3  3mx 2  4x  6                .Où m est un paramètre réel

                                            x 12

            1°) Etudier suivant le paramètre m la limite de fm en   .

            2°) Etudier suivant le paramètre m la limite de fm en 1.

                  Exercice 5 25 min 5 pts

            Déterminer les limites suivantes :

                         1) lim 1                           2) lim 1          3) lim          2x  ²    3x          4) lim            5x  ²    3x    
                            x x                             x x                                                                      
                                                                 5x²  1  x  3x  2                                    x  x  2 

                         5x 3  3x²  1           6) lim  3         7)  lim         2x  ²    3x          8)    lim         2x  ²    3x  
               5) lim  3                                 x  x  2                                                               
                  x  x  1                                                 x1  x  1                                  x1  x  1 

                     9) lim x  2                    10) lim x 3  2          11) lim x 4  2                                12) lim 1  x
                        x x  1                       x x  1               x x ²  1                                   x 2  x

               Exercice 6 25 min 5 pts

            Déterminer les limites suivantes :

1) lim    x²  4x  3               2) lim x²  4x  3        3) lim  5x ²  7x  2                                 4) lim                 1      
                                                                                                                                                          
x  3x ²  x  4                          x1 3x ²  x  4            x1 2x ²  x  1                                                               x²  x  3 
                                                                                                                                                x 
                                                                                                                                                      

5) lim         2  x  1               6) lim   2  x  1             x 3  2x²  x  2                                     8) lim x  x²  1
                                                                       7) lim  3                                                       x 
                                                                              x2 2x  5x²  x  2
x1 x ²  4x  5                          x1    3  x  2
                                                   

              4    x²    x       3                x 3    x   1                                           1         12) lim x ²  2x  1  2x
9) lim                                10) lim                      11) lim x  x²  
                                               x  2x ²  x                                                    x                 x  
x               2x  1                                                     x 
      

            Exercice 7 25 min 5 pts

            Déterminer les limites suivantes :

1) lim   1x          1       x         2) lim x  5  x  3                                            3)                      4) lim  2x²  x  1    
                                                                                                                                       x  4x  3 
                                                      x                                          lim x 2  5  x  3
x0               x                   
                                                                                                   x 

5) lim     x         1                       6) lim        x      1               7) lim 2x  x²  1                 8) lim     2x  1
                                                                                                       x 
         x3 x ²  9                                        x3 x ²  9                                                      x0  x 

9) lim    2x  1                         10)  lim         x²1         x  1       11) lim       x  2x         12) lim   2x  4        
            x  x                                                                                                                                         

                                                      x1                 x  1                x           x  1             x8        x  1  3
                                                                                                                                            

13) lim   6x      x  ²       4x        14) lim           6x   x  ²       4x     15) lim x   x  ²    1                   16)
                                                                                                                                 
x      2x  3                                  x         2x  3                       x2 x  x ²  1                 lim  4x²  x  1  2x 
                                                           
                                                                                                                                         x 
17) lim  4x²  x  1  2x                      18) lim x  5x²  1                              19) lim x  5x ²  1
       x                                             x                                               x                                       20)

                                                                                                                                         lim x²  1  x²  1

                                                                                                                                         x  
```

## [Magazines] Magazine N°2 ( continuité ) V F C

```text
Mathématiques

           Bac Informatique

Magazine N°2 : Continuité
                  TakiAcademy

Exercice 1 25 min 5 pts

1°) Dans le graphique ci-dessous, (C f ) est la courbe représentative, dans un repère

orthonormé(O, i , j) , d’une fonction f            continue  et  dérivable  sur                     .
                                                                                     1,      

La courbe (C f ) admet deux asymptotes les droites d’équations x  1 et y  0 .

Par une lecture graphique, déterminer :

a) f (0), f '(0), lim  f (x) et lim f (x) .
    x  1                                 x

b) f 2, et f 1,1.

2°) Soit g la fonction définie sur  par : g(x )  2 x 3  3 x  4 .

a) Déterminer g 0,1 et montrer que         l’équation g(x )  0 admet dans  une

unique solution , et vérifier que               0, 1 puis donner une valeur approchée de

 à 101 prés.

b) En déduire le signe de g(x ) sur  .

                                                                                      2x2 1
3°) On admet que la fonction f est définie sur  1,   par f (x)  x 3  1 .

                                                                    x g(x )

a) Montrer que pour tout x  1,  , f '(x )  x 3  12 ; en déduire le tableau de

variation de f sur       1,          .
                                    

b) Déterminer lim f  g(x ) et g  f 2, .
                                x 1

Exercice 2 25 min 5 pts

                                f (x )  x   cos x      si x  0 ;x  1.
                          
Soit f la fonction définie par :                 (x  1)²
                                  
                                  f (x )  x ²  2x          si x  0
                                  
                                                                        
Cf  étant sa courbe représentative dans un repère orthonormé (O,i, j) .

1°) a) Calculer lim f (x ) et lim f (x ) .
        x      x x

b) Déterminer la nature de la branche infinie de Cf  au voisinage de  .

2°) Calculer lim f (x ) . Interpréter graphiquement le résultat.

                                 x 1

3°) Etudier la continuité de f en 0.

4°) a) Montrer que lim cos x  0 .
                          x (x  1)²

   b) En déduire que Cf  admet au voisinage de  une asymptote oblique

qu'on précisera.

                                                                            1 
5°) Montrer que l'équation f (x )  0 admet au moins une solution dans  , 0 .
                                                                              2  
                                                                                 

Exercice 3 25 min 5 pts

Le graphique ci-dessous est la représentation graphique d’une fonction f définie sur

IR \ 3, 0 .

  La droite d’équation D : y  x est asymptote à (C f ) au voisinage de .
  La droite d’équation x  0 est une asymptote à (C f ) .

                                                                                  

  (C f ) admet une branche parabolique de direction (O, j ) au voisinage de .

Par lecture graphique déterminer :

1) lim f (x) , lim f (x) , lim f (x 1) et lim f (2x)
x  x x  x   x  x  1                         x  

lim f (x ) , lim f (x ) , lim f (x ) , lim f (x ) .
x  0  x  0    x              x 

2) f  f (2) , f 0,2 , f 1, 3 et f  f 1,3.

3) Répondre par vrai ou faux en justifiant
     a) f est prolongeable par continuité en –3.
     b) lim 2   .
         x f (x)  x

  Exercice 4 25 min 5 pts

Dans la figure ci-dessous, c f est la courbe représentative d’une fonction f définie sur
, 2  2,   ,

 c f admet une branche asymptotique de direction D au voisinage de .

 L’axe des abscisses est une asymptote à c f au voisinage de  .

Par lecture graphique :

1°) Déterminer les limites suivantes :  lim f(x) x et lim 4 x x . 3f x
                                        x                            x x  1

2°) Soit h  la fonction  définie,  continue et dérivable sur    ,  0     2,       par  :
                                                                                             

h x   x x  2 , et ch sa courbe représentative. 3

 On donne ci-dessous le tableau de variation (incomplet) de la fonction h.

a) Compléter le tableau de variation de h et déterminer les branches infinies de ch

b) Montrer que l’équation h x   2 admet une unique solution  sur Dh

et  vérifier  que             3, 2  .
                                            

3°) a) Déterminer les ensembles de définition de h  f et f  h .

b) Montrer que f  h est continue sur chacun des intervalles ,  et 2,   .
4°) Déterminer les limites suivantes : lim f  h x  ; lim h  f x  et lim 1  cosh x  2 .
                                                            x   x  x   x         x                   x 

Exercice 5 25 min 5 pts

                                                 x  x²  21              si x  2
                                                 
                                                  2x²  x  6              si x  2, 3  3, 4  .

Soit f la fonction définie par : f x                                     si x  4 avec a  IR

                                                 x²  5x  6
                                                  x²  x  5  ax

On désigne par c f la courbe représentative de la fonction f .

1°) Déterminer le domaine de définition de f .

2°) a) Calculer :  lim       f  x    et  lim       f  x  
                                                 
                   x 3                    x 3

b) Interpréter graphiquement ce résultat.

3°) Etudier la continuité de f en 2.

4°) Calculer : lim f x. Que peut-on en déduire ?
                              x 

5°) Déterminer a pour que f soit continue en 4.

6°) On suppose que : a 4.

Prouver que :  : y  3x  12 est une asymptote oblique à c f au voisinage de .
```

## [Magazines] magazine n°2 ( limites de fonctions ) v f C

```text
Mathématiques

                                     Bac Informatiq

                               Magazine N°2 : Limites de f
                                                 TakiAcademy

Exercice 1 15 min 4 pts

  Soit f la fonction définie sur  dont la courbe représentative est donnée ci- -dessous :

1. Déterminer, graphiquement :

(a) f 1, f 2, lim f x , lim f x , lim 1 .
x   x                              x f x   2

(b) f ,1, f 1;1 et f 2,  .

2. Soit g la fonction définie par g x   3  x  2x .

(a) Déterminer l'ensemble de définition de la fonction g .

(b) Déterminer g 0,g 1 et lim g x  .
                                                                       x 

(c) En déduire : gof 1 et lim gof x 
                                                                 x 

3. Montrer que gof est continue sur  .

  Exercice 2 25 min 5 pts

On a représenté ci-dessous la courbe g d'une fonction g définie sur   1 dans

                                  

un repère orthonormé O,i , j .

     Les droites Δ : x  1 et Δ : y  0 sont des asymptotes à g
                                                                                                          

   g admet au voisinage de  une branche parabolique de direction O, j .

I ) Par lecture graphique déterminer :

1. lim g x  et lim g x  .
    x x         x1  x

2. lim g x  et lim 1 .
    x           xg x 

3. lim 1 .

   x2g x   1

II ) Soit la fonction h définie sur   1 par h x   2x  1 1  x et f  g  h .

1. Déterminer le domaine de définition de f .

                    1
2. Calculer f  
               2

3.  Calculer  lim    f x ,  lim    f  x  ,  lim       f  x  ;  lim       f  x  ,  lim f x  et  lim f x 
              x            x                                         
                                                x 1                 x 1                 x (2)         x (2)

Exercice 3 25 min 5 pts

Soit f la fonction définie sur  f (x)  x3  x 1

1. (a) Déterminer lim f x ; lim f x ; lim f x  et lim f x  .
                              x           x   x x     x x

    (b) Interpréter graphiquement ces limites.

2. On donne ci-dessous le tableau de variation de f .

    (a) Montrer que l'équation f x   0 admet dans  une unique solution  .

    (b) Vérifier que 0,7    0, 6 .

3. Vérifier que 3  1  

4. Déterminer le signe de f x suivant les valeurs de x dans  .

                                                               f x              si x0
                                                                         1     si x  0

    II) Soit la fonction g définie sur  par g x    2
                                                               x  xsin    1
                                                                       x 

1. Montrer que pour tout x  0;x 2  x  1g x x 2  x  1.

2.  Déduire  l  i  mg     x    et  lim g x  .
                                    x  
             x0

3. Montrer que g est continue en 0 .

Exercice 4 35 min 7 pts

I) Le graphique ci-dessous f est la représentation graphique d'une fonction f définie
et continue sur * .
La droite Δ : y  x  1 est une asymptote oblique à f au voisinage de  .

La droite Δ : y  3 est une asymptote horizontale à f au voisinage de  .
La droite d'équation x  0 est une asymptote verticale à f .

1. A l'aide du graphique et des renseignements fournis, déterminer :

(a) lim f x ; lim 1 .
     x                 xf x   3

(b) lim f x ; lim f x  ; lim f x   x  1 et lim 1 .
     x                 x x                    x                     x f x   x  1

(c)  lim        f  x    et  lim        f  x  .  En  déduire  lim f x 
                                                               x 0
     x0                      x0

2. (a) Dresser le tableau de variation de f .

   (b) Résoudre graphiquement l'équation f x   2 .
   (c) Résoudre graphiquement l'inéquation f x   2 .

II) On donne ci-dessous le tableau de variation d'une fonction g définie et continue sur , 2 .

1. Interpréter graphiquement les limites de g en  et à gauche en 2 .

  2. Déterminer g ,2

   3. Montrer que l'équation g x   0 admet dans ]  ,2 [ une unique solution  .

    4. Montrer que 0    1 .
III) Soit la fonction h  g  f .

1. Montrer que h est définie sur 1, 5 .

2. Calculer h 2.

3.  Déterminer  l  i  mh    x    et  l  i  mh    x    .
                                               
                x 1                   x5

4.  Déterminer le sens de variation de h                     sur chacun des intervalles 1, 2  et  2,  5     .
                                                                                                                  

Exercice 5 20 min 4 pts

Choisir en justifiant la réponse correcte parmi les propositions données :

    1. Soit f une fonction continue sur 1,   et dont la courbe est donnée ci-
        contre. On note que les droites des équations x  1 et y  0 sont deux
         asymptotes de la courbe de f :

    (a) lim f  1  x   
             x 

             2  x 
(b) lim f    1

     x  x 
              1  x 

(c) lim xf    
     x  2x 

2. Répondre en justifiant par vrai ou faux :

On donne les fonctions f et g définies par f x    x x 2  1 et g x   1 cosx

x (a) limfog x   1
              2 

                                  1
(b) Pour tout x  0, ; fog x  
 2                                 sinx

```

## [Magazines] Magazine N°3 ( continuité ) VF C

```text
Mathématiques

           Bac Informatique

Magazine N°3 : Continuité
                  TakiAcademy

Exercice  25 min 5 pts
2

On a représenté le tableau de variation d'une fonction ‫܎‬

1. Déterminer le domaine de définition de la fonction f .

2. Déterminer: lim f x ; lim f x ; limx0 f         x 2      3 .
                                                              
                                                               x  1 

3. Déterminer: limx(1) fof x ; lim fof x .

4. Déterminer f ;1; f 3; ; f 1;5 .

5. Déterminer les asymptotes de f .

6. Montrer que l'équation f x   0 admet une unique solution   5 .

7. Déterminer le tableau de signe de f .

Exercice 2 25 min 5 pts

 Soit la fonction f définie par le tableau de variation suivant:

1. Déterminer le domaine de définition de f .

2. Interpréter les limites de f aux bornes de son domaine de définition.

                                                      4                      x    3  
3. Déterminer fof (3); f( , 2); limx                     ; limx0 f  2  .
                                                       
                                                         f x               x  1

     4. Montrer que l'équation f x  12 admet une solution unique α .

       5. Déterminer le tableau de signe de f .
                                               1 

       6. Déterminer la limite de f   au voisinage de  .
                                              x 

     7. Soit la fonction g définie par : g x  1 f x . Déterminer le domaine de

            définition de g .
       8. Déterminer les limites de g aux bornes de son domaine de définition.

Exercice 3 25 min 5 pts

On a représenté la courbe ( Γ ) d'une fonction f définie sur 3;  , ainsi que son a
   asymptote au voisinage de  .

1. Par lecture graphique déterminer:

limf x ; lim f x  ;limf x   2x  1; lim 1  1
   x    f x   2x 5

                            x 2    5x           2 
                            
2. Déterminer lim0 f  2
                             x  1 

3. Déterminer, en justifiant, le nombre de solution de l'équation f x   4 .

4.  Déterminer              graphiquement       :  f     0;          ;  f      3;         .
                                                                                                  

Exercice 4 25 min 5 pts

Le plan est muni d'un repère orthonormé. La figure ci-contre est la représentation
graphique d'une fonction définie sur IR.

En utilisant le graphique :

1. Déterminer

limx1 f x ; limx1 f x ; lim f x ; lim x .
                                     x                            f x

b. limx3 1 f x ; limx2x  1 2  f x ; limx2 fofx 

limx f   x    2    x 2           4x    5       .
                          
                          ; limx1f  2
             x          x  1                      

    2. a. f est-elle continue à droite en 1 ? Justifier.
        b. f est-elle continue à gauche en 1 ? Justifier.
        c. f est elle continue en 1 ?

    3. f est elle bijective sur ;1 ?
4. Monter que f réalise une bijection ,2 sur un intervalle J qui l’on précisera .

Exercice 5 25 min 5 pts

 La courbe f  ci-dessous est celle d'une fonction définie sur   1 .

  On admet que les droites d'équations :

 y  x  1, x  1 et y  1 sont des asymptotes à f 

1. Par une lecture graphique, déterminer :

   limx f x , limx1f x , limx f x x et limx0 1 f x   2

2. a) Dresser le tableau de variation de f
    b) Déterminer f (;1) et f (1;  )

3. Montrer que 1 'équation f x   x  1 admet une unique solution  dans ]1,2[.

4. Soit la fonction définie sur   par :g x   f  f x 1si x  1
                                                                  si x  1

a) Déterminer g 0;g 2; limxg x  et limxg x ,

b) Montrer que g est continue sur  .
```

## [Magazines] Magazine N°4 ( continuité ) VF C

```text
Mathématiques

           Bac Informatique

Magazine N°4 : Continuité
                  TakiAcademy

Exercice 1 25 min 5 pts

 Dans la figure ci-dessous, on donne la courbe  représentative dans un repère
                       

 orthonormé O,i , j  d'une fonction f .

        admet une branche asymptotique de direction la droite Δ3 : y   12 x au
          voisinage de  .

       Δ1 et Δ2 sont deux asymptotes à la courbe  .

 Partie A :
 Par une lecture graphique, déterminer :

      1. L'ensemble de définition de f noté Df .
      2. Les limites suivantes :

       a) limx f x   12 x

      b) limx f x 
      c) limx 2022 f x   2
      d) limx f  f x  f x 
      e) limx1 f  f x 

                         x

  3. a) f 1, 
     b) f 0,1
     c) f  f 0,1

Partie B :

Soit g une fonction définie et continue sur  .

On donne ci-dessous le tableau de variation de g .

On pose h x   f  g x  .

1. a) Montrer que l'ensemble de définition de h est Dh    3 .

    b) La fonction h est-elle prolongeable par continuité en 3? justifier la réponse.

2. a) Montrer que h est continue sur 1, 2 .
b) Justifier que h est strictement décroissante sur 1, 2 .
                                  h x  2                                       1,     
c)  En  déduire  que  l'équation             admet  une  unique   solution             2    .

Exercice 2 25 min 5 pts

  La courbe  ci-dessous est celle d'une fonction f définie et continue sur  .
  La courbe  admet :

       Au voisinage de  une asymptote horizontale d'équation y  2 .
       Au voisinage de  une branche infinie de direction asymptotique la droite

           Δ:y x.

1. En utilisant le graphique, déterminer :

a) lim f x ; lim f x ; lim f x ; lim f x  ; lim f 2.f x  et lim f  f x   f x .
x   x   x x x f x   2 x   x 

b) f , 0 et f 1, 4 .

2. Soit g la fonction définie par : g x   1 et on pose h x   g  f x  .

                                                          x
    a) Déterminer l'ensemble de définition de h .

b) La fonction h est-elle prolongeable par continuité en 4? justifier la réponse.

Exercice 3 25 min 5 pts

   Dans la figure ci-dessous :

  f est la courbe représentative d'une fonction f définie sur   1 dans repère

                        

 orthonormé O,i, j  .

   La droite d'équation x  1 est une asymptote verticale à f .
   La droite Δ d'équation y  x  1 est une asymptote oblique à f .

   La droite d'équation y  1 est une asymptote verticale à f .

1. A l'aide du graphique, déterminer:

a) lim f x , lim f x  et lim f x  x
x   x                x 

b) lim f x  et lim f x  1
       x  x  1 
x 1

c) lim f x  et   lim       f x 2  1

   x x          x             x

2 . Soit g x       1

                      f x

a) Déterminer l'ensemble de définition de g .

b) Montrer que la fonction g est prolongeable par continuité en 1 .

3. a) Déterminer l'ensemble de définition de f  f .

b) Déterminer : lim f  f x  ; lim f  f x  ; lim f  f x 
                         x                     x   x f x 

Exercice 4 25 min 5 pts

                                                       1  cosx
                                                     f x   1  2          si x  0
                                                   
Soit f la fonction définie sur  par :                     x
                                                             29
                                                     f x   2x  x      si x0

                                                                          4            

On désigne par  sa courbe représentative dans un repère orthonormé 0,i , j .

1. a) Vérifier que pour tout x  0, 1 f x  1  x 2 2 .

b) En déduire lim f x . Interpréter graphiquement.
                                  x 

2. Calculer lim f x , lim f x  et lim f x   3x . Interpréter graphiquement.
       x                      x  x          x 

3. Étudier la continuité de f en 0.

4. a) Justifier la continuité de f sur 0,   .                          [ une unique solution
   b) Montrer que f est strictement croissante sur 0,   .

  c) Montrer que l'équation 2f x  7  0 admet dans [0, 

  et  que                0,  8  ;  0, 9 .
                         

 Exercice 5 25 min 5 pts

                                                                                       

Dans la figure ci-dessous, on tracé dans un repère orthonormé O, i , j  du plan, la courbe Γ

représentative d'une fonction f définie sur * et continue sur chacun des intervalle , 0
et 0,   . On sait que :

La droite Δ d'équation y  x  1 est une asymptote à la courbe Γ au voisinage de 
 admet deux autres asymptotes les droites d'équations x  0 et y  1.

1. Par une lecture graphique :

a) Déterminer lim f x , lim f x  , lim f x , lim f  f x   f x  et limf x  .
x   x                     x x x                        x 0

b) Dresser le tableau de variation de f .

c) Résoudre les équations f x   1 et f x   3 .

d) Déterminer f 0, , f , 0 et f (0, 4).

2. On désigne par g la fonction définie sur   3 par: g x   xx  3 . 2  1

Dans le tableau ci-dessous, on donne les sens de variations de la fonction g sur   3 .

Recopier et compléter le tableau de variation de la fonction g.

3. Soit h la fonction définie par hx  g  f x.

a) Déterminer l'ensemble de définition de la fonction h .

b) Déterminer lim h x  et lim h x  .
x   x 1

c) Prouver que h est prolongeable par continuité en 0 .
```

## [Magazines] Magazine N°5 ( continuité )..VF C

```text
Mathématiques

           Bac Informatique

Magazine N°5 : Continuité
                  TakiAcademy

Exercice 1 25 min 5 pts

On considère la fonction f définie sur * par:

f x   x.sin  si x  ;1  0  
          
           2x 
                                               
    
f x   x  8  x  1 si x  1
       2

1) a) Vérifier que pour tout x  ;1  0, on a: f x   x .

        b) En déduire que f est prolongeable par continuité en 0 .

2) Montrer que f est continue en 1 .

3) a) Déterminer lim f x  et lim f  f x .
                     x                          x 

        b) Calculer lim f x 
                                    x 

                                                          1                               1 
4) a) Montrer que l'équation f x   admet au moins une solution    ;1 .
                                                          2                               2 
                                                                                          

        b) Vérifier que cos                   42  1
                     
                      2                             2

5) Soit g la fonction définie sur ]1;                       par g x   f  .1
                                                                 
                                                                 1  x 

        a) Montrer que g est continue sur 1; .

        b) Déterminer la limite de g à droite en 1 .

Exercice 2 25 min 5 pts

                                                                                     2x  1  x 2  4  si x  0
                                                                  par : f x                             si x  0
On considère la fonction f               définie sur                                3   1  cosx 
                                                                                  

                                                                                          x

                                                                                    

et C sa courbe représentative dans un repère orthonormé O,i , j 

1) a) Montrer que pour tout x  0 , on a : 3  2x  f x   3 .
  b) En déduire limx f x  . Interpréter graphiquement le résultat obtenu.

2) Prouver que la droite  : y  3x  1 est une asymptote oblique à (C) au voisinage de  .

3) Montrer que f est continue en 0 .

4) a) Justifier que l'équation f x   4 admet au moins une solution   0,1 .

    b) Déduire alors que  est une solution de l'équation 3x 2  12x  5  0 .

Exercice 3 25 min 5 pts

                                                                   3
                                                                   x sin( )
                                                             f (x)  3  x²  1
                                                                                            si x  0.

                                                          
                                                             
Soit f la fonction définie sur  par :f (x)  x  x  1             3                         si 0  x  1.

                                                       

                                                            f (x)  x  1  x              si x  1.

                                                       

                                                                                               
C f  étant sa courbe représentative dans un repère orthonormé 0,i , j .

1) Montrer que f est continue en 1.

2) Calculer  lim        f  x    .  En  déduire  que         f   est discontinue à gauche en 0 .
                     
             x0

3) a) Calculer lim f x , lim           f x    et lim f x   x  . Interpréter graphiquement le résultat.

                  x               x  x           x            

                                          
b) Montrer que lim xsin     . Calculer alors lim f x . Interpréter graphiquement le
                               x x                                   x 

résultat.

4) a) Montrer que l'équation f x   0 admet dans 0,1 une solution  .

                1  2  1
b) Vérifier que f                          .
                 

Exercice 4 25 min 5 pts

                                                               x  x  1  x  si x  021
                                                              
                                                                              2
Soit f la fonction définie sur  par : f x                  1  cosx                . On

                                                               2 2  x           si x  0
                                                                x
                                                                                   
désigne par f sa courbe représentative dans un repère orthonormé O, i, j .

1) a) Montrer que pour tout x ]0,  , on a : x  f x   x  22x 2 .

b) En déduire lim f x  puis limf tanx .
               x                               
                                            x 
                                                    2 

2) a) Montrer que f est continue sur  .

b) Déterminer  lim       f 1  cosx  .
                      
               x0  x 

3) Montrer que la droite Δ : y  2x  1 est une asymptote à la courbe f au

voisinage de  .

                                                                                                      1 1

4) a) Montrer que l'équation f x   0 admet au moins une solution  dans  ;  .

                                                                                                       3 2 

  b) Prouver alors que sin  2  24  

Exercice 5 25 min 5 pts

   (I) On a représenté dans l'annexe ci-jointe les courbes représentatives f et g des
                                                                            

  deux fonctions f et g dans un repère orthonormé O,i , j .

         Les point A et B sont deux points de f .
         Les droites Δ et Δ sont les asymptotes à f .
         f admet au voisinage de  une branche parabolique de direction la droite

            d'équation y  3x .

                                             

 La droite D : y  x  3 et O, j  est une asymptote à g .

                                                                         

 g admet une branche parabolique de direction O, j  au voisinage de  .

1. En utilisant le graphique et les données fournis, déterminer :

   a) f 2; f 0 et les domaines de définition Df et Dg des fonctions f et g .
   b) limx f x ; limx f x  f x   2 et limx f x x .

    c) limx g x ; limxg x   x 2 et limxg 4x 2  1  2x .
                    x

  d) limx2f  g x ; limx0f  g x   3g x  et limx4 f g x   4 .

2. a) Montrer que f  f est strictement décroissante sur [2;3].

b) Montrer que l'équation f  f x   1 admet sur 2; 3 une unique solution.
                                                          
                                                                      
                                                            1  xsin   si x  0
                                                                   x 
(II) Soit la fonction h définie sur  par h x   f x 
*                                                                             si0  x  2

                                                                           si x  2
                                                            3
                                                             x  1  3

                                                             x  2

On désigne par h la courbe représentative de h dans un repère orthonormé.

1. (a) Montrer que pour tout x  0;  1  x  h x   1  x .

    (b) En déduire que h est prolongeable par continuité en 0 .

2. Calculer limxh x  et interpréter graphiquement le résultat.

3. Montrer que h est continue en 2 .

4. (a) Calculer limxh x  et limx h x  .

                                                       x
    (b) Interpréter graphiquement les résultats.
```
