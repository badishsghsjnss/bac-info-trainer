# Taki Academy — Algo — Les fichiers texte et binaire

> Texte extrait automatiquement des PDF Taki (usage personnel). Mise en page approximative : les formules et figures exactes sont dans le PDF.

> 4 PDF scannés ou manuscrits ne sont pas transcrits (à transcrire si besoin) :

> - Exercices\fichier 1.pdf
> - Magazines\mag_fichier_binaire_4SI_prog_enoncé+.pdf
> - Magazines\mag_fichier_binaire_4SI_prog_énoncé_amal+.pdf
> - Magazines\mag_fichier_texte_4SI_prog_énoncé_amal+.pdf

---

## [Cours] 1-Présentation des fichier

```text
Les fichiers

Section 1 : INnottrioodnucotimopntable      RAM

         Programme                      Données
                                        Résultats
              Les variables
              Les constantes
              Les instructions

Section 1 : INnottrioodnucotimopntable

Les entrées                             Les sorties

                 RAM

             Données

             Résultats

RAM : Mémoire volatile !

Section 1 : INnottrioodnucotimopntable             RAM

    Support de stockage                          Variable de type?
                                                 Fichier
                     Fichiers
         Disque dur , flash disque ….   Stockage temporaire

   Stockage permanant
```

## [Cours] 2-manipulation d'un fichier

```text
Les fichiers

Section N1o:mNdo’utnionfichoimeprtable            RAM

    Support de stockage                        Nom de la variable
                                               Exemple : F
                Nom du Fichier
                « C:\Taki\Algo.txt »    Nom logique de type
                                                  fichier
  Nom physique de type
  chaine de caractères

Manipulation des fichiers

       Ouverture        Ecriture  Lecture              Fermeture

Trois modes :           Il existe un pointeur de   Transférer le
                        fichier qui avance         contenu de la
              Ecriture  automatiquement après      variable (RAM)
               Lecture  chaque opération           vers le support
                Ajout   d'écriture ou de lecture.  de stockage.
```

## [Cours] 3-fichier texte_ouverture et fermeture

```text
Les fichiers textes

Fichier texte

            • Composé par des lignes.
            • Chaque ligne est une chaine

                de caractères

             Bonjour
             tout
             le monde

Déclaration

                     Déclaration en algorithme

Syntaxe                             Exemple

                TDO  Type/Nature                  TDO  Type/Nature
                     Fichier texte
Objet                               Objet              Fichier texte
Nom_Fichier
                                    Ft

Ouverture

                                       Syntaxe

Algorithmique                                   Python

Ouvrir (NPh, NL, Mode)                 NL = open(NPh, Mode)

Exemple : Ouvrir("Algo.txt" , F, "w")  Exemple :F = open ("Algo.txt" , "w")

• NPh : Nom physique : Nom sur le support de stockage de type chaine de caractères
• NL : Nom logique : Nom de la variable au niveau de la Ram : de type fichier texte
• Mode : il existe trois modes:

      • Ecriture : "w"
      • Lecture : "r"
      • Ajout : "a"

Fermeture

                      Algorithmique  Syntaxe
Fermer (NL)
Exemple : Fermer( F)                                                    Python
                                            NL.close()
                                            Exemple :F.close()
```

## [Cours] 4-fichier texte_ecriture

```text
Les fichiers textes

Ecriture

                                               Syntaxe

                      Algorithmique                                       Python

Sans retour à la ligne : Ecrire ( NL, Chaine)  NL.write(chaine)
                                               NL.write(chaine+ "\n")
Avec retour à la ligne : Ecrire_nl ( NL,
Chaine)

• "\n" : Est un caractère représentant le retour chariot (la touche Entrée)
• Exemple : Ecrire_nl (F, "Bonjour")➔ F.write("Bonjour"+ "\n")

             Remplir un fichier               Objet  Type/Nature
                                                F    Fichier Texte
Procédure Remplir( NPH : chaine)                 i
Début                                           ch       Entier
                                                         chaine
            Ouvrir (NPH, F, "w")
            Pour i de 0 à 5 Faire

                        Répéter
                                    Lire(ch)

                        Jusqu’à long(ch) ≠ 0
                        Ecrire_nl(F,ch)

                                    Fin Pour
            Fermer(F)
Fin
```

## [Cours] 5-fichier texte_lecture

```text
Les fichiers textes

Lecture

                                               Syntaxe

                      Algorithmique                                       Python

À partir de la positon du pointeur jusqu’à la  Variable = NL.read()
fin du fichier: Lire ( NL, Variable)           Variable = NL.readline()

Lire une ligne : Lire_ligne( NL, Variable)

• Variable : c’est une variable de type chaine de caractères.
• Exemple : Lire_ligne (F , Ch) ➔ Ch = F.readline()

Afficher un fichier

Afficher les chaines qui commencent par une lettre  majuscule         Type/Nature
Procédure Afficher ( NPH : chaine)                                    Fichier Texte
Début                                                          Objet
                                                                  F       Entier
            Ouvrir (NPH, F, "r")                                  i       chaine
            Pour i de 0 à 5 Faire                                ch

                        Lire_ligne(F,ch)
                        Si "A" ≤ ch[0] ≤ "Z" alors

                                    Ecrire_nl(ch)
                        Fin Si
            Fin Pour
            Fermer(F)
Fin

Test de fin de fichier

                                     Syntaxe

                      Algorithmique           Python
Fin_fichier (NL)
                                     Pas de correspondance en Python

Afficher un fichier

Afficher les chaines qui commencent par une lettre  majuscule         Type/Nature
Procédure Afficher ( NPH : chaine)                                    Fichier Texte
Début                                                          Objet
                                                                  F       Entier
            Ouvrir (NPH, F, "r")                                  i       chaine
            Tant que non Fin fichier(F) Faire                    ch

                        Lire_ligne(F,ch)
                        Si "A" ≤ ch[0] ≤ "Z" alors

                                    Ecrire_nl(ch)
                        Fin Si
            Fin Tant que
            Fermer(F)
Fin
```

## [Cours] 6-fichier_b_naire_presentation_declaration_ouverture et fermeture

```text
Les fichiers binaires

Structure d’un fichier binaire

• Composé par des blocs.
• Tous les éléments sont de même type.

Bonjour tout                    Le monde

            Déclaration

                     Déclaration en algorithme

            Syntaxe                        Exemple

                              TDNT                                   TDNT

                         Types                               Types

Nom_Type=Fichier de type d’élément  Fiche=fichier de réel

Objet       TDO                     Objet  TDO

Nomfichier        Type/Nature       F        Type/Nature

                    Nom_Type                  Fiche

Ouverture

                        Syntaxe

Algorithmique                    Python

Ouvrir (NPh, NL, Mode)  NL = open(NPh, Mode)

Exemple:Ouvrir("moyenne,dat" , F, "wb") Exemple :F = open ("moyenne,dat", "wb")

• NPh : Nom physique : Nom sur le support de stockage de type chaine de caractères
• NL : Nom logique : Nom de la variable au niveau de la Ram : de type fichier binaire
• Mode : il existe trois modes:

      • Ecriture : "wb"
      • Lecture : "rb"
      • Ajout : "ab"

Fermeture

                      Algorithmique  Syntaxe
Fermer (NL)
Exemple : Fermer( F)                                                    Python
                                            NL.close()
                                            Exemple :F.close()
```

## [Cours] 7-fichier_binaire_écriture

```text
Les fichiers binaires

Ecriture

                    Algorithmique  Syntaxe

Ecrire ( NL, Variable)                                                Python

                                           from pickle import dump
                                           dump(Variable , NL)

• Variable : est une variable de même type que le type des éléments du fichier
• Exemple : Ecrire (F, x)

                     ➔ from pickle import dump
                          dump (x, F)

Remplir un fichier

                                   Remplir

En algorithme                               En python

Procedure remplir(NPH:    Chaine)
Début

   Ouvrir (NPH,F,"wb")
   Pour i de 0 à 5 faire

            Lire(x)
            Ecrire(F,x)
   Fin pour
   Fermer(F)
Fin
```

## [Cours] Lecture FICHIER BINAIRE

```text
Les fichiers binaires

Lecture

                      Algorithmique  Syntaxe

Lire ( NL, Variable)                                                    Python

                                             from pickle import load
                                             Variable =load(NL)

• Variable : est une variable de même type que le type des éléments du fichier
• Exemple : Lire (F, x)

                     ➔ from pickle import load
                          x = load( F)

Afficher un fichier

                                   Afficher

En algorithme                                En python

Procedure Afficher (NPH:  Chaine)
Début

   Ouvrir (NPH,F,"rb")
   Pour i de 0 à 5 faire

            Lire(F,x)
            Ecrire(x)
   Fin pour
   Fermer(F)
Fin

Test de fin de fichier

                                     Syntaxe

                      Algorithmique           Python
Fin_fichier (NL)
                                     Pas de correspondance en Python

Test de fin de fichier
```

## [Exercices] Ex-fichier texte et matrice_sol (2)

```text
Algorithmique
  et Programmation

Classe : 4ème Sciences de l’informatique

4ème année

       Exercice :

             Faire le programme qui permet de :
             1- Remplir une matrice M par L*C entiers (2<L,C<10)

                 comme le montre l’exemple suivant :

                                1 2 3 4 5
                                6 7 8 9 10
                                11 12 13 14 15

             2- Copier chaque ligne de la matrice M dans une ligne
                 du fichier texte nommé physiquement «contenu.txt»
                 en séparant les nombres par un seul espace.

             Travail demandé :
             1- Faire l’algorithme du programme principal
             2- Faire les algorithmes des modules envisagés

                                                                                                                                                            1
```

## [Exercices] Ex-fichier texte et matrice_sol

```text
Algorithmique
  et Programmation

Classe : 4ème Sciences de l’informatique

4ème année

       Exercice :

             Faire le programme qui permet de :
             1- Remplir une matrice M par L*C entiers (2<L,C<10)

                 comme le montre l’exemple suivant :

                                1 2 3 4 5
                                6 7 8 9 10
                                11 12 13 14 15

             2- Copier chaque ligne de la matrice M dans une ligne
                 du fichier texte nommé physiquement «contenu.txt»
                 en séparant les nombres par un seul espace.

             Travail demandé :
             1- Faire l’algorithme du programme principal
             2- Faire les algorithmes des modules envisagés

                                                                                                                                                            1

4ème année

                                                                                                                                                            2
```

## [Exercices] Ex1-Remplissage_affichage_fichier_texte

```text
Algorithmique et Programmation
Remplissage & Affichage d’un fichier texte

                       Algorithme

                                                                                                                                                                         1

Enoncé :

On se propose de remplir et afficher le contenu d’un fichier texte de nom physique
"Destinations.txt" et de nom logique F par les villes visitées par un groupe de
touristes, à raison d’une ville par ligne.
La saisie se termine lorsque l’utilisateur saisit la chaine "fin" (en minuscule)

Travail demandé

1- Ecrire l’algorithme du programme principal .
2- Ecrire les algorithmes des modules envisagés.
N.B. :

- Les noms de villes sont enregistrés tels qu'ils ont été saisis (sans contrôle de saisie)
- La chaîne "fin" sert uniquement de marqueur d'arrêt : elle ne doit pas être enregistrée dans le
fichier.
- L’affichage des villes s’effectue ville par ville sur des lignes séparées.
- Dresser les éventuels tableaux de déclarations d’objets de chaque module.

                                                                                                   2

Solution                                Objet              Type/Nature
                                nph                Chaine de caractères
Algorithme Circuit_Touristique  Remplir, Afficher  Procédure
Début

    nph ← "Destinations.txt"
    Remplir (nph)
    Afficher (nph)
Fin

                                                                         3

Procédure Remplir(nph : Chaîne)  Objet        Type/Nature
Début                            F      Fichier texte
                                 ch     Chaine de caractères
  Ouvrir(nph, F, "w")
  Répéter                        • Le mode "w" permet de créer le fichier
                                 s'il n'existe pas.
       Lire(ch)                  • Si le fichier existe déjà tout son contenu
       Si ch ≠ "fin" Alors       sera effacé !
                                 • L'instruction de fermeture est
             Ecrire_nl(F, ch)    indispensable pour garantir
       Fin Si                    l'enregistrement des modifications.
  Jusqu’à ch = "fin"
  Fermer(F)
Fin

                                                                               4

Procédure Afficher(nph : Chaîne)
Début

     Ouvrir(nph, F, "r")
     Lire (F, ch)
     Ecrire(ch)
     Fermer(F)
Fin

Objet  Type/Nature                               Procédure Afficher(nph : Chaîne)
                                                 Début
F      Fichier texte
                                                      Ouvrir(nph, F, "r")
ch Chaine de caractères                               Tant que NON Fin_fichier(F) Faire

       Si on veut afficher le contenu ligne par            Lire_ligne(F, ch)
       ligne?                                              Ecrire_nl(ch)
                                                      Fin Tant que
                                                      Fermer(F)
                                                 Fin

                                                                                         5

IMPLEMENTATION EN PYTHON

                                                                           6
```

## [Exercices] Ex1-Remplissage_affichage_fichier_texte_Algo

```text
Algorithmique et Programmation
Remplissage & Affichage d’un fichier texte

                                                                                                                                                                         1

Enoncé :

On se propose de remplir et afficher le contenu d’un fichier texte de nom physique
"Destinations.txt" et de nom logique F par les villes visitées par un groupe de
touristes, à raison d’une ville par ligne.
La saisie se termine lorsque l’utilisateur saisit la chaine "fin" (en minuscule)

Travail demandé

1- Ecrire l’algorithme du programme principal .
2- Ecrire les algorithmes des modules envisagés.
N.B. :

- Les noms de villes sont enregistrés tels qu'ils ont été saisis (sans contrôle de saisie)
- La chaîne "fin" sert uniquement de marqueur d'arrêt : elle ne doit pas être enregistrée dans le
fichier.
- L’affichage des villes s’effectue ville par ville sur des lignes séparées.
- Dresser les éventuels tableaux de déclarations d’objets de chaque module.

                                                                                                   2

Solution Algorithmique            Procédure Remplir(nph : Chaîne)
                                  Début
Algorithme Circuit_Touristique
Début                               Ouvrir(nph, F, "w")
                                    Répéter
     nph ← "Destinations.txt"
     Remplir (nph)                       Lire(ch)
     Afficher (nph)                      Si ch ≠ "fin" Alors
Fin
                                               Ecrire_nl(F, ch)
Procédure Afficher(nph : Chaîne)         Fin Si
Début                               Jusqu’à ch = "fin"
                                    Fermer(F)
     Ouvrir(nph, F, "r")          Fin
     Lire (F, ch)
     Ecrire(ch)
     Fermer(F)
Fin

                                                                   3

Implémentation en Python
                                                                                                    4
```

## [Exercices] fichier 1 (2)

```text
Les fichiers texte                                                En python

    Ecriture :                             nom_logique.write(ch)

                         En algorithmique  Exemple :              Ecriture de la chaine ch sans retour à la ligne
                                                                  Ecriture de la chaine ch puis retour à la ligne
  Ecrire (nom_logique , ch)                F.write(ch)
  Exemple :                                F.write(ch + "\n")
  Ecrire (F , ch)
```

## [Exercices] fichier 2 (2)

```text
Les fichiers texte

                          Création , remplissage et affichage

On demande de faire l’algorithme d’un programme nommé « Programmation » qui permet de :

• Créer un fichier nommé physiquement « Liste.txt » et logiquement F
• Remplir le fichier F par les noms de N langages de programmation sachant que 2<N<30 à raison d’un langage par ligne.
• Afficher à l’écran le contenu du fichier. (Le nom de chaque langage sur une ligne)

Travail demandé:
  1- Faire l’algorithme du programme principal.
  2- Faire les algorithmes des modules envisagés.

On demande de faire l’algorithme d’un programme nommé « Programmation » qui permet de :

• Créer un fichier nommé physiquement « Liste.txt » et logiquement F
• Remplir le fichier F par les noms de N langages de programmation sachant que 2<N<30 à raison d’un langage par ligne.
• Afficher à l’écran le contenu du fichier. (Le nom de chaque langage sur une ligne)
```

## [Exercices] fichier 2

```text
Les fichiers de données (binaires)

            Création , remplissage et affichage

On demande de faire l’algorithme d’un programme nommé « Prog» qui permet de :

    • Créer un fichier binaire nommé physiquement « Liste.dat » et logiquement F
    • Remplir le fichier F par les informations de nb élèves sachant que 5≤nb<40 et

       chaque élève est un enregistrement ayant les champs suivants :

                           ELEVE

Champ       Signification                         Type

N      Nom                 Chaine

P      Prénom              Chaine

MG Moyenne Générale Réel (compris entre 0 et 20)

• Afficher à l’écran le nom et le prénom de chaque élève admis.

Travail demandé:
 1- Faire l’algorithme du programme principal.
 2- Faire les algorithmes des modules envisagés.
```

## [Magazines] mag_fichier texte_4SI_prog_meher_énoncé

```text
Algo & Prog

Bac Sciences de l’informatique

        Série : Les fichiers textes
                    - Enoncé -

                 TakiAcademy

Exercice 1 30 min 10 pts

On dispose d’un fichier texte ayant pour nom physique
« liste_verbes.txt » sauvegardé à la racine du lecteur
« D : » et contenant une liste de verbes en langue
française.

                                                        liste_verbes.txt – Exemple
                                                                 de contenu

En considère la « règle générale », les verbes en langues françaises ont les terminaisons
« er », « ir » et « er » et ceci consécutivement pour le premier, le deuxième ainsi que le
troisième groupe. * On ne traitera pas les cas particuliers

1. Ecrire l’algorithme d’un module intitulé « total_verbes » permettant à
   partir du fichier « liste_verbes.txt » de déterminer nombre total des
   verbes en infinitif.

2. Ecrire l’algorithme du module intitulé « groupe_verbes » permettant de
   déterminer le groupe de chaque verbe du fichier « liste_verbes.txt » et
   de placer chaque type de verbe dans un fichier correspondant à son
   groupe. (« G1.txt », « G2.txt » et « G3.txt »)

3. Ecrire l’algorithme du programme permettant à partir du fichier
   « liste_verbes.txt » d’afficher le nombre des verbes par groupe comme
   décrit ci-dessous

                          Résultat d’exécution et affichage

   LE FICHIER « LISTE_VERBES CONTIENT » 145 VERBES EN INFINITIF :

   GROUPE 1 : 45

   GROUPE 2 : 50

   GROUPE 3 : 50

    Exercice 2 35 min 10 pts

Pour le suivi des performances sportive une application
est utilisée pour enregistrer les données relatives à
chaque séance d’entrainement.

Ces données sont stockées dans un fichier intitulé
« mesures.csv » ou chaque ligne représente une séance
et contient les données collectées séparées par « , » :

Structure & données du fichier :

Durée, Fréquence cardiaque moyenne, Fréquence cardiaque maximale,

nombre de calories brulées)

Exemple du contenu du fichier « mesures.csv »

                                                                                      Séance N°1
                                                                  Durée = 60 minutes, Fréquence Cardiaque moyenne =
                                                                  110 bpm, Fréquence cardiaque maximale=130 bpm,
                                                                  calories brulées = 410 Calories

   Travail demandé :
          Ecrire les algorithmes des modules permettant de :
          - Calculer le nombre total des séances d’entrainement.
          - Afficher les informations de la séance au cours de laquelle ont été
              brulées le plus grand nombre de calories.
          - Calculer la moyenne des calories brulées dans toutes les
              séances.

Exercice 3 35 min 10 pts

Pour permettre la diffusion d’une émission payante, une chaine télévisée
transmet périodiquement aux récepteurs des abonnés, un fichier texte nommé
« F_Code.txt » généré selon le procédé suivant :

    1. On remplit aléatoirement une matrice carrée M de dimension NxN par des
        lettres majuscules.

    2. A partir de la matrice M, on génère un fichier texte nommé « F_Inter.txt » en
        parcourant la matrice M sous une forme circulaire ou chaque ligne du
        fichier contient la concaténation des valeurs des cases du même niveau en
        commençant de la case du coin haut à gauche, comme le montre l’exemple
        ci-après.

    3. On remplit le fichier « F_Code.txt » de la manière suivante :

         a. La première ligne contient l’équivalent de N *10 en caractère.

         b. Chacune des autres lignes contient les codes ASCII des caractères
              d’une ligne du fichier « F_Inter.txt », séparés par le caractère « # »

Exemple :

A partir de la matrice M de dimension 5x5 suivante on obtiendra le contenu du
fichier « F_Inter.txt » :

B B A K G  BBAKGREDKESSAAXF
F GME R    GMETREZV
XVGT E     G
AZ ERD
A S S E K

Le fichier « F_Code.txt » généré sera représenté comme suite :

2
66#66#65#75#71#82#69#68#75#69#83#83#65#65#88#70#
71#

Travail demandé :
Ecrire l’algorithme d’un programme modulaire permettant à partir d’un entier
aléatoire d’un seul chiffre de générer le fichier « F_Code.txt » selon les critères

définis précédemment.
```

## [Magazines] Magazine 1 les fichiers texte _ 2022_2023 _énoncé

```text
Algorithmique et programmation

   Classe : 4ème Sciences de l’informatique

            Série : Les fichiers (texte)

Un fichier est une structure de données pouvant contenir un ensemble de
données de façon permanente (≠temporaire). Chaque fichier est identifié par un
nom et enregistré sur un support de stockage physique (disque dur, flash disque,
carte mémoire, …)

L’avantage majeur des fichiers par rapport aux autres structures de données
(tableaux, matrices, …) est sa capacité à garder les données de façon
permanente.

L’utilisation d’un fichier ressemble beaucoup à l’utilisation d’un livre. Pour
utiliser un livre, vous devez d’abord le trouver (à l’aide de son titre), puis l’ouvrir.
Lorsque vous avez fini de l’utiliser, vous le refermez. Tant qu’il est ouvert, vous
pouvez y lire des informations diverses, et vous pouvez aussi y écrire des
annotations, mais généralement vous ne faites pas les deux à la fois. Dans tous les
cas, vous pouvez vous situer à l’intérieur du livre, notamment en vous aidant
des numéros de pages. Vous lisez la plupart des livres en suivant l’ordre normal
des pages, mais vous pouvez aussi décider de consulter n’importe quel
paragraphe dans le désordre. Tout ce que nous venons de dire des livres
s’applique également aux fichiers informatiques. Un fichier se compose de
données enregistrées sur votre disque dur, sur une carte mémoire, une clef USB
ou un CD.

1- En programmation, un fichier peut contenir des caractères, des chaines de
   caractères, des valeurs numériques, des enregistrements, … et possède 2
   noms : Un nom logique (utilisé en programmation) et un nom physique (sur
   lequel est enregistré le fichier).

2- En programmation, un fichier prend le type de son contenu pour cela on
   distingue deux types de fichiers : les fichiers texte et les fichiers de données
   (typés ou binaires)

Un fichier = une structure de données pouvant garder les données de façon permanente. On
distingue deux types de fichiers : …………………………. et les ……………………………………. (typés)

        • Ouverture :                                       Mode d’ouverture :
                                                               • "r" : (read) Lecture
                    En algorithmique                           • "w" : (write) Ecriture ou création
                                                               • "a" : (append) Ajout à la fin
Ouvrir("chemin\nom_physique", nom_logique,"mode")
                                                                            En python
Exemple :
Ouvrir("travail.txt", F ,"w")                      nom_logique=open(" chemin\nom_physique ", "mode")
                                                   Exemple :

                                                   F= open ("travail.txt", "w")

   • Fermeture :                                                     En python
                                                   nom_logique.close()
                    En algorithmique
Fermer(nom_logique)                                Exemple :
                                                   F.close()
Exemple :
Fermer(F)

• Lecture :

           En algorithmique                                         En python

Lire (nom_logique, ch)                                     ch=nom_logique.read()
                                                           Exemple :
Exemple :                                                  ch=F.read()
Lire(F, ch)
                        Lecture de la totalité d’un fichier

           En algorithmique                                         En python

Lire_ligne (nom_logique, ch)                       ch=nom_logique.readline()

                                                   Exemple :

Exemple :                                          ch=F.readline()

Lire_ligne(F, ch) Lecture d’une seule ligne du fichier et placer le curseur sur la ligne suivante

    • Ecriture :                                   En python

     En algorithmique       nom_logique.write(ch)
Ecrire (nom_logique, ch)
                            Exemple :           Ecriture de la chaine ch sans retour à la ligne
Exemple :                   F.write(ch)            Ecriture de la chaine ch puis retour à la ligne
Ecrire(F, ch)               F.write(ch + "\n")

• Test de Fin de fichier :

retourne Vrai si le pointeur est à la fin du fichier sinon elle retourne Faux.

En algorithmique                                   En python

Fin_fichier (nom_logique,)

Exemple :                   Pas de correspondance
Fin_fichier(F)

1 - Lorsque les opérations sur un fichier sont terminées, il faut le fermer en utilisant la
commande :

   Fermer(nom_logique)

Exercice 1  5 min

Un fichier texte contient des caractères « imprimables » et des espaces
organisés en lignes successives, ces lignes étant séparées les unes des
autres par un caractère spécial non imprimable appelé marqueur de fin de
ligne.

Dans un fichier texte, les informations sont lisibles par n’importe quel
éditeur de texte (Notepad, Bloc-Notes, Microsoft Word, …)

Déclaration d’un fichier texte:
Algorithmique :

En algorithmique                               Exemple

Tableau de Déclaration des Objets  TDO             Type / nature
                                        Objet  Fichier Texte
Objet       Type / nature
                                     F
nom_fichier Fichier Texte

Travail demandé :
On vous demande de déclarer algorithmiquement deux fichiers texte ayant les
noms logiques F1 et F2

Exercice 2  10 min

       Pour travailler avec les fichiers il est indispensable d’utiliser les
       commandes de manipulation des fichiers qui permettent l’ouverture, la
       fermeture, la lecture, l’écriture, … :

Travail demandé :
Compléter les pointillées par ce qui manque :

Exercice 3  30 min

On demande de faire l’algorithme d’un programme nommé classe qui permet :
• De créer un fichier texte nommé physiquement D:\liste.txt et logiquement F
• De remplir le fichier F par le nom et le prénom de N élèves à raison d’un élève par

    ligne sachant que 2<N<30.
• D’afficher le contenu du fichier. (élève par ligne)

Travail demandé :
   1- Faire l’algorithme du programme principal.
   2- Faire les algorithmes des modules envisagés.
   3- Implémenter votre programme en Python.

Exercice 4  45 min

On demande de faire l’algorithme d’un programme nommé « Exercice » qui
permet de :
• Créer un fichier nommé physiquement D:\liste_eleves.txt et logiquement F
• Remplir le fichier F par la liste de N élèves ainsi que leurs moyennes générales

   obtenues en fin d’années à raison d’un élève par ligne sachant que :
- N est le nombre d’élèves d’une classe et doit être compris entre 5 et 39.
- Le nom est le prénom est une chaine formée uniquement par des lettres

   alphabétiques et peut contenir aussi des espaces.
- La moyenne générale est un réel compris entre 0 et 20.
- Le nom et le prénom doivent être séparés de la moyenne par l’astérisque "*"
• Afficher le nom, le prénom et la moyenne de chaque élève ainsi que le

   pourcentage des admis et celui des redoublants.

Travail demandé :
1- Compléter l’algorithme du programme principal suivant ainsi que le TDOG,

   sachant que :
• ch désigne le nom physique du fichier
• La procédure saisir permet la saisie de N (N est le nombre d’élèves)
• La procédure remplir permet de remplir le fichier F en respectant les

   conditions données.
• La procédure afficher termine le reste du programme en affichant la liste de

   élèves admis ainsi que les pourcentages des admis et des redoublants.

Algorithme du programme principal  TDOG            Type / nature
                                      Objet   entier
ALGORITHME ………………                             chaine de caractères
DEBUT                               N         Procédure
 ch ……………….                        ch        ………….
 ……………….….. (N)                     saisir    ……………
 remplir(ch , .…….)                 remplir
 afficher(……..…….)                  afficher
FIN

2- Faire les algorithmes des modules du programme principal.
3- Donner le script Python de votre programme

Exercice 5  10 min

Pour chaque code donner le contenu final du fichier exercice.txt :
                      Le contenu du fichier exercice.txt

            Le contenu du fichier exercice.txt

Exercice 6                   30 min

Soit un fichier texte rempli par les informations d’un ensemble d’élèves (le
nombre d’élèves n’est pas connu à l’avance mais ne dépasse pas 40). Sur chaque
ligne du fichier on inscrit le nom et le prénom d’un élève suivi du signe « = » suivi
de sa moyenne générale obtenue à la fin d’année comme le montre l’exemple.

Le fichier avant le tri :            Le fichier après le tri :

      Anis ELBAHI=17.45                1 Yassine ELBAHI=19.20
      Kamel GARROUCH=14.20             2 Ines CHEMLI=18.36
      Olfa TOUNSI=9.27                 3 Anis ELBAHI=17.45
      Ines CHEMLI=18.36                4 Kamel GARROUCH=14.20
      Yassine ELBAHI=19.20             5 Amira BEN SALAH=11.36
      Amira BEN SALAH=11.36            6 Khaled SAYEDI=10.00
      Khaled SAYEDI=10.00              7 Olfa TOUNSI=9.27

On désire trier la liste des élèves par ordre de mérite c’est-à-dire en commençant
par celui ayant la moyenne la plus élevée jusqu’à celui ayant la moyenne la plus
faible en inscrivant devant chaque élève son rang comme le montre l’exemple.
Le programme doit à la fin afficher le contenu du fichier trié.

NB :
   1- Pour faire le tri vous pouvez suivre les étapes suivantes :
    1.1 Transférer le contenu du fichier vers un vecteur d’enregistrements
            sachant que chaque enregistrement doit être formé de 2 champs :
               * le premier de type chaine : pour contenir le nom et le prénom
               * le deuxième de type réel pour contenir la moyenne générale
    1.2 Trier le contenu du vecteur d’enregistrement par ordre décroissant en
            se basant sur la moyenne générale
    1.3 Transférer le contenu du vecteur d’enregistrements après le tri vers le
            fichier.
   2- Utiliser le tri par sélection pour résoudre le problème.

Travail demandé :
   1- Lancer l’editeur de texte disponible sur votre machine et saisir le contenu
       du fichier de départ et enregistrer-le sous le nom « liste.txt »
   2- Faire le programme Python permettant de résoudre le problème.

Exercice 7  30 min

On désire faire un programme Python qui permet de :
1- Remplir un fichier texte mots.txt par des chaines de caractères à raison d’une

   chaine par ligne. (La saisie s’arrête une fois la réponse à la question ''autre
   saisie O/N ? '' est ''N'' ou ''n''). Sachant que chaque chaine de caractères doit
   être non vide et formée uniquement par des lettres minuscules.

2- Afficher à l’écran toutes les chaines palindromes qui se trouvent dans le
   fichier mots.txt à raison d’une chaine par ligne.

NB : Une chaine palindrome est une chaine qui peut être lue de droite à gauche
ou de gauche à droite.

Exemples de chaines palindromes :
                                       radar, aziza, sos, azza, ….
```

## [Magazines] Magazine les fichiers binairee_ 2024 _énoncé

```text
Algorithmique et programmation

   Classe : 4ème Sciences de l’informatique

       Série : Les fichiers (de données)

Un fichier est une structure de données pouvant contenir un ensemble de
données de façon permanente (≠temporaire). Chaque fichier est identifié par un
nom et enregistré sur un support de stockage physique (disque dur, flash disque,
carte mémoire, …)

L’avantage majeur des fichiers par rapport aux autres structures de données
(tableaux, matrices, …) est sa capacité à garder les données de façon
permanente.

L’utilisation d’un fichier ressemble beaucoup à l’utilisation d’un livre. Pour
utiliser un livre, vous devez d’abord le trouver (à l’aide de son titre), puis l’ouvrir.
Lorsque vous avez fini de l’utiliser, vous le refermez. Tant qu’il est ouvert, vous
pouvez y lire des informations diverses, et vous pouvez aussi y écrire des
annotations, mais généralement vous ne faites pas les deux à la fois. Dans tous les
cas, vous pouvez vous situer à l’intérieur du livre, notamment en vous aidant
des numéros de pages. Vous lisez la plupart des livres en suivant l’ordre normal
des pages, mais vous pouvez aussi décider de consulter n’importe quel
paragraphe dans le désordre. Tout ce que nous venons de dire des livres
s’applique également aux fichiers informatiques. Un fichier se compose de
données enregistrées sur votre disque dur, sur une carte mémoire, une clef USB
ou un CD.

1- En programmation, un fichier peut contenir des caractères, des chaines de
   caractères, des valeurs numériques, des enregistrements, … et possède 2
   noms : Un nom logique (utilisé en programmation) et un nom physique (sur
   lequel est enregistré le fichier).

2- En programmation, un fichier prend le type de son contenu pour cela on
   distingue deux types de fichiers : les fichiers texte et les fichiers de données
   (typés ou binaires)

Un fichier = une structure de données pouvant garder les données de façon permanente. On
distingue deux types de fichiers : les fichiers texte et les fichiers de données (typés)

        • Ouverture :                                       Mode d’ouverture :
                                                               • "rb" : (read) Lecture
                    En algorithmique                           • "wb" : (write) Ecriture ou création
                                                               • "ab" : (append) Ajout à la fin
Ouvrir("chemin\nom_physique", nom_logique,"mode")
                                                                            En python
Exemple :
Ouvrir("travail.txt", F ,"wb")                     nom_logique=open(" chemin\nom_physique ", "mode")

                                                   Exemple :
                                                   F= open ("travail.txt", "wb")

   • Fermeture :                                                     En python
                                                   nom_logique.close()
                    En algorithmique
Fermer(nom_logique)                                Exemple :
Exemple :                                          F.close()
Fermer(F)
                                                                       En python
   • Lecture :                                        from pickle import *
                                                      objet=load(nom_logique)
                      En algorithmique                Exemple :
 Lire (nom_logique, objet)                            from pickle import *
                                                      x=load(f)
 Exemple :
 Lire(f, x)

    • Ecriture :                                                    En python
                                        from pickle import *
            En algorithmique            dump(objet, nom_logique)
Ecrire (nom_logique, objet)
                                        Exemple :
Exemple :                               from pickle import *
Ecrire(F, x)                            dump(x,F)

• Test de Fin de fichier :

retourne Vrai si le pointeur est à la fin du fichier sinon elle retourne Faux.

En algorithmique           En python

Fin_fichier (nom_logique)

Exemple :
Fin_fichier(F)

1 - Lorsque les opérations sur un fichier sont terminées, il faut le fermer en utilisant la
commande :

   Fermer(nom_logique)

                                                                               Mode d’ouverture d’un fichier :

Exercice 1         5 min

Soit l’enregistrement eleve suivant:

                                      ELEVE

Champ       Signification                        Valeur
    c
   n        Code                      Entier
   p
    g       Nom                       Chaine de caractères
  mg
            Prénom                    Chaine de caractères

            Genre                     Caractère

            Moyenne Générale Réel

On vous demande de déclarer en algorithmique un fichier d’élève portant le nom
logique F.

Exercice 2          20 min

On vous demande de faire le programme python permettant de :
1- Remplir un fichier de données nommé physiquement « nombres.dat » et
logiquement « F » par tous les nombres de 1 à 1000.
2- Afficher à l’écran tous les nombres du fichier F en mentionnant devant
chaque nombre parfait le message « est parfait »

NB : un nombre est dit parait s’il est égal à la somme de tous ses diviseurs autre
que lui-même.

6,28,496 sont des exemples de nombres parfaits : 6 est parfait car 6=1+2+3

Exercice 3  45 min

Soit l’algorithme « Tri_insertion » suivant permettant de trier par ordre
croissant un tableau T rempli par N entiers.

Procédure Tri_insertion (@T : TAB , N : entier)
Début

  Pour i de 1 à N-1 faire

        V  T[i]
         ji

       Tant que (T[j-1]>V) et (j>0) faire
               T[j] T[j-1]
               j j-1

        Fin tant que

       T[j] V

  Fin pour
Fin

On vous demande de faire le programme Python permettant de :
1- Remplir un fichier F « classe.dat » par les informations de N élèves sachant
que 2<N<10 et l’élève est un enregistrement présentant les caractéristiques
suivantes :

Champ         Signification  ELEVE
id     Identifiant                                   Type
no     Nom
pr     Prénom                   Entier
mg     Moyenne Générale         Chaine formée par des lettres alphabétiques
                                Chaine formée par des lettres alphabétiques
                                Réel compris entre 0 et 20

2- Trier le contenu du fichier par ordre décroissant en utilisant le tri par insertion.
3- Afficher les élites de la classe (les élèves ayant une moyenne générale ≥15)

NB : pour faire le tri du fichier il faut suivre les étapes suivantes :
    1- Transférer le contenu du tableau vers un tableau d’enregistrements.
    2- Trier le contenu du tableau T par ordre décroissant
    3- Transférer le contenu du tableau trié vers le fichier.
```

## [Magazines] Magazine_4si-prog-Les fichiers(Résumé)-meher_ben_salah_08_10_2024

```text
Algo & Prog

Bac Sciences de l’informatique

            Résumé du chapitre

        « Les fichiers »

                 TakiAcademy

             SOMMAIRE

Utilité des fichiers
Les types de fichiers
Le nom physique, le nom logique ?
Les actions appliquées sur les fichiers

      Ouverture & fermeture
      Ecriture & remplissage
      Lecture
      Transferts & Tris
      Suppression des données

Application en Python

Utilité des fichiers :

Les fichiers offrent un moyen pour sauvegarder sur un support de stockage les
données manipulées par un programme de façon permanente.

En effet, dans nos programmes créés antérieurement à ce chapitre, les données saisies par
l’utilisateur seront perdues à la fin de l’exécution du programme. Cela est dû au fait que nous
manipulions des données directement dans la mémoire centrale (R.A.M.) qui est volatile.

- A l’inverse des tableaux, les fichiers n’ont pas une taille limite.
- Le programme officiel ne traite que les fichiers à accès séquentiel.

Les types de fichiers :

On distingue deux types de fichiers :

      - Les fichiers textes : constitués de caractères lisibles et compréhensibles

           par l’humain, comme des lettres, des chiffres, des symboles de
           ponctuation, des retours à la ligne.

           Les fichiers textes peuvent porter les extensions .txt - .csv - .log …

       - Les fichiers binaires : Constitués de séquences d’octets, représentant
           des données sous une forme non lisible directement par l’humain.

       ➢ Les fichiers binaires sont des fichiers typés : toutes les données qui y sont
           sauvegardées doivent être toutes du même type (Entiers, caractères,
           tableaux, enregistrements, ...)

       ➢ Pour être lus, les fichiers binaires nécessitent un programme spécifique.
       ➢ Les fichiers binaires peuvent porter les extensions : .docx - .pdf - .dat

Aperçu d’un fichier texte  Aperçu d’un fichier binaire
     dans Bloc-notes             dans Bloc-notes

Noms physiques & noms logiques

Lorsqu’on manipule des fichiers, on utilise souvent deux types de noms : les noms
physiques et les noms logiques.

                    - Le nom physique : C’est le nom exact du fichier tel qu’il est stocké sur le
                       disque dur. Il peut inclure le chemin d’accès complet.
                       Exemples :
                           « C :\4SI\taki.dat » : nom physique représentant le chemin complet
                           (chemin absolu).
                           « taki.dat » : nom physique d’un fichier qui sera sauvegardé dans le
                           même répertoire du programme (fichier .py).

                    - Le nom logique : Lorsqu’un programme ouvre un fichier, celui-ci sera
                       chargé dans la RAM pour accélérer les opérations de lecture et écriture.
                       (La RAM est beaucoup plus rapide que les disques).

                    Comme les variables, chaque objet chargé dans la RAM doit être reconnu
                    par son nom. Le nom logique est donc le nom de la variable représentant
                    le fichier dans la mémoire.

Les actions appliquées sur les fichiers

                    Ouverture

                                Fichiers textes                    Fichiers binaires

Algorithme          Ouvrir (« Chemin\Nom_physique », Nom_logique, « Mode »)
  Python
                    ** pas de bibliothèque à importer**            from pickle import load, dump
  Modes             Nom_logique=open (‘Nom_physique’ , ‘Mode’)     Nom_logique=open (‘Nom_physique’ ,
                                                                   ‘Mode’)

                    • « r » : Lecture                              • « rb » : Lecture
                    • « w » : Ecriture (création / suppression du  • « wb » : Ecriture (création /
                    contenu)                                       suppression du contenu)
                    • « a » : Ajout à la fin du fichier            • « ab » : Ajout à la fin du fichier

Attention Exemples  Algorithme  Ouvrir("taki.txt",f,a)             Ouvrir("taki.dat ", f,"ab")

                    Python      f=open("taki.txt","a")             f=open("taki.dat","ab")

                    1.Les bibliothèques numpy et pickle disposent toutes deux d'une fonction nommée load,
                    utilisées simultanément peut mener à des erreurs dans le programme.
                    2. Bien qu’en Python le mode « a » permet de créer le fichier s’il n’existe pas, seul le mode « w » est
                    autorisé lors de la création.

Fermeture

                 Fichiers textes       Fichiers binaires               Exemples

Algorithme               Fermer (Nom_logique)                          Fermer(f)

Python                   Nom_logique.close ()                          f.close()

Attention : La fermeture du fichier est obligatoire dans l’algorithme et dans le programme python
* La fermeture garantit que toutes les modifications sont enregistrées dans le fichier

Ecriture & remplissage

Algorithme                   Fichiers textes                     Fichiers binaires
  Python                                                 Ecrire (Nom_logique , Variable)
                       Ecrire(Nom_logique , ch)
                 Ecriture à la fin de la ligne courante  dump (Variable , Nom_logique)

                     Ecrire_nl (Nom_logique , ch)
                   Ecriture dans une nouvelle ligne

                        Nom_logique.write(ch)
                 Ecriture à la fin de la ligne courante

                    Nom_logique.write(ch + "\n")
                   Ecriture dans une nouvelle ligne

Exemple 1 : Remplissage ligne par ligne d’un fichier texte avec N chaines de
caractères :

Méthode 1                                                                           Méthode 2

procédure remplir(nph:chaine,       N:entier)  procédure remplir(@f :fichier texte,
début                                          N:entier)
                                               début
         ouvrir(nph, f, "w")
         Pour i de 0 à N-1 faire                        ouvrir("nom_fichier.txt",f,"w")
                                                        Pour i de 0 à N-1 faire
                   Lire(ch)
                   Ecrire_nl(f,ch)                                Lire(ch)
         Fin pour                                                 Ecrire_nl(f,ch)
         fermer(f)                                      Fin pour
fin                                                     fermer(f)
                                               fin

                                               • Le passage par adresse est obligatoire quel que
                                               soit le mode d’accès

Exemple 2 : Remplissage d’un fichier d’enregistrements représentant N élèves, ou
chaque élève est caractérisé par son nom et sa moyenne.

procédure remplir(nph:chaine, N:entier)        procédure remplir(@f :fiche, N:entier)

début                                          début

ouvrir(nph, f, "wb")                                     ouvrir("nom_fichier.dat", f, "wb")

Pour i de 0 à N-1 faire                                  Pour i de 0 à N-1 faire

            lire(e.nom)                                   lire(e.nom)

            répéter                                       répéter

                 lire(e.moyenne)                                   lire(e.moyenne)

            jusqu'à 0 ≤ e.moyenne ≤20                     jusqu'à 0 ≤ e.moyenne ≤20

            Ecrire(f,e)                                   Ecrire(f,e)

Fin pour                                                 Fin pour

      fermer(f)                     Méthode 1        fermer(f)                      Méthode 2
fin                                            fin

      Lecture                           Fichiers textes                   Fichiers binaires

Algorithme                           Lire (Nom_logique, ch) :        Lire (Nom_logique, Variable)
  Python                         Lecture de la totalité du fichier
                                 Lire_ligne (Nom_logique, ch) :     Variable = load (Nom_logique)
                              .
                                      Lecture ligne par ligne

                                     Nom_logique.read(ch) :
                                 Lecture de la totalité du fichier

                                   Nom_logique.readline(ch)
                                      Lecture ligne par ligne

Exemple 1 : Lecture et affichage ligne par ligne du contenu d’un fichier texte

Méthode 1                                        Méthode 2

procédure affiche(nph:chaine)            faire  procédure affiche(@f :fichier texte)
début                                           début

         ouvrir(nph, f, "r")                             ouvrir("nom_fichier.txt", f, "r")
         Tant que NON(fin_fichier(f))                    Tant que NON(fin_fichier(f)) faire

                   Lire_ligne(f,ch)                                Lire_ligne(f,ch)
                   Ecrire_nl(ch)                                   Ecrire_nl(ch)
         Fin Tant que                                    Fin Tant que
         fermer(f)                                       fermer(f)
fin                                             fin

Exemple 2 : Lecture et affichage du contenu d’un fichier d’enregistrements
représentant les informations d’un nombre d’élèves (Elève = nom, moyenne)

Méthode 1                                        Méthode 2

procédure affiche(nph:chaine)                   procédure affiche(@f :fiche)
début                                           début

         ouvrir(nph, f, "rb")                            ouvrir("nom_fichier.dat", f, "rb")
         Tant que NON(fin_fichier(f)) faire              Tant que NON(fin_fichier(f)) faire

                   Lire(f,e)                                       Lire(f,e)
                   Ecrire(e.nom," ",e.moyenne)                     Ecrire(e.nom, " ",e.moyenne)
         Fin Tant que                                    Fin Tant que
      fermer(f)                                          fermer(f)
fin                                             fin

* e est un enregistrement de type Elève

Tri d’un fichier

Exemple : Trier dans un ordre croissant selon la moyenne un fichier
d’enregistrements représentant un nombre d’élèves (Elève = nom,
moyenne).

Pour trier un fichier, il faut :

   1. Charger son contenu dans un tableau.

   2. Trier le tableau dans l’ordre demandé.

   3. Effacer le contenu du fichier et le remplir à partir du tableau.

procédure tri(nph:chaine)          faire
début

      ouvrir(nph, f, "rb")
      i ← 0
      Tantque NON(fin_fichier(f))

               Lire(f,T[i])
               i ← i + 1
      Fin Tant que
      fermer(f)

n ← i
tri_bulles(T,n)

      ouvrir(nph, f, "wb")
      Pour i de 0 à n-1 faire

              Ecrire(f,T[i])
      Fin Pour
      fermer(f)
fin

* Tri_bulles : module à développer

Suppression de données

Exemple : supprimer depuis un fichier d’enregistrements représentant un
nombre d’élèves (Elève = nom, moyenne) tous les élèves dont la moyenne
est inférieure à 10.

Pour supprimer des données depuis un fichier, il faut :

   1. Charger tout le contenu du fichier dans une structure temporaire
       (tableau ou fichier).

   2. Effacer le contenu du fichier.

   3. Remplir de nouveau le fichier à partir de la structure temporaire par les
       données à conserver.

procédure supprimer(nph:chaine)
début

      ouvrir(nph, f, "rb")
      ouvrir("temp.dat", ft, "wb")

Tantque NON(fin_fichier(f))  faire
        Lire(f,e)
        Ecrire(ft,e)

Fin Tant que
fermer(f)
fermer(ft)

ouvrir(nph, f, "wb")
ouvrir("temp.dat", ft, "rb")

       Tantque NON(fin_fichier(ft)) faire
               Lire(f,e)
               Si e.moyenne ≥ 10 alors
                       Ecrire(f,e)
               Fin si

      Fin Tant que
      fermer(f)
      fermer(ft)
fin

                    APPLICATION EN PYTHON

Ecrire en Python un programme permettant de :

       1. Saisir un nombre d’élèves N compris entre 5 et 20.
       2. Remplir un fichier binaire intitulé « liste.dat » par les informations de N

           élèves (Nom_prénom : Chaine de caractères, Moyenne générale : réel
           compris entre 0 et 20)
       3. Afficher le contenu du fichier.
       4. Calculer et afficher la moyenne de la classe.
       5. Transférer les données des élèves non admis dans un deuxième fichier
           intitulé « non_admis.dat »
       6. Supprimer depuis le fichier « liste.dat » tous les élèves non admis.

     from pickle import load, dump
     from numpy import array

     def saisir():
            n=int(input("Donner le nombre d'eleves : "))
            while not 5<=n<=20 :
                  print("Erreur ! nombre invalide")
                  n=int(input("Donner le nombre d'eleves : "))
            return n

     def remplir(nph,n):
            f=open(nph,"wb")
            for i in range(n):
                  e=dict(nom_prenom=str,moyenne=float)
                  e["nom_prenom"]=input("Donner le nom : ")
                  e["moyenne"]=float(input("Donner la moyenne : "))
                  while not 0<=e["moyenne"]<=20 :
                         print("Moyenne incorrecte !")
                         e["moyenne"]=float(input("Donner la moyenne : "))
                  dump(e,f)
            f.close()

def afficher(nph):                                  def supprimer(nph):
   f=open(nph,"rb")                                       t=array([dict(nom_prenom=str,
   fin_fichier=False                                                          moyenne=float)]*20)
   while not fin_fichier :                                f=open(nph,"rb")
      try:                                                i=0
           e=load(f)                                      fin_fichier = False
           print(e["nom_prenom"],":",e["moyenne"])        while not fin_fichier:
      except:                                                    try :
           fin_fichier =True                                           t[i]=load(f)
   f.close()                                                           i=i+1
                                                                 except:
def calc_moyenne(nph):                                                 fin_fichier = True
      f=open(nph,"rb")                                    f.close()
      s=0                                                 f=open(nph,"wb")
      nb=0                                                n=i
      fin_fichier = False                                 for i in range(n):
      while not fin_fichier:                                     if t[i]["moyenne"]>=10:
             try:                                                      dump(t[i],f)
                   e=load(f)                              f.close()
                   nb=nb+1
                   s=s+e["moyenne"]                 #PP
             except :
                   fin_fichier = True               n=saisir()
      print("La moyenne de la classe = ", s/nb)     nph="liste.dat"
      f.close()                                     nph1="non_admis.dat"
                                                    remplir(nph,n)
def transfert(nph,nph1):                            afficher(nph)
      f=open(nph,"rb")                              calc_moyenne(nph)
      f1=open(nph1,"wb")                            transfert(nph,nph1)
      fin_fichier = False                           supprimer(nph)
      while fin_fichier == False :                  afficher(nph)
             try :
                   e=load(f)
                   if e["moyenne"]<10 :
                          dump(e,f1)
             except :
                   fin_fichier = True
      f.close()
      f1.close()
```
