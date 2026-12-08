# STI — Classroom 4 SI2 (cours, TP et séries du professeur)

> Texte extrait automatiquement des PDF (usage personnel). Mise en page approximative : les figures et tableaux exacts sont dans le PDF.

> 1 PDF scannés ou manuscrits ne sont pas transcrits :

> - Création des sites web interactifs/TP4.pdf

---

## [Création des sites web interactifs] cours-HTML&CSS 

```text
Ministère de l’éducation tunisienne
Lycée Médenine

                                               4 ème
                              Science de l ’Informatique 02

                             Système &
                         Technologie de
                         l’informatique

                             HTML

                             CSS

                 HTML        Javascript
                 CSS                B D
                 Javascript            PHP

          Mr
Hamroun Lassaad

  I.INTRODUCTION

 Les pages Web visualisées dans un navigateur Internet sont écrites avec un langage nommé HTML
 (HyperText Markup Langage). C’est un langage interprété, il est composé d’un ensemble de balise ("tags"
 en anglais) servant à décrire comment un document doit apparaître sur le web.

    Pour créer des pages Web, vous avez besoin d'un éditeur de texte tout simple comme par exemple le
     Blocnotes ou Notepad de Windows ou tout autre équivalent dans votre système d'exploitation.

     Pour tester le fonctionnement de la page web créée, vous avez besoin d’un browser soit Netscape
     Navigator, Firefox, Internet Explorer,…

II. STRUCTURE D’UN DOCUMENT HTML
                                                  Une page web vide se présentera de la façon suivante :

III. STRUCTURE DE BASE D’UN DOCUMENT HTML
    HTML est un langage de balisage permettant de structurer comment le contenu de la page Web va être
     interprété et présenté par le navigateur

Une balise est un élément spécial qui indique une action concernant la mise en page, la mise en forme ou la
 structure logique d’un document, possède un nom et parfois des attributs et qui est comprise entre < et >.

   Une balise HTML prend la forme suivante :<Nom_balise> objet décrit par la balise </nom_balise>
   Le nom de la balise (contenu entre les crochets) n'est pas sensible à la casse, il peut être écrit
indifféremment en majuscule, en minuscule ou un mélange des 2.

Il existe deux types de balise :

 Balise  en paire : <balise      nomattribut=valeur> …</balise> Exemple :

          <p>,<html>, <a>

 Balise orpheline : <balise nomattribut=valeur> Exemple: <br>, <img>,<link>,<input>,…..

 Balises imbriquées : Lorsque des balises sont imbriquées les uns dans les autres, ils doivent suivre une
    règle simple : Si une balise est ouverte, toutes les balises en pair qui sont dans son contenu doivent être
    fermées avant que sa balise fermante.

Les attributs des balises

Les balises peuvent également contenir des attributs. Les attributs sont des propriétés de l’élément, et donnent

des instructions au navigateur. Les attributs d’un élément HTML sont insérés dans la balise ouvrante sous la

forme générale suivante :         <balise attribut= "valeur" ……>

 Le nom de l’attribut est suivi d’un signe égal = et la valeur est mise entre guillemets.
 Il existe quelques attributs qui sont communs à presque toutes les balises dont les plus utilisés sont :

   Attribut                                                    Rôle
Id              Donner un identifiant unique à un élément sur la page Web.
                Cet attribut est presque systématiquement utilisé dans les fichiers CSS et dans le
                code JavaScript.

style et class  Appliquer un style CSS sur un élément. Leurs contenus seront vu dans la partie
title           CSS.
                Ajouter une information supplémentaire sur un élément. Sa valeur est souvent
                présentée comme un texte infobulle par le navigateur.

hidden          Renseigne la visibilité d’un élément

IV. LES BALISES DU LANGAGE HTML

         1- Balises de premier niveau
     Les balises de premier niveau sont les principales balises qui structurent une page HTML. Elles sont
    indispensables pour réaliser le « code minimal » d'une page web.

     <html> : Balise principale

     <head> : En-tête de la page

     <body> : Corps de la page
    2- Balises d'en-tête
Ces balises sont toutes situées dans l'en-tête de la page web, c'est-à-dire entre <head> et </head>
     <meta> : servent à placer des métadonnées (metadata) dans une page HTML. Elles ne seront pas

         affichées sur la page et qui sont destinées aux :

                       Navigateurs web
                       Moteurs de recherche
                       Outils d’indexation
Exemple :
          L’encodage de la page :
          <meta charset="UTF-8">
          Définissez des mots-clés pour les moteurs de recherche :
              <meta name="keywords" content="HTML CSS JAVASCRIPT">
          Définissez une description de votre page Web :
              <meta name="description" content=" COURS HTML ET CSS">
          Définir l'auteur d'une page :
              <meta name="author" content="NOMPRENOM">
          Configuration de la fenêtre d'affichage
              <meta name="viewport" content="width=device-width, initial-scale=1" />
          <link> : Liaison avec une feuille de style
              <link href="Mystyles.css" rel="stylesheet" type="text/css">

           <script> : Code Javascript

              <script src=contrôle.js></script

           <style> : Style CSS

              <style>
                   Body{Font-family :comic sans ms ; } </style>

          <title> : titre de la page.
              <title>inscription</title>

    3- Les balises de structurations
Le HTML5 nous offre une série de nouveaux éléments dit « structurants » et qui vont préciser le sens de
certains contenus.

     header : représente l’en-tête ou le haut d’une page ; <header>……...</header>

 nav : représente un menu de navigation dans une page ; <nav>……...</nav>
 main : représente le contenu principal de l’élément body ; <main>……...</main>
 section : représente un groupement thématique de contenu ; <section>……...</section>
 article : représente une partie de page qui se suffit à elle-même, comme un post sur un blog, météo par

    exemple ; < article>……...</ article>

 aside : représente une partie de contenu non lié au reste ; <aside>……...</aside>
 footer : représente le pied d’une page ; <footer>……...</footer>

4- Les boites
            iframe : l'élément de cadre intégré

L'élément HTML <iframe> représente un contexte de navigation imbriqué qui permet en fait d'obtenir une
page HTML intégrée dans la page courante.

<iframe src= "adresse de la page web" name= "frame"></iframe>

          div : représente une division en mode bloc. Un texte en mode bloc est un texte qui sera

          automatiquement procédé et suivi d'un saut de ligne. <div>……...</div>

              span : met les textes en mode inline (restent sur la même ligne). <span>……...</span>
5- Balise de Structuration de texte

Fonction             Balise                 Exemple de code                      Résultat

Exposant             <SUP> …... </SUP>      X<SUP>2</SUP>                        X²

Indice               <SUB> …… </SUB>        H<SUB>2</SUB>O                       H2O
Retour à la ligne
                     <BR>                   4 SI <Br> STI                        4 SI

                                                                                 STI

                     <HR Size="**" COLOR =                                       4 SI

Ligne de séparation        "#**" wigth = "**"
                     ALIGN="CENTER/LEFT/RI 4 SI <HR color =”red”> STI

                     GHT">                                                       STI

Nouveau Paragraphe    <P>…...</P>           <P > Sousse </P>                     Sousse
Commentaire          < !-- ……….-->          < ! --ceci un commentaire -- >

Citation du titre d’une    <cite>…...</cite>
œuvre ou d’un

évènement

Titre de niveau 1 à 6      <hn> …... </hn>              <h1> 4SI STI </h1>
                                                        <h2> 4SI STI </h2>
                                                        <h3> 4SI STI </h3>

Texte marqué ou met          <mark>…....</mark>         <mark>4SI STI</mark>              4SI STI
en surbrillance            <adrdess> …...</address>
                                                        <p>Contact the author of this
Coordonnée de                                           page:</p> <address>
l’auteur/propriétaire

d’un document ou d’un                                    <a
article                                                 href="tel:+13115552368">(311)
                                                        555-2368</a>
                                                        </address>

Spécifier des détails          <details>…...</details>  <details>
supplémentaires que        <summary>…...</summary>       <summary>Detail</summary>
l’auteur peut ouvrir et                                  Something small enough to
fermer à la demande                                     escape casual notice. </details>

Définit un entête visible
pour l’élément détails

6- Balises de liste

Cette section énumère toutes les balises HTML permettant de créer des listes (listes à puces, listes numérotées,
listes de définitions…)

Fonction                   Balise                       Exemple de code                Résultat

                    liste  <OL>                      <OL>                                 1. ETOILE
Définir                           <LI>…< /LI>               <LI> ETOILE </LI>             2. BUS
                                  <LI>…< /LI>               <LI> BUS </LI>                3. ANNEAU
       une                        ………………. </OL>             <LI> ANNEAU</LI>
numérotée                                                                                 • ETOILE
                                                     </OL>                                • BUS
                    liste                                                                 • ANNEAU
                           <UL>                      <UL>
Définir une non                   <LI>…< /LI>               <LI> ETOILE </LI>
numérotée                         <LI>…< /LI>               <LI> BUS </LI>
                                                            <LI> ANNEAU</LI>
                           ……………………….
                           </UL>                     </UL>

7- Balises de Tableau

Balise                                                  Rôle

<table>…</table>           Définition d’un tableau

<thead>….</thead> Définit l’entête du tableau

<tbody>….</tbody>     Définit le corps du tableau
 <tfoot>….</tfoot>    Définit le pied du tableau
                      Définition d’une ligne
     <tr>…</tr>       Définition d’une cellule
    <td>…</td>        Définition d’une cellule comme une cellule d'en-tête pour un groupe de cellules
                      Définit une légende de tableau
         <th>
      <caption>

    Attribut                            Attributs des balises <tr> et <td>
Rowspan                                                               Rôle
Colspan
                  Fusionner des cellules horizontalement.
                  Fusionner des cellules verticalement.

8- Les liens hypertextes :

Fonction                    Balise                                          Exemple de code

Adressage      local  <A href="file://adresse fichier"> le   <A HREF="file://C:/4SI/site/TP1.htm">
sur un         poste  lien </A>                              Page1 </A>
nondistant
                      <A HREF= "http://adresse Web"> le      <A HREF= "http://www.google.fr"> lien
Lien vers une         lien </A>                              vers
page web                                                     Google </A>

Lien vers une         <A HREF= "mailto:adresse email">       <A HREF= "mailto:Foulen@yahoo.fr">
adresse E-mail        @email </A>                            Foulen Ben foulen </A>

Lien vers un          <A HREF= "ftp://adresse ftp"> fichier  <A HREF=
                      </A>                                   "ftp://ftp.commentçamarche.net/docs/Html.zi
fichier        à                                             p "> fichier html compressé </A>
                      < h 3 id= "nomdel’ancre"> texte
télécharger           </h3>                                  <h3 id= "Haut"> Haut de la page </h3>

Création              <A HREF= "# nomdel’ancre "> le         <A HREF= "#Haut"> Remonter </A>
        d’une         lien
                      </A>                                   <A HREF="file://C:/3SI/site/TP1.htm
ancre                 <A HREF=‘’adresse#Nom_signet>          #Bas">
                      texte</A>                              Page1 </A>
Lien Interne

Lien Mixte

9- Balise de l’image

        Fonction                       Balise                                    Exemple de code

Insérer une image          <IMG SRC= "…" alt="">              <IMG SRC= "C:\3SI\im.gif"
                                                              alt="image">

Spécifier un conteneur     <figure> ………………….</figure>         <figure>
autonome qui peut           <figcaption>……… </figcaption>
contenir divers élément                                            <img src="/media/cc0-images/elephant-

Définit une légende pour                                      660-480.jpg" alt="Elephant at sunset" />
un élément figure
                                                                   <figcaption>An elephant              at

                                                              sunset</figcaption>

                                                              </figure>

- SRC: indique l’emplacement d’origine de l’image.

- ALT: Commentaire relative à l’image à afficher (info bulle)

10- Balise des médias

          Fonction                              Balise                                 Exemple de code
Insérer une vidéo
                           <video controls="">                             <video controls="" >
                           <source src="video.mp4"></video>                      <source

                                                                           src="pizza.mp4"></video>

Insérer un audio           <audio controls="">                             <audio controls="" >
                           <source src="son.mp3"></video>                         <source src="Star Wars.mp3"

                                                                           > </audio>

11- Création de formulaires HTML:

                  Balise                                                   Rôle

<form   name=…             action="…"

method="GET/POST"          target      Définir un formulaire

=”…….”>…</form>

<fieldset> ………</fieldset>              Définir un groupe de champ

<legend> nom du groupe </legend>       Définir une légende pour l’élément fieldset

<label>………..</label>                   Définir un libellé d’un élément graphique

<input type=”nomduchamp”               Définir un champ de formulaire
name=”texte” value=”texte” id=”id”>

        Types d’éléments               Attributs génériques                      Attributs spécifiques

button, reset, submit                na me, value, disabled

submit                               na me, value, disabled
reset                                na me, value, disabled

Text, email, tel                     na me, value, disabled, placeholder,
                                     rea donly, required, list.

Password                           na me, value, disabled, placeholder,           min, max
number, range                      rea donly, required                            min, max
range                                                                             min, max
date, time                         na me, value, disabled, readonly, req          min, max
time                               uired                                          Checked

    checkbox,                      na me, value, disabled, readonly, req
                                   uired

                                   na me, value, disabled, required

                                   na me, value, disabled, required

                   Radio           na me, value, disabled, required

<textarea  cols="…"       rows="…"

name="…" disabled

placeholder="…" readonly required

maxlength= "…" >… </textarea>

<select name="nom">                    Définir la zone de texte à plusieurs lignes
          <option SELECTED > élément1   <select> : Définir une liste de sélection

</option>
          <option>élément2</option>
          <option>élément….</option>

</select>

<input type= "text" list="dlist">
<datalist id="dlist">
<option SELECTED > élément1
</option>
 <option>élément2</option>
<option>élément….</option>
</datalist>

<option> : Définit un élément dans une liste Attribut : selected
de sélection

Remarques :

          Les boutons radio sont utilisés pour faire un et un seul choix.

          Tous les boutons radios, composant un même groupe, porte le même nom

          Pour cocher une valeur par défaut on ajoute CHECKED à la balise input
         Le type button définit un bouton qui exécute une action ou un programme

Le type RESET permet d’annuler les modifications apportées aux contrôles d’un formulaire et de restaurer
les valeurs par défaut.

    Le type SUBMIT Exécute l’action d’envoi des données
    Avec la balise <form> on peut utiliser les attributs suivants :
  Action. C'est-à-dire comment les renseignements acquis par le Formulaire sera acheminés et vers qui ?
  method = get ou =post : Spécifie la manière dont les données remplies dans le formulaire doivent être

      transmises.

Avec GET, les données sont envoyées au serveur via l'URL et sont donc visibles dans celle-ci !
Avec POST, les données sont directement envoyées au serveur et ne sont pas visibles. On utilisera presque
toujours la méthode POST pour les formulaires.

l’attribut TARGET, qui permet de spécifier la fenêtre d’affichage du lien. Cette propriété peut avoir les
 valeurs suivantes :

"_blank" : le document s’ouvre dans une nouvelle fenêtre.
"_self" : le document s’ouvre dans la même fenêtre
"Nom de l’iframe" : le document s’ouvre dans l’iframe identifié
"_parent" : le document s’ouvre dans la fenêtre principale, S'il n'y a pas de parent, se comporte de
la même manière que _self.

"_top" : le document s’ouvre dans une fenêtre séparée. S'il n'y a pas de parent, se comporte de la
même manière que _self.

12- Les évènements Les évènements permettent d’effectuer une action (un algorithme) à

des moments bien précis.

a- Les évènements de la page                                         Description
                             Attribut
                                               Se déclenche lorsque la page est complètement
      onload                                   chargée

                                               Exemple d’appel :
                                               <body onload= "myFunction()"

b- Les évènements des éléments de formulaires

          Attribut                                              Description
onsubmit
                          Se déclenche lorsqu’un formulaire est soumis Exemple
oninput                   d’appel :

                               <form action= "…." onsubmit="return myFunctio()">

                          Se déclenche dès que la valeur d’un élément a changé.
                          Exemple d’appel :

                               <input id= "…." oninput=" myFunctio()">
                               <textarea id= "…." oninput=" myFunctio()">

onblur       Se déclenche au moment ou l’élément perd le focus.
onfocus      Exemple d’appel :
onchange
                  <input id= "…." onblur=" myFunctio()">

             Se déclenche au moment où l’élément obtient le focus.
             Exemple d’appel :

                  <input id= "…." onfocus=" myFunctio()">

             Se déclenche lorsque la valeur d’un élément est modifiée (changer l’option
             d’une liste, par exemple).
             Exemple d’appel :
             <select name='options' onchange="chg()">
              <option value='option-1'>Option 1</option>
              <option value='option-2'>Option 2</option>
              <option value='option-3'>Option 3</option> </select>

onclick      Se déclenche lors d’un clic sur l’élément.
onmouseover  Exemple d’appel :
onmouseout
                <p onclick=" myFunctio()">
                <input id= "…." onclick=" myFunctio()">
                <div onclick=" myFunctio()">
                <h1 onclick=" myFunctio()">

             Se déclenche lorsque le pointeur de la souris survole l’élément Exemple
             d’appel :

                <p onmouseover=" myFunctio()">
                <input onmouseover =" myFunctio()">
                <div onmouseover =" myFunctio()">
                <h1 onmouseover =" myFunctio()">

             Se déclenche lorsque le pointeur de la souris sort de l’élément Exemple
             d’appel :

                <p onmouseout=" myFunctio()">

c- Les évènements sur le clavier

onkeydown    Se déclenche lorsqu’une touche de clavier est pressée Exemple
onkeyup      d’appel :

                 <input type= "text" onkeydown= myFunctio()">

             Se déclenche lorsque une touche est relachée Exemple
             d’appel :

                 <input type= "text" onkeyup= myFunctio()">

d- Les évènements sur les médias

onplay       Se déclenche lorsque la lecture d’un fichier audio/video commence
onpause      Exemple d’appel :

                 <video onplay="myFunction()">

             Se déclenche lorsque le pointeur de la souris sort de l’élément Exemple
             d’appel :

                 <video onpause="myFunction()">

Cascading Style Sheet, permet de styliser les contenus des pages Web (choisir la couleur du texte, la

police utilisée, la taille du texte, les bordures, le fond…) et de faire la mise en page du site, donc il concerne
la mise en forme des pages web.

       I- Déclaration du CSS

  On peut écrire du code en langage CSS à trois endroits différents :

   Directement dans les balises du fichier HTML via un attribut style (méthode la moins recommandée).

   Dans l'en-tête du fichier HTML dans la balise <style></style> ;
   Dans un fichier .css (méthode la plus recommandée) ;

                <link> définit le rapport entre un document et feuille de style.
                rel=stylesheet : indique que c'est une feuille de style.
                href= "adresse" : le chemin vers la feuille de style.
                type : contient le type MIME de la ressource qui est liée.

     II-        Syntaxe
Sélecteur {
                Propriétés 1 : valeur ;

             Propriétés 2 : valeur ;

             }

   III- Sélecteur                                  Description

       Sélecteurs

*                  Sélectionne tous les éléments.

element            Sélectionne tous les éléments de type element.

#id                Cible un élément en fonction de la valeur de son attribut id.

.class             Cible les éléments en fonction de la valeur de leur attributs class.

element[attr]      Cible les éléments qui possèdent l’attribut attr.
                   Exemple: a[target] , p[class]

element[attr=valeur] Cible les éléments en fonction de la valeur de l’attribut attr.

element.class      Exemple: Input[typre=”text”]
                   Cible tous les éléments de type element en fonction de la valeur de leur attributs
                   class. Exemple: li.space : cible tous les éléments li qui ont une class space

a:link             Cible tous les liens non visités.
a:visited
                   Cible tous liens visités.
a:hover
a:active           Cible l’élément au moment où l’utilisateur le survole avec le pointeur de la
                   souris.
                   Cible tous les liens activés.

Element1,element2,.. Pour grouper plusieurs sélecteurs dans une règle

 IV- Propriétés
1. Mise en forme de texte

2. Propriétés des listes

    Propriétés                                                 Description
list-style-type      Définit le type de marqueur d’éléments de liste (circle; square
                     ; upper-roman ; lower-alpha).
list-style-position  Spécifie la position des marqueurs d'éléments d’une liste à
                     puces (outside ; inside).

                     Outside  inside

list-style-image     Spécifie une image comme marqueur d'éléments de liste. Exemple: list-

                     style-image: url("starsolid.jpg");

list-style           Super-propriété de liste. Combine list-style-type, list-

                     style-position, list-style-image.

3. Propriétés d’arrière-plan

      Propriétés                                                  Description
background-color     Définit la couleur d'arrière-plan d'un élément.
background-image     Définit une image d'arrière-plan pour un élément.
                     Exemple1: background-image:url("gabes.jpg")
background-repeat    Exemple 2: Couleur dégradée:
                     background-image:linear-gradient(direction, couleur début, couleur fin) ;
                     background-image:linear-gradient(to left, #F0F0F0, #DBDBDB) ;

background-size  Définit la façon dont une image d’arrière-plan est répétée
Background
                  (repeat ; repeat-x ; repeat-y; no repeat).

                  Spécifie la taille d’une image d'arrière-plan.
                    • contain : Remplir l’arrière plan en dupliquant l’image :.
                    • cover : Étirer l’image pour couvrir l’arrière-plan :.
                    • valeurs numériques et pourcentages : Redimensionner l’image .

                  Super-propriété d’arrière-plan. Combine background-color, background-image,
                  background-size backgroundrepeat.

4. Transformation

           En modifiant l'espace des coordonnées, les
           transformations CSS permettent de changer la forme et
           la position d'un contenu donné sans perturber le flux
           normal du document.

Applique un effet de transformation 2D ou 3D à un Élément

           - rotate() : Rotation

           - rotate(x deg )

           Exemple : transform:rotate(30deg);

           - skew():Inclinaison :

           - skewX( x deg); skewY(y deg);

transform  Exemple: transform : skewX(30deg) skewY(30deg);
             - translate():Translation :

           - translate( x px, y px), translateX( x px), translateY( ypx)

           Exemple: transform:translate(100px,30px);

           - scale(): Mise à l’échelle

           - scale( valeur)

           Exemple: transform:scale(1.5);

5. Propriétés des images

Définit des filtres sur un élément

                 blur( valeur) :Flou ;
                 Exemple: filter:blur(4)

filter           grayscale() :Niveau de gris ;
                 Exemple: filter: grayscale(60%); Exemple: filter: grayscale(0.5);
                 invert():Inversion de couleur ;
                 Exemple: filter: invert(50%); Exemple: filter: invert();

6. Propriétés des Tableau :

Propriétés                                                Description
              Définit la façon de disposer les cellules, lignes et colonnes d’un tableau.

table-layout  - Auto : Les largeurs du tableau et de ses cellules sont ajustées pour s'adapter au
              contenu.

              Exemple : table-layout :auto ;
              - Fixed: Toutes les colonnes du tableau ont la même largeur (largeur doit être indiquée
              sur la cellule de la première ligne du tableau ou sur la balise <col>.) sauf celles dont la
              largeur est précisée

              Exemple : table-layout :fixed ;
              Définit si les bordures des cellules sont fusionnées ou séparées).

              - separate : Séparer les bordures.
              Exemple: border-collapse: separate;

border-collapse
                       - collapse: fusionner les bordures.
                       Exemple: border-collapse: collapse;

7. Propriétés des boites :

width         Définit la largeur d'un élément.
height        Définit la hauteur d'un élément.
              Spécifie le type de la méthode de positionnement utilisée pour un élément (absolute
position      ; fixed ; relative ; static ; sticky).

                                                                            Positionné selon le flux normal de la page;
                                                                            les propriétés left, right, top…ne
                                                                            s’applique pas avec la position Static

                                                            Positionné selon le flux normal de la page
                                                            et va ensuite pouvoir être décalé par
                                                            rapport à sa position initiale grâce aux
                                                            propriétés top, left, bottom et right.

                                                                           Positionné par rapport à son parent le plus
                                                                           proche positionné (avec une valeur de
                                                                           position différente de static).

                                                                            Positionné par rapport au viewport, reste
                                                                            fixe, ne bouge pas quand défile l'écran.

             position: sticky;  positionné selon le flux norma l de la page puis va pouvoir être décalé
             de manière similaire à un élément positionné de nière relative ne bouge pas quand défile
             ma l'écran..
             Place/Fait flotter un élément dans un conteneur
             (left ; right ; none).

float

         Propriété abrégée qui définit la marge intérieure
         d’un élément des 4 cotés.

padding  Exemples: padding:10px; (10px les 4
         cotés) padding : 5px 10px ; (5px haut et bas,
         10px gauche et droite)

         Padding: 5px 10px 15px; (5px haut, 10px gauche
         et droite, 15px bas)

         Padding : 5px 10px 15px 20px; (5px haut, 10px
         droite, 15px bas, 20px gauche)

margin   Définit les marges extérieurs d’un élément.
         Exemples: margin:10px; (10px
         les 4 cotés)

         margin : 5px 10px ; (5px haut et bas, 10px gauche
         et droite)

         margin: 5px 10px 15px; (5px haut, 10px gauche
         et droite, 15px bas) margin : 5px 10px 15px
         20px; (5px haut, 10px droite, 15px bas, 20px
         gauche)

 Chaque coté des propriétés (padding,margin ) peut être traitée de manière indépendantes grâces aux
mots clés : top, right, bottom, left

Exemple : margin-top:10px;      padding-
             margin:right:5px;

bottom:15px;

        padding-left:20px;

top     Spécifie la position verticale, par rapport au haut, d'un élément positionné.
bottom  Spécifie la position verticale, par rapport au bas, d'un élément positionné.
left    Spécifie la position horizontale, par rapport à la gauche, d'un élément positionné.
right   Spécifie la position horizontale, par rapport à la droite, d'un élément positionné.

               Ajoute des ombres à la boîte d’un élément.

                 Box-shadow: decalage X decalage Y flou

               couleur Exemple :
box-shadow

               box-shadow: 10px 5px 3px red;

Types Box Model en CSS ?

     Les CSS offrent plusieurs types de Box Model parmi eux on peut citer :
        Type inline (boîte en ligne) :

        • La boîte ne crée pas de retour à la ligne, les autres éléments se

             suivent donc en ligne.

        • Les propriétés de largeur (width) et de hauteur (height) ne

     s'appliquent pas

        • La propriété margin n’aura d’effets que sur les marges gauches et droites.

Type block (boîte en bloc)

• La boîte s'étend en largeur, occupant 100% de l'espace disponible.
• La boîte occupe sa propre nouvelle ligne et crée un retour à la ligne
• Toutes les propriétés (width, height, margin, padding) sont appliquées (modifiables)

La propriété CSS display permet de modifier le type d’affichage d'un élément.

display   Spécifie le comportement d'affichage d'un élément (inline ; block ; inline-block).
            - display : inline; l'élément est interprété comme étant une seule ligne.
            - display : bloc; l'élément est interprété comme étant un bloc.
            - display : inline-block; l'élément est interprété comme à un élément inline avec un
                comportement bloc

8. Propriétés des bordures:

border-color Définit la couleur des bordures d'un élément.

overflow  Spécifie le comportement du contenu lorsqu’il déborde de la boîte d'un élément
          (visible ; hidden ; clip ; scroll ; auto).

          overflow: visible;

          overflow: hidden;

          overflow: clip;
          Comme hidden, clip ne présente pas de
          barre de défilement mais contrairement à
          hidden, clip empêche tout défilement, y
          compris à l'aide de scripts.
          overflow: scroll;

          overflow: auto;

opacity   Définit le niveau de transparence.

border-style Définit le style des bordures d'un élément.

border-radius Définit le rayon des coins arrondis d’un élément.

                     Définit la largeur des bordures d'un élément (medium ; thin ; thick ; valeur en px).
border-width

border             Super-propriété de bordure. Combine border-width, border-style, border- color.

9. Transition

Les transitions CSS vont nous permettre de modifier la valeur d’une propriété CSS de manière fluide et
selon une durée que l’on va pouvoir définir.

Transition-property  Spécifie les propriétés CSS sur lesquelles
transition-duration  l'effet de transition sera appliqué.
                     Spécifie la durée de la transition.

 transition-delay    Spécifie le délai nécessaire avant que la
                     transition commence.
 transition          Super-propriété de transition. Combine
Exemple :            transition-property, transition-duration
                     et transition-delay.

.box {                                                    transform 2s;
  transition: width 2s, height 2s , background-color 2s,
}
//la transition commence au survol de la souris

.box:hover { background-
color: #ffcccc; width: 200px;
height: 200px; transform:
rotate(180deg) ;}

10. Animation

Les animations CSS permettent de créer des transitions entre deux états de mise en forme. Une animation
est décrite par deux choses : des propriétés propres à l'animation d'une part et un ensemble d'étapes
(keyframes) qui indiquent l'état initial, final et éventuellement des états intermédiaires d'autre part.

        Propriété                                         Description

@keyframes:          Spécifie les états clés de l'animation.

animation-name       Spécifie le nom de l'animation.

animation-delay      Spécifie le délai nécessaire avant que l’animation commence.

animation-duration   Spécifie la durée de l’animation.

animation-iteration- count  Spécifie le nombre de répétition de l'animation.
animation-direction          Par défaut, une animation ne sera jouée qu’une fois.
                             Infinite : l’animation se répète à l’infini,
 animation
                            définit la direction de l'animation
                              reverse : on va dans le sens inverse.
                              alternate : on alterne d’un sens à l’autre (dans ce cas évidemment il faut
                                   prévoir au moins deux exécutions).

                              alternate-reverse : l’animation va être jouée une première fois dans le
                                   sens inverse, puis dans le sens normal, puis à nouveau dans le sens
                                   inverse et etc..

                              Super-propriété de l’animation. Combine animation-name , animation-
                              duration, animation-delay, animationiteration-count et animation-
                              direction.

Exemple :

/*CSS*/ @keyframes

taille{    from {

           width: 0px; background-color: black; }

   25% {   width: 100px;

background-color: yellow;}

   50% {   width: 200px;

background-color: green; }

   75% {   width: 300px;

background-color: pink; } to {

      width: 400px; background-color: blue;

      } }

div{ width:400px;           height:100px;

background-color:red;

animation-name: taille;

animation-duration: 4s;

animation-delay :2s ;

animation-count-iteration : 4 ;

animation-direction : alternate ;

}

Ou bien

div{       width:400px;     height:100px;

background-color:red;

animation: taille 4s 2s 4 alternate;

}
```

## [Création des sites web interactifs] CSS3 Annexe 2025

```text
Annexe CSS3

Sélecteurs                                                                    Propriétés des tableaux
*
element                Sélectionne tous les éléments.                         table-layout  Définit la façon de disposer les cellules, lignes et
#id                    Sélectionne tous les éléments de type element.                       colonnes d’un tableau.
                       Cible un élément en fonction de la valeur de
.class                 son attribut id.                                       border-collapse Définit si les bordures des cellules sont
element[attr]          Cible les éléments en fonction de la valeur de
element[attr=valeur]   leur attributs class.                                                fusionnées ou séparées (separate ; collapse).
                       Cible les éléments qui possèdent l’attribut attr.
element.class          Cible les éléments en fonction de la valeur de         Propriétés des boîtes
a:link                 l’attribut attr.
a:visited              Cible tous les éléments de type element en             width         Définit la largeur d'un élément.
a:hover                fonction de la valeur de leur attributs class.
a:active               Cible tous les liens non visités.                      height        Définit la hauteur d'un élément.
                       Cible tous liens visités.
                       Cible l’élément au moment où l’utilisateur le                        Spécifie le type de la méthode de positionnement
                       survole avec le pointeur de la souris.
                       Cible tous les liens activés.                          position      utilisée pour un élément (absolute ; fixed ;

                                                                                            relative ; static ; sticky).

                                                                              float Place/Fait flotter un élément dans un conteneur
                                                                                                   (left ; right ; none).

                                                                              padding       Propriété abrégée qui définit la marge intérieure
                                                                                            d’un élément des 4 cotés.

                                                                              margin        Définit les marges d'un élément.

Remarque: pour grouper plusieurs sélecteurs dans une règle, il suffit de les  box-shadow Ajoute des ombres à la boîte d’un élément.
lister en les séparant par des virgules « , ».
                                                                              display       Spécifie le comportement d'affichage d'un élément
                                                                                            (inline ; block ; inline-block).

Propriétés de mise en forme du texte                                          top Spécifie la position verticale, par rapport au haut,
                                                                                                   d'un élément positionné.
font-family       Spécifie les noms de polices possibles par ordre de
                  préférence.                                                               Spécifie la position verticale, par rapport au bas,
                                                                              bottom        d'un élément positionné.
                  Spécifie la manière dont les caractères d’un texte
font-weight       doivent être affichés (bold ; bolder ; lighter).            left Spécifie la position horizontale, par rapport à la
                                                                                                   gauche, d'un élément positionné.
font-style        Spécifie le style d'un texte (italic).

font-size         Spécifie la taille d'une police.                            right Spécifie la position horizontale, par rapport à la
                                                                                                   droite, d'un élément positionné.
font Super-propriété de font. Combine font-family, font-
                     weight, font-style, font-size.                                         Spécifie le comportement du contenu lorsqu’il

text-align        Spécifie l'alignement horizontal d’un texte (left ;         overflow      déborde de la boîte d'un élément (visible ;
                  center ; right ; justify).
                                                                                            hidden ; clip ; scroll ; auto).

text-shadow Définit une ombre au texte.                                       opacity       Définit le niveau de transparence.

text-             Spécifie la façon de transformer les caractères d’un        Propriétés des bordures
transform         texte en majuscules ou en minuscules (uppercase ;
                  lowercase ; capitalize).                                    border-color Définit la couleur des bordures d'un élément.

color             Spécifie la couleur du texte.                               border-style Définit le style des bordures d'un élément.

                                                                              border-radius Définit le rayon des coins arrondis d’un élément.

Propriétés des listes                                                         border-width  Définit la largeur des bordures d'un élément
                                                                                            (medium ; thin ; thick ; valeur en px).
                      Définit le type de marqueur d’éléments de liste
list-style-type       (circle; square ; upper-roman ; lower-alpha).           border        Super-propriété de bordure. Combine border-
                                                                                            color, border-style, border-width, border-radius.
                      Spécifie la position des marqueurs d'éléments
list-style-position   d’une liste à puces (outside ; inside).                 Transition
                                                                              transition-delay
list-style-image      Spécifie une image comme marqueur d'éléments            transition-duration   Spécifie le délai nécessaire avant que la
                      de liste.                                               transition-property   transition commence.
                                                                                                    Spécifie la durée de la transition.
list-style            Super-propriété de liste. Combine list-style-type,      transition            Spécifie les propriétés CSS sur lesquelles
                      list-style-position, list-style-image.                                        l'effet de transition sera appliqué.
                                                                                                    Super-propriété de transition. Combine
Propriétés d’arrière-plan                                                                           transition-property, transition-duration et
                                                                                                    transition-delay.
background-color Définit la couleur d'arrière-plan d'un élément.

background-image       Définit une image d'arrière-plan pour un
                       élément.

background-repeat      Définit la façon dont une image d’arrière-plan est     Animation              Spécifie les états clés de l'animation.
                       répétée (repeat ; repeat-x ; repeat-y).                @keyframes:            Spécifie le nom de l'animation.
                                                                              animation-name         Spécifie le délai nécessaire avant que
background-size        Spécifie la taille d’une image d'arrière-plan.                                l’animation commence.
                                                                              animation-delay        Spécifie la durée de l’animation.
background             Super-propriété d’arrière-plan. Combine                                       Spécifie le nombre de répétition de
                       background-color, background-image,                    animation-duration     l'animation.
                       background-repeat                                      animation-iteration-   définit la direction de l'animation
                       background-size.                                       count                  Super-propriété de l’animation. Combine
                                                                              animation-direction    animation-name , animation-duration,
Transformation                                                                                       animation-delay, animation-iteration-count
                                                                              animation              et animation-direction.
transform         Applique un effet de transformation 2D ou 3D à un
                  élément (rotate(), skew(), scale(), translate()).

Propriétés des images

filter           Définit des filtres sur un élément (blur() ; grayscale() ;
                 invert()).
                                                                              Important : pour exprimer les mesures des dimensions, se limiter
                                                                              aux unités (pixel et %).
```

## [Création des sites web interactifs] HTML5  Annexe 2025

```text
Annexe HTML5

Eléments de 1er niveau                                                Conteneurs

<html>        Représente la racine d'un document HTML.                <span>     Regroupe des éléments dans un bloc de contenu.
                                                                      <div>
<head>        Conteneur de métadonnées placé entre la   balise                   Grouper plusieurs éléments Html de type block.
<body>        <html> et la balise <body>.                             <iframe>
              Définit le corps du document.                                      Définit un cadre en ligne.
                                                                                 Attributs : src, name.

Eléments d’en-tête                                                    Listes

<link>        Définit la relation entre le document actuel et une     <ul>         Définit une liste à puces.
              ressource externe.                                      <ol>
<meta>        Attributs : href, rel , type                            <li>         Définit une liste ordonnée.
<script>      Définit les métadonnées du document.                                 Attributs : reversed, type, start.
<style>       Attributs : charset, name, content.                                  Définit un élément dans une liste.
              Intègre un script côté client (JavaScript).
<title>       Attributs : src, type.                                  Tableau    Définit un tableau.
              Définit les informations de style (CSS) pour un                    Définit l’entête d’un tableau.
              document.                                               <table>    Définit le corps d’un tableau.
              Attributs : type, media.                                < thead>   Définit le pied d’un tableau.
              Définit le titre du document.                           <tbody>    Définit une légende de tableau.
                                                                      < tfoot>   Définit une ligne dans un tableau.
Eléments de structuration d’une page web                              <caption>  Définit une cellule d'en-tête dans un tableau.
                                                                      <tr>       Définit une cellule dans un tableau.
<header>      Conteneur pour le contenu d’introduction ou un          <th>
<nav>         ensemble de liens de navigation.                        <td>
              Définit un ensemble de liens de navigation.

<footer>      Définit un pied de page pour un document ou une
<section>     section.
              Définit une section dans un document.

<article> Spécifie un contenu indépendant et autonome.                Evènements

<aside>       Définit un contenu en dehors du contenu principal.      onblur       Se déclenche au moment où l'élément perd le focus.
<main>        Souvent placé sous forme de barre latérale.
              Définit le contenu principal d'un document.             onclick      Se déclenche lors d’un clic sur l’élément.

Eléments de structuration de texte et média                           onfocus      Se déclenche au moment où l'élément obtient le
                                                                      oninput      focus.
<cite>        Définit le titre d'une œuvre.                           onload       Se déclenche dès que la valeur d'un élément a
                                                                      onmouseover  changé.
<p>           Définit un paragraphe.                                  onmouseout   Se déclenche lorsque la page est complètement
                                                                      onplay       chargée.
 <source>     Spécifie plusieurs ressources multimédias pour les      onpause      Se déclenche lorsque le pointeur de la souris
              éléments multimédias.                                   onsubmit     survole l’élément.
 <hn>         Attributs : src, type, media.                                        Se déclenche lorsque le pointeur de la souris sort
 <hr>         Définit un titre de niveau n (de 1 à 6).                             de l’élément.
 <img>                                                                             Se déclenche lorsque la lecture d’un fichier
 <figure>     Définit une rupture thématique sous forme de ligne                   audio/vidéo commence.
<figcaption>  horizontale.                                                         Se déclenche lorsqu’ un élément audio/vidéo est
 <audio>      Intègre une image.                                                   mis en pause.
 <video>      Attributs : src, alt.                                                Se déclenche lorsqu'un formulaire est soumis.
 <a>          Spécifie un conteneur autonome qui peut contenir
 <br>         divers éléments.                                        onchange     Se déclenche lorsque la valeur d’un élément est
 <address>    Définit une légende pour un élément <figure>.           onkeydown    modifiée.
 <output>                                                             onkeyup      se déclenche lorsqu'une touche du clavier est
 <mark>       Intégrer du contenu sonore dans un document.                         pressée.
              Attributs : controls, src.                                           Se déclenche lorsqu'une touche est relâchée.
 <details>    Intègre du contenu vidéo dans un document.
<summary>     Attributs : controls, src.                              Attributs globaux
              Définit un lien hypertexte via l’attribut href.
              Attributs : href, target.                               class Spécifie un nom de classe pour un élément.
              Définit un retour à la ligne.
                                                                      hidden Renseigne la visibilité d'un élément.
              Définit les coordonnées de l'auteur/propriétaire d'un
              document ou d'un article.                               id         Spécifie un identifiant unique pour un élément HTML.

              Définit le texte qui doit être marqué ou mis en         lang       Spécifie la langue du contenu de l'élément.
              surbrillance.
              Spécifie des détails supplémentaires que l’utilisateur  style      Spécifie un style en ligne.
              peut ouvrir et fermer à la demande.
              Attribut : open.                                        title Spécifie des informations supplémentaires sur un élément.
              Définit un en-tête visible pour l'élément <details>.

Eléments de formulaire                                Attribut  Valeurs possibles
                                                       action
<form> Crée un formulaire HTML.                        method   "get" , "post"
                                                       target   "_self”, "_blank", "_parent", "_top”, "iframeName"

<fieldset>  Regroupe des éléments liés dans
<legend>    un formulaire.
<label>     Définit une légende pour
            l'élément <fieldset>.
            Définit un libellé pour un élément
            graphique.

                                                      Types d'élément        Attributs génériques                 Attributs
                                                                                                                 spécifiques

<input> Définit un champ de saisie.                   button, reset, submit  name, value, disabled
                                                      text, email, tel
                                                      password               name, value, placeholder,           min, max
                                                      number, range          readonly, required, disabled, list  min, max
                                                      date, time             name, value, placeholder,
                                                                             readonly, required, disabled
                                                                             name, value, readonly, required,
                                                                             disabled

                                                                             name, value, required, disabled

                                                      checkbox, radio        name, value, required, disabled Checked

                 Définit une zone de saisie de texte  Attributs : name , cols, rows, readonly , required , disabled , placeholder,
<textarea> multilignes.
                                                      maxlength.

<select>    Définit une liste déroulante.             Attribut : selected
<datalist>
<option>    Spécifie une liste d'options
            prédéfinies connectée à un
            élément <input>.

            Définit une option dans une liste
            de sélection.
```

## [Création des sites web interactifs] TP1(html-css)

```text
Création des sites web interactifs                                     Niveau : 4ème SI

                                    TP N° 1 : Rappel HTML5 & CSS3

    Objectifs
          Structure de base d’une page web
          Les titres, les paragraphes, les listes, les images, les liens, …
          Décomposition d’une page web (header, nav, footer, section, article, …)
          La mise en forme avec CSS.

    Important
• Créer un dossier nommé « HTML_CSS » sur le disque C : et y enregistrer tous les fichiers solution.
• Télécharger le fichier « Ressources1.rar » et extraire son contenu dans le dossier de travail.
• Toutes les pages doivent être reliées à la feuille de style « mesStyles.css ».

Contexte du site
Pour promouvoir ses services, la salle de sport « Body Fitness » souhaite mettre en place un site web composé des
pages suivantes :

    • Index.html
    • Accueil.html
    • Exercices.html
    • Abonnement.html.

Partie 1 :
    1) Créer la page principale du site index.html tout en respectant la disposition suivante (4 zones).

Sachant que :

• Zone 1 : est un élément <header> représentant l’entête de la page et qui contient un titre niveau 1 : « Ta
    seule limite, c'est toi-même ».

• Zone 2 : est un élément <nav> contenant le volet de navigation. Elle contient la liste des liens hypertextes
    suivants :

               o  Accueil : lien vers la page « accueil.html »

               o  Exercices : lien vers la page « exercices.html »

               o  Abonnement : lien vers la page « abonnement.html ».

                                    1

Création des sites web interactifs                         Niveau : 4ème SI

• Zone 3 : est un élément <section> qui constitue la zone d’affichage des différentes pages et contient par
    défaut la page « accueil.html ».

• Zone 4 : est un élément <footer> représentant le pied de la page. Elle est composée d’un/une :

o Titre niveau 2 : « Body Fitness »
o Adresse : «Boulevard Farhat Hached, Tunis 71 456 789 ».

2) Créer la feuille de styles « mesStyles.css » puis saisir le code CSS nécessaire pour appliquer à la page index.html
les règles suivantes :

Élément                             Mise en forme
Body
Zone 1 (header)                     Largeur : 80% ; élément centré.

Titre niveau 1 dans Zone 1          Hauteur : 150 px, contenu centré, marge bas : 5 px ; image d’arrière-plan :
                                    logo.jpg, pleine largeur, sans répétition.
Elément Span dans titre h1          Police Cambria, Taille :50 px ; majuscules ; couleur de texte : white ;couleur
ou h2                               d’arrière-plan rgba(48, 48, 48, 0.5), marge interne haut : 50 px.
Zone 2 (nav)
Liste non ordonnée (Zone 2)         Couleur : rouge.
Lien hypertexte (Zone 2)
                                    Largeur : 20% ; hauteur : 450 px ; marge externe bas : 5 px ; contenu centré ;
                                    couleur de fond : silver.
                                    Sans puces ; marges internes et externes : 0 px.

                                    non souligné ; taille 20 px ; marges 20 px ; couleur : noir ; au survol : couleur de
                                    fond whitesmoke

Zone 3 (section)                    Largeur : 79% ; hauteur 450 px ; couleur de fond : beige.
Cadre interne (iframe)
Zone 4 (footer)                     Largeur : 100% ; hauteur : 100% ; ombre : 5px 3px 5px couleur rouge

                                    Largeur : 100% ; Police Cambria ; contenu centré ; couleur de fond : #333 ; couleur
                                    de texte : white ;marges internes : verticales 20 px, horizontales 5 px.

Partie 2 :

     1. Éditer la page accueil.html et ajouter la balise manquante pour relier la page avec la feuille de style
          mesStyles.css.

     2. Ajouter dans mesStyles.css le code CSS nécessaire afin d’obtenir le même résultat que celui indiqué
          (Résultat final).

                                    2

Création des sites web interactifs     Niveau : 4ème SI

                                    3
```

## [Création des sites web interactifs] TP2(html-css)

```text
Création des sites web interactifs                                               Classe : 4ème SI02

                                  TP N° 2 : HTML5 & CSS3

Objectifs
      Les tableaux, Les médias (images, figure, vidéo, audio)
      La mise en forme avec CSS.

Contexte du site
Pour promouvoir ses services, la salle de sport « Body Fitness » souhaite mettre en place un site web composé des
pages suivantes :

    • Index.html
    • Accueil.html
    • Exercices.html
    • Abonnement.html.

1) Créer la page Exercices.html qui contient :

• un titre niveau 1 : « Nos Exercices ».

• une liste numérotée :

                   1. Cardio
                   2. Fitness
                   3. Musculation
                   4. Exercices musculation
• Le tableau suivant :

                                                   Cardio

L'espace cardio-training est équipé par des rameurs,  <image : cardio.jpg>
vélos, elliptiques, tapis de course, etc pour
développer votre endurance, perdre du poids et
améliorer votre condition physique.

                                                Fitness

Composé de 2 salles de cours et une salle RPM, tous <image : fitness.jpg>
les cours sont encadrés par des professionnels.

                                                         Musculation

L'espace musculation pour un entretien physique       <image : musculation.jpg>
général, l'augmentation de la masse musculaire
ainsi qu'une bonne apparence esthétique avec des
poids, haltères, banc de musculation...

 Une vidéo « exercice.mp4 »

                                                1

Création des sites web interactifs                                                  Classe : 4ème SI02

2) Dans le fichier « mesStyles.css », saisir le code CSS nécessaire pour appliquer à la page Exercices.html les règles
suivantes :

               Élément                                                      Mise en forme
Titre1                              Contenu centré, taille 50px
Tableau, ligne, cellule             Largeur de bordure 2px, style de bordure continu, border-collapse :collapse

Lignes du tableau contenant les     taille 20 px, Gras, arrière-plan : Lightyellow
titres (musculation, fitness,
cardio)                             Largeur : 600px, hauteur : 500px
image                               Elément centré, dimensions : 300 × 150px

Vidéo

Titre h2                            Marges externes : 0 px.

3) créer les liens hypertextes suivants :
              Lien vers la section cardio dans le tableau à partir de de mot cardio dans la liste
                  numéroté.
              Lien vers la section fitness dans le tableau à partir de de mot fitness dans la liste
                  numéroté.
              Lien vers la section musculation dans le tableau à partir de de mot musculation
                  dans la liste numéroté.
              Lien vers la vidéo à partir de de mot exercices musculation dans la liste
                  numéroté.

4) En utilisant des règles css, appliquer les filtres suivants aux images :
     Image cardio : filtre blur de 5px
     Image fitness : filtre grayscale de 100%
     Image musculation : filtre invert de 100%

5) Appliquer les règles css suivants afin de rendre :
     Les liens hypertextes non visité avec couleur vert
     Les liens hypertextes visité avec couleur rouge et non souligné
     Les liens hypertextes active avec couleur jaune et taille 30px

                                    2
```

## [Création des sites web interactifs] TP3(html-css)

```text
Création des sites web interactifs                                          Classe : 4ème SI02

Objectifs                           TP N° 3 : HTML5 & CSS3
      Les formulaires
      La mise en forme avec CSS.

Contexte du site
Pour promouvoir ses services, la salle de sport « Body Fitness » souhaite mettre en place un site web composé des
pages suivantes : Index.html, Accueil.html, Exercices.html, Abonnement.html.
Dans la suite, on s’intéresse à la page Abonnement.html.

1) Créer la page Abonnement.html qui contient le formulaire suivant :

2) Dans le fichier « mesStyles.css », saisir le code CSS nécessaire pour appliquer à la page abonnement.html les
règles suivantes :

       Élément                                                              Mise en forme

form                                Largeur 500px, élément centré, Largeur de bordure 3px, style de bordure
label                               continu, marges interne 20px
                                    Display :inline-block, largeur 200px, margin 10px, Gras

Zone de saisie                      taille 20 px, arrière-plan : Lightblue

Bouton valider/annuler              , Largeur de bordure 2px, style de bordure continu, arrière-plan : Lightgreen

                                    1
```

## [Création des sites web interactifs] TP5 HTML

```text
TP 4( HTML5 et CSS3)

                                   Les balises sémantiques

Le responsable du service informatique de l'espace JULIETTE se propose de développer un site web
afin de gérer les locations des robes.
NB:
✓ Toutes les règles CSS définissant des styles de mises en forme doivent être enregistrées dans le fichier
"styles.css".

Travail demandé :

1- Créer la page "index.html" comme illustrée ci-dessous :

Sachant que :

Zone 1 Représente l'entête du site, contient un titre de niveau 1"Espace JULIETTE".

Zone 2  Représente le volet de navigation. Elle contient les liens hypertextes suivants :
             Accueil : servira de lien vers la page "accueil.html"
Zone 3       Location Robe : servira de lien vers la page "location.html"
Zone4        Liste Robe : servira de lien vers la page "robe.html"

        Représente la section où se fait l'affichage des pages web. Elle contient par défaut la
        page "accueil.html".
        Contient les informations de contact : Téléphone :75 600 300 et lien vers la page instagram

2- Appliquer à la page "index.html" la mise en forme suivante :

les corps des pages web :   Un arrière-plan de couleur #f5f7ec,
les entêtes :               Les polices Arial, "sans-serif" avec une taille de 14px,
                            Une marge extérieure nulle.
                            Largeur 100%
                            Un Arrière-plan : couleur de votre choix contenant l'image

                           "logo.jpg"qui ne devra pas se répéter
                            Texte centré ;
                            Une bordure inférieure d'épaisseur 2 pixels.
                            Opacité de 50%
                            marge extérieur bas de 5px

Titre de niveau 1 :             Texte en majuscule gras et centré de taille 36px
Volet de navigation :
Section :                        Largeur de 20% et hauteur de 450px,
iframe :
pied de page (footer) :          Couleur d’arrière-plan à votre choix

Liens hypertextes :              Marge extérieur bas de 5px

                                 Largeur de 78% et hauteur de 450px,

                                 Couleur d’arrière-plan à votre choix

                                 Largeur : 100% ;
                                 Hauteur : 100px.
                                 Bordure arrondi de 5px ;
                                 Un ombrage de 5px horizontal et 10 pixels vertical et couleur
                                de votre choix
                                 Largeur : 100%;
                                 Texte : centré et gras
                                 Arrière-plan : couleur de votre choix

                                Marge extérieure bas : 25 px.
                                Appliquer des coins arrondis : 10px ;
                                Marge intérieure : 5px.
                                largeur de 180px.
                                Couleur d’arrière-plan et de texte de votre choix.
                                De taille 20px gras et non soulignés et centré.

3- Créer la page « accueil.html » qui contient :
          une figure formée par trois images « robe1.jpg », « robe2.jpg » et « robe3.jpg » avec une
             légende « Nos collection des robes »
          un résumé de titre « Plus d’infos » et de détails : « Visitez nous dans notre espace situé au
             route de Tataouine km 2 pour bénéficier des promotions et des réductions sur toutes vos
             locations. »

4- Créer la page « location.html » contenant le formulaire suivant :

5- Appliquer les règles CSS suivantes aux éléments du formulaire :

Groupe d’éléments         Bordure solide de 4 pixels et couleur de votre choix
Etiquette (label)         Largeur de 500px
                          Une marge extérieure de 100px en haut et en bas et de 200px sur les côtés
                         largeur 100px,

                          marge extérieur bas 5px

                          affichage sous forme d’un bloc en ligne

légende                   Gras et de taille 18px

6- Appliquer une transformation sous forme d’une inclinaison horizontale de 10 degré et verticale de 5 degré

aux images de la page accueil.

7- Appliquer au titre h1 un agrandissement 2 fois pendant une durée de 5 secondes au survol de la souris.
```

## [Gestion de données] Carte mentale_anomalies

```text
Comment identiﬁer ?               Duplication du nom des                                                                                              comment identiﬁer?
           Deux champs dans la même table portent le même nom.                     champs                                                                                    Absence ou duplication de clé primaire.

                                      Comment corriger ?                                                                                    contrainte d'intégrité                            comment corriger?
         Il faut proposer des noms différents pour chaque champ.                                                                                      de table                             ALTER TABLE nomTable
                                                                                                                                                                    ADD CONSTRAINT PRIMARY KEY (champ1, champ2,....);
                                   Comment identiﬁer ?                       Relation “un à
           La clé étrangère n’est pas présente dans la table ﬁlle.     plusieurs” mal adaptée

                                    Comment corriger  ?                                        en conception  anomalies  en implémentation  contrainte d'intégrité           comment identiﬁer?
              Il faut ajouter une clé étrangère dans la table ﬁlle.                                                                               référentielle        clé étrangère non conforme.

            Comment identiﬁer ? Si deux tables ont une relation         Relation “plusieurs à                                                                                comment corriger?
          “plusieurs à plusieurs”, il doit exister une table qui fait  plusieurs” mal adaptée                                                                             ALTER TABLE nomTable
                                                                                                                                                                    ADD CONSTRAINT FOREIGN KEY
                               référence aux deux tables.                                                                                                           chp1 REFRENCES Table2(chp2) ;

   Comment corriger ? Il faut créer une nouvelle table contenant                                                                            contrainte de domaine                   comment identiﬁer?
       deux clés étrangères, chacune référant aux tables mères.                                                                                                     valeur non conforme (hors plage autorisé).
                                                                       Redondance des
                                  Comment identiﬁer ?                       données                                                                                               ALTER TABLE nomTable
  La même information se répète inutilement dans une colonne.                                                                                                           ADD CONSTRAINT CHECK condition ;

Comment corriger  ? Il faut créer une nouvelle table pour le sujet
en redondance et remplacer les champs concernés dans la table

                           principale par une référence
```

## [Gestion de données] Devoir de contrôle - DC1_th

```text
LYCEE MEDENINE                                 DEVOIR DE CONTROLE N°1
                *****
                                                     Classe : 4ème Sciences de l’informatique 2
S.T.I (THEORIQUE) 2025-2026
                                                      Date : 11-11-2025          Durée : 1h
                *****
Enseignant : Mr. HAMROUN L

Nom et Prénom :………………………………………………………                                     Note :……………………

Exercice 1 : (……/7 points)

    1) En se basant sur les figures Figure 1 (page 5) et Figure 2 (page 5) complétez le tableau suivant,
         en associant chaque numéro indiqué dans l’extrait du fichier "gestion_Menaces.html" avec les
         informations correspondantes :

              Numéro                     Attribut/Element
                 (1)          …………………………………….
                 (2)         ………………………………………..
                 (3)          ……………………………………..
                 (4)         ……………………………………….

2) Pour chacune des propositions d’amélioration suivantes, cocher (X) la réponse adéquate.

a) Pour rendre la zone de saisie "Nom de la menace" non modifiable par l’utilisateur, on ajoute

l’attribut :

              hidden                                  readonly

              disabled                                blocked

b) Pour que les boutons radio fassent partie du même groupe, on leur affecte la même valeur de

l’attribut :

              value                                   id

              name                                    type

c) Pour rendre la zone de saisie "Description" inactive, on ajoute l’attribut :

              inactive                                hidden

              readonly                                disabled

3) Étant donné une feuille de style intitulée "mesStyles.css" contenant des règles CSS, remplir le
    tableau ci-dessous par le rôle de la règle CSS fournie ou par les éléments manquants de la
    règle CSS correspondante à la description donnée.

                Description/Rôle                                               Règle CSS
 Sélecteur qui met en forme les champs de type radio
                                                      . ............................................. {
…………………………………………………………….                                    margin-right: 10px; }
…………………………………………………………….
……………………………………………………………                               #titre{
……………………………………………………………                                   Text-transform:Uppercase;
…………………………………………………………….                                   Transform: translate(200px);

                                                      }

Transition de 3 s qui permet de changer la couleur    #btn {
d’arrière-plan lorsqu’on survole le bouton "Ajouter         background-color: #153354; color: white;
menace" par la souris.                                      border: none; padding: 12px 20px;
                                                            font-size: 15px; border-radius: 6px; width: 100%;

                                                          . ............................................ …………………….;

                                                      }

                                                      ………………………………….. {

                                                            background-color: #0056b3; }

                                                                                                          Page | 1

 Exercice 2 : (………./6 points)

Dans le cadre de la transition vers une mobilité durable, plusieurs villes mettent en place des services
de location de vélos afin de faciliter les déplacements et réduire l’empreinte carbone.
Les vélos loués aux clients sont attachés à une seule station. A la fin de chaque location le client est appelé
à rendre le vélo dans la station de départ.

Soit une première version d’une base de données simplifiée intitulée "BD_BikeRent" décrite
par la représentation textuelle suivante :

            Client (idCl, nomCl, prenomCl, email, telephone)

Version1    Station (idStat, nomStat, capacite, latStat, longStat)
            Velo (codeV, modele, etat, idStat#)

                  Location (idCl#, codeV#, dateHeurDeb, dateHeurFin)
La description des champs des tables de cette base de données est la suivante :

     Champ                Description              Champ                           Description
idCl        Identifiant d’un client              idStat
nomCl       Nom d’un client                      nomStat            Identifiant d’une station
prenomCl    Prénom d’un client                   capacite
                                                                    Nom d’une station
email       Email d’un client                    latStat            Nombre maximal de vélos d’une
                                                                    station
telephone Téléphone d’un client                  longStat           Latitude de la localisation GPS d’une
                                                                    station
codeV       Code d’un vélo                       dateHeurDeb        Longitude de la localisation GPS
modele                                           dateHeurFin        d’une station
            Modèle d’un vélo (City, Electrique,                     Date et heure de début de location
etat        Enfant, Pliant)
            Etat d’un vélo (Disponible, En                          Date et heure de fin de location
            location, En maintenance)

1) Compléter le schéma graphique de la base de données "BD_BikeRent" en liant les tables et
   en indiquant les cardinalités de chaque relation (types de relations).

    Client     Location                              Station                              Velo

idCl        idCl #                               idStat                              codeV
nomCl       codeV #                              nomStat                             modele
prenomCl    dateHeurDeb                          capacite                            etat
email       dateHeurFin                          latStat                             idStat#
telephone                                        longStat

2) En se référant à la représentation textuelle de cette base de données, compléter la colonne "Validité" du
   tableau ci-dessous par "Oui" lorsque la règle de gestion est valide ou par "Non" dans le cas contraire.

                                            Règle de gestion                             Validité
          Un client peut faire plusieurs locations au cours d’une journée.
          Un vélo peut être loué plusieurs fois pour la même date et la même heure.  …………………
          Chaque vélo est associé à une seule station.                               …………………
          Une station regroupe plusieurs vélos.                                      …………………
                                                                                     …………………..

                                                                                                   Page | 2

     3) Pour faciliter la location des vélos, le client n’est pas obligé de rendre le vélo à la même station
        de location. Pour ce faire, le concepteur de la base de données propose de modifier la base de données
        en ajoutant les règles de gestion suivantes :

   ● R1 : Une station peut être le point de départ de plusieurs locations et chaque location a un seul point de
        départ.

   ● R2 : Une station peut également être le point de retour de plusieurs locations et chaque location
        n’a qu’un seul point de retour (ou NULL si elle n’est pas encore terminée).

   ● R3 : Chaque vélo doit contenir l’identifiant de la dernière station où il est stationné.

Proposer une représentation textuelle des tables Vélo, Station et Location, en tenant compte de cette
modification et des règles de gestion R1, R2 et R3.

Station(…………………………………………………………………………………………………….)

Velo (……………………………………………………………………………………………………….)

Location (…………………………………………………………………………………………………..)

Exercice 3 : (................../ 7 points)

       Dans un contexte de gestion environnementale, une organisation souhaite suivre les incidents liés à la
       pollution (déversements chimiques, émissions illégales, etc.) affectant différents sites naturels. Une base de
       données relationnelle simplifiée nommée "BD_Pollution" est proposée pour enregistrer ces incidents, mais
       elle présente des anomalies.
       Schéma textuel de la base de données :

                Incidents (IdInc, Titre, DateInc, Niveau, DescInc, IdCause#)
                Sites (IdSite, NomSite, Etat, IdInc#)
                Causes (IdCause, TypeCause, DescCause)
       Description des champs :

 Champ                                             Description
IdInc      Identifiant unique d’un incident
Titre      Titre de l’incident (ex. : Déversement chimique, Émission toxique)
DateInc    Date de l’incident (type : date)
Niveau     Niveau de gravité de l’incident (Mineur, Modéré, Grave, Critique) Obligatoire
DescInc    Description détaillée de l’incident
IdSite     Identifiant unique d’un site naturel
NomSite    Nom du site (ex. : Forêt de X, Rivière Y)
Etat       État actuel du site (Sain, Pollué, En restauration)
IdCause    Identifiant unique d’une cause
TypeCause  Type de la cause (Industriel, Naturel, Humain,…….)
DescCause  Description de la cause (texte de maximum 100 caractères)

Règles de gestion :

     R1 : Un incident doit être associé à une cause et à au moins un site affecté.
     R2 : Un site peut être affecté par plusieurs incidents différents.
     R3 : Le niveau de gravité d’un incident doit être spécifié avant son enregistrement.

                                                                                            Page | 3

Extrait des tables :

IdInc              Titre         DateInc   Incidents             DescInc        IdCause
    1    Déversement chimique  10/04/2025    Niveau   Fuite d’usine chimique            1
    2    Émission toxique      12/04/2025             Gaz échappé d’une usine           2
    3    Incendie forestier    15/04/2025  Grave      Feu causé par négligence          3

                                           Modéré

 Important : Pour chaque représentation textuelle demandée, indiquez la clé primaire et les clés
 étrangères de chaque table
1. La colonne Niveau de la table Incidents présente une anomalie.

          a) Identifier le type de cette anomalie.
 ................................................................................................................................................................

          b) Parmi les règles R1 à R3, laquelle est non respectée par cette anomalie ?
 ................................................................................................................................................................

2. Examiner la relation entre les tables Incidents et Sites.
     a) Selon le schéma textuel, quel type de relation existe-t-il entre ces deux tables ? Cocher la
         bonne réponse :
                                         Un-à-un
                                        Un-à-plusieurs
                                        Plusieurs-à-plusieurs

     b) Parmi les règles R1, R2 et R3, laquelle est non respectée par cette relation

 ...................................................................................................................................................................

     c) Proposer une correction pour respecter cette règle de gestion en donnant une nouvelle représentation

  textuelle des tables Incidents et Sites ainsi de d’autre nouvelle table.

 ...............................................................................................................................................................................

 ..............................................................................................................................................................................
 .............................................................................................................................................................................
3. Soit un extrait de la table Causes

IdCause  TypeCause     Causes                         2)En examinant cet extrait, on note une redondance au
    1    Industriel         DescCause                   niveau champ TypeCause. Afin d’éviter cette

    2    Industriel   Usine chimique polluante          redondance, le concepteur crée une nouvelle table
    3     Humain                                        intitulé Types qui contient les valeurs distinct du
    4      Naturel    Rejet de gaz non contrôlé
    5     Humain      Feu allumé par un campeur         champ TypeCause et leurs identifiants.
                      éruptions volcaniques
                      le tabagisme

 Proposer une représentation textuelle de chacune des tables Causes et Types qui respecte la relation à établir
entre elles.
…………………………………………………………………………………………………

…………………………………………………………………………………………………

                                                                                                                                                                   Page | 4

                                           Figure1 : Page web gestion des menaces

<h1 id="titre" > gestion des menaces</h1>
<form>
<label >Nom de la Menace :</label>
<input type="text" ..(1).....="Ex : Phishing Email" >
<label>Description :</label>
<..(2)….. cols="100" rows="7" ></..(2)…...>
<label>Type de la Menace :</label>
<input type="text" …(3).. ….="type">
<..(4)….. id ="type">
<option value="Phishing"></option>
<option value="Malware"></option>
<option value="Ransomware"></option>
<option value="Spyware"></option>
</..(4)…….>
<label>Niveau de Risque :</label> <br>
<input type="radio"> Faible
<input type="radio"> Moyen
<input type="radio">Élevé
<input type="radio">Critique
<input type="submit" value="Ajouter la Menace" id="btn">
<input type="reset " value="Annuler ">
</form>

                       Figure 2 : Extrait du code HTML de la page Gestion_Menaces.html

                                                                                        Page | 5
```

## [Gestion de données] Les anomalies dans une BD

```text
Les anomalies dans une base de donnée

    1. Absence ou duplication de clés primaires :

Une clé primaire est un identifiant unique qui permet de distinguer chaque
enregistrement d'une table dans une base de données relationnelle. Elle ne doit jamais
être dupliquée ou laissée vide (valeur nulle).

L'absence de clé primaire ou la duplication de celle-ci dans une table provoque des
anomalies d'intégrité. Cela empêche d'identifier de manière unique chaque
enregistrement, rendant la manipulation des données incohérente. Ces erreurs peuvent
entraîner des incohérences, des problèmes de redondance et des difficultés lors des
requêtes.

Exemple1 :

            idClient Nom Email

            1        Ahmed Ahmed.ah@yahoo.fr

            NULL     Layla Leyla.gz@gmail.com

            3        Omar BejiOmar@outlook.com

Problème :

Ici, un enregistrement (Layla) n'a pas de idClient, ce qui signifie que cet enregistrement
ne peut pas être identifié de manière unique. Cela peut poser des problèmes lorsqu'on
veut mettre à jour ou supprimer cet enregistrement, car on ne pourra pas le retrouver de
manière fiable.

Exemple2:

                  idClient Nom Email

                  1  Ahmed ahmed@mail.com

                  2  Layla layla@mail.com

                  2  Omar omar@mail.com

        Problème :

Ici, les deux enregistrements pour Layla et Omar ont le même ClientID = 2. Cela pose un
problème, car il devient impossible de distinguer ces deux enregistrements lors d'une
requête ou d'une manipulation de données.

    1. Clés étrangères non conformes
Une clé étrangère (ou foreign key) est un champ dans une table qui fait référence à la clé primaire
d'une autre table. Elle établit un lien entre deux tables et garantit l'intégrité référentielle
dans une base de données relationnelle.

L'anomalie des clés étrangères non conformes se produit lorsque la valeur d'une clé

                                                                                                     1

étrangère fait référence à un enregistrement qui n'existe pas dans la table référencée
(celle contenant la clé primaire). Cela brise l'intégrité référentielle, ce qui peut entraîner
des incohérences dans les données.

Exemple

Supposons que nous avons deux tables dans une base de données : Clients et Achats. La table
Achats contient une clé étrangère qui fait référence à la table Clients.

                             Données de la table Clients :

                          IdClient  Nom           Email

                          1         Ahmed         ahmed@mail.com

                          2         Layla         layla@mail.com

                          3         Omar          omar@mail.com

                             Données de la table Achats :

                idClient            Date d'achat                 Quantité
                1                   2024-01-15                   1
                2                   2024-01-20                   2
                4                   2024-02-10                   1
Problème :

Dans la table Achats, la ligne 3 contient une valeur de idClient = 4, mais il n'y a aucun
enregistrement avec ClientID = 4 dans la table Clients. Cela signifie que cet achat fait référence
à un client qui n'existe pas dans la base de données.

    1. Redondance des données :

La redondance des données se produit lorsqu'une information est répétée inutilement dans
une ou plusieurs tables d'une base de données. Cela entraîne une duplication des
informations, ce qui est inefficace et peut causer des incohérences et des anomalies de
mise à jour.
Les bases de données relationnelles visent à minimiser cette redondance en normalisant
les données (en les organisant dans des tables distinctes reliées par des clés primaires et
étrangères). Lorsque cette normalisation n'est pas respectée, les mêmes données peuvent
apparaître plusieurs fois, ce qui crée des problèmes.

Exemple

Prenons l'exemple d'une base de données qui gère des informations sur des clients, des
produits et des achats. Si toutes ces informations sont stockées dans une seule table,
cela peut entraîner une redondance.

                                    Table Achats:

NomClient  Email                    NomProduit              PrixProduit    DateAchat
Ahmed      ahmed@mail.com           Ordinateur portable     800            2024-01-10

Layla      layla@mail.com           Smartphone              500            2024-01-15
                                    Smartphone
Ahmed      ahmed@mail.com                                   500            2024-02-05

Problème de redondance :

                                                                                                    2

 Les informations sur Ahmed (son nom et son email) sont répétées dans chaque
    ligne où il a effectué un achat.

 Chaque fois qu'Ahmed achète un produit, son nom et son email doivent être
    répétés, ce qui entraîne une duplication des informations.

 Cela peut poser des problèmes lorsque les informations de Ahmed changent (par
    exemple, s'il change d'email). Il faudra mettre à jour chaque ligne où ses
    informations apparaissent, ce qui peut entraîner des incohérences si certaines
    lignes ne sont pas mises à jour correctement.

Solution : Normalisation

Pour résoudre ce problème de redondance, la base de données doit être normalisée. La
normalisation consiste à décomposer une grande table en plusieurs tables plus petites afin de
minimiser la redondance.

Dans cet exemple, nous pouvons diviser la table Achats en plusieurs tables : Clients,
Produits, et Achats, tout en reliant les tables par des clés étrangères.

                          Table Clients (normalisée) :

                    idClient  Nom                         Email

1                             Ahmed  ahmed@mail.com

2                             Layla  layla@mail.com

                          Table Produits (normalisée) :

     idProduit                                NomProduit            Prix
101                           Ordinateur portable                800
102                           Smartphone                         500
103                           Clavier mécanique                  100

         idClient#        Table Achats (normalisée) :                 Date d'achat
1                                                         2024-01-10
2                                      idProduit#         2024-01-15
1                            101                          2024-02-05
                             102
                             103

Résultat :
       Les informations sur les clients sont stockées une seule fois dans la table Clients.
       Les informations sur les produits sont également stockées une seule fois dans la table
           Produits.
       La table Achats ne contient que des références aux idClient et idProduit,
           sans redondance des données.

     2. Violation des contraintes de domaine :

Une contrainte de domaine est une règle qui impose des restrictions sur les valeurs
pouvant être stockées dans une colonne d'une table. Ces contraintes assurent que les
données respectent des critères spécifiques, tels que le type de données, la plage de
valeurs, ou des formats spécifiques.

                                                                                                3

La violation des contraintes de domaine se produit lorsqu'une valeur insérée dans une
colonne ne respecte pas ces règles. Cela peut entraîner des incohérences dans la base
de données et des erreurs lors des requêtes ou des mises à jour.

Exemple

Imaginons une base de données qui gère les informations sur des étudiants et qui contient
une table appelée Étudiants. Supposons que nous avons les contraintes suivantes pour les
colonnes de cette table :

          ID : entier positif.
          Âge : entier devant être compris entre 18 et 50 ans.
          Email : doit respecter un format d'email valide *****@****.*****

         ID  Nom     Âge                    Email
                   20     ahmed@mail.com
         1 Ahmed   17     layla@mail.com
                   30     omar@mail.com
         2 Layla   23     mounir@mail@com

         -3 Omar

         4 Mounir

Problèmes de violation des contraintes de domaine :

1. Âge de Layla :
         o Layla a un âge de 17, ce qui ne respecte pas la contrainte d'âge qui
             exige que les étudiants soient âgés de 18 à 25 ans.

2. ID d'Omar :
         o L’ID de Omar est -3, ne respecte pas la contrainte que l’ID doit être un entier positif.

3. Email de Mounir :
         o L'email de Zara, zara@mail@com, ne respecte pas le format d'un
             email valide (il contient un @ supplémentaire)

                                                                                                     4
```

## [Gestion de données] Notion d'une BD

```text
Prof : HAMROUN.L                      classe : 4ème SI

           Notion de base de données

I- Les bases de données : les notions de base

1. Définition
Une base de données est une collection de données structurées, persistantes, non redondante
stockés ensemble pour servir une ou plusieurs domaines du monde réel.
Exemple :
Base de données « Gestion-lycée » regroupe toutes les données concernant les enseignants, les
élèves, les matières etc… 2. Avantages d'une BD

a. centralisation
Les données peuvent être utilisées par plusieurs programmes et plusieurs utilisateurs.
b. Indépendance entre données et programmes:
Dans une base de données, les données sont décrites indépendamment des programmes. Ce qui
n'est pas le cas avec les fichiers.
c. Intégration des liaisons entre les données
Les relations entre les données font partie de la base de données et non pas des programmes. d.
Intégrité de données :

Un ensemble de règles qui doivent être vérifié pour assurer la cohérence de la base. e.
Concurrence d'accès

Plusieurs utilisateurs peuvent Accéder simultanément à la BD

                                                             2

Prof : HAMROUN.L  classe : 4ème SI

          Notion de système de gestion de bases de données

1. Définition d’un SGBD

Un SGBD (Système de Gestion de Base de Données) est un logiciel qui permet de créer, modifier,
interroger et administrer une base de données.

I. Les fonctions d’un SGBD

1. Définition de données (LDD)
Un SGBD permet la description des :

       - Entités : élève, classe,…
       - Propriétés ou attributs de l’entité : exemple : date de naissance d’un élève, effectif d’une

           classe,….
       - Liens entre les entités : exemple un élève est inscrit dans une classe,…
       - Contraintes : exemple l’effectif d’une classe de baccalauréat ne doit pas dépasser 30 élèves.

           Pour assurer cette fonction, les SGBD offrent un langage spécifique nommé langage de
           définition de données (LDD).
2. La manipulation des données (LMD)
Les SGBD offrent des capacités d’insertion, recherches, modification et de suppression de
données grâce à un langage dit « langage de manipulation des données (LMD).

Exemple : - insertion d’un nouvel élève.
               - modification de l’adresse d’un élève suite à un déménagement. -
                   la recherche de la moyenne d’un élève.

                                                             3

Prof : HAMROUN.L     classe : 4ème SI

3. L’intégrité des données

Il s’agit d’assurer que les contraintes (règles) d’intégrités définies par le LDD soient respectées à
chaque manipulation de la base de données.

Exemple : l’âge d’un élève de bac ne doit pas dépasser 23 ans, ou une adresse e-mail doit contenir le
caractère @ ….
4. La gestion d’accès concurrents :

Le SGBD gère l’accès simultané des utilisateurs à la base de données. Le SGBD doit offrir des
mécanismes de gestion des conflits d’accès. (Autorisation des accès multiples en consultation,
verrouillage lors d’accès en modification….).
Exemple : : lors de la mise à jour des données concernant un élève, le SGBD interdit la
modification de ces données par autre utilisateurs non autorisés.
5. La confidentialité :

Tous les utilisateurs d’une base de données ne sont pas supposés pouvoir consulter ou modifier
toutes les informations donc il faut établir des règles de droit d’accès et de modification de
données par le biais des mots de passe et des privilèges d’accès.

Exemple : Seul le directeur peut changer l’affectation d’un élève d’une classe à une autre.

6. La sécurité de fonctionnement :

Offrir des mécanismes de récupération des données comme la journalisation et les procédures
de reprise après panne en cas d’incident matériel ou logiciel.

Exemple : sauvegarde de la base de données une fois par semaine.

II. Les principaux « SGBD » :

     MySQL, MS.Access, Oracle…

                  4

Prof : HAMROUN.L     classe : 4ème SI

                  5
```

## [Gestion de données] serie 4_BD_LDD

```text
4ème SI                                           Gestion de données

            Série N : 4 Création et Modification de la structure d’une base de données

   Exercice 1

   Dans le cadre de la modernisation de l’agriculture, une entreprise utilise
   des drones pour surveiller les champs, effectuer des pulvérisations de
   produits phytosanitaires, et analyser la santé des cultures. Vous êtes
   chargé d'implémenter une base de données pour gérer les drones agricoles,
   les missions qu'ils effectuent, et les parcelles agricoles.
   Ci-dessous, les requêtes SQL de création des tables appropriées.

   CREATE TABLE Drone (
    numero_serie VARCHAR(20) PRIMARY KEY,
    modele VARCHAR(50) NOT NULL,

   capacite_charge DECIMAL(5,2) CHECK (capacite_charge > 0));

   CREATE TABLE Mission (
   mission_id INT PRIMARY KEY,
   duree_minutes INT NOT NULL,
   produit_utilise VARCHAR(100),
   drone_numero_serie VARCHAR(20) NOT NULL,
   FOREIGN KEY (drone_numero_serie) REFERENCES Drone(numero_serie) );

   CREATE TABLE Parcelle (                           ('Céréales',  'Légumes',
   parcelle_id INT PRIMARY KEY,
   superficie DECIMAL(5,2) CHECK (superficie > 0),

    type_culture VARCHAR(50) CHECK (type_culture IN
   'Fruits', 'Autre')),

    localisation VARCHAR(100) );

   CREATE TABLE Mission_Parcelle (                             DELETE CASCADE,
   mission_id INT,                                             ON DELETE CASCADE);
   parcelle_id INT,
   PRIMARY KEY (mission_id, parcelle_id),
   FOREIGN KEY (mission_id) REFERENCES Mission(mission_id) ON
   FOREIGN KEY (parcelle_id) REFERENCES Parcelle(parcelle_id)

   On se référant sur les requêtes SQL si dessous :

   1- Compléter le tableau suivant en mettant croix (X) dans la bonne colonne

   Proposition                               Vrai Faux

   Un drone peut avoir plusieurs missions

   Dans une mission on peut avoir plusieurs
   drones

   La relation entre les tables mission et
   parcelle est de type m-n

   2- On donne les règles de gestion :

             R1 Chaque drone doit avoir un numéro de série unique.
             R2 La localisation doit être obligatoire.
             R3 La durée de la mission doit être positive.
             R4 Si un drone, est supprimé, les associations correspondantes

                 dans la table Mission doivent être supprimées automatiquement.
             R5 La capacité de charge doit être positive.
   En se basant sur ces règles de gestion compléter le tableau suivant :

   Numéro de la règle de gestion non         Requête SQL correspondante
   respectée

1

   4ème SI                                     Gestion de données

   Exercice 2

   Soient les requêtes en SQL suivantes permettant la création des tables
   ESPECE et CATEGORIE d’une base de données relative à la gestion des espèces
   d’animaux en voie de disparition

   CREATE TABLE ESPECE(                        CREATE TABLE CATEGORIE(
   Idespaece VARCHAR(8),                       Idcategorie VARCHAR(4),
   Nomespece VARCHAR(25) NOT NULL,             Nomcategorie VARCHAR (30),
   Nombrerestant int CHECK(nombrerestant>=0),  Description VARCHAR (10),
   Agemoyen int,                               PRIMARY KEY(Idcategorie)) ;
   PRIMARY KEY(Idespece)) ;

   a) Déduire la représentation textuelle de la table espece
   b) Utiliser la liste des types de contraintes ci-dessous pour compléter
   le tableau par le type de la contrainte correspondante à chaque
   proposition :
   Types de contraintes :de table/de domaine/d’integrité référentielle

                               proposition                     Type de contrainte
   PRIMARY KEY(idespece)                       Contrainte……………………………………………………………

   Nom espece VARCHAR(50) NOT NULL             Contrainte……………………………………………………………

   Nombrerestant int CHECK (nombrerestant>=0) Contrainte……………………………………………………………

      c) Il s’est avéré que la taille du champ description de la table
      CATEGORIE ne suffit pas pour contenir les données nécessaires.
      Écrire en SQL la requête permettant de modifier cette taille à 100
      caractères
      d) Soit la règle de gestion suivante : "une espece appartient à une
      seule catégorie"
      Ecrire en SQL la (ou les) requêtes permettant de prendre en compte cette
      règle
      e) Nomcategorie est une chaine qui commence par une lettre Majuscule.
      Ecrire la requête SQL

   Exercice 3

   Soient les requêtes SQL présentées ci-dessous permettant de créer les
   tablesDEPARTEMENT et EMPLOYE :

   CREATE TABLE DEPARTEMENT (                ON DELETE CASCADE,
   IdDeptIntPRIMARY KEY,                     AND SalEmp< 3000),
   NomDeptVarchar(20) UNIQUE);

   CREATE TABLE EMPLOYE (
   IdEmp Int PRIMARY KEY,
   NomEmp Varchar(30) NOT NULL,
   IdDept Int REFERENCES DEPARTMENT(IdDept)
   SalEmp Decimal(12,3) CHECK (SalEmp> 1000
   SitEmp Char(1) DEFAULT 'T');

2

   4ème SI                                              Gestion de données

                            Description des colonnes des tables

   Nom colonne Description       Nom colonne Description

   IdDept   Identifiant d'un     NomEmp Nom et prénom d'un employé
            département

   NomDept Nom d'un département  SalEmp Salaire d'un employé

   IdEmp    Identifiant d'un     SitEmp  Situation d'un employé
            employé                      ('T':titulaire; 'S':Stagiaire)

   1) Écrire la représentation textuelle des requêtes ci-dessus

           …………………………………………………………………………………………………………………………………………………………………….

           …………………………………………………………………………………………………………………………………………………………………….

   2) En s'appuyant sur les requêtes données ci-dessus, et pour
       chacune des propositions du tableau ci-dessous, répondre par la
       lettre (V) si la proposition est correcte ou par la lettre (F)
       dans le cas contraire. Justifier votre réponse par la clause de
       la contrainte correspondante.

               Proposition                              Réponse  Justification par la
                                                         (V/F)         clause de la
                                                                         contrainte

                                                                     correspondante

   La suppression d'un enregistrement de la table
   DEPARTEMENT entraine la suppression automatique des
   enregistrements qui lui correspondent de la table
   EMPLOYE.

   Il est possible d'insérer un nouvel enregistrement
   dans la table EMPLOYE dont l'identifiant de
   l'employé existe déjà dans cette table.

   Il est possible d'insérer un nouvel enregistrement
   dans la table EMPLOYE dont l'identifiant du
   département n'existe pas dans la table DEPARTEMENT.

   Il est possible d'insérer un nouvel enregistrement
   dans la table EMPLOYE dont le salaire est de 5000
   Dinars.

   Il est possible d'insérer un nouvel enregistrement
   dans la table DEPARTEMENT dont le nom du
   département existe déjà dans cette table.

   Il est possible d'insérer un nouvel enregistrement
   dans la table EMPLOYE sans saisir le nom et le
   prénom de l'employé.

   Exercice 3

   Afin de gérer la publication et l’évaluation des livres électroniques
   (ebook), on se propose de concevoir une base de données respectant les
   règles de gestion suivantes :

                                          Les règles de gestion

               R1 : Un ebook est rédigé par un seul auteur.
               R2 : Un auteur peut rédiger plusieurs ebook

               R3 : Un évaluateur ne peut évaluer le même ebook
               qu’une seule fois.
               R4 : Un ebook peut être évalué par plusieurs
               évaluateurs.

3

   4ème SI                                           Gestion de données

   Les champs des tables de la base sont décrits dans les tableaux suivants :

   Champ     Description                    Champ    Description
   idEval    Identifiant d’un évaluateur.   datePub  Date de publication d’un
                                                     ebook.
   nomPrenEval Nom et prénom                url      Lien de téléchargement d’un
                                            prix     ebook.
   telEval   Numéro de téléphone            idAut    Prix de vente d’un ebook.

   dateEval  Date d’évaluation d’un                  Identifiant d’un auteur.
             ebook.

   noteEval  Note d’évaluation attribuée    nomPrenAut Nom et prénom d’un auteur
             à un ebook (de 1 à 5).

   isbn      Identifiant d’un ebook.        telAut   Numéro de téléphone.

   titre     Titre d’un ebook.              mailAut  Adresse mail d’un auteur.

   1) Il s’est avéré qu’il est nécessaire   de classifier les évaluateurs selon

   une spécialité (Exemples : informatique, mathématique, biologie, etc.).

   Pour ce faire, on se propose d’ajouter une table nommée Spécialité dont les

   champs sont : idSpec comme identifiant, libSpec comme libellé et descSpec

   comme description de la spécialité. Et ceci, en respectant la nouvelle

   règle de gestion suivante :

           R5 : Un évaluateur admet une seule spécialité et une spécialité

           concerne plusieurs évaluateurs.

   Question : Donner la représentation textuelle de la nouvelle table

   Spécialité et de la table Evaluateur tout en y apportant les modifications

   nécessaires.

   Ecrire la (les)requête(s) SQL correspondante(s)

   2) Afin que le système prenne en compte les ebook rédigés par plusieurs

   auteurs, la règle R1 devient : un ebook peut être rédigé par plusieurs

   auteurs.

   Question : Donner la représentation textuelle de la table Ebook en y apportant

   les modifications nécessaires, ainsi que celle de toute nouvelle table

   indispensable.

   Ecrire la (les)requête(s) SQL correspondante(s)

   3) Selon la représentation graphique donnée, un auteur possède une seule

   adresse mail. Toutefois, en réalité, un auteur peut avoir plusieurs

   adresses mail, néanmoins, une adresse mail est propre à un seul auteur.

   Question : Afin de sauvegarder les adresses mail des auteurs dans une

   nouvelle table nommée Adresse, proposer une représentation textuelle des

   tables Auteur et Adresse.

   Ecrire la (les)requête(s) SQL correspondante(s)

   4)            On se propose de modifier la règle R3 afin qu’un évaluateur

       puisse évaluer le même ebook plusieurs fois à des dates différentes.

   Question : Proposer une nouvelle représentation textuelle de la table

   Evaluation en y apportant les modifications nécessaires.

   Ecrire la (les)requête(s) SQL correspondante(s)

4
```

## [Gestion de données] serie2-bd

```text
LYCEE MEDENINE      SYSTEMES & TECHNOLOGIES DE L’INFORMATIQUE
Enseignant : M. HAMROUN L
                                     4ème Sciences de l’informatique
                *****                SERIE N° 2 : BASES DE DONNEES

          2026-2027

Exercice N° 1 :

"Digital Marketing" est une société spécialisée dans le marketing digital. Elle lance une plateforme afin de
commercialiser ses produits par l’intermédiaire d’une liste d’influenceurs possédant chacun plusieurs comptes sur
les réseaux sociaux.
Afin de gérer les réactions des internautes sur les publications des influenceurs, le gérant de la société utilise la
base de données simplifiée intitulée "Gestion_ influenceurs" décrite par la représentation graphique suivante :

N.B. : Cette base de données contient des anomalies.
Soit la description des noms des colonnes des tables de cette base de données :

Soient les règles de gestion suivantes :
        R1 : Un influenceur peut avoir plusieurs comptes.
        R2 : Un compte appartient à un seul influenceur.
        R3 : Un influenceur réside dans un seul pays.
        R4 : Un pays est habité par plusieurs influenceurs.
        R5 : Une publication est publiée à travers un seul compte.
        R6 : Un compte peut contenir plusieurs publications.
        R7 : Une publication peut avoir plusieurs réactions de même type à la même date et à la même heure.
                                                                    1

1. En se basant sur la représentation graphique et les règles de gestion ci-dessus, compléter le tableau ci-après en
    mettant dans la colonne "Respectée" le mot "Oui" si la règle est respectée dans la représentation graphique ou
    le mot "Non" dans le cas contraire. Indiquer dans la colonne "Justification" la cause du non-respect de la
    règle.

Règle   Respectée                                                   Justification
 R1    …n…on………             c…ar…ta…b…inf…lu…nc…er…co…nt…ien…t …co…de…co…m…pt…e …co…mm…e…c…lé …etr…an…ge…r ……………...

                            …………………………………………………………………………………...

                          …ca…r id…in…f …es…t u…n …clé…p…rim…a…ire…e…st …as…oc…ici…e …co…rre…sp…en…d…en…t a…u…n s…e…ule……...
R2 …n…on……… …co…mp…te…………………………………………………………………………...

                          …………………………………………………………………………………...
R3 …o…ui……… …………………………………………………………………………………...

                            …………………………………………………………………………………...

R4 …o…ui ……… …ar………………………………………………………………………………...c
R5 non

                            …………………………………………………………………………………...

R6 …o…ui……… …………………………………………………………………………………...

2. Le gérant de la société a remarqué que la publication "P003" a été publiée dans deux comptes différents
    "C001" et "C005" d’où le non-respect de la règle "R5" lors de la création de la base de données.

Afin de respecter cette règle, apporter les modifications nécessaires sur la table "Publication" puis donner sa

nouvelle représentation textuelle tout en soulignant la clé primaire et en ajoutant "#" devant les clés étrangères,

sachant que la table "PublicationCompte" sera supprimée.

P…u…b…l…ic…a…ti…o…n…(c…o…d…e…P…u…b…,…N…u…m…p…u…b…,c…o…d…e…c…p…te…#…………………………………………………………………………………………………
)

3. Pour vérifier la validité de l’insertion des données dans la table "Reaction", le gérant de la société veut insérer

l’enregistrement suivant :

        CodePub TypeReact                                 DateHeureReact

                   P001     J’aime  01/05/2023 14:52:20

Lors de cette insertion, le système de gestion de base de données affiche le message d’erreur illustré par la
figure suivante :

a. Expliquer la cause de cette erreur.
   d…u…pli…ca…tio…n…de…l…a c…le…p…rim…a…ire…(…co…d…ep…ub…,t…yp…eR…e…ac…t,d…a…teh…e…ur…re…ac…t)……………………………
   =…>…co…nt…ra…int…e …d'…int…eg…rit…é …de…ta…b…le…no…n…re…sp…e…cte…r………………………………….

b. Afin de respecter la règle "R7", apporter les modifications nécessaires sur la table "Reaction" puis donner

    sa nouvelle représentation textuelle tout en soulignant la clé primaire et en ajoutant "#" devant les clés

    étrangères.
    …Re…a…cti…on…(I…dR…e…ac…t, …co…de…p…ub…#,…typ…e…Re…a…ct…,da…te…h…eu…re…re…ac…t)………………………………………
    ……………………………………………………………………………………………………………….

                                                                2

Exercice N°2

Soit EduNum-FOAD, une plateforme éducative offrant à des apprenants la possibilité de suivre des leçons en
ligne. Chaque leçon a une durée de deux heures et peut être diffusée soit le matin à 8h ou l’après-midi à 14h.
Cette plateforme est gérée par une base de données dont les règles de gestion sont les suivantes :

Question 1 : On s’intéresse aux relations entre les tables Apprenant, Assister et Leçon.
Afin qu’une leçon soit diffusée plusieurs fois, le concepteur nous propose deux nouvelles représentations
graphiques, qui répondent aux nouvelles règles de gestion R6 et R7 définies dans le tableau suivant :

                                     Les règles de gestion
R6 : Un apprenant peut assister plusieurs fois à une même leçon.
R7 : Un apprenant ne peut assister qu’une seule fois à une même leçon.
Compléter le tableau ci-dessous en écrivant dans la colonne « Règle », le nom de la règle de gestion (R6 ou R7)
respectée par chaque représentation graphique.

                                                                    3

                                                                    R7

                                                                    R6

Question 2 : On s’intéresse à la relation entre les tables Matiere et Leçon.

En tenant compte du changement réalisé dans la Question 1 sur la table Leçon (migration du champ dateLec vers

la table Assister), la représentation graphique des deux tables devient :

Proposer une représentation textuelle de ces deux tables en y apportant les modifications nécessaires afin de

respecter les règles R1 et R2 (voir page N°3).
L…e…ço…n…(i…dL…e…c,…d…es…c…Le…c…,id…M…a…t#…) ……………………………………………………………………………
M…a…t…ie…r(i…dM…a…t…,L…ib…M…at…) …………………………………………………………………………………………

Question 3 : On s’intéresse aux deux tables Apprenant et Etablissement.

Proposer une représentation textuelle de ces deux tables tout en respectant la règle R5 (voir page N°3).
…E…ta…b…lis…s…em…e…n…t(…id…E…ta…b,…N…om…E…t…ab…,G…o…v…E…ta…b…) ………………………………………………………
…A…p…pr…e…na…n…t(i…dA…p…p…,N…o…m…P…re…n…A…pp…,m…a…il…A…pp…,i…dE…t…ab…#…) ……………………………………………

Exercice N°3 :

       Dans le cadre de la transition vers une mobilité durable, plusieurs villes mettent en place des
       services de location de vélos afin de faciliter les déplacements et réduire l’empreinte carbone.
       Les vélos loués aux clients sont attachés à une seule station. A la fin de chaque location le client est
       appelé à rendre le vélo dans la station de départ.

Soit une première version d’une base de données simplifiée intitulée "BD_BikeRent" décrite
par la représentation textuelle suivante :

            Client (idCl, nomCl, prenomCl, email, telephone)

Version1    Station (idStat, nomStat, capacite, latStat, longStat)
            Velo (codeV, modele, etat, idStat#)

                  Location (idCl#, codeV#, dateHeurDeb, dateHeurFin)
La description des champs des tables de cette base de données est la suivante :

     Champ                Description                  Champ                       Description
idCl        Identifiant d’un client                 idStat
nomCl       Nom d’un client                         nomStat         Identifiant d’une station
prenomCl    Prénom d’un client                      capacite
                                                                    Nom d’une station
email       Email d’un client                       latStat
                                                                    Nombre maximal de vélos d’une
telephone   Téléphone d’un client                   longStat        station
                                                                    Latitude de la localisation GPS d’une
codeV       Code d’un vélo                          dateHeurDeb     station
modele      Modèle d’un vélo (City, Electrique,     dateHeurFin     Longitude de la localisation GPS d’une
            Enfant, Pliant)                                         station
etat        Etat d’un vélo (Disponible, En                          Date et heure de début de location
            location, En maintenance)
                                                                    Date et heure de fin de location

                                                 4

1) Compléter le schéma graphique de la base de données "BD_BikeRent" en liant les
   tables et en indiquant les cardinalités de chaque relation (types de relations).

     Client  ____  Location                                                      Velo

idCl         _______ idCl #                   Station                      codeV
nomCl                     codeV #                                          modele
prenomCl                  dateHeurDeb     idStat                           etat
email                     dateHeurFin     nomStat                          idStat#
telephone                                 capacite
                                          latStat
                                          longStat

2) En se référant à la représentation textuelle de cette base de données, compléter la colonne
   "Validité" du tableau ci-dessous par "Oui" lorsque la règle de gestion est valide ou par "Non" dans le cas
   contraire.

                                       Règle de gestion                        Validité
Un client peut faire plusieurs locations.                                  ………o…u…i ……
Un vélo peut être loué plusieurs fois pour la même date et la même heure.
Un client peut louer le même vélo plusieurs fois au cours d’une journée.   ………o…u…i ……
Chaque vélo est associé à une seule station.                               ………n…o…n……
Une station regroupe plusieurs vélos.                                      ………o…u…i ……
                                                                           ………o…u…i ……..

     3) Pour faciliter la location des vélos, le client n’est pas obligé de rendre le vélo à la même
        station de location. Pour ce faire, le concepteur de la base de données propose de modifier la base de
        données en ajoutant les règles de gestion suivantes :

        R1 : Un client peut louer le même vélo plusieurs fois dans des dates différentes.

        R2 : Une station peut être le point de départ de plusieurs locations et chaque location a un seul point de
        départ.
        R3 : Une station peut également être le point de retour de plusieurs locations et chaque location
        n’a qu’un seul point de retour (ou NULL si elle n’est pas encore terminée).
        R4 : Chaque vélo doit contenir l’identifiant de la dernière station où il est stationné.

Proposer une représentation textuelle des tables Vélo, Station et Location, en tenant compte de cette
modification et des règles de gestion R1, R2 ,R3 et R4

Station(…id…St…at…,N…om…S…t…at,…ca…p…ac…ité…,l…atS…t…at,…lo…ng…S…ta…t ………………………………………………)

Velo (…co…d…eV…e…lo,…M…od…e…le,…E…tat…………………………………………………………………………...)

Location (c…o…de…V…el…o#……………………………………………………………………………………...)

                                       5
```

## [Gestion de données] Structure d'une BDR

```text
Structure d’une base de données Relationnelle

Selon ce modèle, une BD est composée essentiellement de :

         Tables
         Colonnes
         lignes
         Clé primaire
         Clé étrangère
         Contraintes d’intégrités

I. Notion de table

Les données dans une base de données relationnelle sont réparties sur un ensemble de tables.

       1. Définition :
Une table est un ensemble de données relatives à un même sujet (ou entité) et structurées sous forme de
tableau.

- Une table est composée horizontalement d’un ensemble de lignes correspondent aux occurrences du
sujet et verticalement d’un ensemble de colonnes qui décrivent les propriétés (attributs) de la table.

Exemple : table élève

                                   Colonnes (champs)

ELEVE

IdE nom prenom datn           Lignes (enregistrements)
1032 Mensi Azmi 15-10-1992

2103 dhahri fatma 11-11-1991

3210 ouini Maissa 12-12-1990

II. Notion de colonnes

       1. Définition :

Une colonne appelée aussi attribut ou champ, correspond à une propriété élémentaire de l’objet

(entité) décrit par cette table.

       2. Caractéristiques :

     Un nom
     Un type de données : numérique (INT, DECIMAL ou FLOAT), chaîne de caractère

         (VARCHAR), DATE, booléen (BOOLEAN)…
     Une taille éventuelle : Pour le type numérique ou chaînes de caractères, la taille indique la longueur

         maximale que peut prendre la colonne.
     Un indicateur de présence : obligatoire (NOT NULL) ou peut être nulle (NULL).
     Une valeur par défaut éventuelle (DEFAULT): permet d’attribuer une valeur par défaut
     Une règle éventuelle indiquant les valeurs autorisées (CHECK)

                                                                                                              1

III. Notion de ligne :

       1. Définition :

Une ligne appelée aussi enregistrement ou n-uplet, correspond à une occurrence du sujet représenté par
la table. On dit aussi qu’elle correspond à un objet du monde réel

IV. Notion de clé primaire (identifiant):

Activité1 :

Dans chacun des tableaux suivants, cocher chaque case permettant d’identifier d’une manière unique
l’entité :

Article désignation PU  Code-art Qté-stock

personne Nom  prénom NCIN                  adresse

        voiture Modèle N-immatricule Nb- chaises Lieu de fabrication

    1) Quelles sont les caractéristiques des champs que vous avez cochés.
                a. unique, non nulle, obligatoire

    1. Définition :
La clé primaire d’une table est une colonne ou un groupe de colonne permettant d’identifier de façon
unique chaque ligne de la table.

Remarque :

   a. La clé primaire doit être Unique, non nulle et il obligatoire
   b. Pour désigner une colonne qui représente une clé primaire, on la souligne.

V. Liens entre les tables :

 1. Définition :
Une relation est un lien ou liaisons entre deux tables d’une BD à l’aide de deux champs en commun à ces
2 tables. Ces deux champs sont dits : associés. Un tel champ est la clé primaire de l’une des tables et la clé
étrangère dans l’autre table associée

 2. Type des liens :
Soit deux tables A et B base de données. On distingue trois types de relations (appelées cardinalités) :
‘’un- à- un’ , ‘’un- à –plusieurs’’ et ‘’plusieurs- à- plusieurs’’.

     a. Relation un à un (1—1) :

Signifie qu’un enregistrement de la 1ère table ne peut correspondre qu’à un seul champ de la 2ème table.

                                                                                                                2

                                                               A                 1                   B

    A                      B                               a1                       b1
a1 1                  b1
a2                    b2                                   a2                       b2
a3               1 b3                         Ou bien a3
                      a1#                                                           b3

                                                           b1#    1

La clé primaire issue de l’une des tables est dupliquée dans la deuxième table.

A(a1,a2,a3)                   ou bien         A(a1,a2,a3,b1#)

B(b1,b2,b3,a1#)                               B(b1,b2,b3)

Exemple : un directeur dirige un seul lycée.

Directeur                                                         Lycée
Matricule 1                                                       Code_lyc
Nom                                                               Nom_lyc
Prenom                                                            Adresse
Email                                                      1 Matricule#

Directeur (Matricule, Nom, Prenom, Email, Code_lyc#)
Lycée (Code_lyc,Nom_lyc,Adresse)

  Ou bien,
Directeur (Matricule, Nom, Prenom, Email)
Lycée (Code_lyc,Nom_lyc,Adresse, Matricule#))

b. Relation un à plusieurs (1—N) :

Signifie que chaque enregistrement de la 1ère table (contenant la clé primaire) peut être associé à
plusieurs enregistrements de la 2ème table.

             A   1                                      B
                                                   b1
a1                                                 b2

a2                                            ∞ b3

a3                                                 a1#

                                                                  Clé Etrangère

A(a1,a2,a3)                                   B(b1,b2,b3,a1#)

Activité : soit les tables élève et classe de la base de donnée « Gestion_lycée » et le deux règles de gestion
suivantes :

  R1 : un élève est inscrit dans une seule classe
  R2 : une classe peut comporter plusieurs élèves

Questions :
1) Compléter la représentation graphique par la relation entre les tables Elève et Classe en se basant sur

    les règles R1 et R2.
2) Donner la représentation textuelle de la base de données tout en précisant les clés primaires et

    étrangères.

                                                                                                                3

c.Relation plusieurs à plusieurs (N—M) :
Signifie que chaque enregistrement de la 1ère table (contenant la clé primaire) peut être associé à

plusieurs enregistrements de la 2ème table et inversement.

Une relation plusieurs-à- plusieurs (N-M) est composée de deux relations un-à-plusieurs avec une

troisième table.            A_B                                      B
                                                            1 b1
                     A 1
                a1                                              b2
                a2
                a3                                              b3

                          ∞ a1#  ∞

                            b1#

A(a1,a2,a3) ,  B(b1,b2,b3)       , A_B(a1#,b1#)

Activité : soit les tables élève et matière de la base de donnée « Gestion_lycée » et le deux règles de
gestion suivantes :

  R1 : une matière est étudiée par un ou plusieurs élèves
  R2 : un élève peut étudier une ou plusieurs matières

Questions :

3) Compléter la représentation graphique par la relation entre les tables Elève et matière en se basant sur
    les règles R1 et R2.

4) Donner la représentation textuelle de la base de données tout en précisant les clés primaires et
    étrangères.

VI. Notion de contrainte d’intégrité :

       1. Définition :

Une contrainte d’intégrité est une règle appliquée à une colonne ou à une table et qui doit être toujours vérifiée.

       2. Les types de contrainte d’intégrité :
     Les contraintes de domaines : ce sont des contraintes appliquées à des colonnes. Elle vérifie la validité

         des valeurs prises par la colonne comme elle fixe le caractère obligatoire ou pas d’une colonne.

Exemple : -la note d’une matière doit être comprise entre Zéro et Vingt.

              - La quantité commandée dans la table Commande est obligatoire et doit être > 0

    Les contraintes d’intégrité de tables : elle permet d’assurer que chaque table à une clé primaire.

     Les contraintes d’intégrité référentielles : un champ clé étrangère ne peut contenir qu’une valeur déjà
         existante dans la clé primaire correspondante. La suppression d’un enregistrement d’une table mère A utilisé
         par une table fille B est interdit.

                                                                                                                       4
```

## [Gestion de données] Série N°1_BD

```text
Gestion de données                                                   Classe :4ème SI2

                                            Série N°1
                    (Structure d’une base de données relationnelle)

Exercice N°1

                                                                                       1

Gestion de données                                                          Classe :4ème SI2

Exercice N°2:

Soit la base de données simplifiée relative à la gestion des associations actives dans une région, décrite par
la représentation textuelle incomplète suivante :

       ASSOCIATION (IdAss, NomAss, DateCrAss)

       ACTIVITE (IdAct, NomAct)

       ADHERENT (IdAd, NomAd, ProfAd, DatNaisAd, AdrAd)

             Description des colonnes des tables

                    Champ       Description
                                Identifiant de l’association
                    IdAss       Nom de l’association
                    NomAss      Date de création de l’association
                    DateCrAss   Identifiant de l’activité de l’association
                    IdAct       Nom de l’activité de l’association
                    NomAct      Identifiant de l’adhérent
                    IdAd        Nom de l’adhérent
                    NomAd       Profession de l’adhérent
                    ProfAd      Date de naissance de l’adhérent
                    DatNaissAd  Adresse de l’adhérent
                    AdrAd

   Soient les règles de gestion suivantes :

  — R1 : Une association exerce une seule activité.
  — R2 : Une activité peut être exercée par plusieurs associations.
  — R3 : Un adhérent doit s’inscrire dans une seule association.
  — R4 : Dans une association, on trouve plusieurs adhérents inscrits.
Questions :

1) En tenant compte des règles de gestion, réécrire la représentation textuelle de cette base des
    données, en précisant les clés primaires et étrangères.

2) En déduire la représentation graphique de cette base de données.

Exercice N°3 :

   La Fédération Internationale de Tennis (FIT) souhaite concevoir une base de données pour gérer
les parti- cipations des joueurs à des tournois organisés dans différents lieux à travers le monde. Pour
cela on propose la représentation graphique de la base de données simplifiée intitulée
«Gestion_Tournois » :

Dans ce qui suit, on donne la description des colonnes de la base et un extrait du contenu de la table
PARTICIPER.

                                                                                                              2

   Gestion de données                                                                  Classe :4ème SI2

   Extrait  relatif       Champ         Description
                                        Numéro unique d’un joueur
                          NumJoueur     Nom d’un joueur
                          NomJoueur     Prénom d’un joueur
                          PrenJoueur    Nationalité d’un joueur
                          NatJoueur     Nom d’un sponsor
                          NomSpons      Adresse d’un sponsor
                          AdrSpons      Code unique d’un tournoi
                          CodeTournoi   Nom d’un tournoi
                          NomTournoi    Lieu d’un tournoi
                          LieuTournoi   Date d’un tournoi
                          DateTournoi   Prime de participation d’un joueur au tournoi
                          Prime
                                        table PARTICIPER :
                     aux données de la

                       NumJoueur        CodeTournoi  DateTournoi  Prime
                            1520           RGA1000    25/05/2020   5 000
                            2410           WIM2000    05/07/2021   3 500
                            1280           AUS3000    13/01/2020   4 000
                            1520           RGA1000    24/05/2021   8 000
                            1280           USO2300    28/08/2022   2 800
                            2410           WIM2000    03/07/2022   7 200

      Questions :
      1. En se référant à l’extrait ci-dessus, analyser le contenu de la table PARTICIPER et dégager
   l’anomalie ainsi que la contrainte d’intégrité non respectée.
      2. On souhaite corriger la représentation de la base de données en respectant les règles de gestion

         suivantes :

     — R1 : Un joueur est sponsorisé par un seul sponsor.
     — R2 : Un sponsor peut sponsoriser plusieurs joueurs.
     — R3 : Un joueur peut participer à plusieurs tournois.

     — R4 : Un joueur peut participer au même tournoi à des dates différentes.

      Donner la nouvelle représentation textuelle de la base de données « Gestion_Tournois » en
   apportant les modifications nécessaires afin de respecter les règles de gestion présentées ci-dessus.

   Exercice N°4 :

   Pour décrire les employés d’une entreprise et leur répartition entre les différents services la table
   suivante a été créée.

N° Employé Nom         Prénom           Date         N° Service Nom Service            Date
                                        naissance                                      création
                                                                                       service
1               GAFSI  Ali              22/10/1979 10             Financier            18/10/1975
                                                                  Administratif        13/04/1980
2               GABSI  Saleh            13/05/1982 20             Juridique            28/09/1982
                                                                  Financier            18/10/1957
3               TOUNSI Mohamed 02/03/1978 30                      Administratif        13/04/1980
                                                                  Juridique            28/09/1982
4               KEFI   Touhami 11/12/1983 10                      Financier            18/10/1975
                                                                  Administratif        13/04/1980
5               JENDOUBI Anis           25/5/1977 20

6               BEJI   Kais             22/12/1980 30

7               JERBI  Issam            18/09/1983 10

8               SFAXI  Haithem 01/12/1982 20

   Questions :

   1. Identifier les anomalies de cette structure.

   2. Donner la nouvelle structure.

                                                                                                           3

Module : Gestion de données                   Classes : 4ème SI      Prof : HAMROUN.L

Exercice N°5 :

                                              Description des champs des tables

Questions :

1) On s’intéresse aux règles de gestion R1 et R2 relatives aux tables Ville et Centre

a) La règle R1 est-elle respectée ? Répondre par Oui ou Non tout en argumentant la réponse.

b) La règle R2 est-elle respectée ? Répondre par Oui ou Non tout en argumentant la réponse

c) Proposer une représentation textuelle pour chacune des tables Centre et ville tout en respectant les règles

R1 et R2.

2) Soit l’extrait suivant de la table Visite

Immatricule DateVisite                        CodeCentre

             M1              2021-10-02                          C1

Ce même véhicule d’immatricule M1 a été présenté au même centre C1 pour une nouvelle visite le "2022-04-

01". Un message d’erreur indiquant une duplication de la clé primaire "M1" est affiché suite à l’ajout de cette

ligne ("M1","2022-04-01","C1").

                                                                                                                 4

Module : Gestion de données                Classes : 4ème SI       Prof : HAMROUN.L

a) Qu’elle est la règle de gestion non respectée ?

b) Proposer une modification de la représentation textuelle de la table Visite afin de respecter cette

   règle ?

3) On s’intéresse aux tables Personne et véhicule.

Sachant qu’un véhicule peut être à la propriété de plusieurs personnes à des dates différentes et que le

système devra enregistrer les différentes dates de possession d’un véhicule par les personnes

propriétaire, le concepteur crée une table intitulé Propriétaire dont on donne un exemple des lignes à y

insérer.

          Immatricule                      Cin      DatePropriete

1         M1                 11111111               2021-02-01

2         M2                 11111111               2021-02-01

3         M1                 22222222               2022-03-15

4         M1                 11111111               2022-05-14

Questions :

Pour chacune des propositions du tableau ci-après, répondre à ce qui suit :

Q1 :Est-ce que toutes les lignes citées dans l’exemple, seront insérées dans la table Propriétaire ?

Répondre par Oui ou Non.

Q2 : Dans le cas où la réponse est Non, écrire le numéro de ligne non insérée.

                                           non                     L2

                                           OUI

4) Soit un extrait de la table véhicule :

                                                              En examinant cet extrait, on note une redondance au
                                                              niveau du champ Marque.
                                                              Afin d’éviter cette redondance, le concepteur crée une
                                                              nouvelle table intitulée Marquevehicule qui
                                                              contiendra les valeurs distinctes du champ Marque et
                                                              leurs identifiants.

Question : Proposer une représentation textuelle de chacune des tables Marquevehicule et vehicule qui
respecte la relation à établir entre elles.

                                                                                                              5
```

## [Gestion de données] Série3_ BD LDD

```text
Gestion de données                                                                    Niveau :4èmeSI

Série3 : Création et Modification de la structure d’une base de données

Exercice1 :

Une entreprise de gestion des réservations de vacances en Tunisie utilise une base de données pour
enregistrer les informations relatives aux clients, hôtels, et réservations. La représentation textuelle de cette
base est la suivante :

Client(Email, NomClient, Téléphone, Pays)

Hotel (IDHotel, NomHotel, Ville, Classification, Capacité)

Réversation ( EmailClient#, IDHotel#, Date, NombreNuitée , Montant)

La base de données doit aussi respecter les règles de gestions suivantes :

R1 : L’email d’un client doit être une adresse email valide nom@serveur.domaine

R2 : chaque client doit avoir un numéro de téléphone non vide et unique

R3 : La capacité minimale d’un hôtel est 50

R4 : Le nombre des nuitées dans une réservation varie entre 1 et 30

R5 : Un client peut réserver dans le même hôtel dans des périodes différentes

Lors de création de cette base de données l’administrateur a oublié plusieurs contraintes. Cependant, la base
contient plusieurs anomalies qui affectent son intégrité et sa fiabilité. Des extraits de données de cette base
sont décrits dans les tableaux suivants :
Table Client

                              Email              NomClient          Téléphone            Pays
            ali@gmail.com                    Ali Ben Ali     +216 22 022 516          Tunisie
            nadia.t@gmail.com                Nadia Trabelsi  +33 2 12 34 56 78        France
            ali.benali@gmail.com             Ali Ben Ali     NULL                     Maroc
            amine.com@topnet                 Amine Jabli     +216 22 022 516          Tunisie
            fatma.lamine@gmail.com           Fatma Lamine    +213 21 457 689          Algérie
Table Hotel

 IDHotel                    NomHotel               Ville      Classification      Capacité
1                    Hotel El Mouradi        Hammamet        5                   200

2                    Hotel Le Sultan         Tunis           4                   150

2                    Hotel SdraBaal          Sousse          4                   100

4                    Hotel El Mouradi        Hammamet 5                          200

5                    Hotel Sahara Beach      Monastir        3                   45

Table Réservation :

        EmailClient                    IDHotel      Date        NombreNuitée     Montant
ali@gmail.com                          1        2024-06-01      6                1200
fatma.lamine@gmail.com                 2        2024-07-05      1                800
ali.benali@gmail.com                   1        2024-08-15      10               1500
ali.benali@gmail.com                   4        2024-06-15      3                10
ali@gmail.com                          6        2024-09-01      100              1000

                                                                                                                   1

Gestion de données                                                                  Niveau :4èmeSI

1. La colonne idHotel de la table hôtel présente une anomalie.
    a. Identifier le type d’anomalie
    b. Proposez une requête SǪL permettant d’éviter cette anomalie :

2. Le champ email ne respecte pas une règle de gestion :

    a. Identifiez la règle concernée :
    b. Préposez une requête SǪL permettant de respecter la règle :
3. La règle R2 n’est pas respectée dans cette implémentation

    a. Identifier les enregistrements qui montrent que cette règle est n’est pas respectée
    b. Ecrivez une requête SǪL permettant de forcer la règle de gestion R2 :
4. Lors de l’insertion de la novelle réservation décrite ci-dessous, le système affiche un message
    d’erreur

                    EmailClient  ID_Hotel Date_Debut NombreNuitée Montant

ali.benali@gmail.com 1                      2024-09-15 5                       800

a. Identifiez la règle de gestion non respecté :

b. Préposez une nouvelle description de la table réservation afin respecter la règle

identifiée et permettant d’insérer l’enregistrement décrit ci-dessus

c. Donnez une requête SǪL permettant de corriger la table réservation selon la

nouvelle description.

5. Dans la table des réservations, une contrainte d’intégrité référentielle n’a pas été définie.

a. Identifiez l’enregistrement qui viole cette contrainte d’intégrité référentielle.

b. Écrivez une requête SǪL permettant de corriger cette anomalie et d’empêcher

l’insertion de tels enregistrements à l’avenir.

6. L’hôtel dont l’identifiant est 5 ne respecte pas une contrainte de domaine

a. Identifiez la règle de gestion non respectée :

b. Préposez une requête permettant de respecter cette règle de gestion :

7. L’enregistrement suivant ne respecte pas une règle de gestion :

   EmailClient                    ID_Hotel   Date_Debut    NombreNuitée         Montant
ali@gmail.com                    6          2024-09-01   100                   1000

           a. Identifiez la règle de gestion non respectée :
           b. Préposez une requête permettant de respecter cette règle de gestion :
      8. La table client contient une redondance dans les valeurs de l’un de ces champs.
           a. Identifiez le champ qui contient la redondance :

           b. Préposez une nouvelle représentation de table client et de toutes nouvelles tables
               indispensables pour corriger cette anomalie :

           c. Ecrivez la(les) requête(s) SǪL permettant de respecter cette nouvelle représentation :

Exercice2 :

Le Club de Robotique de lycée est divisé en plusieurs équipes. Chaque équipe travaille sur des
projets spécifiques. Les élèves peuvent appartenir à une équipe et participer à plusieurs projets à la
fois. Chaque projet a un responsable qui est aussi un élève membre du club. La représentation
textuelle de cette base est la suivante :

                           Eleve (idEleve , nom, prénom, email, idEquipe#)
                           Equipe (idEquipe , nomEquipe, idProjet#)
                           Projet(idProjet ,nomProjet, responsable# , budget)
                           Participation (idEleve#, idProjet#,rôle)

                                                                                                        2

Gestion de données                  Niveau :4èmeSI

   Champ                   Type                                        Description
idEleve                     INT     Identifiant de l’élève
nom                 VARCHAR(100)    Nom de l’élève. Champ obligatoire
prénom              VARCHAR(100)    Prénom de l’élève.
email               VARCHAR(255)    Adresse email unique de l’élève.
idEquipe            INT             Identifiant unique de chaque équipe
nomEquipe           VARCHAR(100)    Nom de l’équipe.
idProjet            INT             Identifiant unique de chaque projet.
nomProjet           VARCHAR(100)    Nom du projet.
responsable         INT             Identifiant de l'élève responsable du projet

budget              DECIMAL(10, 2)  Budget alloué pour le projet.

rôlle               VARCHAR(5)      Rôle de l’étudiant dans le projet (exemple :"Programmeur",
                                    "Designer", etc.).

1. Ecrire une requête SQL permettant de créer la table élèves avec tous ces

    contraintes :

2. a. Si un élève peut appartenir à plusieurs équipes simultanément, donnez la représentation

    textuelle de la table "Élèves" ainsi que toutes les nouvelles tables indispensables. Ajoutez un
    champ "dateAppartenance" pour indiquer la date à laquelle l'élève a rejoint chaque équipe.
    b. Donnez les requêtes SQL permettant d’effectué ces changements

3. Le champ "budget" de la table "Projet" doit toujours avoir une valeur positive. Si l'utilisateur

    oublie de remplir ce champ, la valeur par défaut sera fixée à 100. Donnez une requête SQL
    permettant de créer cette contrainte.

4. Le champ "idEquipe" de la table équipe est un entier auto incrémenté. Donnez une requête SQL

    permettant d’ajouter cette contrainte.

5. Donnez une requête SQL permettant d’ajouter le champ "DateCreation" à la table "équipe".
6. La contrainte nommée "pkParticipation" représente la clé primaire de la table "Participation".

    Cependant, cette contrainte ne permet pas à un élève de participer à plusieurs projets.
    Donnez les requêtes SQL permettant de supprimer cette contrainte et de créer une nouvelle
    clé primaire conforme à la règle autorisant un élève à participer à plusieurs projets.

7. Le champ "nomProjet" de la table "Projet" doit commencer par le mot "RB", suivi d'au moins

    trois lettres. Donnez une requête SQL permettant de créer cette contrainte de domaine.

8. Les élèves doivent utiliser des adresses email du ministère de l'Éducation, dont le format est

    "ch@education.tn", où "ch" est une chaîne de caractères non vide. Donnez la requête SQL
    permettant d’ajouter cette contrainte à la table appropriée.

                                                                                                     3

Gestion de données  Niveau :4èmeSI

9. L'administration de l'école décide que le responsable d'un projet doit être un enseignant.

    Dans cette base de données, un enseignant est identifié par son adresse email, possède un

    nom et enseigne une matière. Donnez les requêtes SQL permettant de réaliser les
    changements nécessaires pour appliquer ces règles et contraintes.

10. Après la création de la table "enseignant", l'administration de l'école constate une

    redondance au niveau du champ "matière".

   a. Proposez une nouvelle description de la table "enseignant" ainsi que de toutes les

    nouvelles tables nécessaires pour normaliser cette base de données.

   b. Donnez les requêtes SQL permettant de réaliser ces changements.
11. Lors de l'insertion d'une ligne dans la table "Participation", l'administrateur

    remarque que la taille du champ est insuffisante pour contenir une description
    détaillée du rôle d'un élève dans un projet.

   a. Quel type de données en SQL permet de contenir une chaîne sans spécifier de taille

    maximale ?

   b. Donnez une requête SQL permettant de modifier le type de ce champ vers le nouveau type.

                                                                                               4
```

## [Gestion de données] TP1_LDD

```text
Classe : 4ème SI2                                                                       Prof : HAMROUN L

                                 TP N°1 (LDD)

                   Création et modification de la structure d’une base de données

1- Lancer WampServer.

2- Cliquer sur le bouton Admin / phpMyAdmin.

3- Créer en mode SQL la base de données « GestionArticles ».

4- Créer en mode SQL la table Client.
Client (cin, nom, email, age, adresse, tel)

Champs                 Types                                 Contraintes

cin                    Int(8)                                Clé primaire

nom                    Varchar(30)                           Obligatoire

email                  Varchar(20)

age                    Int(2)

adr                    Varchar(50)

tel                    Int(8)                                Ne se répète pas

5- Ajouter au champ email la contrainte suivante : l’email doit contenir @. Elle a pour nom chkem.

6- Modifier la taille du champ email en Varchar(30).
    NB : utiliser MODIFY.

7- Rendre la colonne age obligatoire (NOT NULL).

8- Renommer le champ adr en addresse.
    NB : utiliser CHANGE.

9- Créer en mode SQL la table Article.
Article (numarticle, libellé, PU, QteStock, DLC)

Champs                 Types                                 Contraintes

numarticle             Int                                   Clé primaire, numéro auto

libellé                Varchar(20)

PU                     Decimal(8,3)

QteStock               Int(2)

DLC                    Date

10- Modifier la colonne QteStock en ajoutant 0 comme valeur par défaut.

11- Ajouter au champ DLC la contrainte DLC >= '2026-01-01'.

12- Créer en mode assisté la table Commande.
Commande (numcde, datecommande, datelivraison, #cin)

Champs                                       Types

numcde                                       Int(5)

datecommande                                 Date

Heurecommande                                Time

datelivraison                                Datetime

cin                                          Int(8)

                                                  TP N°1 (LDD) · page 1

Classe : 4ème SI2                                                    Prof : HAMROUN L

13- Créer en mode SQL la table Details_cde.
Details_cde (numligne, #numcde, #numarticle, qtecde)

Champs              Types                             Contraintes

numligne            Int(4)                            Clé étrangère
                                                      Clé primaire
numcde              Int(5)                            Clé étrangère

(numligne, numcde)

numarticle          Int

qtecde              Int(5)

14- Supprimer la contrainte chkem.
15- Supprimer la colonne tel de la table Client.
16- Exporter la base de données au format SQL.

                            TP N°1 (LDD) · page 2
```
