# Taki Academy — STI — Annexe HTML, CSS, JS, SQL

> Texte extrait automatiquement des PDF Taki (usage personnel). Mise en page approximative : les formules et figures exactes sont dans le PDF.

---

## [Magazines] Annexe - css

```text
STI

Classe : 4 ème Sciences De L’informatique
Résumé : CSS3

                         TakiAcademy

        Annexe CSS3

Sélecteurs

*              Sélectionne tous les éléments.

𝐞𝐥𝐞𝐦𝐞𝐧𝐭𝟏       Sélectionne tous les éléments de type element.

#id            Cible un élément en fonction de la valeur de son attribut id.

.class         Cible les éléments en fonction de la valeur de leur
Element.class  attributs class.
A :link        Cible tous les éléments de type element en fonction de
               la valeur de leur attributs class.
               Cible tous les liens non visités.

A :visited     Cible tous liens visités.

A :hover       Cible l’élément au moment où l’utilisateur le survole avec le
A :active      pointeur de la souris.
               Cible tous les liens activés.

𝟏Il est possible de cibler plusieurs element de différents types en les séparant par des virgules «,».

Propriétés des images

filter        Définit des filtres sur un élément (blur(); grayscale(); invert()).

Propriétés des tableaux

table-layout   Définit la façon de disposer les cellules, lignes et colonnes

               d'un tableau.

border-collapse Définit si les bordures des cellules sont fusionnées ou

               séparées (separate; collapse).

Propriétés de mise en forme du texte

font-family    Spécifie les noms de polices possibles par ordre de

               préférence.

font-weight    Spécifie la manière dont les caractères d'un texte

               doivent être affichés (bold; bolder; lighter).

font-style     Spécifie le style d'un texte (italic).

font-size      Spécifie la taille d'une police.

font           Super-propriété de font. Combine font-family, fontweight,

               font-style, font-size.

text-align     Spécifie l'alignement horizontal d'un texte (left; center; right;

               justify).

text-shadow    Définit une ombre au texte.

text-transform Spécifie la façon de transformer les caractères d'un

               texte en majuscules ou en minuscules (uppercase;

               lowercase; capitalize).

color          Spécifie la couleur du texte.

Propriétés des listes

list-style-type  Définit le type de marqueur d'éléments de liste

                 (circle; square; upper-roman; lower-alpha).

list-style-position Spécifie la position des marqueurs d'éléments d'une liste à

                 puces (outside; inside).

list-style-image Spécifie une image comme marqueur d'éléments de liste.

list-style       Super-propriété de liste. Combine list-style-type,

                 list-style-position, list-style-image.

Propriétés de couleur et de fond

background-color Définit la couleur d'arrière-plan d'un élément.

background-image Définit une image d'arrière-plan pour un élément.

background-repeat Définit la façon dont une image d'arrière-plan est répétée

                       (repeat; repeat-x; repeat-y).

background-size Spécifie la taille d'une image d'arrière-plan.

background             Super-propriété d'arrière-plan. Combine
                       background-color, background-image,
                       background-repeat
                       background-size.

Propriétés des boîtes

width            Définit la largeur d'un élément.

height           Définit la hauteur d'un élément.

position         Spécifie le type de la méthode de positionnement utilisée pour un
                 élément (absolute; fixed; relative; static; sticky).

padding          Propriété abrégée qui définit la marge intérieure d'un élément des
                 4 cotés.

margin           Définit les marges d'un élément.

box-shadow Ajoute des ombres à la boîte d'un élément.

display          Spécifie le comportement d'affichage d'un élément (inline;
                 block; inline-block).

top              Spécifie la position verticale, par rapport au haut, d'un élément

                 positionné.

bottom           Spécifie la position verticale, par rapport au bas, d'un élément
                 positionné.

left             Spécifie la position horizontale, par rapport à la gauche, d'un

                 élément positionné.

right            Spécifie la position horizontale, par rapport à la droite, d'un
                 élément positionné.

overflow         Spécifie le comportement du contenu lorsque il déborde de la
                 boîte d'un élément (visible; hidden; clip; scroll; auto).

opacity          Définit le niveau de transparence.

Propriétés des bordures
border-color Définit la couleur des bordures d'un élément.
border-style Définit le style des bordures d'un élément.
border-radius Définit le rayon des coins arrondis d'un élément.

border-width    Définit la largeur des bordures d'un élément (medium; thin;
                thick; valeur en px).

Transformation

transform       Applique un effet de transformation 2D ou 3D

                à un élément (rotate(), skew(), scale(),

                translate()).

Transition                     Spécifie le délai nécessaire avant que la transition
transition-delay               commence.
                               Se déclenche lors d'un clic sur l'élément.
transition-duration
transition-property            Se déclenche au moment où l'élément obtient le
                               focus.
transition                     Se déclenche dès que la valeur d'un élément a
                               changé.
```

## [Magazines] Annexe - js

```text
STI

Classe : 4 ème Sciences De L’informatique

Résumé : javascript

                         TakiAcademy

         Annexe JavaScript

Opérateurs logiques                           Opérateurs de comparaison

&&            ET                              ==               égal à

                                              !=               différent de

||            OU                              >                supérieur à

!             NON                             >=               supérieur ou égal à

                                              <                inférieur à

                                              <=               inférieur ou égal à

Méthodes pour afficher une sortie

alert()              Affiche un message dans

                     une boîte de dialogue.   Opérateurs arithmétiques

document.write() Affiche directement dans     +                addition

                     le document HTML.        -                soustraction

Pour afficher un contenu dynamiquement,       *                multiplication

on peut utiliser la propriété innerHTML

d'un élément HTML                             /                division

                                              %                modulo

Méthode pour saisir une entrée     Affiche une boite de dialogue avec une zone de
prompt()                           saisie

Fonctions JS

isNaN(a)                           Retourne vrai si l'argument a n'est pas un nombre,

                                   sinon elle retourne faux.

Number(ch)                         Convertit une chaine ch en un nombre."

parseFloat(ch)                     Convertit une chaîne ch en réel.

parselnt(ch,b)                     Convertit une chaine ch en entier exprimé dans la

                                   base b.

String(a)                          Convertit la valeur a en chaine.

Si la conversion n'est pas possible, la fonction retourne NaN

Méthodes de l'objet Math (Math.)   Retourne la valeur absolue.
abs()                              Retourne la racine carrée.
sqrt()                             Retourne l'entier le plus proche.
round()                            Retourne la troncature entière d'un nombre en
trunc()                            retirant sa partie décimale.
                                   Retourne un réel aléatoire dans [0,1[
random()

Les chaines de caractères      Propriété qui retourne la longueur de ch.
ch. length                     Retourne le caractère d'indice p.
ch.charAt (p)                  Retourne la position de la 1e occurrence de ch1
chindexOf (ch1, p)             dans ch, effectuant la recherche à partir de la
                               position p (sinon -1).
chlastindexOf(ch1,p)           Retourne la position de la dernière occurence de
                               ch1 dans ch à partir de la la position p.
ch.substr(p,l)                 Retourne une sous-chaine commençant à la
                               position p et de longueur I.
ch.replace(ch1,ch2)            Remplace, dans ch, toutes les occurrences de ch1
                               par ch2.
ch.toLowerCase()               Convertit tous les caractères de ch en minuscule.
ch. toUpperCase()              Convertit tous les caractères de ch en majuscule.
ch.trim()                      Supprime tous les espaces existant au début et à la
                               fin de ch.
String.fromCharCode(num1,...,  Retourne une chaine formée par la concaténation
numN)                          des résultats de conversion des codes* passés en
                               paramètres.
ch.charCodeAt(p)               Retourne le code du caractère à la position p.
ch est un objet String.
*code UTF-16.

L'objet Date

Date()*                        Crée un nouvel objet Date.

d.getDate()                    Retourne le jour du mois (entre 1 et 31).

d.getMonthO                    Retourne le numéro du mois.

d.getFullYear()                Retourne la valeur de l'année sur 4 chiffres.

d.setDate()                    Modifie le numéro du jour du mois.

d.setMonth()                   Modifie le numéro du mois.

d.setFullYear()                Modifie la valeur de l'année.

d.toString()                   Retourne une chaîne de caractères représentant la

                               date d.

*Pour obtenir un objet Date et non pas une chaîne de caractères, il faut utiliser l'opérateur

new.

d est un objet Date.
```

## [Magazines] Annexe - sql

```text
STI

Classe : 4 ème Sciences De L’informatique
Résumé : SQL

                         TakiAcademy

         Annexe SQL

Type de données

INT          Entier

DECIMAL      Réel

CHAR         Chaîne de caractères de longueur fixe.

VARCHAR      Chaîne de caractères de longueur variable dont la longueur
TEXT         maximale fixée.
             Chaîne de caractères de longueur variable.

DATE         Date.

TIME         Temps.

Opérateurs de comparaison

=        Égale à

<>       Différent de

>        Supérieur à

<        Inférieur à

>=       Supérieur ou égale à

<=       Inférieur ou égale à

IN       Dans

BETWEEN Entre deux valeurs d'un intervalle.

LIKE     Recherche de motif/valeur.

IS       Filtre les résultats contenant la valeur NULL.

Opérateurs logiques

AND      ET

OR       OU

NOT      NON

Fonctions définies sur le type date

DAY ()   Retourne le jour.

MONTH() Retourne le mois.

YEAR () Retourne l'année.

NOW () Retourne la date et l'heure courantes.

Fonctions d'agrégation

AVG ()     Retourne la moyenne.

COUNT() Retourne le nombre d'enregistrements.

MAX ()     Retourne le maximum.

MIN ()     Retourne le minimum.

SUM ()     Retourne la somme.

Contraintes d'intégrité

NOT NULL   Interdit une valeur nulle.

DEFAULT    Attribut une valeur par défaut.

CHECK      Spécifie que les valeurs de la colonne doivent respecter une
           condition.

PRIMARY KEY Définit une clé primaire.

UNIQUE     Spécifie l'unicité des valeurs d'une colonne.

FOREIGN KEY Définit une clé étrangère.

REFERENCES Fait référence à une clé primaire d'une autre table.

ON UPDATE  Met à jour la clé étrangère en cas de mise à jour de la clé
CASCADE    primaire.

ON DELETE  Supprime automatiquement tous les enregistrements de la
CASCADE    table fille suite à la suppression de l'enregistrement
           correspondant de la table mère.

Définition des données          Crée une base de données
                                Définit un ensemble de liens de navigation.
CREATE DATABASE nom             Crée une table.

DROP DATABASE nom
CREATE TABLE table1 (
colonne1 type [contrainte],
colonne2 type [contrainte],...
[[CONSTRAINT] [nom]
[contrainte],..)

ALTER TABLE table1              Ajoute une colonne à une table.
ADD colonne type [contrainte]   Supprime une colonne.
ALTER TABLE table1              Modifie le type d'une colonne
DROP colonne                    Modifie le nom d'une colonne.
ALTER TABLE table1              Ajoute une contrainte sur une colonne d'une
ALTER* colonne type             table.
ALTER TABLE table1              Supprime une contrainte.
RENAME* nom1 TO nom2
ALTER TABLE table1
ADD CONSTRAINT [nom]
contrainte
ALTER TABLE table1
DROP CONSTRAINT nom

ALTER TABLE table1  Active/ Désactive une contrainte.
ENABLE/DISABLE
CONSTRAINT nom

DROP TABLE table1   Supprime une table.

* on peut utiliser MODIFY au lieu de ALTER.
**on peut utiliser CHANGE au lieu de RENAME.

Manipulation des données                       Spécifie les colonnes à afficher.
SELECT [DISTINCT] expression [, col,... ou *]
[[AS] alias]                                   Spécifie les tables.
FROM table1 [[AS] alias] [, table2, ...]       Effectue une restriction.
[WHERE condition]                              Organise le résultat en groupes.
[GROUP BY critère]                             Applique un filtre.
[HAVING Condition]                             Trie le résultat.
[ORDER BY expression [ASC/DESC]
                                               Insère des données dans une table.
INSERT INTO table [(liste colonnes)]
VALUES (liste valeurs)                         Modifie des données d'une table.
UPDATE table1
SET colonne = expression                       Supprime des enregistrements d'une
[WHERE condition]                              table.
DELETE FROM table1
[WHERE condition]
```

## [Magazines] Annexe-html

```text
STI

Classe : 4 ème Sciences De L’informatique
Résumé : HTML5

                         TakiAcademy

Annexe HTML5

Eléments de 𝟏𝒆𝒓niveau

<html>      Représente la racine d'un document HTML.

<head>      Conteneur de métadonnées placé entre la balise<html> et la
<body>      balise <body>.
            Définit le corps du document.

Eléments d'en-tête

<link>      Représente la racine d'un document HTML.

<meta> Définit les métadonnées du document.

<script> Intègre un script côté client (JavaScript).

<style> Définit les informations de style (CSS) pour un document

<title>     Définit le titre du document.

Boite       Regroupe des éléments dans un bloc de contenu.
<span>      Grouper plusieurs éléments Html de type block.
<div>       Définit un cadre en ligne.
<iframe>

Tableau     Définit un tableau.
<table>     Définit une légende de tableau.
<caption>   Définit une ligne dans un tableau.
<tr>        Définit une cellule d'en-tête dans un tableau.
<th>        Définit une cellule dans un tableau.
<td>

Formulaire  Crée un formulaire HTML.
<form>
<fieldset>  Regroupe des éléments liés dans un formulaire.
<legend>    Définit une légende pour l'élément <fieldset>.
<input>
            Définit un champ de saisie de types: "button", "time",
<textarea>  "checkbox", "date", "email", "image", "number",
<select>    "password", "radio", "range", "reset", "submit", "tel",
<datalist>  "text", "url".
            Définit une zone de saisie de texte multilignes.
<option>
            Définit une liste déroulante.

            Spécifie une liste d'options prédéfinies connectée à un
            élément <input>.
            Définit une option dans une liste de sélection.

Attributs globaux

class      Spécifie un nom de classe pour un élément.

hidden     Renseigne la visibilité d'un élément.

id         Spécifie un identifiant unique pour un élément HTML.

lang       Spécifie la langue du contenu de l'élément.

style      Spécifie un style en ligne.

title      Spécifie des informations supplémentaires sur un élément.

Eléments de section

<header> Conteneur pour le contenu d'introduction ou un ensemble de liens
                 de navigation.

<nav>      Définit un ensemble de liens de navigation.

<footer> Définit un pied de page pour un document ou une section.

<section> Définit une section dans un document.

<article> Spécifie un contenu indépendant et autonome.

<aside>    Définit un contenu en dehors du contenu principal.
           Souvent placé sous forme de barre latérale.

<main> Définit le contenu principal d'un document.

Eléments de structuration de texte et média

<cite>     Définit le titre d'une œuvre.

<p>        Définit un paragraphe.

<source>   Spécifie plusieurs ressources multimédias pour les éléments

           multimédias.

<hn>       Définit un titre de niveau n (de 1 à 6).

<hr>       Définit une rupture thématique sous forme de ligne horizontale.

<img>      Intègre une image.

<figure>   Spécifie un conteneur autonome qui peut contenir divers

           éléments.

<figcaption> Définit une légende pour unu élément <figure>.

<audio>    Intégrer du contenu sonore dans un document.

<video>    Intègre du contenu vidéo dans un document.

<a>        Définit un lien hypertexte via l'attribut href.

<br>       Définit un retour à la ligne.

<address>  Définit les coordonnées de l'auteur/propriétaire
           d'un document ou d'un article.

<mark>     Définit le texte qui doit être marqué ou mis en surbrillance.

<details>  Spécifie des détails supplémentaires que l'utilisateur
           peut ouvrir et fermer à la demande.

<summary> Définit un en-tête visible pour l'élément <details>.

Listes  Définit une liste à puces.
<ul>    Définit une liste ordonnée.
<ol>    Définit un élément dans une liste.
<li>

Evènements   Se déclenche au moment où l'élément perd le focus.
onblur       Se déclenche lors d'un clic sur l'élément.
onclick      Se déclenche au moment où l'élément obtient le focus.
onfocus      Se déclenche dès que la valeur d'un élément a changé.
oninput      Se déclenche lorsque la page est complètement chargée.
onload       Se déclenche lorsque le pointeur de la souris survole l'élément.
onmouseover  Se déclenche lorsqu'un formulaire est soumis.
onsubmit
```
