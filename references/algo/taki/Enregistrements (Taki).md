# Taki Academy — Algo — Le vecteur d'enregistrements

> Texte extrait automatiquement des PDF Taki (usage personnel). Mise en page approximative : les formules et figures exactes sont dans le PDF.

> 3 PDF scannés ou manuscrits ne sont pas transcrits (à transcrire si besoin) :

> - Cours\enregistrement_déclaration algorithmique.pdf
> - Cours\enregistrement_implementation python.pdf
> - Cours\vecteur d'enregistrements_déclaration algorithmique.pdf

---

## [Cours] enregistrement_définition

```text
L’enregistrement

Définition :

Est un type de données défini par l’utilisateur qui permet le regroupement d’un ensemble de champs décrivant un objet de monde réel.

Exemple d’enregistrement :

   Champ                                          ELEVE            Type
   Id                                 Signification      Entier
   N                        Identifiant                  Chaine
   P                        Nom                          Chaine
   G                        Prénom                       Caractère
   Mg                       Genre                        Réel
   Tel                      Moyenne Générale             Entier
                            Numéro de téléphone

*
```

## [Cours] enregistrement_manipultaion

```text
L’enregistrement                             variable["champ"] = expression
                                             variable["champ"]=type(input(" … "))
Manipulation d’un enregistrement :           print("…" , variable ["champ"])

   Affectation variable.champ  expression
      Lecture Lire(variable.champ)
     Ecriture Ecrire("… " , variable.champ)
```

## [Cours] vecteur d'enregistrements_définition

```text
Vecteur d’enregistrements

Définition :

Est un tableau contenant un ensemble fini d’éléments chaque élément est de type enregistrement.

Exemple d’enregistrement :

Champ                          ELEVE               Type
Id                Signification          Entier
N      Identifiant                       Chaine
P      Nom                               Chaine
G      Prénom                            Caractère
Mg     Genre                             Réel
Tel    Moyenne Générale                  Entier
       Numéro de téléphone

Exemple de vecteurs d’enregistrements :  Le 2ème élève : T[1]  Le prénom du 3ème élève T[2].P

T
```

## [Magazines] Enregistrements énoncé

```text
Algo & Prog

3ème Sciences de l’informatique

       Série : Les enregistrements
                 TakiAcademy

Partie 1 — Rappel de cours

1. Notion d'enregistrement

Un enregistrement (ou structure) est une structure de données qui permet de regrouper,
sous un même nom, plusieurs informations de types éventuellement différents (entier, réel,
caractère, chaîne…) décrivant un même objet du monde réel.

À retenir : un tableau regroupe des données de même type, tandis qu'un enregistrement
regroupe des données de types hétérogènes.

Déclaration générale

                Algorithme                                         Python

                       TDNT               Var = dict(
                       Type                     champ1 = valeur_initiale,
Nom_Type = Enregistrement                       champ2 = valeur_initiale,
                    champ1 : Type_champ1        ...
                    champ2 : Type_champ2
                    ...                   )
                   Fin

           Objet  TDO
           Var    Type/Nature
                  Nom_Type

Exemple :

Règles à retenir

   • Deux champs d'un même enregistrement ne peuvent jamais porter le même nom.
   • Un champ peut être de n'importe quel type, y compris un autre type enregistrement

       déjà défini (on parle alors d'enregistrement imbriqué).
   • Un champ ne peut pas être du type de l'enregistrement dans lequel il se trouve (pas de

       récursivité directe).

L'affectation directe d'un enregistrement à un autre n'est possible que si les deux variables
ont exactement le même type / la même structure. Elle se fait alors champ par champ.

2. Manipulation des champs d'un enregistrement

Soit Var une variable de type enregistrement, et champ l'un de ses champs.

            Opération             Algorithme                Python
Affectation
                       Var.champ ← valeur     Var["champ"] = valeur

Lecture                Lire (Var.champ)       Var["champ"] = input()

Affichage              Ecrire (Var.champ)     print (Var["champ"])

3. Les enregistrements imbriqués

Un champ d'un enregistrement peut lui-même être un enregistrement déjà défini : on parle
d'enregistrement imbriqué. Pour accéder à un sous-champ, on enchaîne les accès.

Exemple

           Algorithme                                              Python

                      TDNT                P = dict (
                      Type                      Age = 0,
Date = Enregistrement                           CIN = "",
               jour : octet                     Date_entree = dict (
               mois : chaine                           jour = 0, mois = "", annee = 0
               annee : entier                   )
            Fin
Patient = Enregistrement                  )
                    Age : entier
                     CIN : chaine   Date
                    Date_entree :
                 Fin

           Objet       TDO
           P           Type/Nature
                       Patient

Partie 2 — Exercices

Exercice 1  5 min

Dans le cadre de suivi de ses patients COVID, le ministère de la santé désire informatiser

les données relatives à chaque patient dans une fiche identique à la suivante :

• codeP : chaine de caractères  • Genre : caractère

• Nom_Prenom : chaine           • Date_entree : chaine

• Num_chambre : entier          • Maladie_chronique : caractère

• Temperature : réel            • Age : entier

1) Quelle structure va-t-on utiliser pour regrouper ces données ?
2) Donner la déclaration de cette structure en algorithme et en python.

  Exercice 2 10 min

On souhaite décrire un livre d'une bibliothèque à l'aide des informations suivantes :
        • titre : chaîne de caractères
        • auteur : chaîne de caractères
        • nb_pages : entier
        • prix : réel
        • disponible : caractère ('O' pour Oui, 'N' pour Non)

1. Proposer la déclaration du type Livre en algorithme, puis l'équivalent en Python.
2. Déclarer une variable L de type Livre.
3. Remplir les champs de L par des valeurs de votre choix.
4. Écrire les instructions permettant d'afficher uniquement le titre et le prix de L.

Exercice 3 15 min

Une société de développement web se propose d’informatiser la gestion de ses projets,
chaque projet est caractérisé par :

   • Date_Création : composée de 3 champs numériques :
              o Jour : entier entre 1 et 31
              o Mois : entier entre 1 et 12
              o Année : entier formé de 4 chiffres

   • Domaine : chaine de caractères de 15 caractères au maximum
   • Nb_employ : entier
   • Chef_projet : composée de 2 champs :

              o Nom : chaine de caractères
              o Num_tél : chaine de 8 chiffres

1) Proposer la déclaration du type projet en algorithme.
2) Déclarer deux variables P1 et P2 de type Projet
3) Ecrire les instructions permettant la saisie du projet P1
4) Pour que les valeurs des champs de P2 soient exactement les mêmes valeurs des

champs de P1, lesquelles de ces propositions sont correctes ? Mettre une croix au-dessous
de la proposition correcte.

P2  P1  P2.Date_Création  P1.Date_Création   P2.jour  P1.jour
         P2.Domaine  P1.Domaine               P2.Mois  P1.Mois
         P2.Nb_employ  P1.Nb_employ           P2.Année  P1.Année
         P2.Chef_projet  P1.Chef_projet       P2.Domaine  P1.Domaine
                                               P2.Nb_employ  P1.Nb_employ
                                               P2.Chef_projet  P1.Chef_projet

                                                                                                

Exercice 4 10 min

Soit le tableau de déclarations des nouveaux types suivants :

                     TDNT                      Objet           TDO

                      Type                     E1, E2          Type/Nature
                                                 D
Departement = Enregistrement                                      Employé
                                Code : entier                  Departement

                             Nom : chaine

                     Fin
Employé = Enregistrement

                     Matricule : entier
                     Nom : chaine
                     Prenom : chaine

                     Salaire : entier

                     Dep : Departement
              Fin

Compléter le tableau suivant :  Valide /       Justification si invalide
                                invalide
            Instructions

 Lire (E2.Departement.Nom)
 E1  D
 Ecrire (E1.Nom)
 E1.Dep.Code  3100
 E1.Dep.Code  E2.Dep.Code
 Ecrire (E1.Dep)
 Lire (D.Salaire)

  Exercice 5 10 min

Dans un repère orthonormé, un point est un enregistrement défini par une abscisse
X et une ordonnée Y

    1) Déclarer l’enregistrement point.
    2) Développer un module qui calcule la distance entre un point P (x, y) et le point

         d’origine O (0,0).

    NB : La distance entre un point P (x, y) et le point d’origine O (0,0) = √𝒙𝟐 + 𝒚𝟐

Exercice 6 10 min

Pour chaque question, cocher la case correspondante à la bonne réponse.

1) Un enregistrement peut contenir des champs de types :

 Identiques seulement                                 entier uniquement

 Hétérogènes                                          réel ou chaîne uniquement

2) En algorithme, pour accéder au champ 'age' d'une variable P de type Personne :

 Personne.age                                         P.age

 age (P)                                              P[age]

3) En Python, pour affecter 42 au champ 'age' de P :

 P.age = 42                                            P['age'] = 42
                                                         age (P) = 42
 P('age') = 42                                       

4) Un enregistrement imbriqué est un enregistrement dont :

    l'un des champs est un autre enregistrement
    tous les champs sont de type entier
    le nom contient le mot 'Fin'
    la taille est variable

5) Soit E un enregistrement Etudiant avec un champ Adresse de type enregistrement, lui-
même avec un champ ville. L'accès correct est :

 E.ville                                              E.Adresse.ville

 E.Adresse(ville)                                     Adresse.E.ville

6) En Python, si E['adresse'] est un dict, l'accès à la ville s'écrit :

 E['adresse.ville']                                   E.Adresse.ville

 E['adresse']['ville']                                E[adresse][ville]

7) Lequel de ces types ne peut pas être le type d'un champ d'enregistrement ?

   Entier
   Booléen
   Un autre enregistrement déjà défini
   Le type de l’enregistrement lui-même
```

## [Magazines] Enregistrements2 énoncé

```text
Algo & Prog

3ème Sciences de l’informatique

  Série : Les tableaux d’enregistrements

                 TakiAcademy

Partie 1 — Rappel de cours

1. Le tableau d'enregistrements

Un tableau d'enregistrements est une structure de données permettant de regrouper
plusieurs enregistrements de même type, repérés chacun par un indice.

Déclaration générale

Algorithme                          Python

                   TDNT             T = array([dict()] * taille)
                    Type            for i in range(taille):
Type_enreg = Enregistrement
    champ1 : Type_champ1              T[i] = dict(
    champ2 : Type_champ2                       champ1 = ...,
    ...                                        champ2 = ...,
   Fin                                          ...
Tab = tableau de taille Type_enreg
                                      )

Objet  TDO
T      Type/Nature
       Tab

Accès à un élément du tableau                  Python : T[i]['champ'] = valeur
Algorithme : T[i].champ ← valeur
                                                             Python
Remplissage et affichage (boucle)   for i in range(n):

                        Algorithme    T[i]['champ1'] = input()
 Pour i de 0 à n-1 faire              T[i]['champ2'] = input()
                                      ...
    Lire (T[i].champ1)
    Lire (T[i].champ2)
    ...
 Fin pour

2. Recherche et tri dans un tableau d'enregistrements

La recherche et le tri sont les mêmes algorithmes que ceux utilisés sur un tableau simple :
la seule différence est que la comparaison ne porte plus sur T[i] directement, mais sur un
champ précis T[i].champ.

Recherche séquentielle (selon un champ)

Principe : on parcourt le tableau du début jusqu'à trouver l'élément recherché (ou jusqu'à
la fin du tableau).

                      Algorithme                                         Python
Fonction Recherche (T : tab, n : entier,
                                                def Recherche (T, n, val):
             val : Type_champ) : booléen          i = 0
Début                                             trouve = False
                                                  while i < n and not trouve:
  i ← 0                                              if T[i]['champ'] == val:
                                                        trouve = True
  Trouve ← Faux                                      i += 1
  Tant que (i < n) et (non Trouve) faire          return trouve

     Si T[i].champ = val alors
        Trouve ← Vrai

     Fin si
     i ← i + 1
  Fin tant que
  Retourner Trouve
Fin

Tri par sélection (selon un champ, ordre croissant)

Principe : à chaque passage i, on recherche le plus petit élément parmi T[i..n-1] selon le
champ choisi, puis on l'échange avec T[i].

                      Algorithme                                         Python

Procédure Tri (@T : tab, n : entier)            def Tri (T, n):
Début                                             for i in range (n - 1):
                                                       imin = i
  Pour i de 0 à n-2 faire                              for j in range (i + 1, n):
       imin ← i                                            if T[j]['champ'] < T[imin]['champ']:
       Pour j de i+1 à n-1 faire                               imin = j
           Si T[j].champ < T[imin].champ alors
               imin ← j                                if i != imin :
           Fin si                                         Aux = T[i]
       Fin pour                                           T[i] = T[imin]
       Si i ≠ imin alors                                  T[imin] = Aux
           Aux ← T[i]

           T[i] ← T[imin]

           T[imin] ← Aux
       Fin si
  Fin pour
Fin

Remarque : comme T[i] est un enregistrement complet, l'échange T[i] ↔ T[imin]
se fait en une seule affectation (tous les champs sont copiés d'un coup),
contrairement à la lecture/l'affichage qui se font toujours champ par champ.

Partie 2 — Exercices

Exercice 1  30 min

On souhaite décrire un livre d'une bibliothèque à l'aide des informations suivantes :
        • titre : chaîne de caractères
        • auteur : chaîne de caractères
        • nb_pages : entier
        • prix : réel
        • disponible : caractère ('O' pour Oui, 'N' pour Non)

1. Déclarer un tableau Bib pouvant contenir au maximum 50 livres.
2. Écrire un algorithme et le programme Python correspondant qui

         a. remplit ce tableau avec n livres, n étant saisi au clavier (5 ≤ n ≤ 50).
         b. affiche les titres des livres disponibles (disponible = 'O').

  Exercice 2 30 min

En utilisant le tableau Bib (rempli de n livres) de l'exercice précédent, écrire :
   1. une fonction Prix_moyen qui calcule et retourne le prix moyen de tous les livres du
       tableau ;
   2. une procédure Livre_plus_cher qui affiche les titres des livres les plus chers du
       tableau ;
   3. une fonction Nb_disponibles qui retourne le nombre de livres disponibles dans le
       tableau.
   4. une procédure Tri_croissant_prix qui trie le tableau Bib par ordre croissant du
       champ prix.
   5. une fonction Existe_titre qui reçoit Bib, n et un titre, et retourne Vrai si un livre
       portant ce titre existe, Faux sinon.
   6. Modifier cette fonction (Indice_titre) afin qu'elle retourne directement l'indice du
       livre trouvé, ou -1 si aucun livre ne porte ce titre.

  Exercice 3 30 min

La bibliothèque souhaite désormais conserver la date d'achat de chaque livre, composée
d'un jour, d'un mois et d'une année.

   1. Proposer un type Date (jour : entier, mois : entier, annee : entier), puis modifier le
       type Livre afin d'y intégrer un champ date_achat de type Date.

   2. Écrire un algorithme et un programme Python qui remplit le tableau avec n livres,
       avec un contrôle de saisie sur le jour (1 ≤ jour ≤ 31) ensuite afficher la liste des titres
       des livres achetés après une date donnée (la date est saisie au clavier).

                                                                        

  Exercice 4 30 min

On souhaite gérer les notes des élèves d'une classe à l'aide d'un tableau T pouvant
contenir au maximum 40 enregistrements de type Eleve, formé des champs suivants :

   • Num_insc : chaîne de 6 caractères (numéro d'inscription)
   • Nom_Prenom : chaîne de caractères
   • Section : caractère ('S' : Sciences, 'E' : Économie, 'L' : Lettres)
   • Notes : enregistrement imbriqué formé des champs devoir_controle (réel),

       devoir_synthese (réel) et moyenne (réel)
La moyenne de chaque élève doit être calculée automatiquement avec la formule :
moyenne = (devoir_controle + 2 × devoir_synthese) / 3.
Travail demandé :

   1. Donner la déclaration algorithmique des types nécessaires (Notes, Eleve, et le type
       tableau).

   2. Écrire un module Saisir qui demande un entier n valide (10 ≤ n ≤ 40), avec contrôle
       de saisie.

   3. Écrire une procédure Remplir qui remplit le tableau T de n élèves, en calculant la
       moyenne de chaque élève au moment de la saisie.

   4. Écrire une procédure Afficher_admis qui affiche le numéro d'inscription et le
       nom/prénom des élèves ayant une moyenne ≥ 10.

   5. Écrire une fonction Rechercher qui reçoit T, n et un numéro d'inscription en
       paramètres, et qui retourne Vrai si un élève possédant ce numéro existe dans T, Faux
       sinon.

   6. Écrire une procédure Trier_par_moyenne qui trie le tableau T par ordre décroissant
       du champ moyenne, afin d'établir un classement.

   7. Écrire une procédure Afficher_classement qui affiche, pour chaque élève du tableau
       trié, son rang, son nom/prénom et sa moyenne.
```

## [Magazines] Enregistrements3 énoncé

```text
Algo & Prog

3ème Sciences de l’informatique

      Série : Manipulation des tableaux
                d’enregistrements

                 TakiAcademy

Partie 1 — Rappel de cours

1. Qu’est-ce qu’un vecteur d'enregistrement ?

Un vecteur d’enregistrement est une structure de données qui contient un ensemble fini
d’éléments chacun d’eux est un enregistrement. Autrement dit un vecteur d’enregistrement
est un tableau dont chaque case est un objet de type enregistrement.
Exemple :
Soit l’enregistrement eleve suivant formé de 4 champs suivants :

                                            Code
                                      Nom_prénom

                                           Genre
                                         Moyenne

Le tableau T suivant est un vecteur formé par 4 enregistrements eleve.
C’est le code de l’élève qui se trouve dans la case d’indice 2 du tableau T : T[2].code

           Code        Code           Code                                    Code
                       Nom_prénom     Nom_prénom                              Nom_prénom
T Nom_prénom           Genre          Genre                                   Genre
                       Moyenne        Moyenne                                 Moyenne
           Genre
           Moyenne

                    0              1              2                                       3

Attention :

Pour afficher la moyenne de l’élève qui se trouve dans la case d’indice 1, on peut écrire :
Ecrire ("La moyenne du deuxième élève est", T[1].Moyenne)

Pour affecter le code 1005 à l’élève de la case d’indice 0, on peut écrire :
T[0].code  1005

Pour saisir le nom "Ali Ben Saleh" à l’élève de la dernière case, on peut écrire :
Lire (T[3].Nom_Prénom)

2. Manipulation en python :

Soit l’enregistrement eleve suivant :
                                                          TDNT
                                                          Type

                                       eleve = Enregistrement
                                                       code : entier
                                                       nom, prenom : chaine
                                                       genre : caractère
                                                       moy_gen : réel

                                                  Fin

   a) Enregistrement :

Le résultat affiché par le code :

   b) Les tableaux d’enregistrements :

Exécution du code et le résultat affiché :

Partie 2 — Exercices

Exercice 1  10 min

Soit la fiche patient suivante constitué des 5 champs suivants :

On désire remplir un tableau T par les informations de 20 patients, pour cela on vous
demande de :

    1. déclarer en algorithme le tableau T.
    2. développer un module remplir (T, n) qui remplit le tableau T par n patients.

  Exercice 2 30 min

Soit l’enregistrement Etudiant suivant :

                       Non vide
                       Non vide

         Compris entre 0 et 20

On désire faire un programme qui permet de remplir un tableau T par N Etudiants (avec
3≤N≤39) puis de calculer et afficher le nombre des admis, des redoublants ainsi que la
moyenne générale de la classe.
NB : un étudiant est considéré comme admis s’il a une moyenne générale ≥ 10 sinon il
est considéré comme redoublant.
Travail demandé :

    1) Développer l’algorithme du programme principal relatif à ce programme en le
         décomposant en modules.

    2) Développer les algorithmes des modules envisagés.
    3) Implémenter votre solution en python

Exercice 3 30 min

Un tournoi de football regroupe au maximum 16 équipes. Chaque équipe est décrite par un
enregistrement Equipe formé des champs suivants :

   • nom : chaîne de caractères alphabétique qui peut contenir un espace
   • Bilan : enregistrement formé des champs victoires (entier), nuls (entier) et defaites

       (entier)
   • points : entier, calculé par la formule points = victoires × 3 + nuls × 1
Travail demandé :
   1. Donner la déclaration algorithmique des types nécessaires (Bilan, Equipe, et le type

       tableau, pour au maximum 16 équipes).
   2. Écrire une procédure Remplir qui saisit n équipes (2 ≤ n ≤ 16) et calcule

       automatiquement le champ points de chaque équipe au moment de la saisie.
   3. Écrire une procédure Classer qui trie le tableau par ordre décroissant du champ

       points, afin d'établir le classement du tournoi.
   4. Écrire une fonction Chercher_equipe qui reçoit le tableau trié, n et un nom d'équipe,

       et retourne le rang de cette équipe dans le classement, ou 0 si elle n'existe pas dans
       le tableau.

       NB : On suppose que deux équipes ne peuvent pas avoir le même rang.

Exercice 4 30 min  

Une pharmacie souhaite gérer les médicaments de son stock. Chaque médicament est
décrit par les informations suivantes :

    • Code : chaîne de 4 caractères (code du médicament)
    • Nom : chaîne de caractères (nom commercial)
    • Prix : réel (prix unitaire en DT)
    • Quantite : entier (nombre d'unités en stock)
    • Ordonnance : caractère ('O' si médicament sur ordonnance, 'N' sinon)
Le stock peut contenir au maximum 30 médicaments. Le nombre réel de médicaments n
est saisi au clavier et vérifié (1 ≤ n ≤ 30).

Travail demandé :

   1. Donner la déclaration algorithmique du type Medicament et du type tableau
       Tab_Med permettant de stocker au maximum 30 médicaments.

   2. Écrire un module Saisir qui saisit un entier n (1 ≤ n ≤ 30).
   3. Écrire une procédure Remplir qui remplit le tableau Stock avec n médicaments saisis

       au clavier.

4. Écrire une procédure Afficher_tout qui affiche tous les médicaments du stock, sous
   la forme : code — nom — prix — quantite.

5. Écrire une procédure Afficher_rupture qui parcourt le tableau et affiche le code et le
   nom de chaque médicament dont la quantite est égale à 0 (médicament en rupture
   de stock). Si aucun médicament n'est en rupture, afficher "Aucune rupture de
   stock".

6. Écrire une fonction Valeur_stock qui calcule et retourne la valeur totale du stock,
   définie par la formule : valeur = somme de (prix × quantite) pour chaque
   médicament.

7. Écrire une procédure Medicament_moins_cher qui parcourt le tableau et affiche le
   nom et le prix du médicament le moins cher (sans ordonnance uniquement, c.-à-d.
   ordonnance = 'N').
```
