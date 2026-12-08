# Taki Academy — Algo — Conventions algorithmiques

> Texte extrait automatiquement des PDF Taki (usage personnel). Mise en page approximative : les formules et figures exactes sont dans le PDF.

---

## [Magazines] conventions algorithmiques

```text
Les conventions alghorithmiques

  Classe : 4ème Sciences de l’informatique

                                       Ministère de l’Éducation
                               Direction Générale des Programmes

                                    et de la Formation Continue
                                          ❖◆❖

LES CONVENTIONS
ALGORITHMIQUES

        Année scolaire 2022/2023

       Dans le but de développer le raisonnement et la capacité de résolution des problèmes chez
l’apprenant, le domaine « Pensée computationnelle et programmation » met l’accent sur
l’algorithmique. L’écriture d’un algorithme doit respecter les conventions citées dans ce
document.

A. La forme générale d’un algorithme

ALGORITHME Nom                   Déclaration des objets
DEBUT                                                    Type / Nature

        Traitements
FIN

                          Objet

B. Les syntaxes des structures algorithmiques                           Page 2 sur 8

1. Les opérations élémentaires simples

   a. L’opération d’entrée

                Lire (Objet)

   b. L’opération de sortie

                Écrire ("Message", Objet, Expression)
                Écrire_nl ("Message", Objet, Expression)

   c. L’opération d’affectation

                Objet  Expression
        N.B. : Objet est de type simple.

2. Les types de données simples

            o Entier
            o Réel
            o Booléen
            o Caractère
            o Chaîne de caractères

3. Les structures de données

            o Tableau (à une ou à deux dimensions)
            o Enregistrement
            o Fichier

Les conventions algorithmiques – Septembre 2022

4. Les déclarations

   a. Les objets de type de donnée simple

                           Objet                         Type / Nature
                 Nom_objet                       Type_objet

b. Les tableaux

                     Objet                       Type / Nature

Tableau à une        Nom_tableau Tableau de N Type _élément
dimension

Tableau à deux Nom_tableau                       Tableau de N lignes * M colonnes Type _élément
dimensions

c. L’enregistrement

             Objet                                                      Type / Nature
Nom_enregistrement                               Enregistrement

                                                       Nom_champ1 : Type_champ1
                                                       Nom_champ2 : Type_champ2
                                                       ...
                                                 Fin

d. Les fichiers

                     Objet                       Type / Nature

Fichier texte        Nom_ fichier Fichier Texte

Fichier de données Nom_ fichier Fichier de Type _élément

e. Les nouveaux types utilisateurs

Tableau à une                                        Nouveau type
dimension            Nom_type = Tableau de N Type _élément

Tableau à deux       Nom_type = Tableau de N lignes * M colonnes Type _élément
dimensions
                     Nom_type = Enregistrement
Enregistrement                                Nom_champ1 : Type_champ1
                                              Nom_champ2 : Type_champ2
                                              ...

                                      Fin

Fichier de données Nom_type = Fichier de Type _élément

Les conventions algorithmiques – Septembre 2022                                        Page 3 sur 8

Recommandations :

  • L’écriture de l’algorithme doit respecter l’indentation.
  • La nomenclature des objets doit être significative.
  • Les éléments d’un tableau doivent être de même type.
  • L’indice du premier élément d’une chaîne de caractères est 0.
  • Les indices des éléments d’un tableau sont de type scalaire.
  • Pour accéder à un caractère d’une chaîne Ch, on utilise la notation Ch[i] avec 0i<long(Ch).
  • Pour accéder à un élément d’un tableau T de n éléments, on utilise la notation T[i].
  • Pour accéder à un élément d’un tableau M à deux dimensions (L, C), on utilise la notation

     M [i, j].
  • Pour accéder à un champ d’un enregistrement E, on utilise la notation E.Nom_champ

5. Les structures de contrôle conditionnelles

   a. La structure de contrôle conditionnelle simple

             Si Condition Alors
                      Traitement

             FinSi

   b. La structure de contrôle conditionnelle complète

             Si Condition Alors
                      Traitement1

             Sinon
                       Traitement2

             FinSi

   c. La structure de contrôle conditionnelle généralisée

             Si Condition1 Alors
                     Traitement1

             Sinon Si Condition2 Alors
                     Traitement2

             Sinon Si Condition3 Alors
                     Traitement3

                      ……………………………………………………………………………
                      ……………..……………………………………………………………..

             Sinon Si conditionN-1 Alors
                      TraitementN-1

             [Sinon
                      TraitementN]

             FinSi

Les conventions algorithmiques – Septembre 2022  Page 4 sur 8

d. La structure de contrôle conditionnelle à choix multiples

          Selon <Sélecteur>
              Valeur1_1[, Valeur1_2, …] : Traitement1
              Valeur2_1 . . Valeur2_2 : Traitement2

                              ……………………………………………..

              [Sinon TraitementN]
          Fin Selon

N.B. : Le sélecteur doit être de type scalaire.

6. Les structures de contrôle itératives

   a. La structure de contrôle itérative complète

              Pour Compteur de Début à Fin [Pas = valeur_pas] Faire
                     Traitement

              Fin Pour

N.B. :  • La valeur du pas peut être positive ou négative. Par défaut, elle est égale à 1.
        • Éviter de modifier la valeur du compteur de la structure itérative complète au

          niveau du traitement.

b. Les structures de contrôle itérative à condition d'arrêt

    • La structure Tant que
              Tant que Condition Faire
                      Traitement
              Fin Tant que

• La structure Répéter
          Répéter
                Traitement
         Jusqu'à Condition

7. Les modules

   a. Les Fonctions

        • La déclaration

             Fonction Nom_fonction (pf1: type1, pf2: type2, … , pfn : typen) : Type_résultat
             DEBUT

                Traitement
                Retourner Résultat
             FIN

• L’appel
    Objet  Nom_fonction (pe1, pe2, …, pen)

Les conventions algorithmiques – Septembre 2022                      Page 5 sur 8

b. Les Procédures

    • La déclaration
        Procédure Nom_procédure (pf1: type1, pf2: type2, … , pfn: typen)
         DEBUT
            Traitement
         FIN

    • L’appel

Nom_procédure (pe1, pe2, … , pen)

• Le mode de passage

    Si le mode de passage est par référence (par adresse), on ajoutera le symbole @ avant

    le nom du paramètre.

N.B. : Une fonction retourne un seul résultat de type simple (entier, réel, booléen,
caractère, chaîne).

8. Les opérateurs arithmétiques et logiques

       Opérateurs arithmétiques                             Opérateurs de comparaison

          Opération                              Opérateur        Opération        Opérateur

Somme                                            +          Egal                   =

Soustraction                                     -          Différent              ≠

Multiplication                                   *          Strictement supérieur  >

Division                                         /          Supérieur ou égal      ≥

Division entière                                 Div        Strictement inférieur  <

Reste de la division entière                     Mod        Inférieur ou égal      ≤

              Opérateurs Logiques                           Appartient (entier, 
Négation                                                    caractère)
Conjonction
Disjonction                                      Non
                                                  Et
                                                 Ou

9. Les fonctions prédéfinies

   a. Les fonctions sur les types numériques

    Algorithmique                                        Rôle
Arrondi (x)          Retourne l’entier le plus proche de la valeur de x.
RacineCarré (x)      Retourne la racine carrée d’un nombre x positif.
Aléa (vi, vf)        Retourne un entier aléatoire de l’intervalle [vi, vf].
Ent (x)              Retourne la partie entière de x.
Abs (x)              Retourne la valeur absolue de x

Les conventions algorithmiques – Septembre 2022                                    Page 6 sur 8

b. Les fonctions sur le type caractère

Algorithmique                                       Rôle

Ord (c)               Retourne le code ASCII du caractère c.

Chr (d)               Retourne le caractère dont le code ASCII est d.

c. Les fonctions sur le type chaînes de caractères

Algorithmique                                       Rôle

Long (ch)             Retourne le nombre de caractères de la chaîne ch.

Pos (ch1, ch2)        Retourne la première position de la chaîne ch1 dans la
                      chaîne ch2, sinon elle retourne -1

Convch (x)            Retourne la conversion d’un nombre x en une chaîne de
                      caractères.

Estnum (ch)           Retourne Vrai si la chaîne ch est convertible en une valeur
                      numérique, elle retourne Faux sinon.

Valeur (ch)           Retourne la conversion d’une chaîne ch en une valeur
                      numérique, si c’est possible.

Sous_chaine (ch, d, f) Retourne une partie de la chaîne ch à partir de la position d
                                 jusqu’à la position f (f exclue).

Effacer (ch, d, f)    Retourne une sous chaîne de ch après la suppression des
                      caractères de la position d à la position f (f exclue).

Majus (ch)            Retourne l’équivalent de la chaîne ch en majuscule.

N.B. : On utilise l’opérateur + pour concaténer deux chaînes.

10. Les fonctions et les procédures prédéfinies sur les fichiers

   a. Les fichiers de données

            Algorithmique                                 Rôle

Ouvrir ("Chemin\Nom_physique",                   Ouverture d’un fichier
        Nom_logique, "Mode")
                                                   • Mode d’ouverture :
                                                       o "rb" : Lecture (pointer au début)
                                                       o "wb" : Ecriture (création)
                                                       o "ab" : Ajout à la fin du fichier

Lire (Nom_logique, Objet)                        Lecture d’un objet à partir d’un fichier

Ecrire (Nom_logique, Objet)                      Écriture d’un objet dans un fichier

Fin_fichier (Nom_logique)                        Retourne Vrai si le pointeur est à la fin du
                                                 fichier sinon elle retourne Faux

Fermer (Nom_logique)                             Fermeture d’un fichier

Les conventions algorithmiques – Septembre 2022                                       Page 7 sur 8

b. Les fichiers textes                                                     Rôle

                     Algorithmique               Ouverture d’un fichier
                                                   • Mode d’ouverture :
        Ouvrir ("Chemin\Nom_physique",                 o "r" : Lecture
                Nom_logique, "Mode")                   o "w" : Ecriture (création)
                                                       o "a" : Ajout à la fin du fichier
       Lire (Nom_logique, ch)
       Lire_ligne (Nom_logique, ch)              Lecture de la totalité d’un fichier
       Ecrire (Nom_logique, ch)
       Ecrire_nl (Nom_logique, ch)               Lecture d’une ligne depuis un fichier texte

       Fin_fichier (Nom_logique)                 Écriture de la chaîne ch dans un fichier texte
       Fermer (Nom_logique)
                                                 Écriture de la chaine ch dans un fichier texte
                                                 et retour à une nouvelle ligne

                                                 Retourne Vrai si le pointeur est à la fin du
                                                 fichier sinon elle retourne Faux

                                                 Fermeture d’un fichier

Les conventions algorithmiques – Septembre 2022  Page 8 sur 8
```

## [Magazines] implémentations conventions algorithmiques

```text
Implémentation en Python
Des conventions algorithmiques

  Classe : 4ème Sciences de l’informatique

                                     Ministère de l’Éducation
                              Direction Générale des Programmes

                                   et de la Formation Continue
                                         ❖◆❖

IMPLEMENTATION
 EN PYTHON DES
   CONVENTIONS

ALGORITHMIQUES

            Année scolaire 2022/2023

Le langage de programmation choisi pour implémenter les solutions algorithmiques est le
langage de programmation Python.

A. Introduction générale

▪ Python est un langage de programmation sensible à la casse.

▪ Dans un code Python, il est recommandé d’ajouter des commentaires.
        o Commentaire sur une seule ligne : débuter la ligne par le symbole #.
        o Commentaire sur plusieurs lignes : délimiter les lignes du commentaire par ’’’.

B. Les syntaxes des structures algorithmiques

1. Les opérations élémentaires simples

   a. L’opération d’entrée

En algorithmique                                                   En python
Lire (Objet)
                        Objet = input()

                        Objet = input(‘message’)

                              N.B. : Par défaut, la valeur saisie est de type chaîne de

                                 caractères.

b. L’opération de sortie

              En algorithmique                                 En python
Écrire ("Message", Objet, Expression)     print ("Message", Objet, Expression)

Écrire_nl ("Message", Objet, Expression)  print ("Message", Objet, Expression, "\n")

Remarques :

 - Objet est de type variable simple (entier, réel, booléen, caractère et chaîne de
 caractères).

 - "\n" permet d’ajouter un retour à la ligne.

 - L’affichage d’un tableau T en python, doit se faire élément par élément et non pas avec
 l’instruction print(T).

c. L’opération d’affectation

   En algorithmique          En python
Objet  Expression      Objet = Expression

Remarque : Objet est une variable de type simple (entier, réel, booléen, caractère et

chaîne de caractères).

Implémentation en python des conventions algorithmiques–2022/2023             Page 2 sur 12

2. Les types de données simples

  En algorithmique         En python
Entier                     int

Réel                       float

Booléen                    bool

Caractère                  str

Chaîne de caractères       str

      Exemples de conversions entre les types simples en python

   Conversion      Syntaxe                               Exemple
De str vers int  int(ch)          x = int("3") signifie que x reçoit l’entier 3

De str vers float float(ch)       x = float("3.2") signifie que x reçoit le réel 3.2

De str vers bool bool(ch)         x = bool("0") signifie que x reçoit True

De int vers str  str(int)         x = str(3) signifie que x reçoit le caractère "3"
                                  x = str(123) signifie que x reçoit la chaîne "123"

3. Les structures de données                                                          En python
                                                                   Ces types seront présentés ci-après (voir
                         En algorithmique                          4.b) , 4.c) et 4.d).
         Tableau (à une et à deux dimensions)
         Enregistrement
         Fichier

4. Les déclarations

   a. Les objets de type de donnée simple

                                En algorithmique

                         Objet                                     Type / Nature
                      Nom_objet                                     Type_objet

                                                En Python

Une variable n’a pas besoin d’être déclarée avec un type particulier : c’est au
moment où on lui attribue une valeur qu’elle sera créée. Ainsi, son type sera défini
en fonction du type de la valeur qui lui a été attribuée. L’identificateur d’une
variable est sensible à la casse.

Implémentation en python des conventions algorithmiques–2022/2023                 Page 3 sur 12

b. Les tableaux

                        En algorithmique

                 Objet                                             Type / Nature

Tableau à une Nom_tableau Tableau de N Type _élément
  dimension

Tableau à deux Nom_tableau Tableau de N lignes * M colonnes Type_élément
dimensions

                                            En Python

• On utilisera la bibliothèque numpy pour implémenter les tableaux.
• Un tableau de la bibliothèque numpy est :

        o homogène, c’est-à-dire constitué d’éléments de même type,
        o statique, car sa taille est fixée lors de la création.
• La déclaration d’un tableau se fait en deux étapes :

        o Importation des modules nécessaires de la bibliothèque numpy

                                 Importation

                          from numpy import array
                                     ou

                          from numpy import *
                                     ou

                          import numpy as alias

o Déclaration du tableau

Tableau à une                       Déclaration
dimension
                        T = array ([Type_élément] * N)
                                       ou bien

                        T = array ([valeur_initiale] * N)

Tableau à deux          T = array ([Type_élément]*Colonnes]* Lignes)
dimensions                                        ou bien

                        T = array ([valeur_initiale]*Colonnes]* Lignes)

Remarque : On peut spécifier le type des éléments d’un tableau avec la syntaxe :
                Nom_tableau = array ([Valeur_initiale] * N, dtype=Type_élément)

Implémentation en python des conventions algorithmiques–2022/2023                 Page 4 sur 12

Exemples de déclarations de tableaux en Python

              Déclaration                                      Explication
T = array ([5] * 10)
                                          Déclarer un tableau T de 10 entiers et
                                          initialiser ses éléments par « 5 ».

T = array ([float ()] * 10)               Déclarer un tableau T de 10 réels et
T = array ([str] * 10)                    initialiser ses éléments par «0.0 ».
T = array ([str()] * 10)
                                          Déclarer un tableau T de 10 chaînes de
T = array ([‘’] * 10 , dtype = ’U20’)     caractères.

T = array ([[int ( )] * 10]*30)           Déclarer un tableau T de 10 caractères et
                                          initialiser ses éléments par le caractère vide.

                                          Déclarer un tableau T de 10 éléments
                                          initialisés par une chaîne vide. Chaque
                                          élément peut contenir 20 caractères au
                                          maximum.

                                          Déclarer un tableau T de 30 lignes x 10
                                          colonnes d’entiers.

c. L’enregistrement

                           En algorithmique

           Objet                                       Type / Nature
Nom_enregistrement                        Enregistrement

                                                Nom_champ1 : Type_champ1
                                                Nom_champ2 : Type_champ2
                                                ...
                                          Fin

                                          En Python

Nom_enregistrement = dict (               Nom_champ1 = Type_champ1,
                                       )  Nom_champ2 = Type_champ2,
                                          ...

Remarque : Pour accéder à un champ d’un enregistrement on utilise la syntaxe
suivante : Nom_Enregistrement [ ‘Nom_Champ’ ].

Implémentation en python des conventions algorithmiques–2022/2023         Page 5 sur 12

d. Les fichiers                    En algorithmique

                    Fichier texte  Objet                           Type / Nature

                                   Nom_ fichier Fichier Texte

Fichier de données Nom_ fichier Fichier de Type _élément

                                                En Python

La déclaration d’un objet de type fichier se fait lors de sa création à l'aide de la
fonction open() détaillée ci-après (voir 10.a) et 10.b) ).

5. Les structures de contrôle conditionnelles

En algorithmique                                                   En python

Si Condition Alors                 if Condition :
         Traitement                        Traitement

FinSi                              if Condition :
                                         Traitement1
Si Condition Alors
         Traitement1               else :
                                         Traitement2
Sinon
         Traitement2

FinSi

Si Condition1 Alors                if Condition1 :
       Traitement1                       Traitement1

Sinon Si Condition2 Alors          elif Condition2 :
       Traitement2                       Traitement2

………                                ………
[Sinon TraitementN]                else :
FinSi
                                         TraitementN

Selon <Sélecteur>                  A partir de la version 3.10
    Valeur1_1[, Valeur1_2, …] :    match Sélecteur :
                Traitement1
    Valeur2_1 . . Valeur2_2 :            case Valeur1 :
                Traitement2                     Traitement1
         ………
    [Sinon TraitementN]                  case Valeur2_1 | Valeur2_2 :
                                                Traitement2
Fin Selon
                                         case Sélecteur if V3_1 <=Sélecteur<= V3_2 :
                                                 Traitement3

                                          case _ : TraitementN

                                   N.B. : Le sélecteur doit être de type scalaire.

Implémentation en python des conventions algorithmiques–2022/2023                 Page 6 sur 12

6. Les structures de contrôle itératives

   a. La structure de contrôle itérative complète

                                           En algorithmique
Pour compteur de Début à Fin [Pas = valeur_pas] Faire

       Traitement

Fin Pour

                                                En Python
for compteur in range (Début, Fin+1, Pas) :

     Traitement
N.B. : La valeur finale du compteur est exclue de la boucle.

    Remarques :
    - La valeur du pas peut être positive ou négative. Par défaut, elle est égale à 1.
    - Ne pas utiliser l’instruction break pour forcer l’arrêt de la boucle for.

b. Les structures de contrôle itératives à condition d'arrêt

               En algorithmique                                        En Python
Tant que Condition Faire
                                                                   while Condition :
      Traitement                                                       Traitement

Fin Tant que
Répéter

       Traitement
Jusqu'à Condition d’arrêt

Remarque : Ne pas utiliser l’instruction break pour forcer l’arrêt de la boucle while.

Implémentation en python des conventions algorithmiques–2022/2023                     Page 7 sur 12

7. Les modules

   a. La déclaration

                En algorithmique                                                      En Python
Fonction Nom_fonction (pf1 : type1 ,                               Un module (fonction ou procédure) se
                                                                   définit en utilisant le mot clé def selon la
  pf2 : type2 , … , pfn : typen) : Type_résultat                   syntaxe suivante :
DEBUT
Traitement                                                            def Nom_module (pf1 , pf2 , … , pfn) :
                                                                          Traitement
    Retourner résultat                                                    [return résultat]

FIN                                                                N.B. : Dans un module, l’instruction
Procédure Nom_procédure (pf1 : type1 ,                             "return" peut être utilisée, et ce, pour
                                                                   retourner un seul résultat de type
                pf2 : type2 , … , pfn : typen)                     simple.
DEBUT

      Traitement

FIN

b. L’appel

Module                 En algorithmique                                            En Python
                                                                   Objet = Nom_module (pe1 , …, pen)
Fonction Objet Nom_fonction (pe1 , …, pen)                        Nom_module (pe1 , … , pen)

Procédure Nom_procédure (pe1 , … , pen)

c. Le mode de passage

                   En algorithmique                                               En Python
Si le mode de passage est par référence (par
                                                                   Nom_module (pf1 , pf2 , … , pfn) :
adresse), on ajoutera le symbole @ avant le nom                                      Traitement

du paramètre.

Procédure Nom_procédure (@pf1 : type1 , @pf2 :                     N.B. : En python, les paramètres
                                   type2 , … , pfn : typen)        de type dictionnaire, tableau et
                                                                   fichier sont, par défaut passés par
DEBUT                                                              référence.
        Traitement

FIN

d. La portée des variables en python :

• Toute variable déclarée au sein d’un module a une portée locale.
• Toute variable déclarée au sein d’un module précédée par le mot clé global a

    une portée globale. Par conséquent, elle ne devra pas figurer parmi les
    paramètres de ce module.

Implémentation en python des conventions algorithmiques–2022/2023  Page 8 sur 12

Exemple d’un programme en python présentant une solution modulaire

2ème façon d’implémentation du module saisieTaille en utilisant une variable globale nommée
Taille

Implémentation en python des conventions algorithmiques–2022/2023   Page 9 sur 12

8. Les opérateurs arithmétiques et logiques

   a. Opérateurs arithmétiques

          Opération             En algorithmique                   En Python
                                                                         +
Somme                                      +                             -
Soustraction                               -                             *
Multiplication                             *                             /
Division                                   /                             //
Division entière                         Div                            %
Reste de la division entière            Mod
                                                                   En Python
b. Opérateurs de comparaison                                            ==
                                                                        !=
            Opération           En algorithmique                         >
                                                                        >=
Egal                                       =                             <
Différent                                  ≠                            <=
Strictement supérieur                      >                            in
Supérieur ou égal                          ≥
Strictement inférieur                      <                       En Python
Inférieur ou égal                          ≤                            not
Appartient (entier, caractère)                                         and
                                                                         or
c. Opérateurs logiques

 Opération                      En algorithmique
 Négation                                Non
Conjonction                               Et
Disjonction                               Ou

9. Les fonctions prédéfinies

a. Les fonctions sur le type numérique

En algorithmique        En Python                       Observation

Arrondi (x)       round (x)             Nécessite l’importation de la
                                        bibliothèque math.
RacineCarré(x)    sqrt (x)              Nécessite l’importation de la
                                        bibliothèque random.
Aléa (vi, vf)     randint(vi, vf)

Ent(x)            int (x)
Abs (x)           abs (x)

Implémentation en python des conventions algorithmiques–2022/2023             Page 10 sur 12

b. Les fonctions sur le type caractère

En algorithmique              En Python

Ord (c)                                   ord (c)
Chr (d)                                   chr (d)

c. Les fonctions sur le type chaîne de caractères

   En algorithmique                     En Python

Long(ch)                      len(ch)
Pos(ch1, ch2)                 ch2.find (ch1)
Convch(x)                     str (x)
Estnum(ch)                    ch.isdecimal()
Valeur (ch)                   int (ch) | float (ch)
Sous_chaine(ch, d, f)         ch[d:f]
Effacer (ch, d, f)            ch = ch[ : d ]+ch[ f :]
Majus(ch)                     ch.upper()

    Remarque : Pour concaténer deux chaînes de caractères, on utilise l’opérateur « + ».

10. Les fonctions et les procédures prédéfinies sur les fichiers

     a. Les fichiers de données

En algorithmique                                                   En Python

Ouvrir("Chemin\Nom_physique",             Nom_logique=open
Nom_logique , "Mode")                     (‘Chemin\Nom_physique’ , ‘Mode’)

Avec mode d’ouverture égal à :

      o "rb" : Lecture (pointer au
          début)

      o "wb" : Ecriture (création)
      o "ab" : Ajout à la fin du fichier

Lire (Nom_logique , Objet)                from pickle import load, dump
                                          Objet = load (Nom_logique)

Ecrire (Nom_logique , Objet)              from pickle import load, dump
                                          dump (Objet , Nom_logique)

Fin_fichier (Nom_logique)                 Fin_fichier = False
                                          while not (Fin_fichier) :

                                               try :
                                                    x = load (Nom_logique)

                                               except :
                                                    Fin_fichier = True

Fermer (Nom_logique)                      Nom_logique.close ()

Implémentation en python des conventions algorithmiques–2022/2023             Page 11 sur 12

b. Les fichiers textes

             En algorithmique                                 En Python
  Ouvrir ("Chemin\Nom_physique" ,        Nom_logique = open
                                         (‘Chemin\Nom_physique’ , ‘Mode’)
          Nom_logique , "Mode")
Avec mode d’ouverture égal à :           ch = Nom_logique.read()
                                         ch = Nom_logique.readline()
      o "r" : Lecture                    Nom_logique.write(ch)
      o "w" : Ecriture (création)        Nom_logique.write(ch + "\n")
      o "a" : Ajout à la fin du fichier  ch= Nom_logique.readline()
Lire (Nom_logique , ch)                  While ch != "" :
Lire_ligne (Nom_logique , ch)
Ecrire(Nom_logique , ch)                         Traitement
Ecrire_nl (Nom_logique , ch)                     ch = Nom_logique.readline()
                                         N.B. : La fin d’un fichier texte est la chaine
Fin_fichier (Nom_logique)                vide
                                         Nom_logique.close ()
Fermer (Nom_logique)

Remarque : Lors de la résolution d’un problème, il est fortement interdit d’utiliser
autres fonctions ne figurant pas dans la liste des fonctions énumérées dans le présent
document. Toutefois, les énoncés des épreuves pratiques du baccalauréat des matières
« Informatique » et « Algorithmique et programmation », pourraient intégrer une
nouvelle fonction. Dans ce cas, le rôle et la syntaxe de cette fonction seront détaillés
dans l’énoncé de l’épreuve.

Implémentation en python des conventions algorithmiques–2022/2023  Page 12 sur 12
```
