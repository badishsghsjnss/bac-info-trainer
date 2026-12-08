# Taki Academy — STI — Gestion de données (SQL)

> Texte extrait automatiquement des PDF Taki (usage personnel). Mise en page approximative : les formules et figures exactes sont dans le PDF.

> 3 PDF scannés ou manuscrits ne sont pas transcrits (à transcrire si besoin) :

> - Magazines\Resumé LMD.pdf
> - Magazines\Resumé_BDR.pdf
> - Magazines\Resumé_LDD.pdf

---

## [Cours] 1-Notion de donnée et d'information

```text
Concepts fondamentaux d’une base de
          données relationnelle

                Notion de donnée et
                     d’information

      SNeocttioionnd1e :doNnontéieonectodm’ipntfaobrlmeation

C’est quoi une donnée ?

    ➢ Une donnée est une description élémentaire d’une chose, d’un événement,
        d’une situation, etc…

    ➢ Elle est conservée ou classée sous différentes formes : papier, numérique
        (texte, image, son, …)

    ➢ Le processus d’enregistrement des données dans une mémoire (fiche,
        ordinateur, …) s’appelle : la mémorisation

SNeocttioionnd1e :doNnontéieonectodm’ipntfaobrlmeation

Exemples de données

Marque d’une         Nom d’une                          Prénom d’une
    voiture           personne                             personne

  Puissance          Donnée                                       Numéro de
d’une voiture                                                      téléphone

Logo d’une           Désignation                           Prix d’un
entreprise           d’un produit                            article

       SNeocttioionnd1e :doNnontéieonectodm’ipntfaobrlmeation

L’information c’est quoi ?

     Le regroupement de plusieurs données et leur rattachement à un contexte
     (situation, condition) donne naissance à une information.

Exemple :  Ahmed, Tounsi,  Regroupement et
            20/05/2006,    mise en contexte
                 18/20                          Elève
                                             Information
              Données

       SNeocttioionnd1e :doNnontéieonectodm’ipntfaobrlmeation

Eléments constituant une information

     ➢ Les données sont regroupées selon leur appartenance à un objet du monde
         réel, L’ensemble d’objets homogènes constitue une entité.

     ➢ Une entité est décrite par un ensemble d’attributs (propriétés), chaque
         attribut prend ses valeurs dans un ensemble appelé domaine.

     ➢ L’information peut provenir de deux ou plusieurs entités reliées entre elles
         par ce qu’on appelle association.

SNeocttioionnd1e :doNnontéieonectodm’ipntfaobrlmeation

 Eléments constituant une information
Exemples :

Objet (Entités)                 Information                            Valeur(s)
     Personne
                      Propriétés (Attributs)            Ben Salah, Tounsi, …
      Voiture                                           Farah, Sami, …
                 Nom                                    10/05/2006, 14/08/2008, …
                 Prénom                                 55 200 000, 98 100 100, …
                 Date de naissance
                 Numéro de téléphone                    2500 TU 120, 5500 TU 132, …
                                                        Peugeot, Renault, Audi, ..
                 Immatricule                            308, Clio, A4, …
                 Marque                                 5ch, 4ch, 7ch
                 Modèle
                 Puissance

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 10-Notion de clé primaire

```text
Structure d’une base de données
            relationnelle

        Notion de clé primaire

    NSoetciotinonde1 c:léNportiimonaicreomptable

Mise en situation

Soit la table ELEVE qui représente la liste des élèves dans un lycée

NomElev  PrenomElev  DateNaiss                            AdrElev          TelElev

Mabrouk      Salma   18/11/2008                   11, rue liberté Tunis  99 100 000

Tounsi   Sami        24/05/2006                   25, rue jasmins Tunis 50 111 000

Béji     Imène       06/03/2007                   3, rue cartage Tunis   22 999 000

Mabrouk  Salma       17/05/2005                   9, rue des jardins Tunis 20 200 000

Question : Quelle est la date de naissance de l’élève Mabrouk Salma ?
Réponse : 18/11/2008 ou 17/05/2005 ?

 NSoetciotinonde1 c:léNportiimonaicreomptable

Constatation

 On peut avoir plusieurs élèves qui portent le même nom, prénom, adresse, …
 Les champs de la table ELEVE ne peuvent pas identifier chaque élève de

   manière unique par rapport aux autres élèves.

Solution  Il faut ajouter un nouveau champ qui permet d’identifier de
          façon unique chaque enregistrement de la table ELEVE

           Le numéro d’inscription de l’élève par exemple

NSoetciotinonde1 c:léNportiimonaicreomptable

Conclusion

                   La table ELEVE devient

NumElev  NomElev   PrenomElev  DateNaiss                AdrElev           TelElev

 100101  Mabrouk       Salma   18/11/2008       11, rue liberté Tunis   99 100 000
 100102    Tounsi       Sami   24/05/2006      25, rue jasmins Tunis    50 111 000
 100103      Béji      Imène   06/03/2007       3, rue cartage Tunis    22 999 000
 100104                Salma   17/05/2005     9, rue des jardins Tunis  20 200 000
         Mabrouk

                   C’est la notion de clé primaire

NSoetciotinonde1 c:léNportiimonaicreomptable

Définition

 La clé primaire d’une table est une colonne ou un groupe de colonnes permettant
   d’identifier de façon unique chaque ligne de la table.

 La connaissance de la valeur de la clé primaire permet de connaître sans
   ambiguïté (doute, hésitation) les valeurs des autres colonnes de la table.

NSoetciotinonde1 c:léNportiimonaicreomptable

Exemples

cocher chaque case permettant d'identifier d'une manière unique chacune des

entités suivantes :

Citoyen   Nom        Prenom  N° CIN           Age  Adresse Téléphone
                                X

Voiture Marque Modèle        N° Immatriculation    Puissance Couleur
                                        X

Etudiant  Nom        Prenom  N° CIN           Age Adresse N° Carte Etudiant
                                X                                               X

NSoetciotinonde1 c:léNportiimonaicreomptable

Remarques

 Chaque table doit comporter une et une seule clé primaire.
 Dans une même table on peut avoir deux ou plusieurs colonnes qui peuvent jouer

   le rôle de clé primaires. Dans ce cas on doit choisir une parmi toutes ces
   colonnes.
 Les colonnes qui constituent la clé primaire sont obligatoires.
 Pour distinguer une colonne qui fait partie de la clé primaire des autres
   colonnes, on la souligne, ou on la met en gras.

NSoetcitoinonde1 c:léNportimonaicroemptable

 Lexique

En français    En anglais   En arabe         Synonymes
Clé primaire  Primary key                    Identifiant
                           ‫مفتاح أساسي‬

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 11-Liens entre tables

```text
Structure d’une base de données
            relationnelle

           Liens entre tables

  SecLtioen s1e:ntNreottioanblceosmptable

Introduction

  Une base de données est la représentation d'un ou de plusieurs domaines
    composés chacun d'un ensemble de sujets (ou entités).

  Les différents sujets de chaque domaine sont généralement inter-reliés par
    des liens (ou associations).

  Les liens entre les sujets doivent se retrouver dans la base de données.

SecLtioen s1e:ntNreottioanblceosmptable

Exemple

  Un élève appartient à une classe                              Table CLASSE
Dans une classe, il y a plusieurs élèves  1 CodeClasse DesClasse CodeSection

                                          CL01        3SI1                    S01
                 La table CLASSE est CL02 4SI1 S01

                 appelée : Table mère     CL03        4EG1                    S02

                 Table ELEVE

NumElev  Nom     Prenom   DateNaiss       CodeClasse  ∞
 100101  Tounsi   Lamia  11/05/2008           CL01
 100102   Jerbi  Amine   24/06/2007           CL02      La table ELEVE est
 100103  Korbi   Rahma   05/09/2007           CL02     appelée : Table fille

 SecLtioen s1e:ntNreottioanblceosmptable

Définition

 Un lien entre deux tables A et B est représenté par l’ajout dans la table B
   d’une nouvelle colonne correspondante à la clé primaire de la table A. Cette
   nouvelle colonne est appelée Clé étrangère.

 Le lien entre deux tables est orienté de la table fille vers la table mère. On
   dit que la table fille se réfère à la table mère.

 SecLtioen s1e:ntNreottioanblceosmptable

Remarques

 Une table peut comporter zéro, une ou plusieurs clés étrangères.
 Une clé primaire peut être référencé par zéro, une ou plusieurs clés étrangères.
 Il est recommandé que le nom de la colonne qui est une clé étrangère soit

   identique au nom de la colonne de la clé primaire au quel elle se réfère.
 Le nom de la clé étrangère doit être suivi du symbole dièse (#).

SecLtioenns1e:ntNreottioanblceosmptable

Lexique

 En français    En anglais   En arabe           Synonymes
Clé étrangère  Foreign key
                            ‫مفتاح خارجي‬         Référence,
                                         Contrainte d’intégrité

                                               référentielle

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 12-Les types de liens

```text
Structure d’une base de données
            relationnelle

         Les types de liaisons

SLeecstitoynp1es: dNeoltiaioisnocnosmptable

Liaison de type [1:1] (un à un)

Une association de type un-à-un détermine que pour chaque enregistrement d'une

table, il ne peut y avoir que zéro ou un enregistrement d'une autre table qui lui soit

lié.       Un directeur dirige               un seul lycée
                                             par un seul directeur
  Exemple

           Un lycée              est dirigé

                        DIRECTEUR                          LYCEE

                     NumDir        1 CodeLycee
                     NomDir                      NomLycee
                     PrenDir                     Adresse
                     TelDir
                                          1 NumDir#

SLeecstitoynp1es: dNeoltiaioisnocnosmptable

Liaison de type [1:N] (un à plusieurs)

Une association de type un à plusieurs détermine que pour chaque enregistrement

d'une table, il peut y avoir plusieurs enregistrements d'une autre table qui lui sont

liés.

Exemple  Un élève  est inscrit          dans un seul lycée
         Un lycée  contient             plusieurs élèves

                          LYCEE                                 ELEVE

                   CodeLycee            1 NumEleve
                   NomLycee                           NomEleve
                   AdrLycee                           AdrEleve
                   TelLycee
                                               ∞ CodeLycee#

SLeecstitoynp1es: dNeoltiaioisnocnosmptable

Liaison de type [N:M] (plusieurs à plusieurs)

Une association de type plusieurs à plusieurs détermine que chaque

enregistrement d'une table A peut être associé à plusieurs enregistrements d'une

table B et qu’un enregistrement de la table B peut être associé à plusieurs

enregistrements de la table A.

Exemple 1  Un client    peut louer             N voitures
           Une voiture  est louée par          M clients

Exemple 2  Un élève      peut emprunter        N livres
           Un livre     est emprunté par       M élèves

      SLeecstitoynp1es: dNeoltiaioisnocnosmptable

Liaison de type [N:M] (plusieurs à plusieurs)
      La liaison de type plusieurs à plusieurs donne naissance à une troisième table qui
      reçoit les clés primaires des deux tables liées.

      CLIENT  1                                                    VOITURE

CodeClient                             LOUER          1 ImmatVoiture
NomClient              ∞                                    Marque
AdrClient                                                   Modele
TelClient                    CodeClient#                    Puissance
                             ImmatVoiture#
                             DateLocation     ∞
                             DateRetour

      SLeecstitoynp1es: dNeoltiaioisnocnosmptable

Liaison de type [N:M] (plusieurs à plusieurs)

Extrait de données de la table LOUER

CodeClient  ImmatVoiture                           DateLocation  DateRetour
   CL001    4500 TU 220                            10/02/2024    15/02/2024
   CL002    8900 TU 235                            14/02/2024    17/02/2024
   CL003    4500 TU 220                            17/03/2024    19/03/2024
   CL001    3800 TU 240                            05/05/2024    10/05/2024
   CL002    6200 TU 230                            14/06/2024    24/06/2024
   CL001    4500 TU 220                            09/09/2024    13/09/2024

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 13-Les contraintes d'integrité

```text
Structure d’une base de données
            relationnelle

   Notion de contrainte d’intégrité

    LSeescctioonntr1ai:ntNesotdio’inntcéogmripttéable

Présentation

     Une base de données doit représenter fidèlement ce qui se trouve en réalité.
     Assurer la cohérence et l’intégrité des données est l’une des principales

       fonctions du SGBD qui consiste à garantir que les données stockées dans une BD
       respectent toutes les règles exigées par le concepteur de la base.
     La cohérence et l'intégrité des données sont assurées à l'aide d'un ensemble de
       règles dites contraintes d'intégrité.

           Une contrainte d'intégrité est une règle appliquée à une colonne ou à
                             une table et qui doit être toujours vérifiée.

      LSeescctioonntr1ai:ntNesotdio’inntcéogmripttéable

Les types de contraintes

      Les principaux types de contraintes sont :
            ❑ Les contraintes de domaines
            ❑ Les contraintes d’intégrité de tables
            ❑ Les contraintes d’intégrité référentielles

    LSeescctioonntr1ai:ntNesotdio’inntcéogmripttéable

Les contraintes de domaine

    ❑ Ce sont des contraintes appliquées à des colonnes. Elles permettent de fixer le
       caractère obligatoire ou pas d'une colonne et les règles de validité des valeurs
       qui peuvent être prises par cette colonne.

    ❑ Exemples :
         ➢ La note obtenue dans une matière doit être comprise entre zéro et vingt.
          ➢ La quantité commandée d’un article dans la table commande est obligatoire
             et doit être strictement positive (>0).

       LSeescctioonntr1ai:ntNesotdio’inntcéogmripttéable

Les contraintes d’intégrité de tables

       ❑ Elles permettent d'assurer que chaque table a une clé primaire.
       ❑ Exemples :

             ➢ La table ELEVE doit avoir une clé primaire, le numéro d’inscription par
                exemple et qui doit être unique pour chaque élève.

            ➢ La table VOITURE doit avoir une clé primaire, le numéro d’immatriculation
                par exemple.

       LSeescctioonntr1ai:ntNesotdio’inntcéogmripttéable

Les contraintes d’intégrité référentielles

       ❑ Elles permettent de s'assurer que les valeurs introduites dans une colonne
           figurent dans une autre colonne en tant que clé primaire. Elle est représentée
           sous forme de lien entre tables.

       ❑ Exemple :
             ➢ On n'accepte pas que le Code article saisi dans une Commande n'existe pas
                dans la colonne Code article de la table Article.

   LSeescctioonntr1ai:ntNesotdio’inntcéogmripttéable

Application

Ci-dessous un extrait de données des tables FOURNISSEUR et ARTICLE

        Table FOURNISSEUR                                      Table ARTICLE

CodeFour NomFour PrenomFour TelFour                   CodeArt  DesArt  QteStock PrixUnit  CodeFour
                                                                                           F10050
F10050  Tounsi  Ahmed 70 120 000 AR1200 Cahier 48 pages                120         3.250   F10050
                                                                                           F10070
F10060  Ouni    Salma 71 500 000 AR1250 Colle le coq 17g                      -50  1.250   F10090

F10070  Brini   Walid 73 800 000 AR1540 Porte folio 40 vues                   25   5.890

F10060  Korbi   Tarek      75 200 000 AR1580 Cahier 200 pages                 -15 13.470

En se basant sur les extraits des tables ci-dessus, dégager les contraintes
d’intégrités non respectées

   LSeescctioonntr1ai:ntNesotdio’inntcéogmripttéable

Application

   Les contraintes d’intégrités non respectées sont :
   ➢ La contrainte d’intégrité de table : Redondance de la clé primaire (Les

      fournisseurs Ouni Salma et Korbi Tarek possèdent le même code F10060)
   ➢ La contrainte de domaine : Les quantités en stock des articles AR1250 et AR1580

      sont négatives : -50 et -15
   ➢ La contrainte d’intégrité référentielle : L’article ayant le code AR1580 est fourni

      par le fournisseur ayant le code F10090 qui n’existe pas dans la table Fournisseur

 LSeescctioonntr1ai:ntNesotdio’inntcéogmripttéable

Lexique

       En français             En anglais           En arabe
Contrainte d’intégrité  Integrity Constraint
                                                     ‫قـــــيــــد‬

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 14-Représentation graphique et textuelle

```text
Structure d’une base de données
             relationnelle

   Représentation de la structure
         d’une base de données

   RSepercétsioennt1at:ioNn odteionlacsotmrupctatubrle d’une BD

Introduction

     Après avoir décrit les différentes structures qui constituent une base de
       données, il reste maintenant à donner un formalisme permettant de représenter
       tous ces concepts.

     La représentation de la structure d’une base de données est appelée Modèle ou
       Schéma d’une base de données.

     On distingue deux formes de représentation :
         ❑ Représentation textuelle
         ❑ Représentation graphique

      RSepercétsioennt1at:ioNn odteionlacsotmrupctatubrle d’une BD

La représentation textuelle

        La représentation textuelle consiste à décrire les tables, les colonnes et les liens
        entre les tables en utilisant du texte :

         Exemple :
       Les deux tables suivantes représentent les établissements et les élèves qui y sont
       inscrits.

              Etablissement (CodeEtab, NomEtab, AdresseEtab, TelEtab)
              Eleve (NumElev, NomElev, PrenElev, DnaissElev, CodeEtab#)

      RSepercétsioennt1at:ioNn odteionlacsotmrupctatubrle d’une BD

La représentation graphique

La représentation graphique consiste à décrire les tables, les colonnes et les liens
entre les tables en utilisant des symboles graphiques :

Exemple :

           Etablissement               Eleve
           CodeEtab 1           NumElev
           NomEtab              NomElev
           AdresseEtab          PrenElev
           TelEtab        ∞ DnaissElev
                                CodeEtab#

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-1-Introduction au langage SQL

```text
Manipulation de la structure d’une BDR en
                    mode SQL

                     Introduction

  SectIionntr1od:ucNtiootnion comptable

Présentation

 ➢ Il existe deux modes pour créer les éléments d’une base de données :
      ❑ Le mode assisté en utilisant l’interface graphique du SGBD
      ❑ Le mode commande en utilisant le langage SQL

               On va s’intéresser dans ce chapitre au mode commande

  SLeectlaionnga1ge: SNQotLion comptable

Introduction

 ➢ SQL ou « Structured Query Language » : langage de requêtes structurées
     est un langage informatique normalisé servant à exploiter les bases de
     données relationnelles.

 ➢ Créé en 1974, normalisé depuis 1986, le langage est reconnu par la grande
     majorité des systèmes de gestion de bases de données relationnelles
     (SGBDR) du marché.

  SLeectlaionnga1ge: SNQotLion comptable

Introduction

 ➢ Le langage SQL peut être composé de trois familles de commandes :
      ❑ Le langage de définition de données (LDD)
      ❑ Le langage de manipulation de données (LMD)
      ❑ Le langage de contrôle de données (LCD)

  SLeectlaionnga1ge: SNQotLion comptable

Introduction

 ➢ Le langage de définition de données (LDD) : permet de créer, modifier et
     supprimer les structures de la base de données :
      ❑ Création de bases de données : CREATE DATABASE
      ❑ Création de table : CREATE TABLE
      ❑ Modification de tables : ALTER TABLE
      ❑ Suppression de tables : DROP TABLE

  SLeectlaionnga1ge: SNQotLion comptable

Introduction

 ➢ Le langage de manipulation de données (LMD) : permet de manipuler le
     contenu de la base de données :
      ❑ Insertion de lignes : INSERT
      ❑ Modification de lignes : UPDATE
      ❑ Suppression de lignes : DELETE
      ❑ Consultation de lignes : SELECT

  SLeectlaionnga1ge: SNQotLion comptable

Introduction

 ➢ Le langage de contrôle de données (LCD) : permet de contrôler l'utilisation
     de la base de données (sécurité de la base, intégrité des données, …) :
      ❑ Création d’utilisateurs : CREATE USER
      ❑ Attribution des droits : GRANT
      ❑ Retrait de droits : REVOKE
      ❑ Etc.

  SLeectlaionnga1ge: SNQotLion comptable

Introduction

                           Dans notre programme, on s’intéresse
                           seulement aux deux familles :

                                o Le langage LDD
                                o Le langage LMD

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-10-Modification de la structure d'une table - Modifier le type d'une colonne

```text
Manipulation de la structure d’une BDR en
                    mode SQL

               Modifier la structure d’une
                    table en mode SQL

            Modifier le type d’une colonne

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Modifier le type d’une colonne
       Syntaxe de base :

                       ALTER TABLE nom_table ALTER nom_colonne Type ;

                                                            OU

                       ALTER TABLE nom_table MODIFY nom_colonne Type ;

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Application

         Soit la description textuelle suivante de la table Article :
         Article (CodeArticle, DesArticle, PrixUnit, QteStock)

           CREATE TABLE Article (
                       CodeArticle VARCHAR(10) PRIMARY KEY,
                       DesArticle VARCHAR(30),
                       PrixUnit DECIMAL(9,3) ,
                       QteStock INT(5)

           );

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Application

         Question :
         Ecrire la requête SQL permettant d’augmenter la taille de la colonne
         DesArticle de 30 caractères à 100 caractères.

         Réponse :
         ALTER TABLE Article ALTER DesArticle VARCHAR(100);

                                                              OU
         ALTER TABLE Article MODIFY DesArticle VARCHAR(100);

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-11-Modification de la structure d'une table - Renommer une colonne

```text
Manipulation de la structure d’une BDR en
                    mode SQL

               Modifier la structure d’une
                    table en mode SQL

                Renommer une colonne

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

     Renommer une colonne

       Syntaxe de base :

                     ALTER TABLE nom_table RENAME Ancien_nom TO Nouveau_nom ;

                                                             OU

                     ALTER TABLE nom_table CHANGE Ancien_nom Nouveau_nom Type ;

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Application

         Soit la description textuelle suivante de la table Matiere
         Matiere (CodeMat, LibMat, CoefMat)

             CREATE TABLE Matiere (
                         CodeMat VARCHAR(5) PRIMARY KEY,
                         LibMat VARCHAR(50),
                         CoefMat DECIMAL(2,1)

             );

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Application

         Question :
         Ecrire la requête SQL permettant de renommer la colonne LibMat de la table
         Matiere par le nouveau nom LibelleMat

         Réponse :
         ALTER TABLE Matiere RENAME LibMat TO LibelleMat;

                                                                  OU
         ALTER TABLE Matiere CHANGE LibMat LibelleMat VARCHAR(50);

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-12-Modification de la structure d'une table - Ajouter la contrainte PRIMARY KEY

```text
Manipulation de la structure d’une BDR en
                    mode SQL

               Modifier la structure d’une
                    table en mode SQL

                 Ajout d’une contrainte

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Les différentes contraintes

            ❑ PRIMARY KEY
            ❑ CHECK
            ❑ UNIQUE
            ❑ FOREIGN KEY
            ❑ NOT NULL
            ❑ DEFAULT

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout d’une contrainte

        Syntaxe de base :

                  ALTER TABLE nom_table ADD CONSTRAINT [nom_contrainte] contrainte

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout de la contrainte : PRIMARY KEY

          Application
         Soit la resprésentation textuelle suivante de la table Article :
         Article (CodeArticle, LibArticle, PrixUnit, QteStock)

                CREATE TABLE Article (
                            CodeArticle VARCHAR(10),
                            LibArticle VARCHAR(50),
                            PrixUnit DECIMAL(9,3),
                            QteStock INT(5)

                );

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout de la contrainte : PRIMARY KEY

          Question : Lors de la création de la table Article, l’administrateur de la base a
          oublié de mentionner la clé primaire de cette table. Ecrire la requête SQL
          permettant d’ajouter la contrainte manquante.

          Réponse :
          ALTER TABLE Article ADD CONSTRAINT pk1 PRIMARY KEY(CodeArticle);

                                                                                 OU

          ALTER TABLE Article ADD CONSTRAINT PRIMARY KEY(CodeArticle);

                                                                                 OU

          ALTER TABLE Article ADD PRIMARY KEY(CodeArticle);

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-13-Modification de la structure d'une table - Ajouter la contrainte CHECK

```text
Manipulation de la structure d’une BDR en
                    mode SQL

               Modifier la structure d’une
                    table en mode SQL

                 Ajout d’une contrainte

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout d’une contrainte

        Syntaxe de base :

                  ALTER TABLE nom_table ADD CONSTRAINT [nom_contrainte] contrainte

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout de la contrainte : CHECK

           Application
          Soit la représentation textuelle suivante de la table Article :
          Article (CodeArticle, LibArticle, PrixUnit, QteStock)

                 CREATE TABLE Article (
                             CodeArticle VARCHAR(10) PRIMARY KEY,
                             LibArticle VARCHAR(50),
                             PrixUnit DECIMAL(9,3),
                             QteStock INT(5)

                 );

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout de la contrainte : CHECK

          Exemple1 : On souhaite ajouter une contrainte sur la colonne QteStock qui doit
          être supérieure ou égale à zéro. Ecrire la requête SQL correspondante pour
          ajouter cette contrainte.

          Réponse :
          ALTER TABLE Article ADD CONSTRAINT ck1 CHECK (QteStock>=0);

                                                                                 OU

          ALTER TABLE Article ADD CONSTRAINT CHECK (QteStock>=0);

                                                                                 OU

          ALTER TABLE Article ADD CHECK (QteStock>=0);

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout d’une contrainte

        Exemple2 : On souhaite ajouter une contrainte sur les colonnes QteStock qui doit
        être ≥ 0 et PrixUnit qui doit être > 0. Ecrire la requête SQL pour ajouter cette
        contrainte.
        Réponse :
        ALTER TABLE Article ADD CONSTRAINT c1 CHECK (QteStock>=0 AND PrixUnit>0);

                                                                                    OU

        ALTER TABLE Article ADD CONSTRAINT CHECK (QteStock>=0 AND PrixUnit>0);

                                                                                    OU

        ALTER TABLE Article ADD CHECK (QteStock>=0 AND PrixUnit>0) ;

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-14-Modification de la structure d'une table - Ajouter la contrainte UNIQUE

```text
Manipulation de la structure d’une BDR en
                    mode SQL

               Modifier la structure d’une
                    table en mode SQL

                 Ajout d’une contrainte

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout d’une contrainte

        Syntaxe de base :

                  ALTER TABLE nom_table ADD CONSTRAINT [nom_contrainte] contrainte

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout de la contrainte : UNIQUE

           Application
          Soit la représentation textuelle suivante de la table Client :
          Client (CodeClient, NomClient, TelClient, EmailClient)

                CREATE TABLE Client (
                            CodeClient VARCHAR(10) PRIMARY KEY,
                            NomClient VARCHAR(50) NOT NULL,
                            TelClient VARCHAR(8) NOT NULL,
                            EmailClient VARCHAR(50)

                );

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout d’une contrainte

         Question : La colonne EmailClient doit être unique. Ecrire la requête SQL
         correspondante pour ajouter cette contrainte.

         Réponse :
         ALTER TABLE Client ADD CONSTRAINT uk1 UNIQUE (EmailClient);

                                                                                OU

         ALTER TABLE Client ADD CONSTRAINT UNIQUE (EmailClient);

                                                                                OU

         ALTER TABLE Client ADD UNIQUE (EmailClient);

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-15-Modification de la structure d'une table - Ajouter la contrainte FOREIGN KEY

```text
Manipulation de la structure d’une BDR en
                    mode SQL

               Modifier la structure d’une
                    table en mode SQL

                 Ajout d’une contrainte

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout d’une contrainte

        Syntaxe de base :

                  ALTER TABLE nom_table ADD CONSTRAINT [nom_contrainte] contrainte

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout de la contrainte : FOREIGN KEY

           Application
          Soit la représentation textuelle suivante des deux tables Client et commande :
          Client (CodeClient, NomClient, TelClient, EmailClient)
          Commande (NumComm, DateComm, CodeClient#)

                CREATE TABLE Commande (
                             NumComm INT(10) PRIMARY KEY,
                             DateComm DATE,
                             CodeClient VARCHAR(10)

                );

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout de la contrainte FOREIGN KEY
          Question : Lors de la création de la table Commande, on a oublié de mentionner la
          contrainte d’intégrité référentielle sur la colonne CodeClient. Ecrire la requête
          SQL permettant d’ajouter la contrainte manquante.
          Réponse :

          ALTER TABLE Commande ADD CONSTRAINT fk1 FOREIGN KEY(CodeClient)
          REFERENCES Client(CodeClient) ON UPDATE CASCADE ON DELETE CASCADE;

                                                                   OU

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout de la contrainte FOREIGN KEY

         ALTER TABLE Commande ADD CONSTRAINT FOREIGN KEY(CodeClient)
         REFERENCES Client(CodeClient) ON UPDATE CASCADE ON DELETE CASCADE;

                                                                  OU
         ALTER TABLE Article ADD FOREIGN KEY(CodeClient) REFERENCES
         Client(CodeClient) ON UPDATE CASCADE ON DELETE CASCADE;

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-16-Modification de la structure d'une table - Ajouter la contrainte NOT NULL

```text
Manipulation de la structure d’une BDR en
                    mode SQL

               Modifier la structure d’une
                    table en mode SQL

                 Ajout d’une contrainte

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout de la contrainte : NOT NULL

         Syntaxe de base en MySQL:

                   ALTER TABLE nom_table MODIFY nom_colonne type NOT NULL

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout de la contrainte : NOT NULL

           Application
          Soit la représentation textuelle suivante de la table Article :
          Article (CodeArticle, LibArticle, PrixUnit, QteStock)

                 CREATE TABLE Article (
                             CodeArticle VARCHAR(10) PRIMARY KEY,
                             LibArticle VARCHAR(50),
                             PrixUnit DECIMAL(9,3) CHECK (PrixUnit > 0),
                             QteStock INT(5) CHECK (QteStock >= 0)

                 );

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout de la contrainte NOT NULL
          Question : Le champ LibArticle est obligatoire. Ecrire la requête SQL
          correspondante pour ajouter cette contrainte.

          Réponse :
          ALTER TABLE Article MODIFY LibArticle VARCHAR(50) NOT NULL;

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout de la contrainte NOT NULL

 Si la table contient déjà des données et s'il existe une valeur à NULL
de la colonne concernée, la requête génère une erreur.

CodeArticle            LibArticle                       PrixUnit     QteStock

    AR001    Stylo Bic bleu                                   0,800      500
    AR002    Gomme                                            0,750      250
    AR003    NULL                                             2,500      120
    AR004    Cahier 48 pages                                  2,350      150

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-17-Modification de la structure d'une table - Ajouter la contrainte DEFAULT

```text
Manipulation de la structure d’une BDR en
                    mode SQL

               Modifier la structure d’une
                    table en mode SQL

                 Ajout d’une contrainte

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout de la contrainte : DEFAULT

         Syntaxe de base en MySQL :

            ALTER TABLE nom_table MODIFY nom_colonne TYPE DEFAULT valeur_par_defaut

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout de la contrainte : DEFAULT

           Application
          Soit la description textuelle suivante de la table Article :
          Article (CodeArticle, LibArticle, PrixUnit, QteStock)

                 CREATE TABLE Article (
                             CodeArticle VARCHAR(10) PRIMARY KEY,
                             LibArticle VARCHAR(50) NOT NULL,
                             PrixUnit DECIMAL(9,3) CHECK(PrixUnit >=0),
                             QteStock INT(5)

                 );

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout de la contrainte : DEFAULT
          Question : La colonne QteStock de la table Article doit contenir par défaut la
          valeur 0. Ecrire la requête SQL permettant d’ajouter cette contrainte.

         Réponse :
         ALTER TABLE Article MODIFY QteStock INT(5) DEFAULT 0;

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-18-Modification de la structure d'une table - Supprimer une contrainte

```text
Manipulation de la structure d’une BDR en
                    mode SQL

               Modifier la structure d’une
                    table en mode SQL

             Suppression d’une contrainte

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Suppression d’une contrainte

         Syntaxe de base :

                   ALTER TABLE nom_table DROP CONSTRAINT nom_contrainte;

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Suppression d’une contrainte

           Application 1
          Soit la description textuelle suivante de la table Article :
          Article (CodeArticle, LibArticle, PrixUnit, QteStock)

                 CREATE TABLE Article (
                             CodeArticle VARCHAR(10), LibArticle VARCHAR(50) NOT NULL,
                             PrixUnit DECIMAL(9,3), QteStock INT(5) DEFAULT 0,
                             CONSTRAINT pk1 PRIMARY KEY(CodeArticle),
                             CONSTRAINT ck1 CHECK(PrixUnit>0)

                 );

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Suppression d’une contrainte

          Question1 : Ecrire la requête SQL permettant de supprimer la contrainte de
          table nommée pk1 de la table Article.

          Réponse :
          ALTER TABLE Article DROP CONSTRAINT pk1;

                                                 ou
          ALTER TABLE Article DROP PRIMARY KEY;

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Suppression d’une contrainte

          Question2 : Ecrire la requête SQL permettant de supprimer la contrainte de
          domaine nommée ck1 appliquée sur la colonne PrixUnit de la table Article.

          Réponse :
          ALTER TABLE Article DROP CONSTRAINT ck1;

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Suppression d’une contrainte

           Application 2
          Soit la description textuelle suivante des deux tables Client et commande :
          Client (CodeClient, NomClient, TelClient, EmailClient)
          Commande (NumComm, DateComm, CodeClient#)

                 CREATE TABLE Client (
                             CodeClient VARCHAR(10) PRIMARY KEY, NomClient VARCHAR(50),
                              TelClient VARCHAR(8) NOT NULL, EmailClient VARCHAR(50),
                             CONSTRAINT uk1 UNIQUE(EmailClient),

                 );

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Suppression d’une contrainte

           Application 2

                 CREATE TABLE Commande (
                             NumComm INT(10) PRIMARY KEY,
                             DateComm DATE DEFAULT DATE(NOW()),
                             CodeClient VARCHAR(10),
                             CONSTRAINT fk1 FOREIGN KEY(CodeClient) REFERENCES
                             Client(CodeClient)

                 );

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Suppression d’une contrainte

          Question1 : Ecrire la requête SQL permettant de supprimer la contrainte
          nommée uk1 appliquée sur la colonne EmailClient de la table Client.

          Réponse :
          ALTER TABLE Client DROP CONSTRAINT uk1;

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Suppression d’une contrainte

          Question2 : Ecrire la requête SQL permettant de supprimer la contrainte
          d’intégrité référentielle nommée fk1 appliquée sur la colonne CodeClient de la
          table Commande.

          Réponse :
          ALTER TABLE Commande DROP CONSTRAINT fk1;

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Suppression d’une contrainte

          Question3 : Ecrire la requête SQL permettant de supprimer la contrainte NOT
          NULL appliquée sur la colonne TelClient de la table Client.

          Réponse : (en MySQL)
          ALTER TABLE Client MODIFY NomClient VARCHAR(50) NULL;

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Suppression d’une contrainte

          Question4 : Ecrire la requête SQL permettant de supprimer la contrainte
          DEFAULT appliquée sur la colonne DateComm de la table Commande.

          Réponse : (en MySQL)
          ALTER TABLE Commande ALTER DateComm DROP DEFAULT;

                                                          ou
          ALTER TABLE Commande MODIFY DateComm DATE;

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-19-Modification de la structure d'une table - Activer ou désactiver une contrainte

```text
Manipulation de la structure d’une BDR en
                    mode SQL

               Modifier la structure d’une
                    table en mode SQL

          Activer/Désactiver une contrainte

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Activer/Désactiver contrainte
         Syntaxe de base :

            ALTER TABLE nom_table DISABLE CONSTRAINT nom_contrainte;

            ALTER TABLE nom_table ENABLE CONSTRAINT nom_contrainte;

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

  Mise en situation

       Présentation :
       Les commandes ENABLE CONSTRAINT et DISABLE CONSTRAINT en SQL
       servent à contrôler l'application de l'intégrité des données de la base :
       ❑ DISABLE : permet de désactiver temporairement une contrainte (CHECK,

           FOREIGN KEY, etc.).
       ❑ ENABLE : la réactive en garantissant que les nouvelles données respecteront

           les règles définies.

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

  Mise en situation

       DISABLE CONSTRAINT
       ❑ Objectif : Suspendre l'application d'une règle d'intégrité (par exemple, une

           clé étrangère ou une vérification).
       ❑ Quand l’utiliser :

             o Pour charger de grandes quantités de données rapidement sans vérifier
                 chaque ligne.

             o Pour supprimer des tables référencées par des clés étrangères (en
                 désactivant d'abord ces clés).

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

  Mise en situation

       ENABLE CONSTRAINT
       ❑ Objectif : Réactiver une contrainte désactivée.
       ❑ Quand l’utiliser :

             o Une fois les opérations de chargement ou de maintenance terminées.
             o Pour reprendre la validation des données.
       ❑ Important : Si des données non conformes existent, la réactivation peut
           échouer.

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Activer/Désactiver une contrainte

           Application
          Soit la description textuelle suivante de la table Article :
          Article (CodeArticle, LibArticle, PrixUnit, QteStock)

                 CREATE TABLE Article (
                             CodeArticle VARCHAR(10) PRIMARY KEY, LibArticle VARCHAR(50)
                             NOT NULL, PrixUnit DECIMAL(9,3), QteStock INT(5) DEFAULT 0,
                             CONSTRAINT ck1 CHECK(PrixUnit>0)

                 );

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Activer/Désactiver une contrainte

          Question : Ecrire la requête SQL permettant de désactiver la contrainte de
          domaine nommée ck1.

          Réponse :
          ALTER TABLE Article DISABLE CONSTRAINT ck1;

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Activer/Désactiver une contrainte

          Question : Ecrire la requête SQL permettant de réactiver la contrainte de
          domaine nommée ck1.

          Réponse :
          ALTER TABLE Article ENABLE CONSTRAINT ck1;

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-2-Création d'une table en mode commande 

```text
Manipulation de la structure d’une BDR en
                    mode SQL

                Création d’une table

       SecCtriéonat1ion: dN’uonteionBDcomptable

Création d’une nouvelle base de données
      ➢ La commande SQL permettant de créer une nouvelle base de données est la
           suivante :

                               CREATE DATABASE Nom_Base_de_données;

           Exemple : CREATE DATABASE gestion_notes;

        SCercétaitoinon1 d:’uNneottioanblceomptable

Création d’une nouvelle table

       ➢ La commande SQL permettant de créer une nouvelle table est la suivante :

                       CREATE TABLE Nom_table (
                                    Nom_colonne1 Type [Contrainte],
                                    Nom_colonne2 Type [Contrainte],
                                    …………,
                                    [[CONSTRAINT][Nom_contrainte][Contrainte]], …

                       );

       SCercétaitoinon1 d:’uNneottioanblceomptable

Les types de données

       Type                                           Description

INT ou INT(N)    Un nombre entier.
DECIMAL(N, D)    Un réel dont N correspond au nombre total de chiffres et D correspond au
                 nombre de chiffres après la virgule.
CHAR ou CHAR(n)  Une chaîne de caractères de longueur fixe (1 par défaut).
VARCHAR(n)       Une chaîne de caractères de longueur variable dont la longueur maximale est n.
TEXT             Une chaîne de caractères de longueur variable.
DATE             Date.
TIME             Temps.
DATETIME         Date et Heure.

       SCercétaitoinon1 d:’uNneottioanblceomptable

Exemple

➢ Soit la description textuelle de la table ARTICLE :
   ARTICLE (CodeArticle, DesArticle, PrixUnit, QteStock)

                          Description des colonnes

    Nom      Description                 Type de    Taille Obligatoire  Valeur par   Valeurs
  colonne                                données                          défaut    autorisées
CodeArticle
DesArticle   Code unique de l’article    Chaîne     10                       0          > 0
  PrixUnit                                                                              ≥ 0
 QteStock    Désignation de l’article    Chaîne     50   O

             Prix unitaire de l’article  Numérique 8,3   O

             Quantité en stock de l’article Numérique 5  N

       SCercétaitoinon1 d:’uNneottioanblceomptable

Exemple

           CREATE TABLE ARTICLE(
                      CodeArticle VARCHAR(10) PRIMARY KEY,
                      DesArticle VARCHAR(50) NOT NULL,
                      PrixUnit DECIMAL(8,3) NOT NULL CHECK(PrixUnit>0),
                      QteStock INT(5) DEFAULT 0 CHECK(QteStock>=0)

           ) ;

       SCercétaitoinon1 d:’uNneottioanblceomptable

Les contraintes d’intégrité

       Les contraintes sont les règles qui peuvent être appliquées au niveau des colonnes
       ou au niveau de la table. On peut citer :
       ❑ NOT NULL : Interdit une valeur nulle
       ❑ DEFAULT : Attribut une valeur par défaut
       ❑ UNIQUE : Spécifie l’unicité des valeurs d’une colonne
       ❑ CHECK : Spécifie que les valeurs de la colonne doivent respecter une condition

       SCercétaitoinon1 d:’uNneottioanblceomptable

Les contraintes d’intégrité

       ❑ PRIMARY KEY : Définit une clé primaire
       ❑ FOREIGN KEY : Définit une clé étrangère
       ❑ REFERENCES : Fait référence à une clé primaire d’une autre table
       ❑ ON UPDATE CASCADE : Met à jour la clé étrangère en cas de mise à jour de la

           clé primaire
       ❑ ON DELETE CASCADE : Supprime automatiquement les lignes de la table fille à

           la suite de la suppression de la ligne correspondante de la table mère

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-20-Modification de la structure d'une table - Supprimer une table

```text
Manipulation de la structure d’une BDR en
                    mode SQL

               Modifier la structure d’une
                    table en mode SQL

                  Supprimer une table

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Supprimer une table

       Syntaxe de base :

         DROP TABLE nom_table;

       Exemple :

         DROP TABLE Article;

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-21-Supprimer une base de données

```text
Manipulation de la structure d’une BDR en
                    mode SQL

           Supprimer une base de données

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Supprimer une base de données

         Syntaxe de base :

            DROP DATABASE nom_base;

         Exemple :

            DROP DATABASE gestion_bibliotheque;

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-3-Création d'une table en mode commande - Application1

```text
Manipulation de la structure d’une BDR en
                    mode SQL

                Création d’une table

    SCercétaitoinon1 d:’uNneottioanblceomptable

Application

   Soit la base de données "gestion_emprunts" qui permet de gérer les emprunts
   des livres dans une bibliothèque, elle est décrite par la représentation textuelle
   simplifiée suivante :

      Abonne (NumAb, NomAb, PrenAb, AdrAb, TelAb)
      Livre (CodeLivre, Titre, Auteur, Editeur, Prix, DateParution)
      Emprunt (NumAb#, CodeLivre#, DateEmprunt, DateRetour)

       SCercétaitoinon1 d:’uNneottioanblceomptable

Description des colonnes

Nom colonne            Description                    Type de  Taille        Contrainte
                                                     données
   NumAb     Numéro de l’abonné                     Numérique   10           Obligatoire
   NomAb     Nom de l’abonné                          Chaîne    30           Obligatoire
   PrenAb    Prénom de l’abonné                       Chaîne    30     Obligatoire et unique
    AdrAb    Adresse de l’abonné                      Chaîne    100          Obligatoire
    TelAb    Téléphone de l’abonné                  Numérique    8
  CodeLivre  Code du livre                            Chaîne    10
             Titre du livre                           Chaîne    100
     Titre   Auteur du livre                          Chaîne    50
    Auteur

       SCercétaitoinon1 d:’uNneottioanblceomptable

Description des colonnes

Nom colonne             Description                   Type de  Taille      Contrainte
   Editeur    Editeur de l’abonné                    données    100
     Prix     Prix d’achat du livre                   Chaîne    8,3    valeur par défaut 0
              Date de parution du livre                                         ≥ 0
DateParution  Date d’emprunt du livre               Numérique
DateEmprunt   Date de retour du livre                                      Obligatoire
 DateRetour                                             Date
                                                        Date
                                                        Date

        SCercétaitoinon1 d:’uNneottioanblceomptable

Création de la table Abonne

      CREATE TABLE Abonne(
          NumAb INT(10) PRIMARY KEY,
          NomAb VARCHAR(30) NOT NULL,
          PrenAb VARCHAR(30) NOT NULL,
          AdrAb VARCHAR(100),
          TelAb INT(8) NOT NULL UNIQUE

      ) ;

      SCercétaitoinon1 d:’uNneottioanblceomptable

Création de la table Livre

  CREATE TABLE Livre(
      CodeLivre VARCHAR(10) PRIMARY KEY,
      Titre VARCHAR(100) NOT NULL,
      Auteur VARCHAR(50),
      Editeur VARCHAR(100),
      Prix DECIMAL(8,3) DEFAULT 0 CHECK(Prix>=0),
      DateParution DATE

  ) ;

        SCercétaitoinon1 d:’uNneottioanblceomptable

Création de la table Emprunt

     CREATE TABLE Emprunt(
         NumAb INT(10) REFERENCES Abonne(NumAb),
         CodeLivre VARCHAR(10) REFERENCES Livre(CodeLivre),
         DateEmprunt DATE NOT NULL,
         DateRetour DATE,
         PRIMARY KEY(NumAb, CodeLivre, DateEmprunt)

     ) ;

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-4-Création d'une table en mode commande - contrainte de colonne

```text
Manipulation de la structure d’une BDR en
                    mode SQL

            Les contraintes d’intégrités

     SCercétaitoinon1 d:’uNneottioanblceomptable

Introduction

           Une contrainte d'intégrité est une règle appliquée à une colonne ou à
                             une table et qui doit être toujours vérifiée.

   SCercétaitoinon1 d:’uNneottioanblceomptable

Syntaxe

            CREATE TABLE Nom_table (
                        Nom_colonne1 Type [Contrainte],
                        Nom_colonne2 Type [Contrainte],
                        …………,
                        [[CONSTRAINT][Nom_contrainte][Contrainte]],
                        …………

            );

       SCercétaitoinon1 d:’uNneottioanblceomptable

Les contraintes sur une colonne

       ce sont les contraintes attachées à une colonne

              Exemple1
             CodeClient VARCHAR(10) PRIMARY KEY ;

              Exemple2
             NomClient VARCHAR(30) NOT NULL ;

             Exemple3
            TelClient VARCHAR(8) UNIQUE ;

       SCercétaitoinon1 d:’uNneottioanblceomptable

Les contraintes sur une colonne

              Exemple4
             QteStock INT(5) DEFAULT 0;

              Exemple5
             PrixArticle DECIMAL(12,3) CHECK(PrixArticle>0);

             Exemple6
             CodeLivreEmp VARCHAR(10) REFERENCES Livre(CodeLivre)
             ON UPDATE CASCADE ON DELETE CASCADE;

 SCercétaitoinon1 d:’uNneottioanblceomptable

       Remarques

➢ ON UPDATE CASCADE : met à jour la valeur de la clé étrangère en cas de
    mise à jour de la valeur de la clé primaire

➢ ON DELETE CASCADE : supprime automatiquement tous les
    enregistrements de la table fille à la suite de la suppression de
    l’enregistrement correspondant de la table mère

       SCercétaitoinon1 d:’uNneottioanblceomptable

Les contraintes sur une colonne

               Exemple7
               CREATE TABLE Employe(

                  CodeEmp VARCHAR(10) PRIMARY KEY,
                  NomPrenEmp VARCHAR(50) NOT NULL,
                  TelEmp VARCHAR(8) UNIQUE,
                  Salaire DECIMAL(9,3) CHECK(Salaire >=500 AND Salaire <=1500),
                  NumService INT(5) REFERENCES Service ON UPDATE CASCADE
                  ON DELETE CASCADE
               );

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-5-Création d'une table en mode commande - contrainte de table

```text
Manipulation de la structure d’une BDR en
                    mode SQL

              Les contraintes de table

      SCercétaitoinon1 d:’uNneottioanblceomptable

Les contraintes sur une table

     ➢ ce sont les contraintes définies au niveau de la table (elles sont écrites
         séparément d'une définition de colonne particulière).

     ➢ Apparaissent comme des éléments distincts dans la liste des colonnes.
     ➢ Elles doivent être utilisées lorsque la contrainte ne s’applique pas à une seule

         colonne.

    SCercétaitoinon1 d:’uNneottioanblceomptable

Syntaxe

    [CONSTRAINT][Nom_contrainte]
           PRIMARY KEY (colonne1, colonne2, …)
           FOREIGN KEY (colonne1, colonne2, …) REFERENCES nom_table (colonne1, colonne2, …)
          [ON UPDATE CASCADE] [ON DELETE CASCADE]
           CHECK (condition1, condition2, …)
           UNIQUE (colonne1, colonne2, …)

      SCercétaitoinon1 d:’uNneottioanblceomptable

Les contraintes sur une table

       Exemple1 : Emprunt (CodeLivre#, NumAbonne#, DateEmprunt, DateRetour)

         CREATE TABLE Emprunt(
            CodeLivre VARCHAR(10),
            NumAbonne INT(10),
            DateEmprunt DATE,
            DateRetour DATE,
            CONSTRAINT p1 PRIMARY KEY(CodeLivre, NumAbonne, DateEmprunt),
            CONSTRAINT fk1 FOREIGN KEY(CodeLivre) REFERENCES Livre(CodeLivre)
            ON UPDATE CASCADE ON DELETE CASCADE,
            CONSTRAINT fk2 FOREIGN KEY(NumAbonne) REFERENCES Abonne(NumAbonne)
            ON UPDATE CASCADE ON DELETE CASCADE

         );

      SCercétaitoinon1 d:’uNneottioanblceomptable

Les contraintes sur une table

       Exemple2 : Employe (IdEmp, NomEmp, AgeEmp, TelEmp, Email, Salaire, NumService#)

         CREATE TABLE Employe(
           IdEmp VARCHAR(10), NomEmp VARCHAR(50) NOT NULL, AgeEmp INT(2),
           TelEmp INT(8), Email VARCHAR(50), Salaire DECIMAL(8,3), NumService INT(5),
           PRIMARY KEY(IdEmp),
           CHECK(AgeEmp >18 AND Salaire >1000),
           UNIQUE(TelEmp, Email),
           FOREIGN KEY(NumService) REFERENCES service(NumService)

         );

      SCercétaitoinon1 d:’uNneottioanblceomptable

Les contraintes sur une table

          Remarque :
          Les contraintes de colonne peuvent être écrites comme des contraintes de table,
          mais l'inverse n'est pas forcément possible puisqu'une contrainte de colonne est
          supposée ne faire référence qu'à la colonne à laquelle elle est attachée.

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-6-Création d'une table en mode commande - Application2

```text
Manipulation de la structure d’une BDR en
                    mode SQL

                     Application

    SCercétaitoinon1 d:’uNneottioanblceomptable

Application

     Soit la base de données "gestion_notes" décrite par la représentation
     textuelle simplifiée suivante :

       Eleve (IdElev, NomElev, PrenElev, DateNaiss, AdrElev)
       Matiere (CodeMat, DesMat, CoefMat)
       Notes (IdElev#, CodeMat#, NC, NS)

       SCercétaitoinon1 d:’uNneottioanblceomptable

Description des colonnes

Nom colonne             Description                 Type de données  Taille   Contrainte
    IdElev   Identifiant unique de l’élève             Numérique      12      Obligatoire
             Nom de l’élève                               Chaîne      30      Obligatoire
  NomElev    Prénom de l’élève                            Chaîne      30
  PrenElev   Date de naissance de l’élève                  Date               Obligatoire
  DateNaiss  Adresse de l’élève                           chaîne     100     Entre 0 et 20
   AdrElev   Code de la matière                           Chaîne       5     Entre 0 et 20
  CodeMat    Désignation de la matière                    Chaîne
   DesMat    Coefficient de la matière                 Numérique     100
  CoefMat    Note du devoir de contrôle                Numérique      2,1
             Note du devoir de synthèse                Numérique      4,2
      NC                                                              4,2
      NS

      SCercétaitoinon1 d:’uNneottioanblceomptable

Création de la table Eleve

      Solution 1 :

    CREATE TABLE Eleve(
        IdElev INT(12) PRIMARY KEY,
        NomElev VARCHAR(30) NOT NULL,
        PrenElev VARCHAR(30) NOT NULL,
        DateNaiss DATE,
        AdrElev VARCHAR(100)

    ) ;

      SCercétaitoinon1 d:’uNneottioanblceomptable

Création de la table Eleve

      Solution 2 :

          CREATE TABLE Eleve(
              IdElev INT(12),
              NomElev VARCHAR(30) NOT NULL,
              PrenElev VARCHAR(30) NOT NULL,
              DateNaiss DATE,
              AdrElev VARCHAR(100),
              CONSTRAINT P1 PRIMARY KEY(IdElev)

          ) ;

        SCercétaitoinon1 d:’uNneottioanblceomptable

Création de la table Matiere

      CREATE TABLE Matiere(
          CodeMat VARCHAR(5) PRIMARY KEY,
          DesMat VARCHAR(100) NOT NULL,
          CoefMat DECIMAL(2,1)

      ) ;

       SCercétaitoinon1 d:’uNneottioanblceomptable

Création de la table Notes

      Solution 1 :

    CREATE TABLE Notes(
        IdElev INT(12) REFERENCES Eleve(IdElev),
        CodeMat VARCHAR(5) REFERENCES Matiere(CodeMat),
        NC DECIMAL(4,2) CHECK(NC >=0 AND NC<=20),
        NS DECIMAL(4,2) CHECK(NS >=0 AND NS<=20) ,
        CONSTRAINT PK PRIMARY KEY(IdElev, CodeMat)

    ) ;

       SCercétaitoinon1 d:’uNneottioanblceomptable

Création de la table Notes

      Solution 2 :

      CREATE TABLE Notes(
          IdElev INT(12), CodeMat VARCHAR(5), NC DECIMAL(4,2), NS DECIMAL(4,2),
          CONSTRAINT PK PRIMARY KEY(IdElev, CodeMat),
          CONSTRAINT FK1 FOREIGN KEY(IdElev) REFERENCES Eleve(IdElev) ON UPDATE CASCADE
          ON DELETE CASCADE,
          CONSTRAINT FK2 FOREIGN KEY(CodeMat) REFERENCES Matiere(CodeMat) ON UPDATE CASCADE
          ON DELETE CASCADE,
          CONSTRAINT C1 CHECK(NC>=0 AND NC<=20),
          CONSTRAINT C2 CHECK(NS>=0 AND NS<=20),

      ) ;

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-7-Modification de la structure d'une table - Introduction

```text
Manipulation de la structure d’une BDR en
                    mode SQL

            Modifier la structure d’une
                     table en SQL

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

 Présentation

         La commande ALTER TABLE en SQL permet de modifier une table existante.
         On peut donc :
          Ajouter une colonne,
          Supprimer une colonne,
          Modifier une colonne existante (Changer le type, renommer la colonne)
          Ajouter une contrainte,
          Supprimer une contrainte,
          Activer / Désactiver une contrainte

 ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Syntaxe de base

                    ALTER TABLE nom_table
                                ADD nom_colonne type [contrainte]
                                DROP nom_colonne
                                ALTER nom_colonne type / MODIFY nom_colonne type
                                RENAME nom1 TO nom2 / CHANGE nom1 nom2 type
                                ADD CONSTRAINT [nom_contrainte] contrainte
                                DROP CONSTRAINT nom_contrainte
                                ENABLE/DISABLE CONSTRAINT nom_contrainte

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-8-Modification de la structure d'une table - Ajouter une colonne

```text
Manipulation de la structure d’une BDR en
                    mode SQL

               Modifier la structure d’une
                    table en mode SQL

                   Ajout d’une colonne

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Ajout d’une colonne
       Syntaxe de base :

                        ALTER TABLE nom_table ADD nom_colonne type [contrainte]

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Application

         Soit la description textuelle suivante de la table client :
         Client (CodeClient, NomClient, PrenomClient, TelClient)

           CREATE TABLE Client (
                       CodeClient VARCHAR(5) PRIMARY KEY,
                       NomClient VARCHAR(30) NOT NULL,
                       PrenomClient VARCHAR(30) NOT NULL,
                       TelClient INT(8) NOT NULL

           );

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Application

         Question1 :
         Ecrire la requête SQL permettant d’ajouter la colonne EmailClient à la table
         Client qui doit être de type Chaîne, de taille 50 et unique

         Réponse :
         ALTER TABLE Client ADD EmailClient VARCHAR(50) UNIQUE ;

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Application

       Question2 :
       Ecrire la requête SQL permettant d’ajouter la colonne GenreClient à la table Client
       qui doit être de type Caractère, de taille 1 et qui accepte seulement les valeurs
       "H" ou "F"

       Réponse :
       ALTER TABLE Client ADD GenreClient CHAR(1) CHECK(GenreClient IN("H","F"));

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-9-Modification de la structure d'une table - Supprimer une colonne

```text
Manipulation de la structure d’une BDR en
                    mode SQL

               Modifier la structure d’une
                    table en mode SQL

               Suppression d’une colonne

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Suppression d’une colonne
        Syntaxe de base :

                      ALTER TABLE nom_table DROP nom_colonne

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Application

         Soit la description textuelle suivante de la table Voiture :
         Voiture (ImmatVoiture, Marque, Modele, Couleur, Puissance)

           CREATE TABLE Voiture (
                       ImmatVoiture VARCHAR(10) PRIMARY KEY,
                       Marque VARCHAR(30) NOT NULL,
                       Modele VARCHAR(30) NOT NULL,
                       Couleur VARCHAR(30),
                       Puissance INT(2) CHECK(Puissance>2)

           );

ModiSfieecrtiloans1tru:cNtuorteiodn’ucnoemptatabblele

Application

         Question :
         Ecrire la requête SQL permettant de supprimer la colonne Couleur de la
         table Voiture

         Réponse :
         ALTER TABLE Voiture DROP Couleur;

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 2-La persistance de données

```text
Concepts fondamentaux d’une base de
          données relationnelle

            La persistance de données

    LSa epcetriosnist1an:ceNodteiodnocnonméepstable

Introduction

      ➢ Une donnée est utilisée à plusieurs reprises
      ➢ Une donnée doit être mémorisée sur un support pour pouvoir la retrouver
      ➢ Lors de la mémorisation d’une donnée, deux aspects doivent être pris en

          considération :
           o Le type du support de mémorisation : doit être adapté à la durée de

               mémorisation
           o Le format de mémorisation : la forme selon laquelle une donnée est

               mémorisée

  LSa epcetriosnist1an:ceNodteiodnocnonméepstable

Définition

➢ La persistance est la capacité de mémoriser et de pouvoir retrouver une

donnée                  = Mémorisation + Disponibilité
           Persistance

➢ La persistance peut être assurée grâce à :
     o Une organisation papier (la gestion des données n’est pas informatisée)
     o Une organisation en fichiers (la gestion des données est informatisée)

    SectiLo’nor1ga:niNsaottiioonn pcaopmieprtable

Définition

    Consiste à utiliser différents supports papiers (fiches, registres, cahiers, etc.)
    pour assurer la persistance.

      SectiLo’nor1ga:niNsaottiioonn pcaopmieprtable

Inconvénients

           Le classement : un document est classé sous une seule référence (recherche
           limitée)
           La consultation : le document ne peut être consulté que par une seule personne
           à la fois
           Les contraintes de volume et de taille des documents
           Le délai de recherche
           La fiabilité de classement
           La sécurité : risque de destruction, de détérioration (dommage), vol, …

    SL’eocrtgiaonnis1at:ioNn oetnionficchoimerpstable

Définition

    Consiste à utiliser différents supports informatiques (Disque dur, CD, DVD, Flash
    disque, …) pour assurer la persistance.

    Exemples :
    ❑ Fichier des employés d’une entreprise
    ❑ Fichier des élèves d’un lycée

      SL’eocrtgiaonnis1at:ioNn oetnionficchoimerpstable

Inconvénients

           Lourdeur d’accès aux données : il faudrait écrire un programme pour chaque
           accès
           Manque de sécurité : tout programmeur peut accéder directement aux fichiers
           Redondance (répétition) de données : des données peuvent figurer dans
           plusieurs fichiers

   SCoencctieopnt 1de: bNaosteiosndceomdopntnaébeles

Solution

                                 La recherche de solutions, en tenant compte des désirs
                                 des utilisateurs et des progrès techniques, a abouti au

                                                   concept de base de données.

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 3-1-Le langage de manipulation de données - LMD

```text
La manipulation des données d’une BDR
                 en mode SQL

                   Introduction

    SLeectlaionnga1ge: SNQotLion comptable

Le langage LMD

   ➢ Le LMD (Langage de Manipulation de Données) est un sous-ensemble
       essentiel du langage SQL qui regroupe les commandes pour interagir avec les
       données de la base : récupérer (SELECT), ajouter (INSERT), modifier
       (UPDATE) et supprimer (DELETE) des enregistrements.

   ➢ Il permet de rendre les bases de données utiles en gérant le contenu des
       tables, par opposition au LDD (Langage de Définition des Données) qui
       s'occupe de la structure de la base (tables, colonnes, contraintes).

    SLeectlaionnga1ge: SNQotLion comptable

Le langage LMD

  ➢ Les commandes principales du langage LMD :
       ❑ INSERT INTO : Pour ajouter de nouvelles lignes dans une table.
       ❑ UPDATE : Pour modifier des lignes existantes dans une table.
       ❑ DELETE FROM : Pour supprimer des lignes spécifiques dans une table.
       ❑ SELECT : Pour consulter (rechercher) des lignes dans une ou plusieurs tables.

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 3-10-La requête SELECT - L'opérateur BETWEEN

```text
Manipulation des données d’une BDR en
                   mode SQL

                 La recherche de lignes
                       en mode SQL

               Filtrer vos lignes avec la
                     clause WHERE

 ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

L’opérateur BETWEEN

       L'opérateur BETWEEN en SQL permet de sélectionner des valeurs situées dans un
       intervalle spécifié, pour des nombres, des dates ou du texte. Il filtre les résultats
       pour inclure les enregistrements dont la valeur de la colonne est supérieure ou égale
       à la première borne et inférieure ou égale à la seconde borne.

                                                  Syntaxe
              SELECT colonne1, colonne2, …
              FROM nom_table
              WHERE nom_colonne BETWEEN valeur_début AND valeur_fin;

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple1

        Quels sont les clients ayant un cumul de chiffres d’affaires compris entre 5 000 et 10 000
        dinars ? On affichera les champs « CodeClient » et « CumulCA ».

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple1

                                       SELECT CodeClient, CumulCA
                                       FROM client
                                       WHERE CumulCA >= 5000 AND CumulCA <= 10000;

                                       SELECT CodeClient, CumulCA
                                       FROM client
                                       WHERE CumulCA BETWEEN 5000 AND 10000;

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple2

        Quels sont les commandes passées entre le 1er et le 30 novembre 2025 ? On affichera les
        champs « NumComm » et « DateComm ».

                                               SELECT NumComm, DateComm
                                               FROM commande
                                               WHERE DateComm BETWEEN '2025-11-01' AND '2025-11-30' ;

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 3-11-La requête SELECT - L'opérateur IN

```text
Manipulation des données d’une BDR en
                   mode SQL

                 La recherche de lignes
                       en mode SQL

               Filtrer vos lignes avec la
                     clause WHERE

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

   L’opérateur IN

      L'opérateur IN en SQL est utilisé dans une clause WHERE pour vérifier si une
      valeur correspond à n'importe quelle valeur d'une liste donnée. Il permet d'éviter
      d'écrire plusieurs conditions OR répétitives.

                                                Syntaxe
             SELECT colonne1, colonne2, …
             FROM nom_table
             WHERE nom_colonne IN (Valeur1, Valeur2, …);

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple1

        Quels sont les clients qui habitent la ville de "GAFSA" ainsi que ceux qui habitent la ville de
        "TUNIS" ? On affichera les champs « NomClient », « PrenomClient » et « TelClient ».

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

 Exemple

                              SELECT NomClient, PrenomClient, TelClient
                              FROM client
                              WHERE VilleClient = 'GAFSA' OR VilleClient = 'TUNIS';

                              SELECT NomClient, PrenomClient, TelClient
                              FROM client
                              WHERE VilleClient IN ('GAFSA', 'TUNIS');

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 3-12-La requête SELECT - L'opérateur LIKE

```text
Manipulation des données d’une BDR en
                   mode SQL

                 La recherche de lignes
                       en mode SQL

               Filtrer vos lignes avec la
                     clause WHERE

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

  L’opérateur LIKE

      ➢ L'opérateur LIKE en SQL est utilisé dans une clause WHERE pour rechercher un
          modèle/motif spécifique dans une colonne. Il est particulièrement utile pour
          effectuer des recherches partielles sur des chaînes de caractères.

     ➢ Il s'utilise principalement avec deux caractères génériques :
           ❑ % : Représente zéro, un ou plusieurs caractères.
           ❑ _ : Représente un seul caractère.

       ➢ C'est un outil essentiel pour des recherches partielles ou floues, permettant de
           trouver des enregistrements quand on ne connaît pas la valeur exacte.

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

  L’opérateur LIKE

                                                  Syntaxe
               SELECT colonne1, colonne2, …
               FROM nom_table
               WHERE nom_colonne LIKE 'modèle';

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple1

        Quels sont les clients dont le prénom commence par la lettre « R » ? On affichera les
        champs « NomClient » et « PrenomClient ».

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple1

                                         SELECT NomClient, PrenomClient
                                         FROM client
                                         WHERE PrenomClient LIKE 'R%';

                                                La forme du nom est : R X X X X … X

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple2

        Quels sont les clients dont le nom contient la lettre « E » en deuxième position ? On
        affichera les champs « NomClient » et « PrenomClient ».

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple2

                                         SELECT NomClient, PrenomClient
                                         FROM client
                                         WHERE NomClient LIKE '_E%';

                                               La forme du nom est : X E X X X X … X

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple3

        Quels sont les clients dont le prénom contient la lettre « m » à n’importe quelle
        position ? On affichera les champs « NomClient » et « PrenomClient ».

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple3

                                         SELECT NomClient, PrenomClient
                                         FROM client
                                         WHERE PrenomClient LIKE '%m%';

                                               La forme du nom est : XXX…XmXXX…X

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

  L’opérateur LIKE

        Exemples d’utilisation :
        ❑ LIKE 'A%’ : Trouve toutes les valeurs commençant par « A » (Ex : Ahmed, Anouar).
        ❑ LIKE ‘%a’ : Trouve toutes les valeurs se terminant par « a » (Ex : Samira, Roua).
        ❑ LIKE ‘%a%’ : Trouve toutes les valeurs contenant « a » à n’importe quelle position

            (Ex : Gabes, Sfax, Beja, Ain Draham).
        ❑ LIKE '_o%’ : Trouve toutes les valeurs contenant « o » en deuxième position

           (Ex : Monastir, Rochdi)
        ❑ LIKE 'A%a’ : Trouve toutes les valeurs commençant par « A » et se terminant par

            « a » (Ex : Amina, Asma, Ariana)

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 3-13-La requête SELECT - L'opérateur IS

```text
Manipulation des données d’une BDR en
                   mode SQL

                 La recherche de lignes
                       en mode SQL

               Filtrer vos lignes avec la
                     clause WHERE

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

L’opérateur IS

      En SQL, l’opérateur IS permet de filtrer les résultats qui contiennent la valeur
      NULL. Cet opérateur est indispensable car la valeur NULL ne peut pas être filtrée
      par les opérateurs de comparaison (=, <, >, <=, >=, <>).

                                En SQL, NULL représente l'absence de valeur ou une donnée inconnue, ce n'est ni
                               un zéro, ni une chaîne vide. C'est un état indiquant que l'information est
                                manquante ou non applicable nécessitant des opérateurs spéciaux comme IS NULL
                                ou IS NOT NULL pour les filtrer.

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

L’opérateur IS

                 Syntaxe                                  Filtrer les résultats
                                                         où les valeurs d’une
SELECT colonne1, colonne2, …                             colonne sont à NULL
FROM nom_table
WHERE nom_colonne IS NULL;

Filtrer les résultats                                                     Syntaxe
où les valeurs d’une
colonne ne sont pas                                      SELECT colonne1, colonne2, …
                                                         FROM nom_table
        à NULL                                           WHERE nom_colonne IS NOT NULL;

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple1

        Quels sont les clients qui n’ont pas d’adresse E-mail ? On affichera les champs
        « NomClient » et « PrenomClient ».

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple1

                                        SELECT NomClient, PrenomClient
                                        FROM client
                                        WHERE EmailClient IS NULL;

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple2

        Quels sont les clients qui possèdent une adresse E-mail ? On affichera les champs
        « NomClient », « PrenomClient » et « EmailClient ».

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple2

                                         SELECT NomClient, PrenomClient, EmailClient
                                         FROM client
                                         WHERE EmailClient IS NOT NULL ;

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 3-14-Les sous-requêtes

```text
Manipulation des données d’une BDR
               en mode SQL

             Les sous-requêtes

                                                                                                          1

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Définition

      ❑ En SQL, une sous-requête appelée aussi requête imbriquée consiste à exécuter
          une requête à l’intérieur d’une autre.

      ❑ Une requête imbriquée est souvent utilisée au sein de la clause WHERE pour
          remplacer une ou plusieurs valeurs constantes.

      ❑ Les sous-requêtes constituent un moyen simple et efficace de gérer les requêtes
          qui dépendent des résultats d'une autre requête.

      ❑ Elles offrent une meilleure structure, permettant de décomposer des requêtes
          complexes en étapes plus simples.

 ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Syntaxe générale

                                               Syntaxe
                  SELECT colonne1, colonne2, …
                  FROM nom_table
                  WHERE Condition (SELECT nom_colonne

                                         FROM nom_table
                                         WHERE Condition);

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple1

        Quels sont les clients ayant un chiffre d’affaires encours supérieur à la moyenne de tous
        les chiffres d’affaires encours ? On affichera les champs NomClient, PrenClient et
        CAEncours.

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple1

                    SELECT NomClient, PrenClient, CAEncours
                    FROM client
                    WHERE CAEncours > (SELECT AVG(CAEncours)

                                               FROM client);

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple2

Quels sont les articles qui n’ont jamais été commandés ? On affichera les champs
CodeArticle et DesArticle.

Table article                                            Table details

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple2

Liste de tous les articles                               Liste des articles commandés

       AR001                                                      AR001

AR002         AR003                                      ∉ AR002  AR003

       AR004                                                      AR004

AR005         AR006

                            Liste des articles non
                                 commandés

                                   AR005

                                   AR006

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple2

               SELECT CodeArticle, DesArticle
               FROM article
               WHERE CodeArticle NOT IN (SELECT DISTINCT CodeArticle

                                                   FROM details);

 ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Points clés

       ❑ Parenthèses : La sous-requête doit être toujours entourée de parenthèses ()
       ❑ Emplacement : La sous-requête doit être placée dans la clause WHERE
       ❑ Opérateurs : =, <, <=, >, >=, <> (pour une valeur unique) ou IN, NOT IN (pour des listes

           de valeurs)
       ❑ Ordre d’exécution : La requête interne (sous-requête) est exécutée en premier,

           puis son résultat est utilisé par la requête externe.

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 3-2-présentation de la base de données - Gestion Commandes

```text
La manipulation des données d’une BDR
                 en mode SQL

                 Base de données
            « Gestion_commandes »

       SLeectlaionnga1ge: SNQotLion comptable

Base de données : Gestion_commandes

       ➢ Soit la représentation textuelle suivante d’une base de données simplifiée
           intitulée "Gestion_commandes" d’une entreprise spécialisée dans la vente en
           gros d’articles de fournitures scolaires :
           Client (CodeClient, NomClient, PrenClient, VilleClient, TelClient, EmailClient,
                     CAEncours, CumulCA)
          Commande (NumComm, DateComm, CodeClient#)
          Article (CodeArticle, DesArticle, PrixUnit, QteStock)
          Details (NumComm#, NumLigne, CodeArticle#, QteComm)

       SLeectlaionnga1ge: SNQotLion comptable

Base de données : Gestion_commandes
       ➢ Représentation graphique de la base de données "Gestion_commandes" :

       SLeectlaionnga1ge: SNQotLion comptable

Base de données : Gestion_commandes

➢ Soit le tableau de description des colonnes :

   Colonne                 Description                      Type                  Contrainte

CodeClient   Code unique d’un client                Chaîne de taille 5   Obligatoire
NomClient    Nom d’un client                        Chaîne de taille 30  Obligatoire
PrenClient   Prénom d’un client                     Chaîne de taille 30  Obligatoire
VilleClient  Ville d’un client                      Chaîne de taille 30  Unique
TelClient    Numéro de téléphone d’un client        Chaîne de taille 8   Unique
EmailClient  Adresse électronique d’un client       Chaîne de taille 50  >=0
CAEncours    Chiffre d’affaires de l’année encours  Decimal (12,3)       >=0
CumulCA      Cumul des chiffres d’affaires          Decimal (12,3)

       SLeectlaionnga1ge: SNQotLion comptable

Base de données : Gestion_commandes

  Colonne                 Description                  Type                     Contrainte

NumComm      Numéro unique d’une commande       Chaîne de taille 10  Obligatoire
DateComm     Date d’une commande                Date
CodeArticle  Code unique d’un article           Chaîne de taille 5   Obligatoire
DesArticle   Désignation d’un article           Chaîne de taille 50  (PrixUnit > 0)
PrixUnit     Prix unitaire d’un article         Decimal (12,3)       (Par défaut 0) et (QteStock >= 0)
QteStock     Quantité en stock d’un article     Entier
NumLigne     Numéro de la ligne d’une commande  Entier               >0
QteComm      Quantité commandée d’un article    Entier

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 3-3-Création de la base de données - Gestion Commandes - mode assisté

```text
La manipulation des données d’une BDR
                 en mode SQL

                 Base de données
            « Gestion_commandes »

       SLeectlaionnga1ge: SNQotLion comptable

Base de données : Gestion_commandes

         Client (CodeClient, NomClient, PrenClient, VilleClient, TelClient, EmailClient,
                    CAEncours, CumulCA)

         Commande (NumComm, DateComm, CodeClient#)
         Article (CodeArticle, DesArticle, PrixUnit, QteStock)
         Details (NumComm#, NumLigne, CodeArticle#, QteComm)

       SLeectlaionnga1ge: SNQotLion comptable

Base de données : Gestion_commandes
       ➢ Représentation graphique de la base de données "Gestion_commandes" :

       SLeectlaionnga1ge: SNQotLion comptable

Base de données : Gestion_commandes

➢ Soit le tableau de description des colonnes :

   Colonne                 Description                      Type                  Contrainte

CodeClient   Code unique d’un client                Chaîne de taille 5   Obligatoire
NomClient    Nom d’un client                        Chaîne de taille 30  Obligatoire
PrenClient   Prénom d’un client                     Chaîne de taille 30  Obligatoire
VilleClient  Ville d’un client                      Chaîne de taille 30  Unique
TelClient    Numéro de téléphone d’un client        Chaîne de taille 8   Unique
EmailClient  Adresse électronique d’un client       Chaîne de taille 50  >=0
CAEncours    Chiffre d’affaires de l’année encours  Decimal (12,3)       >=0
CumulCA      Cumul des chiffres d’affaires          Decimal (12,3)

       SLeectlaionnga1ge: SNQotLion comptable

Base de données : Gestion_commandes

  Colonne                 Description                  Type                     Contrainte

NumComm      Numéro unique d’une commande       Chaîne de taille 10  Obligatoire
DateComm     Date d’une commande                Date
CodeArticle  Code unique d’un article           Chaîne de taille 5   Obligatoire
DesArticle   Désignation d’un article           Chaîne de taille 50  (PrixUnit > 0)
PrixUnit     Prix unitaire d’un article         Decimal (12,3)       (Par défaut 0) et (QteStock >= 0)
QteStock     Quantité en stock d’un article     Entier
NumLigne     Numéro de la ligne d’une commande  Entier               >0
QteComm      Quantité commandée d’un article    Entier

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 3-4-Insertion de lignes en mode SQL

```text
Manipulation des données d’une BDR en
                   mode SQL

                 Insertion de lignes
                      Mode SQL

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

 Insertion de lignes

       Syntaxe de base :

          INSERT INTO nom_table [(Liste_colonnes)] VALUES (Liste_valeurs);

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Application

Question :
On souhaite ajouter un nouveau client. Ecrire la requête SQL permettant
d’ajouter les informations suivantes à la base de données :

CodeClient  NomClient  PrenClient  VilleClient           TelClient      EmailClient   CAEncours    CumulCA
   CL004      CHARFI      Imed       GAFSA               82300200   charfi@gmail.com        0.000        0.000

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Application

       Réponse1 :
       INSERT INTO Client (CodeClient, NomClient, PrenClient, VilleClient, TelClient,
       EmailClient, CAEncours, CumulCA) VALUES (‘CL004’, ’CHARFI’, ’Imed’, ‘GAFSA’,
       ’82300200’, ‘charfi@gmail.com’, 0, 0);

       Réponse2 :
       INSERT INTO Client VALUES (‘CL004’, ’CHARFI’, ’Imed’, ’GAFSA’, ’82300200’,
       ‘charfi@gmail.com’, 0, 0);

 ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Remarque 1

       ➢ L’ordre des valeurs fournies par le paramètre "liste_valeurs" doit être le
           même que celui des colonnes données pour "liste_colonnes".

       Exemple :
       INSERT INTO Client (NomClient, PrenClient, CodeClient, VilleClient,
       EmailClient, CAEncours, TelClient, CumulCA) VALUES (’BEJI’, ’Firas’,
       ‘CL005’, ’SIDI BOUZID’, NULL, 0, ’88250250’, 0);

 ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Remarque 2

       ➢ On peut insérer plusieurs lignes dans une table avec une seule requête
        Exemple :
        INSERT INTO Article VALUES
        (‘AR005’, ‘Cahier 48 pages’, 4.850, 20),
        (‘AR006’, ‘Crayon BIC’, 2.350, 200),
        (‘AR007’, ‘Chemise Craft’, 0.450, 2000);

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 3-5-Insertion de lignes en mode SQL - Conditions à respecter

```text
Manipulation des données d’une BDR en
                   mode SQL

                 Insertion de lignes
              Conditions à respecter

 ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Insertion de lignes

        ➢ Les conditions suivantes doivent être respectées :
             o Les types de données pour "liste_valeurs" doivent être compatibles avec
                 ceux des colonnes de la table.
             o Unicité des lignes (contrainte de clé primaire).
             o Caractère obligatoire associé à une colonne (clause NOT NULL).
             o Contrainte d’intégrité référentielle (FOREIGN KEY : Clé étrangère).
             o Unicité des valeurs d’une colonne (contrainte UNIQUE).
             o Vérification des conditions de validité (clause CHECK).

 ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Insertion de lignes

        Exemple1 :
        INSERT INTO Client (CodeClient, NomClient, PrenClient, VilleClient)
        VALUES (‘CL006’, ’SEFI’, ’Roua’, ’TOZEUR’) ;

     Les colonnes absentes ne sont pas obligatoires, ils vont recevoir une NULL au
     moment de l’insertion.

 ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Insertion de lignes

        Exemple2 : Contrainte de table (clé primaire)
        INSERT INTO Client (CodeClient, NomClient, PrenClient, VilleClient)
        VALUES (‘CL005’, ’CHOUCHENE’, ’Fraj’, ’MEDENINE’) ;

     Cette commande n’est pas exécutée : violation de la contrainte de table, le client
     ayant le code 'CL005' est déjà existant dans la table.

 ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Insertion de lignes

Exemple3 : Contrainte NOT NULL                            ’CHOUCHENE’,  ’Fraj’,  NULL,
INSERT INTO Client VALUES ('CL007’,
‘89280280’,’fraj@yahoo.fr’,0,0) ;

Cette commande n’est pas exécutée : violation de la contrainte NOT NULL pour
la colonne VilleClient.

 ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Insertion de lignes

        Exemple4 : Contrainte UNIQUE
        INSERT INTO Client VALUES (‘CL007’, ’CHOUCHENE’, ’Fraj’, ‘MEDENINE’,
        ‘80200200’, ‘fraj@gmail.com’, 0, 0) ;

     Cette commande n’est pas exécutée : violation de la contrainte UNIQUE pour la
     colonne TelClient.

 ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Insertion de lignes

        Exemple5 : Contrainte CHECK
        INSERT INTO Article VALUES (‘AR008’, ’Tube colle’, 1.250,-50);

     Cette commande n’est pas exécutée : violation de la contrainte CHECK pour la
     colonne QteStock qui doit être >=0.

 ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Insertion de lignes

        Exemple6 : Contrainte FOREIGN KEY
        INSERT INTO Commande VALUES (‘104-2025’, ‘2025-12-18’, ‘CL009’);
     Cette commande n’est pas exécutée : violation de la contrainte FOREIGN KEY
     sur la colonne CodeClient, Le client ayant le code ‘CL009’ n’existe pas dans la
     table Client

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 3-5-Mise à jour de lignes en mode SQL

```text
Manipulation des données d’une BDR en
                   mode SQL

              Modification de lignes
                    en mode SQL

 ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Modification de lignes

        Syntaxe de base :

           UPDATE nom_table
           SET nom_colonne1 = Valeur1 [, nom_colonne2 = Valeur2, …]
           [WHERE Condition];

 ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Modification de lignes

      Rôle et importance de la clause WHERE :
            ➢ Elle sert à filtrer les enregistrements à modifier, en spécifiant une
                condition pour cibler uniquement les lignes qui doivent être mises à jour.
            ➢ Sans WHERE, la commande UPDATE affecterait toutes les lignes de la
                table.
            ➢ On peut utiliser les opérateurs (<, >, <=, >=, =, <>, AND, OR, NOT, IN,
                BETWEEN, LIKE, IS) pour créer des conditions.

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Application

       Exemple 1 :
       Ecrire la requête SQL permettant d’augmenter le prix unitaire de tous les
       articles de 15%.

       Réponse :
       UPDATE article
       SET PrixUnit = PrixUnit + PrixUnit*15/100 ;

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Application

       Exemple 2 :
       Le client ayant le code ‘CL003’ vient de changer de numéro de téléphone, le
       nouveau numéro est ‘85125125’. Ecrire la requête SQL correspondante.

       Réponse :
       UPDATE client
       SET TelClient = ‘85125125’
       WHERE CodeClient = ‘CL003’;

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Remarque

          Lors de la modification des lignes de la table, il faut prendre en
          considération les contraintes déjà indiquées afin d’éviter les
          erreurs à l’exécution de la requête UPDATE.

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Remarque

      Exemple :
      Mettre à jour la quantité en stock du produit dont le code est 'AR001' en lui
      retranchant une quantité égale à 200.
      Réponse :
      UPDATE article
      SET QteStock = QteStock – 200
      WHERE CodeArticle = ‘AR001’;

       Si la quantité en stock après mise à jour est < 0, la commande ne sera pas
       exécutée : violation de la contrainte CHECK, la quantité en stock doit être >=0

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Conclusion

      Rôle de la requête UPDATE :
            ➢ Elle sert à modifier des données existantes dans une ou plusieurs lignes
                d’une table.
            ➢ C'est une commande fondamentale pour maintenir les bases de données à
                jour, en remplaçant les anciennes valeurs par de nouvelles.
            ➢ Elle permet de mettre à jour des valeurs de colonnes spécifiques en
                utilisant une clause « WHERE » pour cibler les enregistrements concernés,
                ou de modifier toutes les lignes si aucune condition n'est spécifiée.

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 3-6-Suppression de lignes en mode SQL

```text
Manipulation des données d’une BDR en
                   mode SQL

             Suppression de lignes en
                      mode SQL

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Suppression de lignes

        Syntaxe de base :

              DELETE FROM nom_table
              [WHERE Condition];

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Application

       Exemple 1 :
       Ecrire la requête SQL permettant de supprimer tous les détails de la commande
       ayant le numéro ‘102-2025’.

       Réponse :
       DELETE FROM details
       WHERE NumComm = ‘102-2025’;

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Remarque

          Contraintes d'intégrité : Si une ligne est liée à une autre table par une clé
          étrangère (foreign key), la suppression peut échouer ou entraîner des
          suppressions en cascade selon la configuration de votre base de données.

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Remarque

      Exemple 2 :
      Ecrire la requête SQL permettant de supprimer l’article ayant le code ‘AR001’

      Réponse :
      DELETE FROM article
      WHERE CodeArticle = ‘AR001’;

        Si l’article ‘AR001’ est lié à une ou plusieurs lignes dans la table details et en cas
        d’absence de la clause ON DELETE CASCADE, la commande ne sera pas
        exécutée à cause de la violation de la contrainte d’intégrité référentielle.

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Remarque

      Exemple 3 :
      Ecrire la requête SQL permettant de supprimer le client dont le code est
      ‘CL003’
      Réponse :
      DELETE FROM client
      WHERE CodeClient = ‘CL003';

        La suppression de ce client entraine la suppression de toutes ses commandes ainsi
        que les lignes associées à ses commandes si la contrainte d’intégrité ON DELETE
        CASCADE est vérifiée.

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Application

       Exemple 4 :
       Ecrire la requête SQL permettant de supprimer tous les enregistrements de la
       table details

Réponse :             Attention : la table sera vidée, mais sa
DELETE FROM details;  structure restera intacte

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 3-9-La requête SELECT - Les opérateurs de comparaison

```text
Manipulation des données d’une BDR en
                   mode SQL

                 La recherche de lignes
                       en mode SQL

               Filtrer vos lignes avec la
                     clause WHERE

 ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

La commande SELECT

       La commande SELECT est l'instruction la plus utilisée en SQL. Son rôle principal est
       d'extraire des données à partir d'une ou plusieurs tables d'une base de données.

                                                  Syntaxe
                              SELECT nom_des_colonnes
                              FROM nom_tables
                              WHERE conditions_de_filtrage

        La clause WHERE est utilisée dans les requêtes afin de filtrer les données qui
        respectent une condition précise. Cela permet d’extraire uniquement les lignes
        désirées d’une table dans une base de données.

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

 Exemple1

                                                                   Afficher la liste des articles ayant une
                                                                   quantité en stock > 100

                                                               SELECT *
                                                               FROM article
                                                               WHERE QteStock > 100 ;

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Les opérateurs de comparaison

 opérateur                               Description de l’opérateur

=            Égal
<            Strictement inférieur
>            Strictement supérieur
<=           Inférieur ou égal
>=           Supérieur ou égal
<>           Différent
IN           Vérifie si une valeur correspond à une valeur dans une liste
BETWEEN      Valeurs comprises entre un intervalle de données (plage de valeurs ou de dates)
LIKE         Recherche un motif dans une colonne (souvent avec des jokers comme % et _)
IS NULL
IS NOT NULL  Vérifie si une valeur est nulle ou non

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

   Les opérateurs logiques

 opérateur                   Description de l’opérateur

AND         VRAI si toutes les conditions liées sont VRAIES
OR          VRAI si au moins une des conditions liées est VRAIE
NOT         Inverse le résultat d'une condition

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple2

        Quels sont les commandes appartenant au client ayant le code « CL001 » ? On affichera les
        champs « NumComm » et « DateComm ».

                                                                                 SELECT NumComm, DateComm
                                                                                 FROM commande
                                                                                 WHERE CodeClient = 'CL001' ;

ManipSuelacttiioonnd1es:dNonontéieosn dc’oumneptBaDbRle

Exemple3

        Quels sont les articles ayant un prix unitaire inférieur ou égal à 1 dinar et une quantité en
        stock supérieure à 200 ? On affichera tous les champs de la table article.

                                                                           SELECT *
                                                                           FROM article
                                                                           WHERE PrixUnit <= 1.000 AND QteStock > 200;

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 3-Notion de base de données

```text
Concepts fondamentaux d’une base de
           données relationnelle

                    Notion de base de
                          données

     C’Seescttqiounoi1un:eNBoatsioendceomdpotnanbéeles ?

 Mise en situation

• On suppose que vous êtes le chef d’une entreprise et vous pensez toujours à gagner plus d’argent
• Alors vous allez poser plusieurs questions tel que :

Entreprise  • Quel est le produit
               le plus vendu ?

            • Quel est le meilleur
               client ?

                                                                                                    2

   C’Seescttqiounoi1un:eNBoatsioendceomdpontanbéeles ?  Service client

Mise en situation

                    J’ai besoin de :
                    • La liste des clients
                    • La liste des produits
                    • La Liste des commandes

Magasinier                                              Service Comptabilité et Gestion

                                                                                                                                                    3

    C’Seescttqiounoi1un:eNBoatsioendceomdpontanbéeles ?

Organisation des données

   • Les informations dont vous-avez besoin sont sauvegardées sous différents supports :

                   Ordinateur          • Fiches
Organiser les données sur des          • Cahiers
supports informatiques                 • Registres
                                       • Boites d’archives
            • Disque dur               • Casiers
            • Flash disque             • armoires
            • CD, DVD
            • Etc.             papier

                                                                                          4

    C’Seescttqiounoi1un:eNBoatsioendceomdpontanbéeles ?        La solution consiste à
                                                               grouper, organiser et
Organisation des données                                       structurer les données

                                          Comment je peux
                                      prendre des décisions

                                         avec des données
                                      éparpillés partout sous
                                      différents supports et

                                               formats ?

                                                                                       5

     C’Seescttqiounoi1un:eNBoatsioendceomdpontanbéeles ?

Notion de base de données

Le fait de grouper les données, les organiser et les structurer, donne naissance à une base de données

                           Client                         Commande                    Produit

                          NumClient                       NumComm                    IdProduit
                          NomClient                       NumClient                  Designation
                          …                               DateComm                   Prix
                                                                                     …

NumClient  Nom et Prénom  Adresse  Téléphone                         IdProduit  Désignation       Quantité  Prix
   CL001    Taki Academy  Sahloul  73 832 000                         P12345       Cahier            1000   2,500
      …             …                                                     …           …                …
                              …         …                                                                     …

                                   N° Commande            NumClient  Date Commande
                                      1250/2024              CL001       10/07/2024
                                            …                   …              …

                                                                                                                   6

     C’Seescttqiounoi1un:eNBoatsioendceomdpontanbéeles ?

Définition d’une base de données

   Une base de données est une collection de données structurées relative à un ou plusieurs
   domaines du monde réel, Elle est persistante, structurée, non redondante et exhaustive.

❑ Persistante )‫ : )دائمة‬Mémorisation + Disponibilité
❑ Structurée ‫ : (منظمة)‬Bien organisée
❑ Non redondante : Eviter les répétitions inutiles ‫(تجنب التكرار الزائد)‬
❑ Exhaustive : Complète ‫ ,(كاملة)‬intégrale ‫(شاملة)‬

       En français       En anglais   En arabe
Base de données (BD)  Database (DB)
                                     ‫قاعدة بيانات‬

                                                                                             7

   C’Seescttqiounoi1un:eNBoatsioendceomdpontanbéeles ?

Utilité d’une base de données

 Qu'est-ce que   ✓ Modifier une commande                  ✓ Ajouter un client
  je peux faire  ✓ Modifier adresse, tel, … d’un client   ✓ Ajouter un produit
avec cette base  ✓ Modifier prix, désignation, … d’un     ✓ Ajouter une commande
  de données ?
                    produit                              ✓ Supprimer un client
                                                         ✓ Supprimer un produit
                 ✓ Rechercher un client                  ✓ Supprimer une commande
                 ✓ Rechercher un produit
                 ✓ Consulter une commande                                                                                8

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 4-Intérets et modèles de bases de données

```text
Concepts fondamentaux d’une base de
          données relationnelle

               Intérêts de l’utilisation des
                    bases de données

                  Modèles de bases de
                         données

      SectNioonti1on: dNeobtiaosnecdoempdtoanbnléees

Définition d’une BD

     Une base de données est une collection de données structurées relative à un ou
     plusieurs domaines du monde réel, Elle est persistante, structurée, non redondante et
     exhaustive.
     .

     SInetcétrioênts1d:e Nl’uotiloisnactioomnpdtaebsleBD

La centralisation

   Les données sont regroupées dans une structure centrale en évitant la redondance et
   peuvent être utilisées par plusieurs programmes et plusieurs utilisateurs.

                                                                 Serveur
                                                                                               BD

Client  Client  Client

      SInetcétrioênts1d:e Nl’uotiloisnactioomnpdtaebsleBD

Indépendance entre données et programmes

     Les données sont décrites indépendamment des programmes contrairement aux langages
     traditionnelles (cobol, pascal, etc.) où elles sont décrites dans les programmes qui les
     exploitent.

                        Séparer les données de tous les programmes qui les utilisent

     SInetcétrioênts1d:e Nl’uotiloisnactioomnpdtaebsleBD

Intégration des liaisons entre les données

   Les relations entre les données font partie de la base de données et non pas des
   programmes comme dans le cas d’une organisation en fichiers.

Exemple :

    SInetcétrioênts1d:e Nl’uotiloisnactioomnpdtaebsleBD

Intégrité des données

  Se traduit par un ensemble de règles (unicité, référence et valeur) permettant d’assurer
  la cohérence des données. Les données stockées doivent représenter exactement ce qui se
  produit dans la réalité.
  Exemples :

        o Chaque élève possède un identifiant unique
        o La note d’un élève dans une matière doit être comprise entre 0 et 20
        o Un élève appartient à une section existante dans le lycée

   SInetcétrioênts1d:e Nl’uotiloisnactioomnpdtaebsleBD

Partage de données

Des utilisateurs différents peuvent accéder en même temps aux mêmes données, le
système doit gérer la concurrence d’accès en ordonnançant les demandes.

    LSeesctmiondè1le:s Ndeotbioansecsomdeptdaobnlenées

Le modèle hiérarchique

Organise les données dans une structure arborescente, où chaque enregistrement dispose
d'un seul parent

Exemple :          Produit
                   Ventes
           Client
                                Représentant
                                 Département

 LSeesctmiondè1le:s Ndeotbioansecsomdeptdaobnlenées

Le modèle réseau

Est une extension du modèle hiérarchique qui autorise des relations plusieurs-à-plusieurs
entre des enregistrements liés.

Exemple :

           Produit                                   Département
           Ventes                                    Représentant
           Client

     LSeesctmiondè1le:s Ndeotbioansecsomdeptdaobnlenées

Le modèle orienté objet

    Ce modèle définit une base de données comme une collection d'objets associés à des
    caractéristiques et des méthodes.

Objet 1           Objet 2           Objet 3

         Objet 5           Objet 4

    LSeesctmiondè1le:s Ndeotbioansecsomdeptdaobnlenées

Le modèle relationnel

  Consiste à présenter les objets et les liens à l’aide d’une structure appelée table.
Exemple :

   LSeesctmiondè1le:s Ndeotbioansecsomdeptdaobnlenées

Le modèle relationnel

Exemple :               Table Matière                                  Table Elève
                        Designation
          IdMat  Algo et programmation  Coefficient        NumElev     NomElev PrenomElev   DateNaiss
            M01                                3             1234                          10/10/2005
            M02               STI              3             1277      Tounsi       Ahmed  05/03/2008
            M03            Anglais            1,5            1458                          23/07/2006
                                                                       Ouni         Wafa

                                                                       Selmi        Amina

                                                           Table Note

                 IdMat                  NumElev            NC                 NS
                  M01                                                        17.25
                  M02                                1234  18.25             19.75
                  M02                                                        18.00
                  M03                                1234  20.00             16.25

                                                     1458  16.75

                                                     1277  15.00

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 5-Notion de SGBD

```text
Concepts fondamentaux d’une base de
          données relationnelle

        Définition et fonctionnalités
                   d’un SGBD

  SectDioénfi1nit:ioNnodti’oun cSoGmBpDtable

Introduction

 Une base de données permet de manipuler les données d’une manière simple et
 fiable. Afin de pouvoir contrôler ces données ainsi que les utilisateurs, on fait
 appel à un logiciel qui permet de gérer les données de la base, assurer sa
 protection et sa sécurité et fournir des interfaces pour accéder aux données :
 c’est le Système de Gestion de Base de Données (SGBD).

          En français              En anglais              En arabe

Système de Gestion de Base  Database Management  ‫نظام التصرف في قواعد البيانات‬
      de Données (SGBD)         System (DBMS)

 SectDioénfi1nit:ioNnodti’oun cSoGmBpDtable

 Définition

➢ Un Système de Gestion de Base de Données (SGBD) est un logiciel qui
    permet de décrire, modifier, interroger et administrer les données d’une
    base de données.

➢ Le SGBD est constitué de deux composantes principales :
     ❑ un moteur
     ❑ une interface.

       SecDtiéofnin1iti:onNdot’uionnScGoBmDptable

Les composants d’un SGBD

Utilisateur  Interface du SGBD                     L’interface est située entre le moteur
                                                   et les utilisateurs et offre un accès
                 Moteur du SGBD                    facile et convivial aux données.

                                        BD         Le moteur assure la plupart des
                 SGBD                              fonctionnalités du SGBD (Définition
                                                   des données, manipulation des
                                                   données, contrôle des données, etc.)

     LSeesctfionc1tio:nsNodt’uionnScGoBmDptable

La définition des données

   ➢ Offre à l’utilisateur des moyens pour décrire les objets qui vont constituer la
       base de données, leurs attributs, leurs liens ainsi que leurs contraintes
       éventuelles.

   ➢ Ces moyens constituent un langage de description de données (LDD).
   ➢ Exemple : création des entités : Elève, Section, Classe, ...

      LSeesctfionc1tio:nsNodt’uionnScGoBmDptable

La manipulation des données

     ➢ Regroupe les outils et les mécanismes qui permettent de manipuler le contenu
         d’une BD par les utilisateurs (création, recherche, consultation, suppression,
         etc.).

     ➢ Ces outils forment un langage de manipulation de données (LMD).
     ➢ Exemple : insertion d’un nouvel élève, création d’une section, suppression

         d’une classe, etc.

   LSeesctfionc1tio:nsNodt’uionn ScGoBmDptable

L’intégrité des données

  ➢ C’est un concept relatif à la qualité de l’information enregistrée, celle-ci doit
      vérifier certaines propriétés (conditions) appelées contraintes d’intégrité
      qui peuvent être spécifiées lors de la définition du schéma de la BD ou par le
      SGBD et nécessitent un effort de programmation.

  ➢ Exemple : lors de l’inscription d’un élève, on doit vérifier l‘existence de la
      section ainsi que son âge et son niveau d’études.

     LSeesctfionc1tio:nsNodt’uionnScGoBmDptable

La gestion des accès concurrents

    ➢ Plusieurs utilisateurs peuvent accéder simultanément aux données d’une base.
    ➢ Le SGBD offre des mécanismes de gestion de conflits d’accès (autorisation

        d’accès multiple en consultation, verrouillage lors d’accès en modification,
        etc.).

     LSeesctfionc1tio:nsNodt’uionnScGoBmDptable

La confidentialité

   ➢ La mise en commun des données de la BD accroît le besoin en confidentialité.
       Cette dernière est assurée par le biais de mots de passe et de privilèges
       d’accès.

   ➢ Exemple : seulement le directeur du lycée a le droit de changer l’affectation
       d’un élève d’une classe à une autre.

       LSeesctfionc1tio:nsNodt’uionnScGoBmDptable

La sécurité de fonctionnement

      ➢ Le SGBD offre des mécanismes permettant de remettre la base de données
          à un état opérationnel en cas d’incident matériel ou logiciel.

      ➢ Ces mécanismes sont basés sur l’historique des opérations réalisées sur la
          base de données.

      ➢ Exemple : sauvegarde de la base de données une fois par semaine et
          restauration en cas de panne.

      SecLteiosnp1rin:cNipoatuixonScGoBmDptable

Quelques exemples de SGBD

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 6-Structure d'une BDR-Introduction

```text
Structure d’une base de données
            relationnelle

              Introduction

 SectiSotnru1ct:uNreotdi’ounnecoBmDpRtable

Objectifs

➢ Découvrir les éléments constituant une base de données relationnelle
➢ Apprendre à représenter la structure d’une base de données relationnelle.

  SectiSotnru1ct:uNreotdi’ounnecoBmDpRtable

Introduction

➢ Une base de données est structurée est organisée selon un modèle de
    données (hiérarchique, réseau, relationnel, …).

➢ Le modèle le plus utilisé aujourd’hui est le modèle relationnel : c’est une
    manière de structurer les informations sous la forme de matrices que l’on
    appelle tables ou relations.

➢ C’est à ce modèle que nous allons nous intéresser.

  SectiSotnru1ct:uNreotdi’ounnecoBmDpRtable

Introduction

➢ Selon le modèle relationnel, une base de données est composée
    essentiellement de :
      o Tables
      o Colonnes (champ, attribut, propriété)
      o Lignes (enregistrement, occurrence, n-uplet)
      o Clés primaires
      o Clés étrangères
      o Contraintes d’intégrités

 SecStitornuc1tu:reNodt’uionne cBoDmRptable

Exemple
 Soit la base de données : Gestion_notes

                                             Représentation graphique

     SecStitornuc1tu:reNodt’uionne cBoDmRptable

     Exemple
Extrait de données de la base Gestion_notes

              Table Matière                                  Table Elève
              Designation
IdMat  Algo et programmation  Coefficient        NumElev     NomElev PrenomElev   DateNaiss
 M01                                 3             1234                          10/10/2005
 M02                STI              3             1277      Tounsi       Ahmed  05/03/2008
 M03             Anglais            1,5            1458                          23/07/2006
                                                             Ouni         Wafa

                                                             Selmi        Amina

                                                 Table Note

       IdMat                  NumElev            NC                 NS
        M01                                                        17.25
        M02                                1234  18.25             19.75
        M02                                                        18.00
        M03                                1234  20.00             16.25

                                           1458  16.75

                                           1277  15.00

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 7-Notion de table

```text
Structure d’une base de données
            relationnelle

            Notion de table

  SectNioonti1on: dNeotaiobnlecomptable

Présentation

 ➢ Les données d’une base de données sont réparties sur un ensemble de tables.
 ➢ Une table est un ensemble de données relatives à un même sujet (ou entité)

     structurées sous forme de tableau.
 ➢ Exemples :

      ✓ Table ELEVE
      ✓ Table VOITURE
      ✓ Table PRODUIT
      ✓ …

SectNioonti1on: dNeotaiobnlecomptable

Exemple

Structure de la table ELEVE                                    Ligne

  Colonne

Numero  Nom                  Prenom     DateNaiss  Telephone
  1100  Tounsi                Dorra    10/05/2005  20 100 000
  1200   Ouni                 Walid    11/08/2008  50 200 200
  1300  Korbi                 Sana     18/09/2007  98 200 000
  1400  Jemli                 Salem    23/04/2009  52 555 555

        SectNioonti1on: dNeotaiobnlecomptable

Structure de la table

       ➢ Une table est composée horizontalement d’un ensemble de lignes et
           verticalement d’un ensemble de colonnes.

       ➢ Les colonnes décrivent les propriétés relatives au sujet représenté par la
           table.

       ➢ Les lignes correspondent aux occurrences du sujet.
       ➢ Une table peut être désignée par le terme Relation du fait qu’on trouve des

           données qui sont en relation avec un sujet donné.

SectNioonti1on: dNeotaiobnlecomptable

Lexique

En français  En anglais  En arabe                   Synonymes
    Table       Table                  Relation / Table relationnelle
                           ‫جدول‬

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 8-Notion de colonne

```text
Structure d’une base de données
            relationnelle

          Notion de colonne

  SeNctoitoinon1d:e Ncoltoionnecomptable

Présentation

 ➢ Dans une table une colonne correspond à une propriété élémentaire de l’objet
     décrit par cette table.

 ➢ Une colonne est décrite par :
      o Un nom
      o Un type de données
      o Une taille éventuelle
      o Un indicateur de présence obligatoire
      o Une valeur par défaut éventuelle
      o Une règle éventuelle indiquant les valeurs autorisées

 SeNctoitoinon1d:e Ncoltoionnecomptable

Description

               Un nom                        Un type de données                         Une taille

Il est soumis aux mêmes règles de     Numérique, chaîne de caractères     Pour certains types de données
nommage des variables dans les        (texte), date, booléen, multimédia  (numérique texte), la taille indique
langages de programmation.            (image, son, vidéo), etc.           la longueur maximale que peut
                                                                          prendre la colonne.
   Un indicateur de présence                    Colonne
             obligatoire                                                  Une règle indiquant les valeurs
                                            Une valeur par défaut                      autorisées
Indique si cette colonne doit être
renseignée ou vide dans certains      Permet d’attribuer une valeur par   Une colonne peut être soumise à
cas, on dit qu’elle contient une      défaut lorsqu’aucune valeur n’a     certaines règles (exemple la
valeur nulle (≠0 et de chaine vide).  été attribuée à cette colonne.      valeur de la colonne doit être
                                                                          inférieure à une certaine valeur).

SeNctoitoinon1d:e Ncoltoionnecomptable

Exemple

Structure de la table ARTICLE

  Nom     Description                    Type de données       Taille  Obligatoire
colonne                                                                          Valeur par

                                                                                    défaut
                                                                                             Valeurs
                                                                                                 autorisées

CodeArt   Code de l’article              Chaîne de caractères  10      Oui

DesArt    Désignation de l’article       Chaîne de caractères  50      Oui

PrixUnit  Prix unitaire de l’article     Réel                  8,3     Non     >0

QteStock Quantité en stock de l’article  Entier                5       Non  0  ≥0

SeNctoitoinon1d:e Ncoltoionnecomptable

Exemple
    Aperçu de la structure de la table ARTICLE avec le SGBD MySQL

SeNctoitoinon1d:e Ncoltoionnecomptable

Lexique

En français  En anglais  En arabe       Synonymes
  Colonne      Column
                           ‫عمود‬            Champ
                                         Attribut
                                         propriété

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] 9-Notion de ligne

```text
Structure d’une base de données
            relationnelle

            Notion de ligne

  SectiNonot1ion: dNeotliognecomptable

Présentation

 ➢ Une table est composée verticalement d’un ensemble de colonnes et
     horizontalement d’un ensemble de lignes.

 SectiNonot1ion: dNeotliognecomptable

 Exemple1
Aperçu de quelques lignes de la table ELEVE

 SectiNonot1ion: dNeotliognecomptable

 Exemple2
Aperçu de quelques lignes de la table ARTICLE

       SectiNonot1ion: dNeotliognecomptable

Définition d’une ligne

       ➢ Une ligne correspond à une occurrence du sujet représenté par la table. On
           dit aussi qu’elle correspond à un objet du monde réel.

       ➢ Une table est initialement vide lorsqu’elle est créée.
       ➢ Remplir une table par des données revient à remplir ses lignes.
       ➢ Le nombre de lignes peut être limité à quelques dizaines comme il peut

           atteindre des millions de lignes.

SectiNonot1ion: dNeotliognecomptable

Lexique

En français  En anglais  En arabe        Synonymes
    Ligne
               Record      ‫سجل‬        Enregistrement
                 Row                       n-uplet

SectiMoner1ci: pNouortiovnotcroemaptttaebnlteion
```

## [Cours] delete

```text
Supprimer des données avec DELETE FROM

LSaecCtoiomnm1an:deNoDtEioLnETcoEmFpRtaObMle

   Numero         NomPrenom                           Classe       Moyenne
1          Salem Tourki                       4SI1            15,75
2          Imen Ben Mahmoud                   3SI1            13,25
3          Mohamed Mabrouk                    4SI2            14,50

           Imen a été transférer dans un autre lycée , Mais dans la base de données
           elle existe encore.
           Comment supprimer cette élève

           En SQL, on utilise la commande DELETE FROM

 LSaecCtoiomnm1an:deNoDtEioLnETcoEmFpRtaObMle

La commande DELETE FROM sert à supprimer une ou plusieurs lignes (enregistrements) d’une table dans
une base de données.

                    DELETE FROM nom_table
                    WHERE Condition;

                             Sans WHERE, toutes les lignes de la table sont supprimées !

Section 1 : Notion coEmxpetmapbllee

Ecrire la commande SQL qui permet de supprimer l’élève dont le numéro est 2

                  DELETE FROM eleve
                  WHERE numero=2;

Section 1 : Notion coEmxpetmapbllee

  Écrire la commande SQL qui permet de supprimer tous les élèves
                  DELETE FROM eleve ;
```

## [Cours] Devoir de contrôle1 4STI-2025-2026 - Enoncé

```text
STI

3ème Sciences de l’informatique

     Devoir de contrôle n°1 (Enoncé)
(Devoir Théorique : Bases de données)

                  TakiAcademy

Exercice 1  10 min 1,5 pts

Dans un contexte de bases de données et pour chacune des propositions
suivantes, mettre une croix  devant la réponse correcte (Une seule réponse
est correcte)

1) Le terme persistance signifie :
       Assurer la cohérence des données.
       Garantir l’intégrité des données.
       La capacité de mémoriser et de pouvoir retrouver une donnée.

2) Une relation de type plusieurs à plusieurs entre deux tables A et B se traduit
   par :
       L’ajout de la clé primaire de la table A à la table B.
       L’ajout de la clé primaire de la table B à la table A et inversement.

       La création d’une nouvelle table C contenant les clés primaires des tables
       A et B.

3) La gestion des accès concurrents est une fonctionnalité du SGBD qui permet
   de :
       Gérer l’accès simultané aux données entre les utilisateurs de la base.
       Gérer la confidentialité des données entre les utilisateurs de la base.

       Remettre la base de données à un état opérationnel en cas d’incident
       matériel ou logiciel.

4) En SQL, pour supprimer une table on utilise la commande :
       DELETE TABLE NomTable
       ERASE TABLE NomTable
       DROP TABLE NomTable

5) Dans une table, la clé primaire :
       Doit être composée d’une seule colonne.
       Peut être composée d’un groupe de colonnes.
       Peut prendre la valeur NULL.

6) En SQL, la clause DISTINCT est utilisée pour :
       Interdire la redondance des valeurs de la clé primaire.
       Interdire la répétition des valeurs dans une colonne numérique.
       Eliminer les lignes en doubles dans le résultat de la requête.

Exercice 2 15 min 4,5 pts

Soit la représentation graphique suivante d’une base de données simplifiée
représentant la gestion médicale dans un centre hospitalier.

Medicament  1       Prescription       1  Consultation       1      Medecin
                ∞                 ∞                              MatMed
CodeMedic          NumConsult#            NumConsult    ∞        NomMed
Libelle            CodeMedic#             DateConsult   ∞
                   NbPrises               MatMed#                    Patient
                                          MatPat#            1  MatPat
                                                                NomPat

1. Donner la représentation textuelle de cette base de données.
…………………………………………………………………………………………………………………………
…………………………………………………………………………………………………………………………
…………………………………………………………………………………………………………………………
…………………………………………………………………………………………………………………………
…………………………………………………………………………………………………………………………

2. Compléter le tableau suivant en mettant une croix (X) dans la colonne Vrai

lorsque la proposition citée est vérifiée, ou dans la colonne Faux dans le cas

contraire.

                    Proposition                           Vrai   Faux

Un patient peut-il effectuer plusieurs consultations ?

Un médecin peut-il recevoir plusieurs patients durant la
même consultation ?
Peut-on prescrire plusieurs médicaments dans une
même consultation ?
Deux médecins différents peuvent-ils prescrire le même
médicament ?

Exercice 3 15 min 6 pts

 Afin de gérer la publication et l’évaluation des livres électroniques (ebook), on
 se propose de concevoir une base de données respectant les règles de gestion
 suivantes :

                                     Les règles de gestion
      R1 : Un ebook est rédigé par un seul auteur.
      R2 : Un auteur peut rédiger plusieurs ebook.
      R3 : Un évaluateur ne peut évaluer le même ebook qu’une seule fois.
      R4 : Un ebook peut être évalué par plusieurs évaluateurs.

Ci-dessous la représentation graphique de cette base de données conformément
aux règles de gestion déjà citées.

 Evaluateur  1       Evaluation       1     Ebook             1      Auteur
                 ∞               ∞                        ∞
idEval              idEval#              isbn                    idAut
nomPrenEval         isbn#                titre                   nomPrenAut
telEval             dateEval             datePub                 telAut
                    noteEval             url                     mailAut
                                         prix
                                         idAut#

Les champs des tables de la base sont décrits dans les tableaux suivants :

    Champ                                 Description
idEval       Identifiant d’un évaluateur.
nomPrenEval  Nom et prénom d’un évaluateur.
telEval      Numéro de téléphone d’un évaluateur.
dateEval     Date d’évaluation d’un ebook.
noteEval     Note d’évaluation attribuée par un évaluateur à un ebook
isbn         Identifiant d’un ebook.
titre        Titre d’un ebook.
datePub      Date de publication d’un ebook.
url          Lien de téléchargement d’un ebook.
prix         Prix de vente d’un ebook.
idAut        Identifiant d’un auteur.
nomPrenAut   Nom et prénom d’un auteur.
telAut       Numéro de téléphone d’un auteur.
mailAut      Adresse mail d’un auteur.

1) Il s’est avéré qu’il est nécessaire de classifier les évaluateurs selon une
   spécialité (Exemples : informatique, mathématique, biologie, etc.). Pour ce
   faire on se propose d’ajouter une table nommée Spécialité dont les champs
   sont : idSpec comme identifiant, libSpec comme libellé et descSpec comme
   description de la spécialité. Et ceci, en respectant la nouvelle règle de gestion
   suivante :

     R5 : Un évaluateur admet une seule spécialité et une spécialité concerne
     plusieurs évaluateurs.

Question : Donner la représentation textuelle de la nouvelle table Spécialité
et de la table Evaluateur tout en y apportant les modifications nécessaires.
………………………………………………………………………………………………………………………

………………………………………………………………………………………………………………………

………………………………………………………………………………………………………………………

2) Afin que le système prenne en compte les ebook rédigés par plusieurs
   auteurs, la règle R1 devient : un ebook peut être rédigé par plusieurs auteurs.
   Question : Donner la représentation textuelle des tables Ebook et Auteur en
   y apportant les modifications nécessaires, ainsi que celle de toute nouvelle
   table indispensable.

   ………………………………………………………………………………………………………………………

   ………………………………………………………………………………………………………………………

3) Selon la représentation graphique donnée, un auteur possède une seule
   adresse mail. Toutefois, en réalité, un auteur peut avoir plusieurs adresses
   mail, néanmoins, une adresse mail est propre à un seul auteur.
   Question : Afin de sauvegarder les adresses mail des auteurs dans une
   nouvelle table nommée Adresse, proposer une représentation textuelle des
   tables Auteur et Adresse.
   ………………………………………………………………………………………………………………………

   ………………………………………………………………………………………………………………………

   ………………………………………………………………………………………………………………………

Exercice 4 20 min 8 pts

 Soit la base de données intitulée "Gestion_projet" permettant de gérer les
 projets relatifs au développement de logiciels. Elle est décrite par la
 représentation textuelle simplifiée suivante :

         Developpeur (NumDev, NomDev, PrenomDev, AdrDev, EmailDev)
         Projet (NumProj, TitreProj, DateDeb, DateFin)
         Logiciel (CodeLog, NomLog, PrixLog, NumProj#)
         Realisation (NumProj#, NumDev#)

   Champ                           Description
NumDev     Numéro unique du développeur
NomDev     Nom du développeur
PrenomDev  Prénom du développeur
AdrDev     Adresse du développeur
EmailDev   Adresse Email du développeur
NumProj    Numéro unique du projet
TitreProj  Titre du projet
DateDeb    Date de début du projet
DateFin    Date de fin du projet
CodeLog    Code unique du logiciel
NomLog     Nom du logiciel
PrixLog    Prix du logiciel

Partie 1 : Création et modification de la structure de la base de données :

Soient les requêtes SQL suivantes permettant la création des tables de la base
de données :

CREATE TABLE Developpeur (
  NumDev VARCHAR(5) PRIMARY KEY,
  NomDev VARCHAR(30) NOT NULL,
  PrenomDev VARCHAR(30) NOT NULL,
  AdrDev VARCHAR(100),
  EmailDev VARCHAR(50));

CREATE TABLE Projet (
  NumProj INT(5) PRIMARY KEY,
  TitreProj VARCHAR(50) NOT NULL,
  DateDeb DATE NOT NULL,
  DateFin DATE NOT NULL);

CREATE TABLE Logiciel (
  CodeLog VARCHAR(5) PRIMARY KEY,
  NomLog VARCHAR(30) NOT NULL,
  PrixLog DECIMAL(8,3),
  NumProj INT(5));

CREATE TABLE Realisation (
  NumProj INT(5) REFERENCES Projet (NumProj),
  NumDev VARCHAR(5) REFERENCES Developpeur (NumDev));

1) L’administrateur de la base de données s’est aperçu qu’il a oublié certaines
   contraintes lors de la création des différentes tables. En s’appuyant sur le
   tableau suivant, écrire les requêtes SQL correspondantes afin d’appliquer ces
   contraintes :

 C1 La clé primaire de la table Realisation n’est pas mentionnée.
 C2 La colonne EmailDev de la table Developpeur doit être unique.
 C3 La contrainte d’intégrité référentielle entre les tables Projet et Logiciel

      n’est pas mentionnée.
 C4 La colonne PrixLog de la table Logiciel doit être > 0.

N°                      Requête SQL

    ………………………………………………………………………………………………………………..

C1 ………………………………………………………………………………………………………………..

     ………………………………………………………………………………………………………………..
C2 ………………………………………………………………………………………………………………..

     ………………………………………………………………………………………………………………..
C3 ………………………………………………………………………………………………………………..

     ………………………………………………………………………………………………………………..
C4 ………………………………………………………………………………………………………………..

2) Afin de faciliter la communication avec les Développeurs, l’administrateur a

décidé d’ajouter un nouveau champ TelDev à la table Developpeur ayant les

propriétés suivantes :

    Type     Taille Obligatoire              Contrainte

    Chaîne   8          Oui      Commence par "2", "5" ou "9"

Ecrire la requête SQL correspondante pour réaliser cette opération.
………………………………………………………………………………………………………………………

………………………………………………………………………………………………………………………

Partie 2 : Manipulation de la base de données :

1) Un nouveau projet vient d’être programmé. Ecrire la requête SQL permettant
   d’effectuer cette opération en s’appuyant sur le tableau suivant :

    NumProj      TitreProj        DateDeb      DateFin
       150   Gestion de stock    01/10/2025  31/12/2025

………………………………………………………………………………………………………………………

………………………………………………………………………………………………………………………

………………………………………………………………………………………………………………………

2) Tous les logiciels du projet dont le numéro est 115 auront une augmentation
   de prix de 15%. Ecrire la requête SQL correspondante permettant d’effectuer
   cette opération.

   ………………………………………………………………………………………………………………………
   ………………………………………………………………………………………………………………………
   ……………………………………………………………………………………………………………………..

3) Ecrire les requêtes SQL permettant de répondre aux questions suivantes :
   a. Quels sont les logiciels appartenant au projet dont le numéro est 95 ? On
       affichera les champs CodeLog, NomLog et PrixLog.
       …………………………………………………………………………………………………………………
       …………………………………………………………………………………………………………………
       …………………………………………………………………………………………………………………
       …………………………………………………………………………………………………………………
   b. Quels sont les développeurs dont le prénom commence par la lettre "A" ?
       On affichera les champs Numdev, NomDev et PrenomDev. Le résultat doit
       être trié dans l’ordre croissant du nom des développeurs.
       …………………………………………………………………………………………………………………
       …………………………………………………………………………………………………………………
       …………………………………………………………………………………………………………………
       …………………………………………………………………………………………………………………

   c. Quels sont les développeurs qui ont participé dans la réalisation du projet
       numéro 85 ? On affichera les champs NumProj, NomDev et PrenomDev.
       …………………………………………………………………………………………………………………
       …………………………………………………………………………………………………………………
       …………………………………………………………………………………………………………………
       …………………………………………………………………………………………………………………
```

## [Cours] fonctions agregations

```text
Les fonctions d’agrégation en SQL

   Section 1 : Notion comptable Définition

          Commandes

   ID Client Montant  Date        Combien de commandes ont été passées?
                                  Le chiffre d’affaires total ?
1  Ahmed 150          2026-01-05  Le montant moyen des commandes ?
                                  Le montant maximum des commandes ?
2  Fatima 200         2025-10-12  le montant minimum des commandes ?

3  Youssef 300        2021-01-15

4  Amina  250         2026-01-02

5  Khaled 100         2025-12-20

      Section 1 : Notion comptable Définition

Une fonction d’agrégation est une fonction SQL qui permet de calculer une valeur unique à partir de
plusieurs lignes d’une table

SeLcetsiofnon1ct:ioNnostido’nagcroémgaptiaobnleprincipales
                                                        :

Fonction                             Description
COUNT()     Compte le nombre de lignes ou de valeurs non nulles
           Calcule la somme des valeurs d’une colonne numérique
 SUM()    Calcule la moyenne des valeurs d’une colonne numérique
  AVG()
  MIN()            Renvoie la valeur minimale d’une colonne
 MAX()             Renvoie la valeur maximale d’une colonne

          SELECT fonction_agregation(colonne)
          FROM nom_table1 , nom_table2
          WHERE Condition(s);

   Section 1 : Notion coEmxpetmapbllee

          Commandes

   ID Client Montant  Date

1  Ahmed 150          2026-01-05

2  Fatima 200         2025-10-12        Afficher le nombre total de commandes l’année en
                                        cours
3  Youssef 300        2026-01-07
                                            SELECT COUNT(*)
4  Amina  250         2026-01-02            FROM Commandes
                                            WHERE Year(Date) = Year(Now());
5  Khaled 100         2025-12-20

   Section 1 : Notion coEmxpetmapbllee

          Commandes

   ID Client Montant  Date

1  Ahmed 150          2026-01-05

2  Fatima 200         2025-10-12        Afficher le chiffre d'affaires total

3  Youssef 300        2026-01-07        SELECT SUM(Montant)
                                        FROM Commandes ;
4  Amina  250         2026-01-02
                                                                    SUM(Montant)
5  Khaled 100         2025-12-20                                           1000

   Section 1 : Notion coEmxpetmapbllee

          Commandes

   ID Client Montant  Date

1  Ahmed 150          2026-01-05

2  Fatima 200         2025-10-12        Afficher le chiffre d'affaires Moyen

3  Youssef 300        2026-01-07        SELECT AVG(Montant)
                                        FROM Commandes ;
4  Amina  250         2026-01-02
                                                                     AVG(Montant)
5  Khaled 100         2025-12-20                                            200

   Section 1 : Notion coEmxpetmapbllee

          Commandes

   ID Client Montant  Date

1  Ahmed 150          2026-01-05

2  Fatima 200         2025-10-12        Afficher la date de la première et de la dernière
                                        commande
3  Youssef 300        2026-01-07

4  Amina  250         2026-01-02

5  Khaled 100         2025-12-20        SELECT MIN(Date) , MAX(Date)
                                        FROM Commandes ;

                                        MIN(Date)   MAX(Date)
                                        2025-10-12  2026-01-07
```

## [Cours] Group by

```text
GROUP BY en SQL

Section 1 : Notion comptable Définition

          ventes

id produit categorie prix quantite

1 Stylo   Fourniture 2     10

2 Cahier Fourniture 5      4                     Quel est la quantité totale des
                                                 ventes?
3 Clavier Informatique 40 2
                                    SELECT SUM(quantite)
4 Biscuit Alimentation 1   50       FROM ventes ;

5 Souris  Informatique 20  3

Section 1 : Notion comptable Définition

          ventes

id produit categorie prix quantite

1 Stylo   Fourniture 2     10

2 Cahier Fourniture 5      4             Quel est la quantité totale des
                                         ventes pour chaque catégorie?
3 Clavier Informatique 40 2

4 Biscuit Alimentation 1   50

5 Souris  Informatique 20  3

Section 1 : Notion comptable Définition

          Groupe1 : Fourniture

id produit categorie prix quantite           SUM(quantite)

1 Stylo   Fourniture 2                   10         14

2 Cahier Fourniture 5                    4   SUM(quantite)

          Groupe2: Informatique                     5

id produit categorie prix quantite           SUM(quantite)

3 Clavier Informatique 40 2                         50

5 Souris  Informatique 20                3

          Groupe3: Alimentation

id produit categorie prix quantite

4 Biscuit Alimentation 1                 50

      Section 1 : Notion comptable Définition

GROUP BY est une clause SQL qui permet de regrouper des lignes ayant les mêmes valeurs dans une ou
plusieurs colonnes, afin d’appliquer des fonctions d’agrégation comme SUM, COUNT, AVG, MIN ou
MAX.

                            SELECT Colonne 1 , fonction_agregation(Colonne 2)
                            FROM nom_table1 , nom_table2
                            WHERE Condition(s)
                            GROUP BY Colonne 1;

                                         SELECT : colonnes groupées et/ou agrégées
                                         FROM : table source
                                         WHERE (optionnel) : filtre les lignes avant le groupement
                                         GROUP BY : regroupe les lignes ayant la même valeur

Section 1 : Notion coEmxpetmapbllee

          ventes

id produit categorie prix quantite

1 Stylo   Fourniture 2     10

2 Cahier Fourniture 5      4         Quel est la quantité totale des
                                     ventes pour chaque catégorie?
3 Clavier Informatique 40 2

4 Biscuit Alimentation 1   50

5 Souris  Informatique 20  3

SELECT categorie , SUM(quantite)        categorie  SUM(quantite)
FROM ventes
GROUP BY categorie;                   Fourniture          14
                                     Informatique         5
                                     Alimentation         50

Section 1 : Notion coEmxpetmapbllee

             ventes

id produit id_Cat prix quantite

1 Stylo  1           2     10        Quel est le prix moyen des articles
                                                 par catégorie?
2 Cahier 1           5     4

3 Clavier 2          40    2

4 Biscuit 3          1     50        SELECT nom , AVG(prix)
                                     FROM ventes v, categories c
5 Souris 2           20    3         WHERE v.id_Cat = c.id_Cat
                                     GROUP BY nom;
         categories

id_cat       nom

1            Fourniture                    nom     AVG(prix)

2            Informatique             Fourniture       3,5
                                     Informatique      30
3            Alimentation            Alimentation       1
```

## [Cours] Having

```text
HAVING en SQL

Section 1 : Notion comptable Définition

          ventes

id produit categorie prix quantite

1 Stylo   Fourniture 2     20                    Quelles sont les catégories de ventes
                                                 dont la quantité est supérieure ou
2 Cahier Fourniture 5      40                    égale à 20 ?

3 Clavier Informatique 40 2         SELECT categorie , quantite
                                    FROM ventes
4 Biscuit Alimentation 1   60       WHERE quantite >=20;

5 Souris  Informatique 20  3

Section 1 : Notion comptable Définition

          ventes

id produit categorie prix quantite

1 Stylo   Fourniture 2     20            Quelles sont les catégories dont la
                                         quantité totale est supérieure ou
2 Cahier Fourniture 5      40            égale à 50 ?

3 Clavier Informatique 40 2

4 Biscuit Alimentation 1   60

5 Souris  Informatique 20  3

Section 1 : Notion comptable Définition

                                                                                                 SUM(quantite)

                                                                                             60

SUM(quantite)                                                                                                   SUM(quantite)>=50?

       5

SUM(quantite)

       60

      Section 1 : Notion comptable Définition

La clause HAVING est utilisée en SQL pour filtrer les résultats après un regroupement (GROUP BY).
Elle permet d’appliquer des conditions sur des fonctions d’agrégation telles que COUNT, SUM, AVG,
MIN ou MAX.

               Contrairement à WHERE, qui filtre les lignes avant le regroupement, HAVING filtre les
               groupes de résultats.

                                      SELECT colonne1, fonction_aggregation(colonne2)
                                      FROM table
                                      WHERE (optionnel) : Condition(s) sur les lignes avant le groupement
                                      GROUP BY colonne1
                                     HAVING condition_sur_fonction_aggregation;

Section 1 : NotionEcxoemmpptlaeb1le

                                     Afficher les clients qui ont
                                     passé plus de 1 commande .

Section 1 : Notion coEmxpetmapbllee

                                     COUNT(*)  COUNT(*)> 1?

                                          2

                                     COUNT(*)

                                          1

                                     COUNT(*)

                                          1

                                     COUNT(*)

                                          1

Section 1 : NotionEcxoemmpptlaeb1le

                                     Afficher les clients qui ont
                                     passé plus de 1 commande .

                                     SELECT id_cl, COUNT(*)
                                     FROM Commandes
                                     GROUP BY id_cl
                                     HAVING COUNT(*) > 1 ;

                                     id_cl  COUNT(*)

                                       1         2

Section 1 : NotionEcxoemmpptlaeb2le

                                     Afficher les clients de Sfax
                                      dont le total de quantités
                                     commandées dépasse 15 .

Section 1 : NotionEcxoemmpptlaeb2le

                                                            Jointure

Section 1 : NotionEcxoemmpptlaeb2le

                                                          Ville=Sfax

Section 1 : NotionEcxoemmpptlaeb2le

                                     SUM(quantite)> =15?
                                        SUM(quantite)

                                               17

                                        SUM(quantite)

                                               8

                                        SUM(quantite)

                                               15

Section 1 : NotionEcxoemmpptlaeb2le

                                     Afficher les clients de Sfax
                                      dont le total de quantités
                                      commandées dépasse 15 .

                                     SELECT id_cl, SUM(quantite)
                                     FROM Client cl , Commandes com
                                     Where cl.id_cl = com.id_cl

                                                    AND
                                                ville= "Sfax"
                                     GROUP BY id_cl
                                     HAVING SUM(quantite) > 15 ;
```

## [Cours] insert

```text
Comment ajouter des données avec INSERT

  SectionLa1C:omNmotainodnecoImNpStEaRbTle

La commande INSERT sert à ajouter une nouvelle ligne dans une table.

   Numero         NomPrenom     DateNaissance                               Moyenne
1          Salem Tourki      2008-10-07                               15,75
2          Imen Ben Mahmoud  2007-06-10                               13,25
3          Mohamed Mabrouk   2010-03-17                               14,50

  SectionLa1C:omNmotainodnecoImNpStEaRbTle

La commande INSERT sert à ajouter une nouvelle ligne dans une table.

   Numero         NomPrenom     DateNaissance                               Moyenne
1          Salem Tourki      2008-10-07                               15,75
2          Imen Ben Mahmoud  2007-06-10                               13,25
3          Mohamed Mabrouk   2010-03-17                               14,50
4          Salma Youssef     2008-05-25                               17,33

  SectionLa1C:omNmotainodnecoImNpStEaRbTle

La commande INSERT sert à ajouter une nouvelle ligne dans une table.

                    INSERT INTO nom_table (colonne1, colonne2, ……)
                    VALUES (valeur1, valeur2, ……..);

                      ❑ nom_table → le nom de votre table
                      ❑ (colonne1, colonne2, …..) → les colonnes dans lesquelles on ajoute des données
                      ❑ VALUES → les valeurs à insérer

Section 1 : Notion coEmxpetmapbllee

Soit la table suivante :
Eleve(id, nom, age, ville )

      Nom du champ                Type de données           Description           Contraintes

id                           INT                   Identifiant unique de  Clé primaire
nom                          VARCHAR(50)           l’élève                NOT NULL
age                          INT                   Nom de l’élève         age entre 10 et 20
ville                        VARCHAR(50)                                  Facultatif
                                                   Âge de l’élève

                                                   Ville de résidence

   Section 1 : Notion coEmxpetmapbllee                         id  Nom  Age                ville

Ecrire la commande SQL qui permet d’insérer l’élève suivant :  2 Imen Ben Mahmoud 14 Sfax

INSERT INTO eleve (id, nom, age, ville )
VALUES (2, ‘Imen ben mahmoud’, 14, ‘sfax');

INSERT INTO eleve
VALUES (2, ‘Imen ben mahmoud’, 14, ‘sfax');

Section 1 : Notion coEmxpetmapbllee

                                     id  Nom  Age
Ecrire la commande SQL qui permet d’insérer l’élèves suivants : 5 Salma 17

INSERT INTO eleve (id, nom, age )
VALUES (5, ‘Salma’, 17);

      Nom du champ       Type de données          Contraintes

id                  INT                   Clé primaire
nom                 VARCHAR(50)           NOT NULL
age                 INT                   age entre 10 et 20
ville               VARCHAR(50)           Facultatif

INSERT INTO Eleve (id, nom, age, ville)
VALUES (10, ‘Karim', ‘Siliana’ ,18);

      Nom du champ       Type de données          Contraintes

id                  INT                   Clé primaire
nom                 VARCHAR(50)           NOT NULL
age                 INT                   age entre 10 et 20
ville               VARCHAR(50)           Facultatif

INSERT INTO Eleve (id , age)
VALUES (20, 11);

      Nom du champ       Type de données          Contraintes

id                  INT                   Clé primaire
nom                 VARCHAR(50)           NOT NULL
age                 INT                   age entre 10 et 20
ville               VARCHAR(50)           Facultatif

INSERT INTO Eleve
VALUES (30, ‘Youssef’,25, ‘Kasserine’ );
```

## [Cours] jointure

```text
La commande SELECT (jointure)

Section 1 : Notion comptable Définition  commandes

         employes

employes.id = commandes.id

  Section 1 : Notion comptable Définition

Une SELECT avec jointure est une requête SQL qui permet d’afficher des données provenant de plusieurs
tables en les reliant grâce à une condition basée sur la clé primaire d’une table et la clé étrangère d’une autre.

                     La relation se fait lorsque : clé primaire = clé étrangère

Section 1 : NotionLacojmoipnttaubrlee

                   SELECT colonne 1, colonne 2, ….
                   FROM nom_table1 , nom_table2
                   WHERE nom_table1. CléPrimaire = nom_table2. CléEtrangère ;

                           SELECT : indique les colonnes qu’on veut afficher.
                           FROM : Liste les tables à utiliser.
                           WHERE: Définit la condition de relation entre les tables.

Section 1 : Notion coEmxpetmapbllee

employes  commandes

                                     Afficher les commandes qui ont un montant >=1000,
                                     on affiche les champs (numero, montant et poste)

commandes.id = employes.id

                            Montant >=1000

                                     select numero, montant , poste
                                     from commandes as c, employes as e
                                     where c.id = e. id and montant>=1000;
```

## [Cours] projection

```text
La commande SELECT (Projection)

 SectionLa1 C:oNmomtaionndecoSmEpLtEaCbTle

La commande SELECT est utilisée pour extraire des données d’une ou plusieurs tables dans une base de
données

SectionLe1s :prNinoctipioanuxcoumspatgaebslede SELECT

Section 1 : NotLioan pcroomjepcttaibolne

                   SELECT colonne 1, colonne 2, ….
                   FROM nom_table ;

                           SELECT : indique les colonnes qu’on veut afficher.
                           FROM : indique la table où chercher les données.
                           Si vous voulez toutes les colonnes, on utilise *

Section 1 : Notion coEmxpetmapbllee

                                                            eleve

                        Afficher le nom et prénom des élèves
                        SELECT nomPrenom
                        FROM eleve ;

Section 1 : Notion coEmxpetmapbllee

                                                            eleve

                        Afficher le nom et prénom ainsi que la moyenne des élèves
                        SELECT nom_Prenom, moyenne
                        FROM eleve ;

Section 1 : Notion coEmxpetmapbllee

                                                            eleve

                            Afficher toutes les informations des élèves
                                  SELECT numero, nom_Prenom, id_Classe, moyenne
                                  FROM eleve ;
                                  SELECT *
                                  FROM eleve ;
```

## [Cours] selection

```text
La commande SELECT (sélection)

SectionLe1s :prNinoctipioanuxcoumspatgaebslede SELECT

  Section 1 : NotioLnacsoémlepcttaibolne

Une requête SELECT de type sélection permet d’afficher des données d’une table en filtrant les lignes selon
des conditions.

Section 1 : NotioLnacsoémlepcttaibolne

Une requête SELECT de type sélection permet d’afficher des données d’une table en filtrant les lignes selon
des conditions.

                                        eleve

numero  nom_Prenom                             id_Classe       moyenne
1                                                         8.50
        Ahmed Ali                              1
2                                                         16.00
        Fatima Zahra                           2
3                                                         9.75
4       Youssef Karim                          2          9.50

5       Sarra Youssef                          1          18.25
6                                                         15.00
        Mohamed Amine 2

        Leila Mahmoud 1

Section 1 : NotioLnacsoémlepcttaibolne

                   SELECT colonne 1, colonne 2, ….
                   FROM nom_table
                   WHERE Condition(s) ;

                           SELECT : indique les colonnes qu’on veut afficher.
                           FROM : indique la table où chercher les données.
                           WHERE: La condition doit être vraie pour que la ligne soit affichée.

Section 1 : Notion coEmxpetmapbllee

                                                            eleve

                        Afficher le nom et le prénom des élèves inscrits dans la classe dont l’identifiant est 2
                        select nom_prenom
                        from eleve
                        where id_classe=2

Section 1 : Notion cCoomnpdtitaibolne

Section 1 : Notion coEmxpetmapbllee

                                                            eleve

                        Afficher le nom et le prénom des élèves inscrits dans la classe dont l’identifiant est 1 ou 3
                        select nom_prenom
                        from eleve
                        where id_classe IN (1,3) ;

Section 1 : Notion coEmxpetmapbllee

                                                            eleve

                        Afficher le nom et prénom ainsi que la moyenne des élèves qui ont une moyenne
                        comprise entre 15 et 20
                        SELECT nom_Prenom, moyenne
                        FROM eleve ;
                        WHERE moyenne BETWEEN 15 AND 20 ;

Section 1 : Notion coEmxpetmapbllee

eleve           Afficher toutes les informations des élèves dont le nom et

                prénom contient la lettre o en deuxième position

       Symbole                               Signification
       %        zéro ou plusieurs caractères (n’importe quoi)
       _        exactement un caractère

       La forme du nom_prenom est : X o XXXXX…..X

       SELECT *
       FROM eleve ;
       WHERE nom_prenom LIKE "_o%" ;
```

## [Cours] update

```text
Modifier des données avec la commande UPDATE

SectionLa1C:omNmotainodnecoUmPDptAaTbEle

   Numero         NomPrenom                       Classe       Moyenne
1          Salem Tourki                   4SI1            15,75
2          Imen Ben Mahmoud               3SI1 3SI2       13,25
3          Mohamed Mabrouk                4SI2            14,50

           Imen a changé de classe, Mais dans la base de données, son ancienne
           classe est toujours affichée.
           Comment corriger cette information

           En SQL, on utilise la commande UPDATE

  SectionLa1C:omNmotainodnecoUmPDptAaTbEle

La commande UPDATE sert à modifier des informations existantes dans une base de données.

                    UPDATE nom_table
                    SET colonne1 = valeur1 , colonne2 = valeur2, ……..
                    WHERE Condition;

                             Sans WHERE, toutes les lignes seront modifiées !

Section 1 : Notion coEmxpetmapbllee

Ecrire la commande SQL qui permet de modifier la classe de l’élève dont le numéro est 2 en
3si2

                  UPDATE eleve
                  SET classe = ‘3si2'
                  WHERE numero=2;

Section 1 : Notion coEmxpetmapbllee

  Écrire la commande SQL qui permet d’ajouter 1 à la moyenne des élèves

                  UPDATE eleve
                  SET moyenne = moyenne+1;
```

## [Exercices] CORREC EX LDD

```text
Exercice

                                                                                1

Soit la représentation textuelle d’une BD nommée "GestionNotes"

      Elève (numéro, nomprenom, classe, datenais, adresse)
      Matière (code, libellé, coef)
      Note (numéro#, code#, dc, ds)

                                                                                                                              2

       Nom colonne                        Description des colonnes
numéro                                                                  Type
nomprenom
classe              Entier de 5 chiffres
datenais            Chaine de taille 30 (Obligatoire)
Adresse             Chaine de taille 30 (Valeur par défaut "4SI" )
code                Date
libellé             Texte
coef                Chaine de taille 10
dc                  Chaine de taille 30
ds                  Decimal (3,2) (> 0 )
                    Decimal (4,2)
                    Decimal (4,2)

                                                                              3

1) Donner la commande SQL correspondante pour créer la base de données "GestionNotes"
                          CREATE DATABASE GestionNotes ;

2) Donner les commandes SQL correspondantes pour créer les tables de la base de données "GestionNotes"

                                                                                                                                  4

CREATE TABLE Eléve (

numéro    INT(5)        PRIMARY KEY ,
                        NOT NULL ,
nomprenom VARCHAR(30)   DEFAULT "4SI" ,

classe    VARCHAR(30)

datenais  DATE ,

adresse   TEXT

);

CREATE TABLE matière    (
                        PRIMARY KEY ,
code VARCHAR(10)        ,
                        CHECK ( coef > 0 )
libellé VARCHAR(30)

coef      DECIMAL(3,2)

);

                                            5

CREATE TABLE Note (

numéro INT(5) REFERENCES Eléve (numéro) ON DELETE CASCADE ON UPDATE CASCADE ,

code VARCHAR(10) REFERENCES Matière (code) ON DELETE CASCADE ON UPDATE CASCADE ,

dc  DECIMAL(4,2) ,

ds  DECIMAL(4,2) ,

CONSTRAINT PK PRIMARY KEY ( numéro, code)

);

                                                                                  6

3) On souhaite ajouter une nouvelle colonne à la table "Eléve" nommé "Tél" de type chaîne de
caractères et de taille égale à 8. Ecrire la requête SQL correspondante.

ALTER TABLE Eléve ADD Tél CHAR(8) ;

4) On souhaite augmenter la taille maximale de la colonne "nomprenon" de la table "Eléve"  de 30 à 100
caractères. Ecrire la requête SQL correspondante.

     ALTER TABLE Eléve ALTER nomprenom VARCHAR(100) ;

                                                        OU
     ALTER TABLE Eléve MODIFY nomprenom VARCHAR(100) ;

                                                                                                        7

5) On souhaite changer le nom de la colonne "classe" de la table "Eléve" par "niveau" . Ecrire la
requête SQL correspondante.

     ALTER TABLE Eléve RENAME classe TO niveau ;
                                                         OU

     ALTER TABLE Eléve CHANGE classe TO niveau ;
6) On souhaite supprimer la colonne "Tél" dans la table "Eléve". Ecrire la requête SQL correspondante.

       ALTER TABLE Eléve DROP tél ;

                                                                                                                                      8

 7) Pour apporter plus d’efficacité à cette base de données, l’administrateur décide d’ajouter deux
 contraintes sur les colonnes "dc" et "ds" de la table "Note" afin de vérifier la validité des ses
 valeurs qui doivent être comprise entre 0 et 20. Ecrire les requêtes SQL correspondante.

        ALTER TABLE Note ADD CONSTRAINT C1 CHECK (dc BETWEEN 0 AND 20) ;
        ALTER TABLE Note ADD CONSTRAINT C2 CHECK (ds BETWEEN 0 AND 20) ;
8) Désactiver la contrainte clé primaire dans la table "Note"
        ALTER TABLE Note DISABLE CONSTRAINT PK ;

 9) Supprimer la table "Note"
        DROP TABLE Note ;

                                                                                                                                       9
```

## [Exercices] exercice 2 (2)

```text
Exercice

Soit la représentation textuelle suivante d'une base de données simplifiée " gestionIn-
tervention" représentant la gestion des interventions des techniciens d'une entreprise
d'électroménagers.

        Client (CodeCl, Nom, Prenom, Adresse, CP)
        Produit (Reference, Designation, Prix)
        Technicien (CodeT, NomT, PrenomT)
        Intervention (NumInt, DateInt, CodeCl#, Reference#, CodeT#)
Ecrire les requêtes SQL suivantes :

            a) Afficher les noms des clients triés par ordre croissant .

    SELECT Nom
    FROM Client
    ORDER BY Nom ASC ;

    OU

     SELECT Nom
    FROM Client
    ORDER BY 1 ;

            b) Afficher les informations des clients qui ont un code postale commen-
                çant par 4.

    SELECT *
    FROM Client
    WHERE CP LIKE "4%" ;

                                                                                   1

        c) Afficher les références des produits utilisé dans les interventions sans ré-
            pétition

 SELECT DISTINCT Reference
 FROM Intervention ;

        d) Afficher les interventions effectuées aujourd’hui (on affiche le numéro
            d’intervention et le nom de technicien qui a effectué cette intervention)

SELECT I.NumInt , T.NomT
 FROM Intervention AS I, Technicien AS T
 WHERE ( I.CodeT = T.CodeT ) AND

                (I.DateInt = now() ) ;

        e) Afficher le prix moyen des produits

SELECT AVG(Prix)
FROM Produit ;

        f) Afficher le nombre des clients qui ont le code postale 5040

SELECT COUNT(*)
 FROM Client
 WHERE CP = "5040" ;

                                                                                2

       g) Afficher le nombre des interventions pour chaque technicien, le résultat
           doit être affiché sous le format suivant :

                   Code Technicien Nombre des interventions

  SELECT CodeT AS "Code Technicien" ,
              COUNT(*) AS "Nombre des interventions"

  FROM Intervention
  GROUP BY CodeT ;

       h) Afficher les clients qui ont subi plus qu’une intervention, le résultat doit
           être affiché sous le format suivant :

  SELECT C.Nom AS "Nom",
               C.Prenom AS "Prenom",
                COUNT(*) AS "Nombre des interventions"

  FROM Intervention AS I, Client AS C
  WHERE I.CodeT = C.CodeT
  GROUP BY CodeT ;

RQ :
    ✓ Cette réponse est correcte dans les versions MySQL avant 5.7
    ✓ Dans SQL standard toute colonne dans le SELECT qui n’est pas agré-
        gée (COUNT, SUM, etc.) doit apparaître dans le GROUP BY

  SELECT C.Nom AS "Nom",
               C.Prenom AS "Prenom",
                COUNT(*) AS "Nombre des interventions"

  FROM Intervention AS I, Client AS C
  WHERE I.CodeT = C.CodeT
  GROUP BY C.Nom, C.Prenom ;

                                                                               3

    i) Afficher les techniciens qui ont effectuées plus qu’une intervention au-
        jourd’hui , le résultat doit être affiché sous le format suivant :
                      CodeT Nombre des interventions

SELECT CodeT ,
            COUNT(*) AS "Nombre des interventions"

FROM Intervention
WHERE DateInt= now()
GROUP BY CodeT
HAVING COUNT(*) > 1;

    j) Afficher les numéros des interventions dans lesquelles on a utilisé le
        même produit de l’intervention 1000

SELECT NumInt
FROM Intervention
WHERE Reference IN ( SELECT Reference

                               FROM Intervention
                               WHERE NumInt = 1000 ) ;

                                                                             4
```

## [Exercices] exercice 2

```text
Exercice

Soit la représentation textuelle suivante d'une base de données simplifiée " gestionIn-
tervention" représentant la gestion des interventions des techniciens d'une entreprise
d'électroménagers.

        Client (CodeCl, Nom, Prenom, Adresse, CP)
        Produit (Reference, Designation, Prix)
        Technicien (CodeT, NomT, PrenomT)
        Intervention (NumInt, DateInt, CodeCl#, Reference#, CodeT#)
Ecrire les requêtes SQL suivantes :

            a) Afficher les noms des clients triés par ordre croissant .

    SELECT Nom
    FROM Client
    ORDER BY Nom ASC ;

    OU

     SELECT Nom
    FROM Client
    ORDER BY 1 ;

            b) Afficher les informations des clients qui ont un code postale commen-
                çant par 4.

    SELECT *
    FROM Client
    WHERE CP LIKE "4%" ;

                                                                                   1

        c) Afficher les références des produits utilisé dans les interventions sans ré-
            pétition

 SELECT DISTINCT Reference
 FROM Intervention ;

        d) Afficher les interventions effectuées aujourd’hui (on affiche le numéro
            d’intervention et le nom de technicien qui a effectué cette intervention)

SELECT I.NumInt , T.NomT
 FROM Intervention AS I, Technicien AS T
 WHERE ( I.CodeT = T.CodeT ) AND

                (I.DateInt = now() ) ;

        e) Afficher le prix moyen des produits

SELECT AVG(Prix)
FROM Produit ;

        f) Afficher le nombre des clients qui ont le code postale 5040

SELECT COUNT(*)
 FROM Client
 WHERE CP = "5040" ;

                                                                                2

       g) Afficher le nombre des interventions pour chaque technicien, le résultat
           doit être affiché sous le format suivant :

                   Code Technicien Nombre des interventions

  SELECT CodeT AS "Code Technicien" ,
              COUNT(*) AS "Nombre des interventions"

  FROM Intervention
  GROUP BY CodeT ;

       h) Afficher les clients qui ont subi plus qu’une intervention, le résultat doit
           être affiché sous le format suivant :

  SELECT C.Nom AS "Nom",
               C.Prenom AS "Prenom",
                COUNT(*) AS "Nombre des interventions"

  FROM Intervention AS I, Client AS C
  WHERE I.CodeT = C.CodeT
  GROUP BY CodeT ;

RQ :
    ✓ Cette réponse est correcte dans les versions MySQL avant 5.7
    ✓ Dans SQL standard toute colonne dans le SELECT qui n’est pas agré-
        gée (COUNT, SUM, etc.) doit apparaître dans le GROUP BY

  SELECT C.Nom AS "Nom",
               C.Prenom AS "Prenom",
                COUNT(*) AS "Nombre des interventions"

  FROM Intervention AS I, Client AS C
  WHERE I.CodeT = C.CodeT
  GROUP BY C.Nom, C.Prenom ;

                                                                               3

    i) Afficher les techniciens qui ont effectuées plus qu’une intervention au-
        jourd’hui , le résultat doit être affiché sous le format suivant :
                      CodeT Nombre des interventions

SELECT CodeT ,
            COUNT(*) AS "Nombre des interventions"

FROM Intervention
WHERE DateInt= now()
GROUP BY CodeT
HAVING COUNT(*) > 1;

    j) Afficher les numéros des interventions dans lesquelles on a utilisé le
        même produit de l’intervention 1000

SELECT NumInt
FROM Intervention
WHERE Reference IN ( SELECT Reference

                               FROM Intervention
                               WHERE NumInt = 1000 ) ;

                                                                             4
```

## [Exercices] EXP1

```text
Exercice

                                                                                1

Soit la représentation textuelle d’une BD nommée "GestionNotes"

      Elève (numéro, nomprenom, classe, datenais, adresse)
      Matière (code, libellé, coef)
      Note (numéro#, code#, dc, ds)

                                                                                                                              2

       Nom colonne                        Description des colonnes
numéro                                                                  Type
nomprenom
classe              Entier de 5 chiffres
datenais            Chaine de taille 30 (Obligatoire)
Adresse             Chaine de taille 30 (Valeur par défaut "4SI" )
code                Date
libellé             Texte
coef                Chaine de taille 10
dc                  Chaine de taille 30
ds                  Decimal (3,2) (> 0 )
                    Decimal (4,2)
                    Decimal (4,2)

                                                                              3

1) Donner la commande SQL correspondante pour créer la base de données "GestionNotes"
                          CREATE DATABASE GestionNotes ;

2) Donner les commandes SQL correspondantes pour créer les tables de la base de données "GestionNotes"

                                                                                                                                  4

CREATE TABLE Eléve (

numéro    INT(5)        PRIMARY KEY ,
                        NOT NULL ,
nomprenom VARCHAR(30)   DEFAULT "4SI" ,

classe    VARCHAR(30)

datenais  DATE ,

adresse   TEXT

);

CREATE TABLE matière    (
                        PRIMARY KEY ,
code VARCHAR(10)        ,
                        CHECK ( coef > 0 )
libellé VARCHAR(30)

coef      DECIMAL(3,2)

);

                                            5

CREATE TABLE Note (

numéro INT(5) REFERENCES Eléve (numéro) ON DELETE CASCADE ON UPDATE CASCADE ,

code VARCHAR(10) REFERENCES Matière (code) ON DELETE CASCADE ON UPDATE CASCADE ,

dc  DECIMAL(4,2) ,

ds  DECIMAL(4,2) ,

CONSTRAINT PK PRIMARY KEY ( numéro, code)

);

                                                                                  6
```

## [Magazines] CorrectionSerie1

```text
STI

4 Sciences de l’informatique

                  Correction
                TakiAcademy

Exercice

Partie A : Interprétation et modification de la structure de la base de données

   1.                                                            Valide
                                         Affirmation              Oui
                                                                  Non
Chaque équipe est composée de plusieurs participants              Non
Un événement est supervisé par plusieurs arbitres                 Non
Un participant peut participer au même événement plusieurs fois
Un évènement peut se dérouler dans plusieurs compétition

    2.
         a)

CREATE TABLE participants (
   id_participant INT AUTO_INCREMENT PRIMARY KEY,
   nom VARCHAR(50) NOT NULL,
   prenom VARCHAR(50) NOT NULL,
   date_naissance DATE NOT NULL,
   pays VARCHAR(50),
   id_equipe INT,
   CONSTRAINT FK1 FOREIGN KEY (id_equipe) REFERENCES equipes(id_equipe)

);
         b)
              ALTER TABLE resultats
              MODIFY position INT NOT NULL;
         c)
              ALTER TABLE participants
              DROP COLUMN pays;
         d)
              ALTER TABLE resultats
              CHANGE temps_score temps DECIMAL(5,2);
         e)
              ALTER TABLE evenements
              ADD CONSTRAINT CHK1 CHECK (type IN ('Individuel', 'Equipe'));

         f)
                ALTER TABLE equipes
                ADD CONSTRAINT CHK2 UNIQUE (nom_equipe);

Partie B : Manipulation de la base de données

 1.                 Nom du champ     Nom de la table      Contrainte non respectée
                    id_participants     participants    Contrainte d’intégrité de table
Numéro de la ligne                       resultats
           1             position        resultats          Contrainte de domaine
           3        id_participants                   Contrainte d’intégrité référentielle
           4

2.
     INSERT INTO competitions
     VALUES (NULL, 'Tournoi International', '2026-06-10', '2026-06-15', 'Tunisie');

3.
UPDATE competitions
SET date_debut = DATE_ADD(date_debut, INTERVAL 3 DAY),

        date_fin = DATE_ADD(date_fin, INTERVAL 3 DAY)
WHERE id_competition = 25;
4.

 a)
              SELECT nom, prenom, nom_evenement
              FROM participants p, resultats r, evenements e
              WHERE p.id_participant = r.id_participant
               AND r.id_evenement = e.id_evenement
               AND nom_evenement LIKE '%marathon%';

 b)
              SELECT DISTINCT nom, prenom, email
              FROM arbitres a, evenements e
              WHERE a.id_arbitre = e.id_arbitre
                          AND id_competition = 25
              ORDER BY nom DESC;

c)
       SELECT nom_competition, lieu
       FROM competitions
       WHERE MONTH(date_debut) = MONTH(NOW())
        AND YEAR(date_debut) = YEAR(NOW())
        AND DATEDIFF(date_fin, date_debut) > 5;

d)

       SELECT nom_evenement, MIN(temps) AS meilleur_temps
       FROM evenements e, resultats r
       WHERE e.id_evenement = r.id_evenement
       GROUP BY e.id_evenement ;
e)

       SELECT nom_evenement, COUNT(id_participant) AS nb_participants
       FROM evenements e, resultats r
       WHERE e.id_evenement = r.id_evenement
       GROUP BY id_evenement
       HAVING COUNT(id_participant) > 100;

f)
       SELECT nom, prenom
       FROM participants
       WHERE id_participant NOT IN (
          SELECT id_participant
          FROM resultats
          WHERE id_evenement = 2026 );

g)
       SELECT nom_evenement, type
       FROM evenements e, resultats r
       WHERE e.id_evenements = r.id_evenements AND temps = SELECT MIN(temps)
                                                                               FROM resultats ;
```

## [Magazines] CorrectionSerie2

```text
STI

4 Sciences de l’informatique

                 Correction

Exercice 1                                                         Réponse

1)                                                                     X
                                       Question                        X

    La règle 1 est-elle respectée ?                             X
    La règle 2 est-elle respectée ?                                     X

    La règle 3 est-elle respectée ?

    La règle 4 est-elle respectée ?

2)
    Attaque(IdAtt, DescAtt, DateAtt, Gravité, IdSrc# , IdCat#)
    Categorie (IdCat, Titre )

3)

   Système (IdSys, TypeSys, statut)

   Attaque_Systeme(IdSys#, IdAtt#)

   Attaque(IdAtt, DescAtt, DateAtt, Gravité, IdSrc# , IdCat#)

Exercice 2

1)            Nom du champ   Nom de la table Nom de la contrainte non respecté
            idE             ENTRENEUR Contrainte d’intégrité de table
  N° ligne
 5

2           idE             EQUIPE               Contrainte d’intégrité référentielle

             age            JOUEUR               Contrainte de domaine
2

2)                                                                     Réponse
                                         Question
                                                                            X
      Une équipe peut être associé à plusieurs entraineurs

Un joueur peut -il être affecté dans deux équipes.                     X

Un joueur peut-il marquer un but dans un match auquel son équipe X

ne participe pas ?

Est-il possible de savoir dans quel Stade a été marqué chaque but ? X

Un joueur peut-il jouer dans plusieurs équipes                         X

3)

              Entraineur (idE, nomPrenomEn)
              Equipe (idEquipe, NomEq)
              EntraineurEquipe (idE#, idEquipe#)
4)

              Ville (idVille, nomVille)
              Stade (idStade, nom, nbPlaces, idVille#)
5)

        R5 : Un joueur peut marquer plus qu’un but dans un match.

a) Cette règle est-elle respectée ?             X

b)
         But (idBut , idJoueur#, idMatch#, minute, penalty)

Exercice 3

1)                                                         Type de contrainte  Champ(s)
                      Contrainte d’intégrité                                   concerné(s)
                                                               Contrainte
Contrainte qui garantit que chaque livre est associé à un      d’intégrité       NumAut
Auteur.                                                       référentielle

Contrainte qui garantit que le Numéro d’un thème est        Contrainte de      NumTheme
entier strictement positif                                     domaine          NumEtd

Contrainte qui garantit qu’on ne peut pas attribuer le      Contrainte
même numéro pour deux étudiants                            d’intégrité de

                                                                table

2)                                                                     Vrai     Faux
                                                                               X
                                        Proposition                   X        X
    Un livre peut avoir plusieurs thèmes                              X
    Un étudiant peut emprunter le même livre à des dates différentes
    Un livre est écrit par un seul auteur
    Plusieurs étudiants peuvent emprunter le même livre

3)
         Livre( CodeLiv, Titre, DateEdition, NumTheme# )
         Auteur( NumAut, NPAut, Pays )
         Rediger( CodeLiv#, NumAut# )

4)
         Pret( NumEtd#, CodeLiv#, DatePret, DateRetour )

5)
         Reservation( Id, DateRes, Statut, NumEtd#, CodeLiv# )
         Etudiant( NumEtd, NPEtd, DateNais, Niveau )
         Livre( CodeLiv, Titre, DateEdition, NumTheme# )

Exercice 4

1)       Non
    a)   Non
    b)
    c)  Ville (CodeVille, NomVille)
        Centre (CodeCentre, Tel, CodeVille#)
2)

   a) R3
   b) Visite (Immatricule, DateVisite, CodeCentre#)

3)

            Non                                      4

            Oui

            Non                                      2

Exercice 5

     1)

                                                                                         R7

                                                                                         R6

     2)
         Lecon(idLec, desclec, lienLec, idMat#)
         Matiere(idMat, libMat)

    3)
        Apprenant(idApp, nomPrenApp, mailApp, idEtab#)
        Etablissement(idEtab, libEtab, govEtab)

Exercice 6

          1.
             CREATE DATABASE BdMagasin;

          2.
             CREATE TABLE Client (
                codeClt INT(4) PRIMARY KEY ,
                nomPrenom VARCHAR(20) NOT NULL,
                adresse VARCHAR(100) NOT NULL,
                chiffreAffaire DECIMAL(10,3) DEFAULT 0 CHECK (chiffreAffaire >= 0)
             );

          3.
             ALTER TABLE Client
             ADD telClt VARCHAR(8) UNIQUE;

          4.
             ALTER TABLE Client
             MODIFY nomPrenom VARCHAR(50);

          5.
             ALTER TABLE commander
             RENAME COLUMN qt TO quantite ;

          6. Ajouter une contrainte d’intégrité référentielle sur la colonne codeArt dans la table
              commander
                    ALTER TABLE commander
                    ADD CONSTRAINT fk1 FOREIGN KEY (codeArt)
                                                    REFERENCES Article(codeArt);

          7.
                    ALTER TABLE commander
                    ADD CONSTRAINT chk CHECK (quantite > 0);

          8.
                    ALTER TABLE Client
                    DROP adresse;

          9.
                    ALTER TABLE Client
                    DISABLE CONSTRAINT c1;

 Exercice 7

1)

         CREATE TABLE Appartement (
             CodeImmeuble VARCHAR(3) DEFAULT 'AAA' PRIMARY KEY,
             NumAppart INT(3),
             NumEtage INT,
             CONSTRAINT chknumetage CHECK (NumEtage > 0)

         );
2)

       a)

         ALTER TABLE CLIENT
         ADD CONSTRAINT chkgenre CHECK (GenreClient IN ('H', 'F'));
       b)

         ALTER TABLE LOUER
         ADD CONSTRAINT chkmensuel CHECK (LoyerMensuel > 0);
       c)

           ALTER TABLE CLIENT
           DROP AdrClient;
       d)

           ALTER TABLE CLIENT
           CHANGE Tel TelClient VARCHAR(12);
       e)

           ALTER TABLE Appartement
           MODIFY NumEtage INT NOT NULL;
       f)

           ALTER TABLE CLIENT
           ADD CONSTRAINT PKClient PRIMARY KEY (NumCIN);
       g)

             ALTER TABLE LOUER
             ADD CONSTRAINT FKClient FOREIGN KEY (NumCIN)

                                                     REFERENCES CLIENT(NumCIN);

      h)

           ALTER TABLE CLIENT
           DROP CONSTRAINT PKClient ;

Exercice 8

      1-

           CREATE TABLE Affectation (
              CIN VARCHAR(20),
              CodeTheme VARCHAR(20),
              DateDebut DATE,
              NumSalle INT,
              CONSTRAINT pkaffectation PRIMARY KEY (CIN, CodeTheme, DateDebut),
              CONSTRAINT fkformateur FOREIGN KEY (CIN)
                                                  REFERENCES Formateur(CIN),
              CONSTRAINT fktheme FOREIGN KEY (CodeTheme)
                                                  REFERENCES Theme(CodeTheme)

           );
      2-

           ALTER TABLE Formateur
           MODIFY NomPrénom VARCHAR(50) NOT NULL;
      3-

           ALTER TABLE Theme
           ADD CONSTRAINT chkniveau CHECK (Niveau IN ('1', '2', '3'));
      4-

           ALTER TABLE Affectation
           ADD NumAff INT;
       5-

           ALTER TABLE CLIENT
           CHANGE PrSeance PrixSeance DECIMAL(5,3);

      6-

             ALTER TABLE Affectation
             ADD CONSTRAINT fktheme FOREIGN KEY (CodeTheme)

                                                     REFERENCES Theme(CodeTheme);

       7-

             ALTER TABLE Affectation
             DROP CONSTRAINT fktheme;

Exercice 9

        1)
           ALTER TABLE Client
           ADD CONSTRAINT unique_telephone UNIQUE (telephone);

        2)
           ALTER TABLE Commande
           ADD CONSTRAINT chkstatut CHECK (statut IN ('confirmée', 'en cours', 'annulée'));

        3)
           ALTER TABLE TableResto
           MODIFY capacite INT DEFAULT 4;

        4)
             ALTER TABLE Client
             DROP COLUMN email;

        5)
                a-
                    DROP TABLE Commande;

               b- Non, La table Commande est référencée par une clé étrangère dans la
                   table DetailCommande
```

## [Magazines] Magazine- Cours Bases de données

```text
STI

 Bac Sciences de l’informatique

Résumé : Cours Bases de données
                   TakiAcademy

Les concepts fondamentaux d’une base de
               données relationnelle

 I. Bases de données : notions de bases

       1. Définition d’une base de données

Une base de données est une collection de données structurées relatives à un ou
plusieurs domaines du monde réel. Elle est persistante, structurée, non redondante
et exhaustive.

      En français       En anglais                     En arabe
Base de données (BD)  Database (DB)                    ‫قاعدة بيانات‬

   2. Intérêts de l’utilisation d’une base de données
➢ Centralisation
➢ Intégrité des données
➢ Partage de données
➢ Indépendance entre données et programmes
➢ Intégration des liaisons entre données

3. Les modèles de bases de données

• Modèle hiérarchique : organise les données dans une structure arborescente,
    où chaque enregistrement dispose d'un seul parent.

• Modèle réseau : est une extension du modèle hiérarchique qui autorise des
    relations plusieurs-à-plusieurs entre des enregistrements liés.

• Modèle relationnel : Consiste à présenter les objets et les liens à l’aide d’une
    structure appelée table.

• Modèle orienté objet : Ce modèle définit une base de données comme une
    collection d'objets associés à des caractéristiques et des méthodes.

 II. Notion de Système de Gestion de Bases de Données (SGBD)

       1. Définition d’un SGBD

Un Système de Gestion de Base de Données (SGBD) est un logiciel qui permet de
décrire, modifier, interroger et administrer les données d’une base de données.

       En français            En anglais            En arabe
Système de Gestion de         Database            ‫نظام التصرف في‬
                       Management System           ‫قواعد البيانات‬
   Base de Données

   2. Les fonctions d’un SGBD
➢ La définition des données
➢ La manipulation des données
➢ L’intégrité des données
➢ La gestion des accès concurrents
➢ La confidentialité

III. Structure d’une base de données relationnelle

       1. Notion de table (table, entité, sujet, relation)

Les données d’une BD sont réparties sur un ensemble de tables. Une table est un
ensemble de données relatives à un même sujet (ou entité) et structurées sous forme
de tableau.

Exemple : Structure de la table Personne                            Lignes

Colonnes                                           DateNaiss
                                                  12/01/2005
            NCIN        Nom               Prenom  23/05/1988
          05584123     Tounsi             Ahmed   08/07/2008
          02774412      Ouni              Wided
          05893320     Selmi               Fahmi

       2. Notion de colonne (colonne, champ, attribut, propriété)

Dans une table, une colonne correspond à une propriété élémentaire de l’objet décrit
par cette table. Une colonne est décrite par un nom, un type de données, une taille,
une valeur par défaut, un indicateur de présence obligatoire et une règle indiquant les
valeurs autorisées.

       3. Notion de ligne (ligne, enregistrement, occurrence, n-uplet)
Une ligne correspond à une occurrence du sujet représenté par la table. (Exemple : la
table personne contient 3 lignes correspondant chacune à une personne).

       4. Notion de clé primaire
La clé primaire d’une table est une colonne ou un groupe de colonnes permettant
d’identifier de façon unique chaque ligne de la table. La connaissance de la valeur de
la clé primaire permet de connaître sans ambiguïté les valeurs des autres colonnes de
la table.

       5. Notion de clé étrangère
Les différents sujets de chaque domaine sont généralement inter-reliés par des liens
(association). Les liens entre les sujets doivent se retrouver dans la base de données.

Exemple : Soient les deux tables suivantes : Client et Commande

Table client     CodeClient  Nom      Prenom                     Telephone
Table mère          CL01     Toumi      Zied                     22111222
                    CL02              Amine                      55333555
                    CL03      Beji     Salwa                     98444000
                             Korbi

Table commande   NumComm  DateComm    CodeClient #
    Table fille      100  20-06-2023      CL01
                     101  27-06-2023      CL02
                     102  04-07-2023      CL01

➢ Un lien entre deux tables A et B est représenté par l’ajout dans la table B d’une
    nouvelle colonne correspondante à la clé primaire de la table A. Cette nouvelle
    colonne est appelée Clé étrangère.

➢ Le lien entre deux tables est orienté de la table fille vers la table mère. On dit
    que la table fille se réfère à la table mère.

       6. Les types de liens
           a) Liaison de type un à un [1 : 1]

Une association de type un-à-un détermine que pour chaque enregistrement d'une
table, il ne peut y avoir que zéro ou un enregistrement d'une autre table qui lui soit
lié.

Exemple :             dirige       un seul lycée
        Un directeur  est dirigé   par un seul directeur
        Un lycée

                      DIRECTEUR                              LYCEE
                                   1
                  NumDir
                  NomDir                            CodeLycee
                  PrenDir
                  TelDir                            NomLycee

                                                    Adresse
                                            1 NumDir#

           b) Liaison de type un à plusieurs : [1 : ∞]

Une association de type un à plusieurs détermine que pour chaque enregistrement
d'une table, il peut y avoir plusieurs enregistrements d'une autre table qui lui sont
liés.

Exemple :             est inscrit  dans un seul lycée
        Un élève      contient     plusieurs élèves
        Un lycée

                         LYCEE                               ELEVE
                                   1
                  CodeLycee
                  NomLycee                          NumEleve
                  AdrLycee
                  TelLycee                          NomEleve

                                                    AdrEleve

                                           ∞ CodeLycee#

           c) Liaison de type plusieurs à plusieurs : [∞ : ∞]

Une association de type plusieurs à plusieurs détermine que chaque enregistrement
d'une table A peut être associé à plusieurs enregistrements d'une table B et qu’un
enregistrement de la table B peut être associé à plusieurs enregistrements de la table
A.

Exemple1 :           peut emprunter                     plusieurs livres
        Un élève     est emprunté par                   plusieurs élèves
        Une livre

Exemple2 :           peut louer        plusieurs voitures
        Un client    est louée par     plusieurs clients
        Une voiture

La liaison de type plusieurs à plusieurs donne naissance à une troisième table qui reçoit
les clés primaires des deux tables liées.

       CLIENT        1                                                          VOITURE
                                                                  1
CodeClient                                       LOUER
NomClient                      ∞                                         ImmatVoiture
AdrClient                                                                Marque
TelClient                             CodeClient#                        Modele
                                      ImmatVoiture#                      Puissance
                                      DateLocation
                                      DateRetour        ∞

       7. Notion de contrainte d’intégrité

Les contraintes d’intégrité sont des règles appliquées aux données (colonnes, tables)
de la base de données afin de garantir leur cohérence, leur pertinence et leur validité.

On distingue trois types de contraintes :

    ❖ Les contraintes de domaines : s’assurer de la validité des données des colonnes
        (exemple : La note d’un élève doit être comprise entre 0 et 20).

    ❖ Les contraintes d’intégrité de tables : s’assurer de l’unicité des lignes des tables
        (chaque table possède une clé primaire).

    ❖ Les contraintes d’intégrité référentielles : s’assurer que les valeurs introduites
        dans une colonne (clé étrangère) figurent dans une autre colonne en tant que
        clé primaire. Elle est représentée sous forme de lien entre tables.

       8. Représentation de la structure d’une base de données
La représentation de la structure d’une base de données est appelée Modèle ou
Schéma d’une base de données. Elle peut être sous forme textuelle ou graphique.

    ➢ Représentation textuelle
Consiste à décrire les tables, les colonnes et les liens entre les tables en utilisant du
texte.
Exemple :

        Etablissement (CodeEtab, NomEtab, AdresseEtab, TelEtab)
        Eleve (NumElev, NomElev, PrenomElev, DnaissElev, CodeEtab#)

    ➢ Représentation graphique

Consiste à décrire les tables, les colonnes et les liens entre les tables en utilisant des
symboles graphiques.

Exemple :

 Etablissement  1  Eleve

CodeEtab                  NumElev
NomEtab                   NomElev
AdresseEtab               PrenElev
TelEtab            ∞ DnaissElev
                          CodeEtab #

    Création et modification de la structure
                  d’une BD relationnelle

Objectifs :

    • Exploiter des outils logiciels pour créer et mettre à jour la structure d’une BD ;
    • Découvrir les commandes SQL pour la création et la modification de la

        structure d’une BD.

IV. Introduction

Il existe deux modes pour créer les éléments d’une base de données :
    • Le mode assisté en utilisant l’interface graphique du SGBD
    • Le mode commande en utilisant le langage SQL

V. Création d’une base de données en mode commande

       1. Présentation

Le mode commande consiste à créer les différentes structures de la base de données
à l'aide de commandes du langage SQL (Structured Query Language), c’est un langage
informatique normalisé servant à exploiter des bases de données relationnelles. Ce
langage est composé de trois familles de commandes:

        a) Le langage de définition de données (LDD) : permet de créer, modifier et
            supprimer les structures de la base de données :
            ➢ Création de tables : CREATE TABLE
            ➢ Modification de tables : ALTER TABLE
            ➢ Suppression de tables : DROP TABLE

        b) Le langage de manipulation de données (LMD) : permet de manipuler le
            contenu de la BD :
            ➢ Insertion de lignes : INSERT
            ➢ Modification de lignes : UPDATE
            ➢ Suppression de lignes : DELETE
            ➢ Consultation de lignes : SELECT

        c) Le langage de contrôle de données (LCD) : permet de contrôler l'utilisation
            de la base de données (sécurité de la base, intégrité des données, …).

       2. Création d’une nouvelle base de données
La commande SQL permettant de créer une nouvelle base de données est :

        CREATE DATABASE Nom_base ;

       3. Création d’une nouvelle table

La commande SQL permettant de créer une nouvelle table est :

        CREATE TABLE Nom_table (
        colonne1 type [contrainte],
        colonne2 type [contrainte], …
        [[CONSTRAINT] [nom_contrainte] [contrainte]], …) ;

a) Les types de données :

INT ou INT(n)   Un nombre entier de 4 octets compris entre -2 147 483 648 et
                2 147 483 647. Pour les entiers positifs de 0 à 4 294 967 295
DECIMAL (M, D)  Un nombre réel dont M correspond au nombre total de chiffres
                et D correspond au nombre de chiffres après la virgule.
CHAR            Une chaîne de caractères de longueur fixe (1 par défaut)
VARCHAR         Une chaîne de caractères de longueur variable dont la longueur
                maximale est fixée.
TEXT            Une chaîne de caractères de longueur variable
DATE            Date (exemple 2023-09-10)
TIME            Heure (exemple 12:05:54)
DATETIME        Date et Heure (exemple : 2023-09-15 12:20:33)

        b) Les contraintes d’intégrité :

Les contraintes sont les règles qui peuvent être appliquées au niveau des colonnes ou
au niveau de la table. On peut citer :

    • NOT NULL
    • DEFAULT
    • CHECK
    • PRIMARY KEY
    • UNIQUE
    • FOREIGN KEY
    • REFERENCES
    • ON UPDATE CASCADE
    • ON DELETE CASCADE

    ➢ Les contraintes sur une colonne :

Permet de définir une contrainte d’intégrité sur une seule colonne

    • [NOT] NULL : L’option NULL signifie que la colonne n’est pas obligatoire,
         l’option NOT NULL veut dire que la colonne est obligatoire.
         Exemple :
         TelClient VARCHAR(8) NOT NULL

    • DEFAULT : permet d’attribuer une valeur par défaut à cette colonne.
         Exemple :
         QteComm INT(2) DEFAULT 1

    • UNIQUE : empêche que deux enregistrements aient des valeurs identiques
         dans une colonne.
         Exemple :
         TelClient VARCHAR(8) UNIQUE

    • PRIMARY KEY : spécifie que la colonne est utilisée comme clé primaire.
         Exemple :
         CodeArticle VARCHAR(10) PRIMARY KEY

    • CHECK(condition) : active une condition permettant de vérifier la valeur saisie
         dans un enregistrement.
         Exemple :
         Prix DECIMAL(12, 3) CHECK(Prix>0)

    • REFERENCES Nom_table [(Nom_colonne)] [ON UPDATE CASCADE]
         [ON DELETE CASCADE] : définit une contrainte d’intégrité référentielle.
         Exemple :
         CodeLivreEmp VARCHAR(10) REFERENCES Livre(CodeLivre)
         ON UPDATE CASCADE ON DELETE CASCADE

        ✓ ON UPDATE CASCADE : maintient l’intégrité référentielle en modifiant
            automatiquement les valeurs d’une clé étrangère dépendant des valeurs
            d’une clé primaire modifiée.

        ✓ ON DELETE CASCADE : maintient l’intégrité référentielle en supprimant
            automatiquement les valeurs d’une clé étrangère dépendant des valeurs
            d’une clé primaire supprimée.

    ➢ Les contraintes sur une table :

Permet de définir une contrainte d’intégrité au niveau de la table. Elle doit être utilisée
lorsque la contrainte ne s’applique pas à une seule colonne.
La syntaxe est la suivante :

        [CONSTRAINT Nom_contrainte]
        PRIMARY KEY (colonne1, colonne2, …)
        FOREIGN KEY (colonne1, colonne2, …) REFERENCES

                          nom_table [(colonne1, colonne2, …)][ON UPDATE CASCADE]
                          [ON DELETE CASCADE]
        CHECK (condition)
        UNIQUE (colonne1, colonne2, …)

    • CONSTRAINT Nom_contrainte : sert à attribuer un nom à la contrainte, elle est
         optionnelle.

    • PRIMARY KEY (Nom_colonne1, [Nom_colonne2, …]) : spécifie que les
         colonnes sont utilisées comme clé primaire.
         Exemple :
         CONSTRAINT p1 PRIMARY KEY(CodeLivre, NumAbonne, DateEmprunt)

    • FOREIGN KEY : définit une contrainte d’intégrité référentielle relative à
         plusieurs colonnes. Le nom de la table précisé après REFERENCES est celui de
         la table mère, les noms des colonnes sont ceux des colonnes vers lesquelles on
         se réfère.
         Exemple :
         CONSTRAINT ke1 FOREIGN KEY(CodeLivre) REFERENCES Livre(CodeLivre) ON
         UPDATE CASCADE ON DELETE CASCADE

    • CHECK (condition) : mot clé associé à une condition qui doit être vérifiée pour
         chaque valeur insérée, elle peut concerner ici plus qu’une colonne.
         Exemple :
         CREATE TABLE Employe(IdEmp INT PRIMARY KEY, NomEmp VARCHAR(100) NOT
         NULL, Age INT(2), Salaire DECIMAL(18,3), CONSTRAINT ck1 CHECK(Age>18 AND
         Salaire >1000));

    • UNIQUE (colonne1, colonne2, …) : on peut appliquer la contrainte UNIQUE sur
         un groupe de colonnes.
         Exemple :
         CREATE TABLE Employe(IdEmp INT PRIMARY KEY, NomEmp VARCHAR(100) NOT
         NULL, Tel VARCHAR(8) , Email VARCHAR(50), CONSTRAINT uc1 UNIQUE(Tel,
         Email)) ;

VI. Modifier la structure d’une table en mode commande

   1) Modifier la structure d’une table

La forme générale de cette commande est la suivante :
ALTER TABLE nom_table

        ADD [COLUMN] nom_colonne type [contrainte]
        DROP [COLUMN] nom_colonne
        ALTER nom_colonne type
        MODIFY nom_colonne type
        RENAME [COLUMN] nom1 TO nom2
        CHANGE [COLUMN] ancien_nom nouveau_nom type_données
        ADD CONSTRAINT [nom_contrainte] contrainte
        DROP CONSTRAINT nom_contrainte
        ENABLE / DISABLE CONSTRAINT nom_contrainte

    • ADD [COLUMN] : permet de rajouter des nouvelles colonnes à la table.
         Exemple1 :
         ALTER TABLE Client ADD COLUMN EmailClient VARCHAR(50) NOT NULL;

         Exemple2 :
         ALTER TABLE Client ADD (DateNaiss DATE, ChiffreAffaire DECIMAL(9,3)) ;

    • DROP [COLUMN] : permet de supprimer une colonne de la table.
         Exemple :
         ALTER TABLE Client DROP EmailClient ;

    • ALTER nom_colonne type : permet de modifier le type d’une colonne.
         Exemple :
         ALTER TABLE Client ALTER EmailClient VARCHAR(200) ;

         Remarque : On peut remplacer le mot ALTER par MODIFY
         Exemple :
         ALTER TABLE Client MODIFY TelClient INT(8) ;

    • RENAME [COLUMN] nom1 TO nom2 : permet de modifier le nom d’une
         colonne.
         Exemple :
         ALTER TABLE Client RENAME TelClient TO TelephoneClient ;

         Remarque : On peut remplacer le mot RENAME par CHANGE
         Exemple :
         ALTER TABLE Client CHANGE TelClient TelephoneClient INT(8) ;

• ADD CONSTRAINT [nom_contrainte] contrainte : permet de rajouter une
    nouvelle contrainte à la table.
    Exemple1 : contrainte de clé primaire
    ALTER TABLE Client ADD CONSTRAINT PK1 PRIMARY KEY(CodeClient) ;

    Exemple2 : contrainte de clé primaire
    ALTER TABLE Emprunt ADD CONSTRAINT PK1 PRIMARY KEY(CodeLivre,
    NumAbonne, DateEmprunt) ;

    Exemple3 : contrainte de clé étrangère
    ALTER TABLE Emprunt ADD CONSTRAINT FK1 FOREIGN KEY(CodeLivre)
    REFERENCES Livre(CodeLivre);

    Exemple4 : contrainte de domaine
    ALTER TABLE Personne ADD CONSTRAINT C1 CHECK(Age >18);

    Exemple5 : contrainte d’unicité
    ALTER TABLE Client ADD CONSTRAINT U1 UNIQUE(TelClient) ;

   Remarques :
       o Pour ajouter la contrainte NOT NULL, on utilise la syntaxe suivante :
           ALTER TABLE nom_table MODIFY nom_colonne Type NOT NULL ;

           Exemple : ALTER TABLE Client MODIFY AdrClient VARCHAR(100)
                        NOT NULL ;

       o Pour ajouter la contrainte DEFAULT, on peut utiliser l’une des syntaxes
           suivantes :
           ALTER TABLE nom_table MODIFY nom_colonne Type DEFAULT
           valeur_par_defaut ;

           Exemple : ALTER TABLE Article MODIFY QteStock INT DEFAULT 0 ;

           ALTER TABLE nom_table ALTER COLUMN nom_colonne SET DEFAULT
           valeur_par_defaut ;

           Exemple : ALTER TABLE Article ALTER QteStock SET DEFAULT 0 ;

    • DROP CONSTRAINT nom_contrainte : permet de supprimer une contrainte
         d’intégrité de la table.

         Exemple1 :
         ALTER TABLE Client DROP CONSTRAINT PK1 ;

         Exemple2 :
         ALTER TABLE Client DROP PRIMARY KEY;

         Exemple3 :
         ALTER TABLE Client DROP FOREIGN KEY FK1;

    • ENABLE / DISABLE CONSTRAINT nom_contrainte : permet de réactiver ou
         désactiver une contrainte d’intégrité de la table.

         Exemple1 :
         ALTER TABLE Client DISABLE CONSTRAINT PK1 ;

         Exemple2 :
         ALTER TABLE Client ENABLE CONSTRAINT PK1 ;

         Exemple3 :
         ALTER TABLE Client DISABLE PRIMARY KEY ;

   2) Renommer une table
Pour renommer une table on utilise la syntaxe suivante :
ALTER TABLE nom_table RENAME TO nouveau_nom ;

Exemple : ALTER TABLE details_commande RENAME TO details ;

   3) Supprimer une table
Pour supprimer une table on utilise la syntaxe suivante :
DROP TABLE nom_table ;

Exemple : DROP TABLE Emprunts ;

   4) Supprimer une base de données
Pour supprimer une base de données on utilise la syntaxe suivante :
DROP DATABASE nom_base ;

Exemple : DROP DATABASE gestion_emprunts ;

        Manipulation d’une base de données

Objectifs :

    • Insertion de nouvelles lignes dans une table (INSERT)
    • Modification de lignes d’une table (UPDATE)
    • Suppression de lignes d’une table (DELETE)
    • Consulter, rechercher des lignes dans une ou plusieurs tables (SELECT)

Application :
Soit la représentation textuelle de la base de données "GestionCommandes" :

        Client (CodeClient, NomClient, PrenomClient, VilleClient, Telclient,
                EmailClient, CAEncours, CumulCA)

        Article (CodeArticle, DesArticle, PrixUnit, QteStock)
        Commande (NumComm, DateComm, CodeClient#)
        Details (NumLigne, NumComm#, QteComm, CodeArticle#)

                         Description des colonnes

    Nom colonne          Type                  Nom colonne              Type
CodeClient                                                     Chaîne de taille 5
NomClient (*)            Chaîne de taille 5 CodeArticle        Chaîne de taille 50
PrenomClient                                                   Décimale (8,3)
VilleClient (*)          Chaîne de taille 30 DesArticle (*)    Entier de 5 chiffres
TelClient                                                      Chaîne de taille 10
EmailClient              Chaîne de taille 30 PrixUnit (*) (2)  Date
CAEncours (1)                                                  Entier de 2 chiffres
CumulCA (1)              Chaîne de taille 30 QteStock (2)      Entier de 5 chiffres

                         Chaîne de taille 8 NumComm

                         Chaîne de taille 50 DateComm (*)

                         Décimale (12,3)       NumLigne

                         Décimale (12,3)       QteComm (2)

(*) : Champ obligatoire
(1) : Doit être >= 0
(2) : Doit être > 0

Ci-dessous un extrait du contenu des tables de la base de données :

                                 Table Client

Code     Nom    Prenom    Ville           Tel  Email                    CA        Cumul
Client  Client   Client  Client                                      Encours        CA
CL001   Tounsi   Amine    Tunis  Client        Client                              0.000
CL002   Mokni    Samia   Mahdia                                        0.000
CL003   Turki    Tarek    Sfax   70111222 ahmed@gmail.com            1 000.000  15 000.000
                                                                     5 000.000  10 000.000
                                 73500400 samia@yahoo.fr

                                 74300222 tarek@live.fr

         Table Article                                    Table Commande

 Code    Des              Prix        Qte           Num   Date            Code
Article                              Stock                                Client
AR001    Article          Unit       1 000          Comm  Comm            CL001
AR002                                 250                                 CL002
AR003    Stylo BIC Noir   0.800       120           1002023 12/10/2023    CL003

         Cahier 48 Pages  3.520                     1012023 14/10/2023

         Cahier 200P Spirale 13.250                 1022023 17/10/2023

                                     Table Details

         NumLigne         NumComm CodeArticle             QteComm
               1                                               50
               2          1002023           AR001              10
               3                                               5
               1          1002023           AR002              15
               2                                               2
               1          1002023           AR003              10

                          1012023           AR002

                          1012023           AR003

                          1022023           AR001

I. Mise à jour de données
     1. Insertion de lignes

 La commande SQL permettant d’insérer une ligne est la suivante :

 INSERT INTO nom_table [(liste_nom_colonnes)] VALUES (liste_valeurs)

 - L’ordre des valeurs fournies par le paramètre « liste_valeurs » doit être le même
     que celui des colonnes données pour « liste_nom_colonnes ».

 - Les conditions suivantes doivent être respectées :
     • Les types de données pour « liste_valeurs » doivent être compatibles avec ceux
          des colonnes de la table ;
     • Unicité des lignes (contrainte de clé primaire) ;
     • Caractère obligatoire associé à une colonne (clause NOT NULL) ;
     • Contrainte d’intégrité référentielle (FOREIGN KEY : Clé étrangère) ;
     • Vérification des conditions de validité (clause CHECK).
     • Etc.

 Exemple 1 :
 INSERT INTO client (CodeClient, NomClient, PrenomClient, VilleClient, TelClient,
 EmailClient, CAEncours, CumulCA) VALUES ('CL004', 'Charfi', 'Amin', 'Nabeul',
 '72100100', 'am@gmail.com',0,0) ;

 Exemple 2 :
 INSERT INTO client VALUES ('CL005', 'Ouni', 'Walid', 'Zaghouane', '75100100',
 'wo@gmail.com',0,0);

Exemple 3 :
INSERT INTO client (NomClient, PrenomClient, CodeClient, EmailClient, TelClient,
VilleClient, CumulCA, CAEncours) VALUES ('Hamila', 'Chaker', 'CL006', NULL, NULL, 'Ben
arous', 0, 100);

Exemple 4 :
INSERT INTO client (CodeClient, NomClient, VilleClient)
VALUES ('CL007', 'Chatti', 'Kairouan');
Les colonnes absentes ne sont soumises à aucune contrainte, ils vont recevoir une NULL
au moment de l’insertion.

Exemple 5 :
INSERT INTO client (CodeClient, NomClient, PrenomClient, VilleClient)
VALUES ('CL005','Gazzeh', 'Rafik', 'Gabes');
Cette commande n’est pas exécutée : violation de la contrainte de clé primaire, le client
ayant le code 'CL005' est déjà existant dans la table.

Exemple 6 :
INSERT INTO client (CodeClient, NomClient) VALUES ('CL008', 'Safi');
Cette commande n’est pas exécutée : violation de la contrainte NOT NULL pour la
colonne VilleClient.

Exemple 7 :
INSERT INTO Commande (NumComm, DateComm, CodeClient)
VALUES ('1032023', '18/10/2023', 'CL011');
Cette commande n’est pas exécutée : violation de la contrainte FOREIGN KEY. Le client
ayant le code 'CL011' n’existe pas dans la table client.

Exemple 8 :
INSERT INTO Article VALUES ('AR004', 'Marqueur Tableau Bleu', 0, 5);
Cette commande n’est pas exécutée : violation de la contrainte de valeur CHECK. Le
prix unitaire doit être >0.

Exemple 9 :
INSERT INTO client VALUES
('CL008', 'Safi', 'Sihem', 'Tozeur', 72100100, 'am@live.fr',0,0),
('CL009', 'Turki', 'Jouda', 'Beja', 77100100, 'tj@yahoo.fr',100,5000),
('CL010', 'Ben Fraj', 'Yosra', 'Monastir', 73100100, 'bfy@gmail.com',1500,0) ;

   2. Modification de lignes

La forme générale de cette commande est la suivante :

UPDATE nom_table
SET nom_colonne1=Expression1 [, nom_colonne2=Expression2, …]
[WHERE condition] ;

Exemple 1 :
Augmenter le prix unitaire de tous les articles de 10%
UPDATE Article SET PU = PU + PU*10/100 ;
En cas d’absence de la clause WHERE, toutes les lignes de la table seront mises à jour.

Exemple 2 :
A la fin de chaque année, on remet à zéro le chiffre d’affaires en cours après l’avoir
ajouté au montant du cumul des chiffres d’affaires antérieurs.
UPDATE Client SET CumulCA = CumulCA + CAEncours, CAEncours = 0;

Exemple 3 :
Mettre à jour la ville du client ayant le code 'CL003' à 'Monastir'
UPDATE Client SET VilleClient = 'Monastir' WHERE CodeClient='CL003';

Exemple 4 :
Mettre à jour à NULL la ville du client ayant le code 'CL006'
UPDATE client SET VilleClient = NULL WHERE CodeClient='CL006';
La commande n'est pas exécutée : violation de la contrainte NOT NULL de la colonne
VilleClient.

Exemple 5 :
Mettre à jour la quantité en stock du produit dont le code est 'AR001' en lui
retranchant une quantité égale à 100.
UPDATE article SET QteStock = QteStock - 100 WHERE CodeArticle = 'AR001';
Si la quantité en stock après mise à jour est ≤ 0, la commande ne sera pas exécutée :
violation de la contrainte CHECK, la quantité en stock doit être >0

   3. La suppression de lignes

La forme générale de cette commande est la suivante :

DELETE FROM nom_table
[WHERE condition];

  Exemple 1 :
  Supprimer les détails des commandes ayant une quantité commandée <5
  DELETE FROM Details WHERE QteComm < 5 ;

  Exemple 2 :
   Supprimer l’article ayant le code 'AR001'
  DELETE FROM article WHERE CodeArticle = 'AR001';
  Si l’article ayant le code 'AR001' existe dans la table Details, la commande ne sera pas
  exécutée, violation de la contrainte d’intégrité référentielle.

  Exemple 3 :
  Supprimer le client dont le code est 'CL003'
  DELETE FROM client WHERE CodeClient = 'CL003';
  La suppression de ce client entraine la suppression de toutes ses commandes ainsi que
  les lignes associées à ces commandes si la contrainte d’intégrité ON DELETE CASCADE
  est vérifiée.

  Exemple 4 :
  Supprimer toutes les lignes de la table Details
  DELETE FROM Details;

II. La recherche de données

  Une recherche peut consister à effectuer :
      • Une projection sur certaines colonnes d’une table ;
      • Une sélection sur certaines lignes d’une table ;
      • Une jointure sur deux tables ;
      • Toute combinaison de projection sélection et jointure.

      1. Recherche de colonnes à partir d’une table : projection

  La projection consiste à afficher un sous ensemble des colonnes d’une table, toutes les
  lignes de ce sous ensemble feront partie du résultat. La forme générale de la
  commande est la suivante :

  SELECT [DISTINCT] expression [, liste_colonnes ou *] [[AS] alias]
  FROM nom_table [[AS] alias] ;

      - Le paramètre : liste_ colonnes peut être remplacé par le symbole « * » qui
           désigne toutes les colonnes de la table ;

    - Le paramètre DISTINCT sert à éliminer les lignes en double dans le résultat ;
    - Le résultat de la commande SELECT est une nouvelle table résultat de

        l’opération de projection de la table initiale ;
    - Il est possible de donner aux colonnes de la table résultat des noms différents

        de ceux de la table d’origine, cet entête est appelé « Alias ».

Activité1 : On souhaite afficher la liste de tous les clients.
SELECT *
FROM Client ;

Activité2 : On souhaite afficher les codes, les noms et les prénoms de tous les clients.
SELECT CodeClient, NomClient, PrenomClient
FROM Client ;

Activité3 : Afficher les cumuls des chiffres d’affaires de tous les clients (CodeClient et
CumulCA). A l’affichage les colonnes seront remplacées par « Code du client » et
« Cumul du chiffre d’affaires ».
SELECT CodeClient 'Code du client', CumulCA "Cumul du chiffre d’affaires"
FROM Client ;

Activité4 : Afficher sans redondance, les codes des clients qui ont déjà passés des
commandes.
SELECT DISTINCT CodeClient
FROM Commande ;

Activité5 : Afficher la liste des articles (code et désignation de l’article) et pour chacun
calculer la valeur du stock en appliquant la formule suivante :
Valeur Stock = PrixUnit * QteStock.
SELECT CodeArticle, DesArticle, PrixUnit*QteStock AS 'Valeur Stock'
FROM Article ;

   2. Recherche de lignes à partir d’une table : sélection

Souvent, l’utilisateur n’a besoin que d’un sous-ensemble des lignes d’une table. Cette
opération est appelée Sélection. La sélection est souvent combinée à la projection. La
forme générale de la commande SQL est la suivante :

SELECT [DISTINCT] expression [, liste _colonnes ou *] [[AS] alias]
FROM nom_table [[AS] alias]
WHERE condition ;

- Le paramètre condition sert à préciser le critère. Ce critère est donné sous forme
    d’une expression logique.

- Dans l’expression logique, on peut utiliser :
        o Les opérateurs de comparaison : =, >, <, >=, <=, <>
        o L’opérateur BETWEEN pour les intervalles de valeurs.
        o L’opérateur IN pour la liste des valeurs.
        o L’opérateur IS pour filtrer les résultats contenant la valeur NULL
        o L’opérateur LIKE pour rechercher un motif/valeur (on peut utiliser les
            opérateurs % et _).
        o Les opérateurs logiques : AND, OR et NOT.

Activité6 : Afficher la liste des clients qui ont un chiffre d’affaires encours ≥ 1500.
SELECT *
FROM Client
WHERE CAEncours >=1500 ;

Activité7 : Afficher les noms et les prénoms des clients qui n’ont pas d’adresse Email.
Solution 1 :
SELECT NomClient, PrenomClient
FROM Client
WHERE EmailClient = '' ;

Solution 2 :
SELECT NomClient, PrenomClient
FROM Client
WHERE EmailClient IS NULL;

Activité8 : Afficher la liste des clients qui ont un chiffre d’affaires encours compris entre
2000 et 5000 et qui habitent à une ville qui contient la lettre « o » en deuxième position.
Solution 1 :
SELECT *
FROM Client
WHERE CAEncours >=2000 AND CAEncours <=5000 AND VilleClient LIKE '_o%';

Solution 2 :
SELECT *
FROM Client
WHERE CAEncours BETWEEN 2000 AND 5000 AND VilleClient LIKE '_o%';

Activité9 : Afficher la liste des clients qui habitant la ville de « Sousse » ou la ville de
« Tunis ».
Solution 1 :
SELECT *
FROM Client
WHERE VilleClient = 'Sousse' OR VilleClient ='Tunis';

Solution 2 :
SELECT *
FROM Client
WHERE VilleClient IN ('Sousse', 'Tunis');

   3. Recherche de données à partir de plusieurs tables : jointure

La forme générale de la commande de jointure est la suivante :

SELECT [DISTINCT] expression [, liste _colonnes ou *] [[AS] alias]
FROM nom_table1 [[AS] alias], nom_table2 [[AS] alias], …
WHERE condition ;

- L’opération relationnelle de jointure réalise une liaison entre deux tables en se
    basant sur l’égalité des valeurs entre l’une des colonnes de chaque table ;

- Un alias permet de donner un nom synonyme abrégé à la table ;
- Le paramètre condition sert en particulier à préciser la condition de jointure qui

    doit porter sur les colonnes en commun des deux tables jointes (clé primaire – clé
    étrangère).

Activité10 : Afficher les noms et les prénoms des clients qui ont déjà passés des
commandes.
SELECT cl.NomClient, cl.PrenomClient
FROM Client cl, Commande cd
WHERE cl.CodeClient = cd.CodeClient;

Activité11 : Afficher la liste des articles (code et désignation de l’article) appartenant à
la commande numéro « 1012023 ».
SELECT ar.CodeArticle, ar.DesArticle
FROM Article AS ar, Details AS dt
WHERE ar.CodeArticle = dt.CodeArticle AND dt.NumComm = '1012023';

Activité12 : Afficher la liste des clients (Nom, Prénom et Numéro de téléphone) ayants
commandés l’article « AR001 ».
SELECT cl.NomClient, cl.PrenomClient, cl.TelClient
FROM Client AS cl, Commande AS cd, Details AS dt
WHERE cl.CodeClient = cd.CodeClient AND cd.NumComm = dt.NumComm
AND dt.CodeArticle = 'AR001';

Activité13 : Afficher la liste des commandes (numéro, date et quantité commandée)
concernant l’article ayant la désignation « Cahier 48 Pages ».
SELECT cd.NumComm, cd.DateComm, dt.QtéComm
FROM Commande cd, Details cd, Article ar
WHERE cd.NumComm = dt.NumComm AND ar.CodeArticle = dt.CodeArticle
AND ar.DesArticle = 'Cahier 48 Pages';

   4. Recherche de données avec tri

La forme générale de la commande de recherche est la suivante :
SELECT [DISTINCT] expression [, liste _colonnes ou *] [[AS] alias]
FROM nom_table1 [[AS] alias], nom_table2 [[AS] alias], …
[WHERE condition]
ORDER BY nom_colonne1 [ASC/DESC] [, nom_colonne2 [ASC/DESC] …] ;

- Les colonnes à trier doivent figurer dans la liste des noms de colonnes à afficher ;
- Par défaut c’est l’ordre croissant qui est pris en considération ;
- Le tri peut être associé à n’importe quelle opération de projection, sélection et

    jointure.

Activité14 : Afficher la date de chaque commande ainsi que le nom et le prénom du
client qui a fait la commande. Le résultat doit être trié par ordre croissant des noms des
clients et par ordre décroissant des dates de commandes.
Solution 1 :
SELECT cd DateComm, cl.NomClient, cl.PrenomClient
FROM Client cl, Commande cd
WHERE cl.CodeClient = cd.CodeClient
ORDER BY cd.DateComm DESC, cl NomClient ASC;

Solution 2 :
SELECT cd DateComm, cl.NomClient, cl.PrenomClient
FROM Client cl, Commande cd
WHERE cl.CodeClient = cd.CodeClient
ORDER BY 1 DESC, 2 ASC;

   5. Utilisation des fonctions de calcul dans les opérations de recherche (les
       fonctions agrégat)

SQL offre certaines fonctions standards de calculs appelées « Fonctions agrégat ». Ces
fonctions ne peuvent être utilisées qu’avec la commande SELECT et en dehors de la
clause WHERE.
- La fonction COUNT : sert à compter le nombre de lignes du résultat obtenu.
- La fonction SUM : faire la somme des valeurs numériques d’une colonne.
- La fonction MIN : détermine la valeur minimale d’une colonne.
- La fonction MAX : détermine la valeur maximale d’une colonne.
- La fonction AVG : détermine la moyenne des valeurs numériques d’une colonne.

Activité15 : Afficher le nombre de clients qui existent dans la base de données.
SELECT COUNT (*) AS 'Nombre de clients'
FROM Client

Activité16 : Afficher le nombre de clients qui ont déjà passés des commandes.
SELECT COUNT (DISTINCT CodeClient) 'Nombre de clients'
FROM Commande ;

Activité17 : Afficher le nombre de clients qui ont un chiffre d’affaires encours > 1500.
SELECT COUNT (CodeClient) AS 'Nombre de clients'
FROM Client
WHERE CAEncours >1500 ;

Activité18 : Afficher la somme des chiffres d’affaires encours des clients qui ont un
cumul des chiffres d’affaires >10000
SELECT SUM (CAEncours) AS "Somme des chiffres d’affaires"
FROM Client
WHERE CumulCA >10000 ;

Activité19 : Pour les clients qui ont un cumul des chiffres d’affaires compris entre 10000
et 50000, Afficher le plus haut et le plus bas chiffre d’affaires encours ainsi que leur
moyenne.
SELECT MAX(CAEncours) 'Plus haut chiffre affaires', MIN(CAEncours) 'Plus bas
chiffres affaires', AVG(CAEncours) 'Moyenne chiffres affaires'
FROM Client
WHERE CumulCA BETWEEN 10000 AND 50000 ;

   6. La commande GROUP BY

La commande GROUP BY est utilisée en SQL pour grouper plusieurs résultats selon un
ou plusieurs critères et utiliser les fonctions agrégats (COUNT, SUM, AVG, MIN, MAX)
sur ce groupe de résultats. La forme générale de la commande est la suivante :

SELECT [DISTINCT] expression [, liste__colonnes ou *] [[AS] alias]
FROM nom_table1 [[AS] alias], nom_table2 [[AS] alias], …
[WHERE condition]
GROUP BY nom_colonne1, nom_colonne2, …
ORDER BY nom_colonne1 [ASC/DESC] [, nom_colonne2 [ASC/DESC] …]

Activité20 : Afficher pour chaque client, le nombre de ses commandes.
SELECT CodeClient, COUNT (NumComm) 'Nombre de commandes'
FROM Commande
GROUP BY CodeClient ;

Activité21 : Afficher le nombre d’articles par commande.
Solution1 :
SELECT NumComm, COUNT(CodeArticle) 'Nombre articles'
FROM Details
GROUP BY NumComm ;

Solution2 :
SELECT NumComm, COUNT(NumLigne) 'Nombre articles'
FROM Details
GROUP BY NumComm ;

Activité22 : Calculer le montant total de chaque commande. On affichera le numéro de
la commande ainsi que le montant total.
SELECT dt.NumComm, SUM(ar.PrixUnit*dt.QteComm) 'Montant Total'
FROM Article ar, Details dt
WHERE ar.CodeArticle = dt.CodeArticle
GROUP BY dtNumComm ;

   7. La clause HAVING

La clause HAVING est presque similaire à WHERE, à la seule différence que HAVING
aide à récupérer les valeurs pour les groupes qui remplissent certaines conditions en
utilisant des fonctions telles que SUM, COUNT, AVG, MIN ou MAX.
La forme générale de la commande est la suivante :

SELECT [DISTINCT] expression [, liste__colonnes ou *] [[AS] alias]
FROM nom_table1 [[AS] alias], nom_table2 [[AS] alias], …
[WHERE condition]
[GROUP BY nom_colonne1, nom_colonne2, …]
[HAVING condition]
[ORDER BY nom_colonne1 [ASC/DESC] [, nom_colonne2 [ASC/DESC] …]

Activité23 : Afficher les numéros des commandes qui ont plus que 2 articles.
SELECT NumComm
FROM Details
GROUP BY NumComm ;
HAVING COUNT(CodeArticle)>2;

Activité24 : Afficher la liste des clients (CodeClient, NomClient, PrenomClient) ayant
effectués plus que 10 commandes durant l’année 2023.
SELECT cl.CodeClient, cl.NomClient, cl.PrenomClient
FROM Client cl, Commande cd
WHERE cl.CodeClient = cd.CodeClient
AND YEAR(cd.DateComm)=2023
GROUP BY cd.CodeClient
HAVING COUNT(cd.NumComm) >10 ;

   8. Les fonctions définies sur le type date
        La fonction DAY() : Renvoie le jour du mois pour une date spécifiée. Le jour
        renvoyé sera compris entre 1 et 31.

Activité 25 : Afficher les numéros des commandes qui ont été effectuées le 15 de chaque
mois.
SELECT NumComm

FROM Commande

WHERE DAY(DateComm) = 15 ;

        La fonction MONTH() : Permet d’extraire le numéro de mois à partir d’une date.
Activité 26 : Afficher les numéros des commandes qui ont été effectuées durant le mois
de février.
SELECT NumComm
FROM Commande
WHERE MONTH(DateComm) = 2 ;

        La fonction YEAR() : Permet d’extraire une année à partir d’une date.
Activité 27 : Afficher les numéros des commandes qui ont été effectuées durant l’année
2023.
SELECT NumComm
FROM Commande
WHERE YEAR(DateComm) = 2 023;

La fonction NOW() : Permet de retourner la date et l’heure du système.

Activité 28 : Ecrire la requête SQL permettant d’insérer la ligne suivante dans la table

commande.

NumComm      DateComm                                       CodeClient

"1230-2024"  Date système                                   CL019

INSERT INTO Commande VALUES ('1230-2024', NOW(), 'CL019');

La fonction DATE() : Retourne une date extraite à partir d’une chaîne contenant
une valeur au format DATE ou DATETIME.

Activité 29 : Afficher la liste des commandes qui ont été effectuées aujourd’hui.
SELECT *
FROM Commande
WHERE DateComm = DATE(NOW());

        La fonction ADDDATE() : Ajoute un nombre de jours ou un intervalle de temps
        à une date.

    Exemple1 : Ajouter 15 minutes à une date et renvoyer la date.
SELECT ADDDATE("2024-11-13 08:15:45", INTERVAL 15 MINUTE)

    ➔ Le résultat sera : 2024-11-13 08:30:45

    Exemple2 : Ajouter 10 jours à une date et renvoyer la date.
SELECT ADDDATE("2024-11-13", INTERVAL 10 DAY)

    ➔ Le résultat sera : 2024-11-23

        La fonction DATEDIFF() : retourne la différence entre deux dates en jours.

    Exemple1 : Afficher le nombre de jours entre deux dates
SELECT DATEDIFF("2024-11-13", "2024-11-03")

    ➔ Le résultat sera : 10

    Exemple2 : Afficher la liste des commandes ayant été commandées depuis 10 jours.
SELECT *
FROM commande
WHERE DATEDIFF(DATE(NOW()), DateComm)=10;

   9. Les sous-requêtes ou requêtes imbriquées
        a) Définition

Dans le langage SQL, une sous-requête appelée aussi requête imbriquée consiste à
exécuter une requête à l’intérieur d’une autre requête. Une requête imbriquée est
souvent utilisée au sein de la clause WHERE pour remplacer une ou plusieurs
constantes. Les sous-requêtes constituent un moyen simple et efficace de gérer les
requêtes qui dépendent des résultats d'une autre requête.
La forme générale de la commande est la suivante :

SELECT liste_nom_colonnes
FROM nom_table
WHERE Condition (SELECT liste_nom_colonnes

                        FROM nom_table WHERE Condition) ;

On distingue principalement deux types de sous-requêtes :
    • Les sous-requêtes corrélées.
    • Les sous-requêtes non corrélées (indépendantes).

        b) Les sous requêtes non corrélées
Dans les sous-requêtes non corrélées, l'exécution de la requête commence de la
requête la plus interne vers la plus externe. L'exécution d'une requête interne est
indépendante de la requête externe, mais le résultat de la requête interne est utilisé
dans l'exécution de la requête externe. Divers opérateurs sont utilisés tels que : IN,
NOT IN, ANY, ALL, etc.

Activité 30 : Afficher la liste des clients (code, nom et prénom) ayants réalisés un chiffre
d’affaires supérieur à la moyenne des chiffres d’affaires réalisés par tous les clients.
SELECT CodeClient, NomClient, PrenomClient
FROM Client
WHERE CAEncours > (SELECT AVG(CAEncours)

                           FROM Client);

Activité 31 : Afficher les articles (code et désignation) qui n’ont pas été commandés.
SELECT CodeArticle, DesArticle
FROM Article
WHERE CodeArticle NOT IN (SELECT DISTINCT CodeArticle

                                    FROM Details);
```

## [Magazines] Revision BD

```text
STI

4 Sciences de l’informatique

                      STI
     Révision base de données

               TakiAcademy

Exercice 1 BAC 2018

    Lors des tests préalables avent l’exploitation s’une Base de données , nous relevons des
    anomalies. Pour chaque numéro d’anomalie, compléter la colonne Réponses par la lettre
    correspondante à la fonction d’un SGBD non respectée

                    ANOMALIES                      REPONSES    FONCTIONS
1. Il existe deux enregistrements d’une même     1. ………      a. Manipulation
                                                 2. ………      des données
   table ayant le même identifiant               3. ………
2. L’application ne permet pas de répondre à     4. ………      b. Gestion des
                                                 5. ………      accès concurrents
   tous les besoins de recherche sur les         6. ………
   données de la base                                        c. Sécurité du
3. Une partie des données de la base est                     fonctionnement
   perdue à la suite d’une coupure de courant                d. Définition des
4. Des colonnes nécessaires à la description                 données
   d’un sujet ne figurent pas dans la base                   e. Intégrité des
5. Des données secrètes sont consultées par                  données
   tous les utilisateurs de la base
6. La mise à jour d’une même table peut se                   f. Confidentialité
   faire simultanément par deux utilisateurs de
   la base

Exercice 2 BAC 2018

      Soit la représentation textuelle simplifiée d'une base de données qui gère les annonces de
      ventes de véhicules publiées par des clients sur un site de ventes en ligne.
      CONSTRUCTEUR (IdConst, NomConst)
      MODELE (IdMod, NomMod, IdConst#)
      VEHICULE (ImmatVeh, PuisFisc, Energie, Couleur, IdMod#)
      VENDEUR (IdVend, Email, Tel, NomReg)
      ANNONCE (RefAnn, DateAnn, PrixVente, IdVend#, ImmatVeh#)

                                Description des colonnes des tables

Partie A : Écrire les requêtes SQL pour
    1. Créer la table MODELE avec la description suivante :

    2. Diminuer de 10 % les prix de vente des véhicules ayant une puissance fiscale
        supérieure ou égale à 6 chevaux (6CV).

    3. Supprimer toutes les annonces effectuées avant l'année 2010.

    4. Afficher la liste des annonces de véhicules (Nom du modèle, puissance fiscale,
        énergie, couleur et prix de vente) classée par ordre décroissant des prix de vente.

    5. Afficher tous les noms distincts de modèles de véhicules roulant au DIESEL et dont
        le prix de vente est inférieur ou égal à 50 000 Dinars.

    6. Afficher, pour chaque modèle, son identifiant et le nombre d'annonces
        correspondant.

Partie B : Création de la table REGION

Après l'analyse de la structure de la base, il s’avère nécessaire de créer une nouvelle table
REGION avec la structure suivante : REGION (IdReg, Libelle)

    1. Nommer la contrainte d'intégrité à respecter pour prendre en compte l'ajout de cette
        table dans la base.

    2. Après la création de la table REGION, des modifications devront être apportées sur
        une autre table de la base :
              a) Donner la nouvelle représentation textuelle de la table concernée.
              b) Écrire l'ensemble des requêtes SQL permettant ces modifications.

Exercice 3 BAC 2019

Soient les requêtes SQL présentées ci-dessous permettant de créer les tables
DEPARTEMENT et EMPLOYE :

CREATE TABLE DEPARTEMENT (idDept int PRIMARY KEY,
                                 NomDept Varchar(20) UNIQUE);

CREATE TABLE EMPLOYE (idEmp int PRIMARY KEY,
                          NomEmp Varchar(30) NOT NULL,
                          IdDept int REFERENCES DEPARTMENT(idDept) ON DELETE
                          CASCADE,
                          SalEmp Decimal(L12,3) CHECK (SalEmp > 1000 AND SalEmp < 3000),
                          SitEmp Char(1) DEFAULT 'T');

                     Description des colonnes des tables

Nom de la  Description                              Nom de la  Description

colonne                                             colonne

IdDept     Identifiant d’un département             NomEmp Nom et prénom d’un employé

NomDept Nom d’un département                        SalEmp     Salaire d’un employé

IdEmp      Identifiant d’un employé                 SitEmp     Situation d’un employé (T:

                                                               Titulaire; 'S': Stagiaire)

En s’appuyant sur les requêtes données ci-dessus, et pour chacune des propositions du

tableau ci-dessous, répondre par la lettre (V) si la proposition est correcte ou par la lettre

(F) dans le cas contraire. Justifier votre réponse par la clause de la contrainte

correspondante utilisée dans la requête.

                                                    Réponse Justification par la clause de
                        Proposition                            la contrainte
                                                    (V/F)
La suppression d’un enregistrement de la table                 correspondante
DEPARTEMENT entraîne la suppression
automatique des enregistrements qui lui             ……….       ……………………..
correspondent de la table EMPLOYE.
Il est possible d’insérer un nouvel enregistrement  ……….       ……………………..
dans la table EMPLOYE dont l’identifiant de
l’employé existe déjà dans cette table.             ……….       ……………………..
Il est possible d’insérer un nouvel enregistrement
dans la table EMPLOYE dont l’identifiant du
département n’existe pas dans la table
DEPARTEMENT.

Il est possible d’insérer un nouvel enregistrement  ……….        ……………………..
dans la table EMPLOYE dont le salaire est de 5000   ……….        ……………………..
Dinars.                                             ……….        ……………………..
Il est possible d’insérer un nouvel enregistrement
dans la table DEPARTEMENT dont le nom du
département existe déjà dans cette table.
Il est possible d’insérer un nouvel enregistrement
dans la table EMPLOYE sans saisir le nom et le
prénom de l’employé.

Exercice 4 BAC 2019

Soit la base de données intitulée "Gestion_Parkings" permettant de gérer, en ligne, un
ensemble de parkings de voitures situés au centre-ville. Elle est décrite par la
représentation textuelle simplifiée suivante :

VOITURE (ImmatVoit, CarVoit)

PARKING (NumPark, NomPark, AdiPark, Capacite, TarifHeur)

PLACEDISPO (NumPark#, NumPlace,CodeDispo)

STATION (NumPark#, NumPlace#, ImmatVoit#, DateStat, HeureEnt, HeureSort)

                     Description des colonnes des tables

Nom de la             Description                    Nom de la             Description
  colonne  Immatriculation d’une voiture              colonne
                                                                Tarif d’une heure de
ImmatVoit                                           TarifHeur   stationnement en dinars
                                                    NumPlace    Numéro de place dans un
CarVoit Caractéristiques d’une voiture              CodeDispo   parking
                                                                Code de disponibilité d’une
NumPark Numéro du parking                           DateStat    place dans un parking('O' :
                                                    HeureEnt    Disponible / 'N' : Non
NomPark    Nom du parking                           HeureSort   disponible)
AdiPark                                                         Date de stationnement d’une
Capacite   Adresse du parking                                   voiture
                                                                Heure d’entrée d’une voiture
           Capacité du parking en nombre                        au parking
           de places                                            Heure de sortie d’une voiture
                                                                du parking

1. Sachant que cette base de données est accessible au public durant toute la journée, écrire
   les requêtes SQL permettant d'afficher :

     a) la liste des parkings dont la capacité dépasse 150 places (nom, adresse, capacité et
          tarif d’une heure), triée par ordre croissant des noms.

     b) la liste des parkings (nom, adresse) ayant le tarif de stationnement le moins cher.
     c) le nombre de places disponibles, à n'importe quel moment, par parking.

2. Sachant que la voiture d’immatriculation "4444 Tu 144" a occupé la place numéro 25 du
   parking numéro 110 le 15/06/2020 à 8h du matin et elle l’a quitté la même journée à 13h.
   Écrire les requêtes SQL permettant :

     a) d'ajouter à la base de données, le stationnement de cette voiture et de mettre à jour
          la disponibilité de la place qu'elle a occupée.

     b) de mettre à jour la base de données à la sortie de cette voiture du parking.
```

## [Magazines] Serie1

```text
STI

4 Sciences de l’informatique

             Série d’exercices
         (Gestion des données)

                TakiAcademy

 Exercice

CompetitionDB, est une base de données conçue pour gérer les compétitions sportives.
Elle permet de suivre les équipes, participants, événements, résultats, arbitres et compétitions.
Cette base de données, dans sa version simplifiée, est représentée par le schéma graphique suivant :

   Description des tables
        1. Equipes : Contient les informations sur les équipes participant aux compétitions.
        2. Participants : Contient les informations sur les participants .
        3. Competitions : Contient les informations sur les compétitions sportives.
        4. Arbitres : Contient les informations sur les arbitres supervisant les événements.
        5. Evenements : Contient les informations sur les différents événements organisés dans
            chaque compétition.
        6. Resultats : Contient les résultats obtenus par les participants lors des événements.

     Champ                      Type                                 Description
id_equipe        INT, AUTO_INCREMENT               Identifiant unique de l’équipe
nom_equipe       VARCHAR(50)                       Nom de l’équipe
pays             VARCHAR(50)                       Pays de l’équipe
id_participant   INT AUTO_INCREMENT                Identifiant unique du participant
nom              VARCHAR(50)                       Nom du participant
prenom           VARCHAR(50)                       Prénom du participant
date_naissance   DATE                              Date de naissance du participant
id_equipe        INT                               Identifiant de l’équipe à laquelle appartient
                                                   le participant
id_competition   INT, AUTO_INCREMENT               Identifiant unique de la compétition
nom_competition  VARCHAR(100)                      Nom de la compétition
date_debut       DATE                              Date de début de la compétition
date_fin         DATE                              Date de fin de la compétition
lieu             VARCHAR(100)                      Lieu de la compétition
id_arbitre       INT, AUTO_INCREMENT               Identifiant unique de l’arbitre
nom              VARCHAR(50)                       Nom de l’arbitre
prenom           VARCHAR(50)                       Prénom de l’arbitre
email            VARCHAR(100)                      Email de l’arbitre (unique)
id_evenement     INT, AUTO_INCREMENT               Identifiant unique de l’événement
nom_evenement    VARCHAR(100)                      Nom de l’événement
type             VARCHAR(100)                      Type de l’événement
id_resultat      INT AUTO_INCREMENT                Identifiant unique du résultat
position         INT                               Position finale du participant dans
                                                   l’événement
temps_score      VARCHAR(20)                       Temps ou score obtenu

Partie A : Interprétation et modification de la structure de la base de données

1. En se référant à la représentation graphique de la base de données CompetitionDB

compléter la colonne Valide du tableau ci-dessous par Oui ou Non

                 Affirmation                                      Valide

Chaque équipe est composée de plusieurs participants              …….

Un événement est supervisé par plusieurs arbitres                 …….

Un participant peut participer au même événement plusieurs fois   …….

Un évènement peut se dérouler dans plusieurs compétition          …….

2. Écrire les requêtes SQL permettant de réaliser les opérations suivantes :
    a) Créer la table participants
    b) Rendre le champ position obligatoire
    c) Supprimer le champ pays dans participants
    d) Renommer le champ temps_score en temps et changer son type en DECIMAL(5,2)
    e) Limiter les valeurs du champ type dans la table Evenements à Individuel ou Equipe.
    f) Imposer que le champ nom_equipe de la table Equipes ne puisse pas contenir deux
         fois la même valeur

Partie B : Manipulation de la base de données

1. On donne ci-dessous un extrait des données à insérer dans les tables participants, resultats
   et evenements.

                                     participants

id_participant                nom       prenom date_naissance    id_equipe
1                            Ahmed                               1
2                            Salma   Chelly 1998-05-12           1
3                            Smith                               2
1                            Karim   Youssef 1997-09-20          3

                                     John          1996-03-15

                                     Mabrouk 1999-11-08

                                        resultats

id_resultat               id_evenement id_participant    position  temps
1                                                        1         10.52
2                         1                1             2         10.78
3                                                        1         145.30
4                         1                2                       6.45

                          3                3

                          4                4

                                        evenements

id_evenement           id_competition id_arbitre    nom_evenement     type
1                                                   100m Sprint    Individuel
2                      1                1           Relais 4x100m  Equipe
3                                                   Marathon       Individuel
                       1                2

                       2                1

Lors de l’insertion des données à insérer, le SGBD génère des erreurs au niveau de quelques
lignes, compléter le tableau ci-dessous en indiquant pour chaque erreur le numéro de la ligne, le
nom du champ , le nom de la table et le nom de la contrainte non respectée.

Numéro de la ligne     Nom du champ     Nom de la table        Contrainte non respectée
         …..                  …..              …..                           …..
         …..                  …..              …..                           …..
         …..                  …..              …..                           …..

2. Écrire la requête SQL permettant d’insérer cette nouvelle compétition dans la base de données :

 nom_competition           date_deb                  date_fin                 lieu
Tournoi International     10 juin 2026             15 juin 2026             Tunisie

3. La compétition avec l’ID = 25 a été reprogrammée à une date plus éloignée , elle sera décalée
   de 3 jours. Écrire la requête SQL permettant de réaliser cette modification

4. Ecrire les requêtes SQL permettant de répondre aux questions suivantes :

 a) Quels sont les participants qui ont participé à l’événement dont le nom contient le mot
     « marathon » ? On affichera le nom et le prénom du participant ainsi que le nom de
     l’événement.

 b) Quels sont les arbitres de la compétition dont l’ID est 25, affichés sans redondance et par
     ordre décroissant selon leur nom ? On affichera le nom, le prénom et l’email de l’arbitre.

 c) Quelles sont les compétitions prévues durant le mois en cours dont la durée dépasse 5 jours ?
     On affichera le nom et le lieu de chaque compétition.

 d) Quel est le meilleur temps réalisé pour chaque événement ? On affichera le nom de
     l’événement ainsi que le meilleur temps réalisé.

 e) Quels sont les événements dont le nombre de participants dépasse 100 ? On affichera le nom
     de l’événement ainsi que le nombre de participants

 f) Quels sont les participants qui n’ont pas participé à l’événement dont l’ID est 2026 ? Afficher
     le nom et le prénom des participants

 g) Quels sont les événements qui ont le meilleur temps ? Afficher le nom de l’événement ainsi
     que son type.
```

## [Magazines] Serie2

```text
STI

4 Sciences de l’informatique

            Serie d’exercices

Règles de gestions + Commandes SQL (LDD)

Exercice 1

  Dans un monde de plus en plus connecté, la gestion des cyberattaques est devenue une priorité pour
  les organisations afin de protéger leurs systèmes et données sensibles. Les cyberattaques peuvent
  prendre plusieurs formes : attaques par phishing, malwares, ransomwares, ou encore des attaques
  provenant de groupes de hackers bien organisés. La mise en place d'une base de données pour suivre
  et gérer ces attaques est essentielle pour une organisation afin de répondre rapidement et
  efficacement. L’objectif est de modéliser un système de suivi des cyberattaques à l'aide d'une base
  de données relationnelle. Une base simplifiée qui présente des anomalies est proposée et décrite par
  la représentation graphique suivante :

Le concepteur de la base de données a posé les règles de gestions suivantes :
R1 : Une attaque doit avoir une seule catégorie.
R2 : Pour une catégorie, plusieurs attaques peuvent être effectuées.
R3 : Une attaque doit avoir une source et un ou plusieurs systèmes affectés.
R4 : Un système peut être affecté par une ou plusieurs attaques.

1) En se référant au schéma graphique de la base de données et aux règles de gestion décrites ci-

dessous, répondre aux questions suivantes en cochant la case adéquate (X)

Question                         Réponse

La règle 1 est-elle respectée ?

La règle 2 est-elle respectée ?

La règle 3 est-elle respectée ?

La règle 4 est-elle respectée ?

2) Proposer une nouvelle représentation textuelle des tables Attaque et Catégorie afin de respecter
     les règles R1 et R2 en y apportant les modifications nécessaires :

3) Proposer une nouvelle représentation textuelle de tables Système et Attaque ainsi que celle de
     toute nouvelle table indispensable afin de respecter les règles R3 et R4 .

Exercice 2

Soit la base de données FootSenior permettant de gérer un championnat de football de la Tunisie.
Cette base est décrite par la représentation textuelle suivante :

       Stade (idStade,nom, nbPlaces)
       Entraîneur (idE, nomPrenomEn)
       Equipe (idEquipe, NomEq, idE #)
       Joueur (idJoueur, idEquipe#, nomJ,prénomJ, age)
       Match (idMatch, idStade #, dateheureMatch, idEquipe1#, idEquipe2#, score)
       But (idJoueur#, idMatch#, minute, penalty)

Voici un extrait des tables Entraineur, Equipe et Joueur

 idE   ENTRAINEUR                       EQUIPE
E1000       NomPrenomEn
E2345         AMINE ALI        idEquipe NomEq    idE
R1234       LOTFI SALEMI                        E1000
P0987                          100      ESS     E2000
E1000     ZOUHIR MOHSEN                         R1234
          MONDHER SALHI        200      EST     P0987
       SOFEIENE MIMOUNA
                               300      CSS

                               400      CA

                               JOUEUR

            idJoueur idEquipe  nomJ     prénomJ age

            10            100 Ben mahmoud Ali 22

            20            200  Mammadou Atomani -26

            30            100  Salah    Anas 29

            40            400  Kamatou  Alain 27

1) En se basant sur les contenus de ces tables, il apparait que trois contraintes d’intégrité n’ont pas
   été respectées. compléter le tableau ci-dessous en indiquant pour chaque erreur le numéro de la
   ligne, le nom du champ , le nom de la table et le nom de la contrainte non respectée.

  N° ligne Nom du champ Nom de la table Nom de la contrainte non respecté

2) Répondre par oui ou non en cochant la case adéquate (✓) d’après le schéma précédant

Question                                                             Réponse

Une équipe peut être associé à plusieurs entraineurs

Un joueur peut -il être affecté dans deux équipes.

Un joueur peut-il marquer un but dans un match auquel son équipe
ne participe pas ?

Est-il possible de savoir dans quel Stade a été marqué chaque but ?

Un joueur peut-il jouer dans plusieurs équipes

3) Soit les deux règles de gestion suivantes:
        R1 : Un entraineur entraine plusieurs équipes
        R2 : Une équipe est entrainée par plusieurs entraineurs.

Afin de respecter les règles R1 et R2 , donner la nouvelle représentation textuelle de la table
Equipe en y apportant les modifications nécessaires, ainsi que celle de toute nouvelle table
indispensable .
4) On se propose d’ajouter une nouvelle une table Ville (IdVille, NomVille) toute en respectant

   les règles suivantes :
        R3 : Une ville peut avoir plusieurs stades.
        R4 : Un stade est situé dans une seule ville.

Proposer une nouvelle représentation textuelle des tables ville et stade afin de respecter les règles
R3 et R4.
5) Soit le régle de gestion suivante :

        R5 : Un joueur peut marquer plus qu’un but dans un match.

     a) Cette règle est-elle respectée ?

b) Afin de respecter cette règle. Donner la nouvelle représentation textuelle de la table But.

Exercice 3

Soit la représentation textuelle d’une base de données représentant la gestion d'une bibliothèque
universitaire. Ce système gère les informations relatives aux étudiants, aux ouvrages disponibles,
ainsi qu'aux emprunts et aux retours de ces ouvrages.

Etudiant( NumEtd, NPEtd, DateNais, Niveau)
Auteur(NumAut, NPAut, Pays)
Livre(CodeLiv, Titre, DateEdition, NumTheme#, NumAut# )
Thème(NumTheme, Libelle )
Prêt(NumEtd#, codeLiv#, DatePret, DateRetour)

Les champs des tables sont décrits dans le tableau ci-dessous :

           Champs                                    Description
NumEtd             Numéro d’un étudiant , de type entier
NPEtd              Nom et prénom d’ un étudiant, de type chaine de caractères

DateNais           Date naissance d’un étudiant, de type date
Niveau             Niveau d’étude d’un étudiant, de type chaine de caractères
NumAut             Numéro d’un auteur, de type entier
NPAut              Nom et prénom d’un auteur, de type chaine de caractères
Pays               Pays d’un l’auteur, de type chaine de caractères
CodeLiv            Code d’un livre, de type chaine de caractères
Titre              Titre d’un livre, de type chaine de caractères
NumTheme           Numéro d’un thème, (entier strictement positif )
Libelle            Libelle d’un thème de type chaine de caractères
DatePret           Date de prêt d’un livre, de type date
DateRetour         Date de retour d’un livre , de type date

1) Compléter le tableau ci-après par les informations manquantes relatives aux colonnes (Type
   de contrainte : contrainte d’intégrité de table, contrainte d’intégrité référentielle , contrainte de
   domaine ).

                      Contrainte d’intégrité                                        Type de contrainte          Champ(s)
                                                                                        .....................  concerné(s)
Contrainte qui garantit que chaque livre est associé à un
Auteur.                                                                                                          NumAut

Contrainte qui garantit ..........................................................  Contrainte de              NumTheme
                                                                                      domaine                   ...............
Contrainte qui garantit qu’on ne peut pas attribuer le même
numéro pour deux étudiants                                                          ...................

2) Compléter le tableau ci-dessous en mettant une croix (X) dans la colonne Vrai lorsque la
   proposition citée est vérifiée, ou l dans la colonne faux dans le cas contraire .

                                    Proposition                         Vrai Faux
Un livre peut avoir plusieurs thèmes
Un étudiant peut emprunter le même livre à des dates différentes
Un livre est écrit par un seul auteur
Plusieurs étudiants peuvent emprunter le même livre

3) Le concepteur de la base de données propose la règle de gestion suivante :

                        R1 : Un livre peut être rédiger par plusieurs auteurs
Donner la nouvelle représentation textuelle des trois tables "Livre", "Auteur" et "Rediger".

4) Le concepteur de la base de données propose la règle de gestion suivantes :
            R4 : Un étudiant peut emprunter le même livre à des dates différentes

Donner la nouvelle représentation textuelle de la table "Prêt" .

5) L'administration de la bibliothèque veut permettre à un étudiant de réserver un livre. Pour cela,
   le concepteur de la base de données a décidé de créer une nouvelle table nommée
   "Réservation" contenant les champs suivants :

          Champs                                 Description
Id                Identifiant unique de la réservation, Auto-incrémenté
DateRes           Date de la réservation de type date
Statut            Statut de la réservation , de type chaine de taille maximum 10
                  caractères

Sachant que les règles de gestion ci-dessous doivent être respectées :

                         R5 : Un étudiant peut faire plusieurs réservations
                         R6: Une réservation est faite par un seul étudiant.
                         R7 : une réservation est liée un seul livre
                         R8 : un livre peut être concerné par plusieurs réservations
Donner la représentation textuelle de la nouvelle table "Réservation" et apporter les modifications
nécessaires aux tables concernées par les règles de gestion R5, R6, R7 et R8

   Exercice 4

On se propose d’informatiser la gestion des visites techniques des véhicules. Pour ce faire on définit
les règles de gestion suivantes :

   R1 : Un centre de visite technique est situé dans une seule ville.
   R2 : Une ville peut contenir plusieurs centres de visite technique.
   R3 : Un véhicule peut subir plusieurs visites techniques.
   R4 : À une date donnée, un véhicule ne peut subir qu’une seule visite technique.
   R5 : À une date donnée, une personne peut être propriétaire d’un ou de plusieurs véhicules.
   R6 : À une date donnée, un véhicule est la propriété d’une seule personne.
   Le concepteur a conçu une première version de cette base de données comme présentée ci-dessous.
Toutefois, cette version comporte des anomalies.

                                         Description des champs des tables

1) On s'intéresse aux règles de gestion R1 et R2 relatives aux tables Ville et Centre.
    a) La règle R1 est-elle respectée ? Répondre par Oui ou Non
    b) La règle R2 est-elle respectée ? Répondre par Oui ou Non
    c) Proposer une représentation textuelle pour chacune des tables Centre et Ville tout
             en respectant les règles R1 et R2.

2) Soit l’extrait suivant de la table Visite :

                         Immatricule DateVisite CodeCentre

                         M1           2024-08-02     C1

Ce même véhicule d’immatricule "M1" a été présenté au même centre "C1" pour une nouvelle

visite le "2025-08-01".

Un message d’erreur indiquant une duplication de la clé primaire "M1" est affiché

a) Quelle est la règle de gestion non respectée ?

b) Proposer une modification de la représentation textuelle de la table Visite afin de

respecter cette règle.

3) On s’intéresse aux tables Personne et Véhicule.

Sachant qu’un véhicule peut être à la propriété de plusieurs personnes à des dates différentes et que

le système devra enregistrer les différentes dates de possession d’un véhicule par les personnes

propriétaires, le concepteur crée une table intitulée Proprietaire dont on donne un exemple de

lignes à y insérer.

                         Immatricule            Cin  DatePropriete

                         L1 M1        11111111 2021-02-01

                         L2 M2        11111111 2021-02-01

                         L3 M1        22222222 2022-03-15

                         L4 M1        11111111 2022-05-14

   Question : Pour chacune des propositions du tableau ci-après, répondre à ce qui suit :
   Q1 : Est-ce que toutes les lignes, citées dans l’exemple, seront insérées dans la
   table Propriétaire ? Répondre par Oui ou Non.
   Q2 : Dans le cas où la réponse est Non, écrire le numéro de la ligne non insérée.

Exercice 5

   Une plateforme éducative offre à des apprenants la possibilité de suivre des leçons en ligne.
   Chaque leçon a une durée de deux heures et peut être diffuée soit le matin ou l’après midi

Cette plateforme est gérée par une base de données dont les règles de gestion sont les suivantes :
Ci-dessous une représentation graphique de cette base de données comportant des anomalies.
1) On s’intéresse aux relations entre les tables Apprenant, Assister et leçon.
Afin qu’une leçon soit diffusée plusieurs fois, le concepteur nous propose deux nouvelles
représentations graphiques, qui répondent aux nouvelles règles de gestion R6 et R7 définies dans
le tableau suivant :

Compléter le tableau ci-dessous en écrivant dans la colonne « Règle », le nom de la règle de
gestion (R6 ou R7) respectée par chaque représentation graphique.

  2) On s’intéresse à la relation entre les tables Matière et leçon.
  En tenant compte du changement réalisé dans la question 1 sur la table Leçon (migration du
  champ dateLec vers la table Assister), la représentation graphique des deux tables devient :

  Proposer une représentation textuelle de ces deux tables en y apportant les modifications
  nécessaires afin de respecter les règles R1 et R2
  3) On s’intéresse à la relation entre les tables Apprenant et Établissement.
  Proposer une représentation textuelle de ces deux tables tout en respectant la règle R5

Exercice 6

      Soit la représentation textuelle d’une base de données d’un magasin :
           client (codeClt, nomPrenom, adresse, chiffreAffaire)
           Article (codeArt, libelle , designation )
           commander (codeClt#, codeArt, dateCom, qt)

     Soit la description des colonnes suivante :

  Écrire les commandes SQL permettant de :

1. Créer la base de données « BdMagasin »
2. Créer la table « Client » en respectant la description détaillée donnée ci-haut .
3. Ajouter la colonne telClt (chaine de taille 8 , unique) à la table client.
4. Modifier le type de la colonne nomPrenom dans la table client en chaine de taille 50.
5. Renommer la colonne qt dans la table commander en quantite.
6. Ajouter une contrainte d’intégrité référentielle sur la colonne codeArt dans la table

    commander
7. Assurer que la colonne quantité est >0
8. Supprimer la colonne adresse dans la table client.
9. Supposant que la contrainte de domaine sur la colonne chiffreAffaire est nommée c1,

    désactiver cette contrainte .

Exercice 7

Une société immobilière se propose d’implémenter une base de données permettant la gestion de
location de ses appartements à travers ses différentes agences réparties sur tout le territoire du
pays. Cette base de données est composée de cinq tables décrites ci-dessous :

CLIENT(NumCIN, NomClient , GenreClient, AdrClient, Tel)

AGENCE(IdAgence, NomAgence, AdrAgence, TelAgence)

IMMEUBLE(CodeImmeuble, NomImmeuble, AdrImmeuble, IdAgence#)

APPARTEMENT(CodeImmeuble#, NumAppart, NumEtage)

LOUER(NumCIN#, CodeImmeuble#, NumAppart#, DateLoc, LoyerMensuel)

1) Ecrire la requête SQL permettant de créer la table Appartement décrite dans le tableau ci-après :

                                 Appartement

            Nom colonne          Type              Contrainte

CodeImmeuble             Chaîne de 3 caractères Valeur par défaut "AAA"

NumAppart                Entier de 3 chiffres

NumEtage                 Entier                >0

2) Après la création de cette base de données, le concepteur a remarqué qu’il a oublié quelques
     contraintes.

       a) Ecrire la requête SQL permettant de s’assurer que la colonne “GenreClient“ de la table client
          ne peut prendre que la valeur H ou F.

       b) Ecrire la requête SQL permettant de s’assurer que la colonne “LoyerMensuel“ de la table
          Louer est strictement positif.

   c) Ecrire la requête SQL permettant de supprimer la colonne AdrClient
   d) Ecrire la requête SQL permettant de renommer la colonne Tel en TelClient et de changer son

       type en chaine de 12 caractères
   e) Ecrire la requête SQL permettant de rendre la colonne NumEtage obligatoire

   f) La table Client manque sa clé primaire. Ecrire la requête SQL permettant d’ajouter cette clé.
   g) Ecrier les requêtes SQL permettant d’ajouter la contrainte d’intégrité référentielle reliant la

       table Client à la table Louer
  h) Ecrire la requête SQL permettant de désactiver la clé primaire de la table client .

Exercice 8

 Afin de gérer l’affectation des thèmes de formation aux formateurs, un centre de formation utilise
 la base de données simplifiée intitulée "Formation" décrite par le schéma textuel suivant :

            Formateur (CIN, NomPrénom, Tel, Diplôme)
            Theme (CodeTheme, Titre, Niveau, NBRSeance, PrSeance)
            Affectation (CIN#, CodeTheme#, DateDébut, NumSalle)

                                              Description des champs de tables

      1- Ecrire la requête SQL permettant de créer la table affectation
      2- L’administrateur de la base à oublier d’ajouter la contrainte obligatoire au champ

           NomPrenom de la table Formateur . Ecrire la commande SQL pour ajouter cette
           contrainte
      3- Le champ Niveau de la table thème doit prendre seulement une valeur parmi les suivantes
           (1, 2, 3). Ecrire la commande SQL pour ajouter cette contrainte
      4- Ajouter un champ nommé NumAff de type entier à la table Affectation . Ecrire la
           commande SQL pour ajouter cette colonne
       5- Modifier le nom du champ PrSeance par PrixSéance de la table Thème et son type
  devient decimal(5,3)
      6- Ecrier les requêtes SQL permettant d’ajouter la contrainte d’intégrité référentielle reliant la
           table Theme à la table Affectation
       7- Supprimer la relation entre la table Theme et la table Affectation

Exercice 9

  La base de données décrite ci-dessous, modélise un système de gestion des réservations et des
  commandes pour un restaurant. Elle stocke les informations sur les clients, les tables disponibles,
  les plats proposés ainsi que les réservations et les détails des commandes. Ces données permettent
  au restaurant de gérer efficacement ses opérations et d'offrir un service de qualité à ses clients.

  On vous donne les commandes SQL qui permettent de créer les différentes tables :

   CREATE TABLE Client (
      id_client INT AUTO_INCREMENT PRIMARY KEY,
      nom VARCHAR(50),
      prenom VARCHAR(50),
      email VARCHAR(100),
      telephone VARCHAR(20) );

   CREATE TABLE TableResto (
    id_table INT PRIMARY KEY,
    capacite INT,
    disponible char(1) check disponible='R' OR disponible='D' );
   CREATE TABLE Plat (

      id_plat INT PRIMARY KEY,
      nom_plat VARCHAR(100) UNIQUE,
      description VARCHAR(100),
      prix DECIMAL(10, 2) );

CREATE TABLE Reservation (
   id_reservation INT AUTO_INCREMENT PRIMARY KEY,
   id_client INT,
   id_table INT,
   date_reservation DATE,
   heure_reservation TIME,
   commentaire varchar(50),
   CONSTRAINT fk_RC FOREIGN KEY (id_client) REFERENCES Client(id_client),
   CONSTRAINT fk_RT FOREIGN KEY (id_table) REFERENCES TableResto(id_table) );

CREATE TABLE Commande (
   id_commande INT PRIMARY KEY,
   id_reservation INT,
   statut VARCHAR(20),
   CONSTRAINT fk_CR FOREIGN KEY (id_reservation) REFERENCES Reservation );

CREATE TABLE DetailCommande (
   id_detail_commande INT PRIMARY KEY,
   id_commande INT,
   id_plat INT,
   quantite INT,
   CONSTRAINT fk_DC FOREIGN KEY (id_commande) REFERENCES Commande,
   CONSTRAINT fk_DP FOREIGN KEY (id_plat) REFERENCES Plat(id_plat) );
        Les champs des tables de la base de données sont décrits dans le tableau suivant:

         Champ                                         Description
id_client           Identifiant unique du client
nom                 Nom du client
prenom              Prénom du client
email               Adresse e-mail du client
telephone           Numéro de téléphone du client
id_table            Identifiant unique de la table
capacite            Capacité de la table (nombre de personnes qu'elle peut accueillir)
disponible          Indique si la table est disponible('D') ou non disponible('R')
id_plat             Identifiant unique du plat
nom_plat            Nom du plat
description         Description du plat
prix                Prix du plat
id_reservation      Identifiant unique de la réservation
date_reservation    Date de la réservation
heure_reservation   Heure de la réservation
commentaire         Commentaire facultatif sur la réservation
id_commande         Identifiant unique de la commande
statut              Statut de la commande ('confirme', 'en cours' ou 'annulée')
id_detail_commande  Identifiant unique du détail de la commande

Ecrire les commande SQL permettant de :
1) Ajouter la contrainte UNIQUE à la colonne "telephone" pour assurer l'unicité des numéros

     de téléphone dans la table "Client".
2) Ajouter une contrainte à la colonne "statut" de la table "commande" afin de se limiter aux

     valeurs "confirmée", "en cours" et "annulée".
3) définir la valeur 4 comme valeur par défaut de la colonne capacite.
4) Supprimer la colonne email
5) On se propose de supprimer la table commande :

         a- Donner la commande SQL qui permet de réaliser cette tâche
         b- Peut-on exécuter cette commande ? Justifier votre réponse
```
