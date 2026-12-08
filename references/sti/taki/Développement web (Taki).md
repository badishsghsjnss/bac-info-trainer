# Taki Academy — STI — Développement web

> Texte extrait automatiquement des PDF Taki (usage personnel). Mise en page approximative : les formules et figures exactes sont dans le PDF.

> 22 PDF scannés ou manuscrits ne sont pas transcrits (à transcrire si besoin) :

> - Cours\absolute.pdf
> - Cours\audio et video.pdf
> - Cours\fixed.pdf
> - Cours\iframe.pdf
> - Cours\oninput et onchange.pdf
> - Cours\onkeyup+onkeydown.pdf
> - Cours\onmouseover-onmousout.pdf
> - Cours\relative.pdf
> - Cours\require.pdf
> - Cours\sticky.pdf
> - Cours\tableau.pdf
> - Exercices\correction (10).pdf
> - Exercices\correction (12).pdf
> - Exercices\correction (13).pdf
> - Exercices\correction (3).pdf
> - Exercices\correction (4).pdf
> - Exercices\correction (6).pdf
> - Exercices\correction (8).pdf
> - Magazines\CSS.pdf
> - Magazines\HTML (2).pdf
> - Magazines\JS.pdf
> - Magazines\Magazine Annexe2.pdf

---

## [Autres] generalisé

```text
La structure
conditionnelle

 généralisée

            vrai    Condition   faux
                         1
Traitement 1                     Condition
                  vrai                2
                                            faux
Traitement 2                   vrai
                                             Condition
                                                  3     faux

                  Traitement 3                            …….

                                            vrai        Condition  faux
                                                            (N)
                               Traitement (N)

                                                                   Traitement (N+1)

if ( condition 1 )

            { liste d'instructions (1)}

else if ( condition 2 )

             { liste d'instructions (2)}

else  if ( condition 3 )

.     { liste d'instructions (3)}
.
.     if ( condition (N) )

else  { liste d'instructions (N)}
      { liste d'instructions (N+1)}
else

❖ application

  Écrire un script javascript qui permet de saisir un nombre , un opérateur (+,-,*,/) et un nombre puis calculer et
  afficher le résultat de l’expression

                                              <script>
                                                              let x=Number(prompt("Donner Nombre 1: "));
                                                              let op=prompt("Choisir un operateur: ");
                                                              let y=Number(prompt("Donner Nombre 2: "));

                                                    if(op=='+')
                                                    res=x+y ;
                                                    else if(op=='-')
                                                    res=x-y ;
                                                    else if(op=='*')
                                                    res=x*y;
                                                    else if(op=='/')
                                                    res=x/y;
                                                    else
                                                    alert('ERREUR’);

                                                                alert(x+op+y+'='+res);
                                                    </script>
```

## [Autres] les keyframes en css (2)

```text
Les keyframes

                                                                                         1

transition VS animation

                                       Transition                         Animation

                         ❑ Permet à un élément de passer   ❑ Permet à un élément de passer d'un
                            d'un état A à un état B           état A à un état D avec des étapes
                                                              intermédiaires entre les deux
                         ❑ Nécessite un événement pour se
                            déclencher                     ❑ Peut se déclencher automatiquement

                                                                                                  2

Les animations

    ❑ Une animation est définie en utilisant les règles @keyframes nous permettent de concevoir des
        animations avec plusieurs étapes, et ainsi de créer des animations plus complexes et dynamiques.

  ❑ Chaque règle @keyframes contient une liste de sélecteurs d'étapes dont chacun contient le pourcentage
      d'avancement de l'animation auquel il correspond ainsi que les informations de styles qui correspondent
      à cette étape..

  ❑ Les étapes peuvent être listées dans n'importe quel ordre. Elles seront enchaînées dans l'ordre indiqué
      par le pourcentage d'avancement.

 ❑ Seules les propriétés qui sont définies sur les étapes de début (0%) et de fin (100%) seront animées.
     Toutes les propriétés qui ne sont pas incluses dans les descriptions de ces étapes conserveront leurs
     valeurs de départ au cours de l'animation.

                                                                                                                                     3

❑ La syntaxe générale de la propriété @keyframes est la suivante :

@keyframes nom_de_l'animation {
            0% {
                        propriété: valeur;
            }

             pourcentage {                                          ✓ nom_de_l'animation est le nom de
                          propriété: valeur;                            l'animation (il doit être unique)
                         }
                                                                    ✓ pourcentage : les propriétés CSS
   ...                                                                  appliquées à l'élément à chaque
                                                                        étape de l’animation(de 0% à
   100%{  propriété: valeur;                                            100%)
     }
                                                                                                                 4
}

Pour appliquer une animation a un élément on utilise les propriétés css suivants:
❑ animation-name: permet de définir le nom de l’animation à exécuter
❑ animation-duration : permet de définir le temps que doit durer une animation
❑ animation-delay : permet de définir le délai entre le moment où l'élément est chargé et le moment où

    l'animation commence.
❑ animation-direction : permet d’indiquer si l'animation doit alterner entre deux directions de

    progressions (faire des allers-retours) ou recommencer au début à chaque cycle de répétition.
❑ animation-iteration-count : permet d’indiquer le nombre de fois que l'animation est répétée. On peut

    utiliser le mot-clé infinite afin de répéter une animation infiniment.
❑ animation-fill-mode : permet d’indiquer les valeurs qui doivent être appliquées aux propriétés avant et

    après l'exécution de l'animation.
❑ animation-timing-function :permet de configurer la fonction de minutage d'une animation, autrement

    dit comment celle-ci accélère entre l'état initial et l'état final notamment grâce à des fonctions décrivant
    des courbes d'accélération.
❑ animation-play-state : permet d'interrompre (« pause ») ou de reprendre l'exécution d'une animation.

                                                                                                                                 5
```

## [Autres] les keyframes en css

```text
Les keyframes

                                                                                         1

transition VS animation

                                       Transition                         Animation

                         ❑ Permet à un élément de passer   ❑ Permet à un élément de passer d'un
                            d'un état A à un état B           état A à un état D avec des étapes
                                                              intermédiaires entre les deux
                         ❑ Nécessite un événement pour se
                            déclencher                     ❑ Peut se déclencher automatiquement

                                                                                                  2

Les animations

    ❑ Une animation est définie en utilisant les règles @keyframes nous permettent de concevoir des
        animations avec plusieurs étapes, et ainsi de créer des animations plus complexes et dynamiques.

  ❑ Chaque règle @keyframes contient une liste de sélecteurs d'étapes dont chacun contient le pourcentage
      d'avancement de l'animation auquel il correspond ainsi que les informations de styles qui correspondent
      à cette étape..

  ❑ Les étapes peuvent être listées dans n'importe quel ordre. Elles seront enchaînées dans l'ordre indiqué
      par le pourcentage d'avancement.

 ❑ Seules les propriétés qui sont définies sur les étapes de début (0%) et de fin (100%) seront animées.
     Toutes les propriétés qui ne sont pas incluses dans les descriptions de ces étapes conserveront leurs
     valeurs de départ au cours de l'animation.

                                                                                                                                     3

❑ La syntaxe générale de la propriété @keyframes est la suivante :

@keyframes nom_de_l'animation {
            0% {
                        propriété: valeur;
            }

             pourcentage {                                          ✓ nom_de_l'animation est le nom de
                          propriété: valeur;                            l'animation (il doit être unique)
                         }
                                                                    ✓ pourcentage : les propriétés CSS
   ...                                                                  appliquées à l'élément à chaque
                                                                        étape de l’animation(de 0% à
   100%{  propriété: valeur;                                            100%)
     }
                                                                                                                 4
}

Pour appliquer une animation a un élément on utilise les propriétés css suivants:
❑ animation-name: permet de définir le nom de l’animation à exécuter
❑ animation-duration : permet de définir le temps que doit durer une animation
❑ animation-delay : permet de définir le délai entre le moment où l'élément est chargé et le moment où

    l'animation commence.
❑ animation-direction : permet d’indiquer si l'animation doit alterner entre deux directions de

    progressions (faire des allers-retours) ou recommencer au début à chaque cycle de répétition.
❑ animation-iteration-count : permet d’indiquer le nombre de fois que l'animation est répétée. On peut

    utiliser le mot-clé infinite afin de répéter une animation infiniment.
❑ animation-fill-mode : permet d’indiquer les valeurs qui doivent être appliquées aux propriétés avant et

    après l'exécution de l'animation.
❑ animation-timing-function :permet de configurer la fonction de minutage d'une animation, autrement

    dit comment celle-ci accélère entre l'état initial et l'état final notamment grâce à des fonctions décrivant
    des courbes d'accélération.
❑ animation-play-state : permet d'interrompre (« pause ») ou de reprendre l'exécution d'une animation.

                                                                                                                                 5
```

## [Autres] operations de sorties

```text
alert
document.write

   innerHTML

alert() affiche une boîte toute simple (composée d'une fenêtre et d'un
bouton OK) le texte qu'on lui fournit en paramètre.

document.write() Écrit un texte dans le document (à la position de l'appel du script).

innerHTML est une propriété de tout élément HTML qui désigne le contenu qui se
trouve entre la balise entrante et la balise fermante..
```

## [Autres] Résume JS+PHP+SQL

```text
Résumé :
Méthodes JavaScript + Méthodes PHP

               + Fonctions SQL

                                                                                                                          Sousse - Nabeul - Bardo
                                                                                                                          Sfax-Menzah- Ezzahra
                                                                                                                          Bizerte - Kairouan - Kebili
                                                                                                                          Monastir - CUN- Gabes
                                                                                                             73832000
                                                                                                             www.takiacademy.com
                                                                                                             contact@takiacademy.com

                           Méthode prédéfinies sur les nombres

    ➢ Number
Utilisée pour convertir d’autres types de données en un format numérique . Il renvoie NaN si le
paramètre d’entrée est indéfini ou non convertible en nombre. Par exemple:
document.write(Number("246")) /* 246*/
document.write (Number("246.5")) /*246.5*/

document.write (Number(undefined)) /*NaN*/
document.write (Number("Hello")) /*NaN */

    ➢ isNaN
La fonction isNaN() est utilisée pour vérifier si une valeur donnée est un nombre illégal ou non.
Il renvoie vrai si la valeur est un NaN sinon renvoie faux.
document.write(isNaN(12));/*false*/

document.write(isNaN(0 / 0));/*true*/
document.write(isNaN(12.3)); /*false*/
document.write(isNaN("Geeks"));/*true*/

document.write(isNaN("13/12/2020"));/*true*/
document.write(isNaN(-46));/*false*/

document.write(isNaN(NaN));/*true*/

                                                                           1

    ➢ toString
Renvoie la valeur qui lui est donnée au format chaîne
var num=12;

      document.write("Output : " + num.toString(2)); /* Output : 12*/

    ➢ valueOf
En JS tout est objet, et donc de type object, Cette méthode renvoie le number valeur d'un objet
Number
const age = new Number(36)

typeof age //object

age.valueOf() //36

    ➢ parseInt
Convertit une chaîne de caractères en nombre entier
document.write(parseInt("100.5") + "<br>"); /* 100 */
document.write(parseInt("aa10") + "<br>"); /*NaN */
document.write(parseInt("100.2a") + "<br>"); /* 100 */

    ➢ parseFloat
Convertit une chaîne en nombre décimal
document.write(parseFloat("100.5") + "<br>"); /* 100.5 */
document.write(parseFloat("aa10") + "<br>"); /*NaN */
document.write(parseFloat("100.2a") + "<br>"); /* 100.2*/

    ➢ eval
Exécute le code JS contenu dans une chaîne
Var ch="5*10";
document.write(eval(ch)); /* 50 */

                                                                           2

var a=1;
chaine="a = a + 10";
eval(chaine);
document.write("Valeur de a = "+a);

                           Méthode prédéfinies sur les chaines

    ➢ indexOf
Donne la position de la première occurrence de la chaîne passée en paramètre dans la chaîne
courante. Renvoie -1 si la chaîne n'est pas trouvée.
Var ch='JavaScript'
ch.indexOf('Script') //4
ch.indexOf('JavaScript') //0
ch.indexOf('aSc') //3
ch.indexOf('C++') //-1

    ➢ lastIndexOf
Retourne l'indice de la dernière occurence de souschaine trouvée dans chaine .
Le premier caractère d'une chaîne de caractères est à l'indice 0.
Ainsi, si souschaine n'est pas trouvée, lastIndexOf() retourne -1.
var domaine="www.toutjavascript.com";
var extension=domaine.lastIndexOf(".");
document.write(extension); /* 18 */

    ➢ substring
Extrait une sous-chaîne d'une chaîne de caractères en partant de l'indice debut et jusqu'à
l'indice fin L'indice debut commence à 0.
Si fin n'est pas précisé, la chaîne est extraite depuis l'indice debut et jusque sa fin.
var date = "25/12/2017";
var jour = date.substring(0,2);
var mois = date.substring(3,5);

                                                                           3

var annee = date.substring(6,10);
document.write(jour+"<br>"); /* 25*/
document.write(mois+"<br>"); /* 12 */
document.write(annee+"<br>"); /* 2017 */

    ➢ substr

Presque identique à substring() .
La seule différence tient dans le second paramètre qui indique le nombre de caractères à extraire.
var s = "abcdef";
document.write(s.substr(0,2)+"<br>"); /* ab */
document.write(s.substr(1,2)+"<br>"); /* bc*/
document.write(s.substr(3,5)+"<br>"); /* def*/
document.write(s.substring(0,2)+"<br>"); /*ab*/
document.write(s.substring(1,2)+"<br>"); /* b*/
document.write(s.substring(3,5)+"<br>"); /* de */

➢ replace

La fonction replace() en Javascript permet de remplacer une partie d’une chaîne de caractères
par une autre. Seulement la première occurrence trouvée.

var str="Remplacement de JS avec ToutJS";

document.write(str);  /* Remplacement de JS avec ToutJS */

str=str.replace("JS", "JavaScript"); /*

document.write(str); /* Remplacement de JavaScript avec ToutJS */

str=str.replace("JS", "JavaScript");

document.write(str); /* Remplacement de JavaScript avec

ToutJavaScript*/

                                                                                                    4

➢ concat

La méthode concat() combine le texte de plusieurs chaînes avec la chaîne appelante et renvoie la
nouvelle chaîne ainsi formée.

var str1 = 'Hello';                           Hello World */
var str2 = 'World';                           World, Hello */
document.write(str1.concat(' ', str2)); /*
document.write (str2.concat(', ', str1)); /*

➢ trim

Méthode de nettoyage de texte qui retourne la chaîne débarrassée des blancs, tabulations et
espaces inutiles en début et fin de chaîne.

let text = "  Hello World!  ";

let result = text.trim(); /*Hello World!*/

    ➢ charAt

Retourne le caractère de la chaîne correspondant à la position indiquée en paramètre
de charAt().
Le premier caractère d'une chaîne correspond à l'indice 0.
Le dernier caractère correspond donc à l'indice longueur – 1

var chaine="Hello World";
document.write(chaine.charAt(6)) /* W */

                                                                                                  5

    ➢ split
Retourne un tableau de sous-chaînes de caractères en utilisant comme séparateur une chaîne de
caractères

var chaine="Jean-Paul/Arthur/Léon/Marcel/Paul";
var tableau=chaine.split("/");
Tableau=

                           Méthode prédéfinies sur les tableaux

    ➢ length
Contient le nombre d'éléments d'un tableau.

var fruits=new Array("Fraise", "Pomme", "Poire", "Abricot");
document.write(fruits.length); /* 4 */

    ➢ toString
         retournera une représentation sous forme de chaîne du tableau:

var num = new Array(2, 5, 8, 1, ])
num.toString(); // "2,5,8,1,4"

                                                                           6

                           Méthode prédéfinies sur les chaines

    ➢ strlen
La fonction strlen renvoie la longueur d'une chaîne.

$chaine = 'abcdef';
      echo strlen($chaine); // Affiche 6

    ➢ strpos
La fonction strpos retourne la position de la première occurrence d'une chaîne à l'intérieur d'une
autre chaîne.

$machaine = 'abc';
                       $trouveMoi = 'a';
                       $pos = strpos($machaine, $trouveMoi); //$pos=0

                                                                           7

➢ trim

Supprime les espaces (ou d'autres caractères) en début et fin de chaîne

$str = "  WayToLearnX!                ";

echo trim($str); /*WayToLearnX!*/

➢ strcmp

La fonction strcmp (prononcez string compare) est une fonction qui permet de comparer deux
chaînes de caractères

Cette fonction ( strcmp(str1, str2))  renvoie:
0 : si les deux chaînes sont égales
< 0 : si str1 est inférieure à str2
> 0 : si str1 est supérieure à str2

    ➢ strrev
La fonction strrev renverse une chaîne.

      echo strrev("bonjour le monde!"); // Affiche "!ednom el ruojnob"

    ➢ strtolower
La fonction strtolower convertit une chaîne en lettre minuscule.

         echo strtolower("BONJOUR MONDE.");// Affiche bonjour monde

    ➢ strtoupper
La fonction strtoupper convertit une chaîne majuscules.

         echo strtoupper("Bonjour monde");// Affiche BONJOUR MONDE

                                                                                            8

    ➢ str_replace
Cette fonction recherche la sous-chaîne donnée et la remplace par la valeur fournie. La syntaxe
correcte pour utiliser cette fonction est la suivante.

     ➢ str_replace($search, $replace, $subject, $count);

$mystring = "This is my string.";
echo($mystring); //This is my string.
echo("\n");
$mynewstring = str_replace(" my ", " ", $mystring);
echo($mynewstring); //This is string.

    ➢ substr
renvoie une partie d'une chaîne.

$rest = substr("abcdef",1,3); // retourne "bcd"
$rest = substr("abcdef", -2); // retourne "ef"
$rest = substr("abcdef", -3, 1); // retourne "d"

                           Méthode prédéfinies sur les tableaux

    ➢ mysql_fetch_row()
le tableau ne contient que des index de type entier ($query[0] par exemple)

    ➢ mysql_fetch_array()
le tableau contient à la fois des index de type chaîne de caractères et des index de type entier

                                                                           9

                     Les fonctions SQL sur les chaînes de caractères

    ➢ CONCAT() :

    Permet de concaténer les valeurs de plusieurs colonnes pour ne former qu’une seule chaîne de
    caractères.
Afficher les noms et prénoms de tous les clients. À l’affichage les deux colonnes doivent être
concaténées en une seule colonne.

SELECT CONCAT(nom_client, ' ', prenom_client) 'Nom et Prénom'
FROM client ;

    ➢ LENGTH()

Permet de calculer la longueur d’une chaîne de caractères.
On souhaite connaitre la longueur du champ email de chaque client.

SELECT code_client, LENGTH(email_client) 'Longueur email'
FROM client ;

Afficher la liste des articles (code et désignation) dont le champ désignation a une longueur
supérieure à 20 caractères.

SELECT code_article, des_article
FROM article
WHERE LENGTH(des_article) > 20 ;

    ➢ SUBSTRING(chaîne, début, longueur)

Permet d’extraire une partie d’une chaîne de caractères.
Extraire pour chaque client, les 3 premières lettres de son nom.

SELECT code_client, SUBSTRING(nom_client,1,3) 'initiales nom'
FROM client ;

                                                                           10

    ➢ LEFT(chaîne, longueur)

    Permet de retourner le nombre souhaité de caractères parmi les premiers caractères d’une
    chaîne
Extraire pour chaque client, les 3 premières lettres de son nom.

SELECT code_client, LEFT(nom_client,3) 'initiales nom'
FROM client ;

    ➢ RIGHT(chaîne, longueur)

     Permet d’extraire la fin d’une chaîne de caractères en définissant la longueur souhaitéé.
Extraire pour chaque client, les 3 dernières lettres de son nom.

SELECT code_client, RIGHT(nom_client,3) 'dernières lettres'
FROM client ;

                                 Les fonctions SQL sur les dates

    ➢ DAY()

     Renvoie le jour du mois pour une date spécifiée. Le jour renvoyé sera compris entre 1 et 31.
Afficher les numéros des commandes qui ont été effectuées le 15 de chaque mois.

SELECT num_comm
FROM commande
WHERE DAY(Date_comm) = 15 ;

➢ MONTH()
Permet d’extraire le numéro de mois à partir d’une date.
Afficher les numéros des commandes qui ont été effectuées durant le mois de février.

SELECT num_comm
FROM commande
WHERE MONTH(Date_comm) = 2 ;

➢ YEAR()
     Permet d’extraire une année à partir d’une date.

Afficher les numéros des commandes qui ont été effectuées durant l’année 2022.

SELECT num_comm
FROM commande
WHERE YEAR(Date_comm) = 2022 ;

                                                                           11

➢ NOW()
     Permet de retourner la date et l’heure du système. Cette fonction est très pratique pour
    enregistrer la date et l’heure d’ajout ou de modification d’une donnée.

SELECT NOW();

Cette requête va retourner la date et l’heure. Un résultat possible est donc le suivant :

2022-06-06 16:19:43

                                                                           12
```

## [Autres] selon

```text
L’instruction
    switch

 ❖ L’instruction switch va nous permettre d’exécuter un traitement en fonction de la valeur d’une variable..

❖ Les deux types d’instructions if et switch ne sont pas strictement équivalentes puisque dans
   un switch chaque cas va être lié à une valeur précise. En effet, l’instruction switch ne supporte pas
   l’utilisation des opérateurs de supériorité ou d’infériorité.

❖ Dans certaines situations, il va pouvoir être intéressant d’utiliser un switch plutôt qu’un if…else if…
   car cette instruction peut rendre le code plus clair et légèrement plus rapide dans son exécution.

switch (x) {                       (1);
case value1:                       (2);

            liste d'instructions
            break ;

case value2:

            liste d'instructions
            break;

.                  d'instructions  (N);
.                  ;
.

default:

            liste
            break

}

❖ application

  Écrire un script javascript qui permet de saisir un nombre , un opérateur (+,-,*,/) et un nombre puis calculer et
  afficher le résultat de l’expression
```

## [Autres] simple

```text
La structure
conditionnelle simple

              Condition(s)

vrai                                       faux

Traitement 1                Traitement 2

❖ L'instruction if

      if (condition)
        { liste d'instructions }

❖ L'instruction if….else

     if (condition)
          { liste d'instructions (1)}

     else
          { liste d'instructions (2)}

❖ application

Écrire un script javascript qui permet de calculer le montant total à payer qui est égal au prix unitaire * quantité
sachons que le prix unitaire et la quantité seront donnés par l’utilisateur
Rq : si le montant total >100 une remise de 10% sera appliqué

<script>

               let pu=Number(prompt("Donner le prix unitaire "));
               let qt=Number(prompt("Donner la quantité "));
               let montant=pu*qt;
               if(montant >100)
               {

                     montant=montant*0.9 ;
               }

               alert("montant total= "+montant)

</script>

❖ application

Écrire un script javascript qui permet de calculer le montant total à payer qui est égal au prix unitaire * quantité
sachons que le prix unitaire et la quantité seront donnés par l’utilisateur
Rq : si le montant total >100 une remise de 10% sera appliqué sinon une remise de 5%

<script>                                         prix unitaire  "));
                let pu=Number(prompt("Donner le  quantité "));
                let qt=Number(prompt("Donner la
                let montant=pu*qt;
                if(montant >100)
                {
                       montant=montant*0.9 ;
                }
                else{
                       montant=montant*0.95 ;
                }

              alert("montant total= "+montant)
    </script>
```

## [Cours] 3.Champs de saisie

```text
Les formulaires

Section L1es: Nchoatmiopnscdoempstaaisbilee

Les champs de saisie dans un formulaire HTML permettent à l’utilisateur d’entrer des données (texte,
nombre, mot de passe, email, etc.) avant de les envoyer au serveur.

                                             type="text"

                                                          type="email"

type="range"

type="number"                                <input>      type="tel"

type="time"                                               type="password"

                                             type="date"

Section L1es: Nchoatmiopnscdoempstaaisbilee

        Type de champ  Balise HTML            Description / Usage                        Exemple d’affichage               Attributs

Texte                  <input type="text">    Saisie de texte libre (nom, prénom, etc.)                       name, value, placeholder, readonly, required,
                                                                                                              disabled
E-mail                 <input type="email">   Saisie d’une adresse e-mail
                                                                                                              name, value, placeholder, readonly, required,
                                                                                                              disabled

Téléphone              <input type="tel">     Saisie d’un numéro de téléphone                                 name, value, placeholder, readonly, required,
                                                                                                              disabled

Mot de passe           <input type="password"> Saisie d’un mot de passe                                       name, value, placeholder, readonly, required,
Date                                                                                                          disabled
Heure
Nombre                 <input type="date">    Sélection d’une date dans un calendrier                         name, value, required, disabled , min, max
Plage (curseur)
                       <input type="time">    Sélection d’une heure                                           name, value, required, disabled , min, max
                       <input type="number">  Saisie d’une valeur numérique                                   name, value, required, disabled , min, max
                       <input type="range">   Sélection d’une valeur avec un curseur                          name, value, required, disabled , min, max
```

## [Cours] background

```text
Les arrière-plans

background-color  background-image

                   background-color

La propriété CSS background-color définit la couleur d'arrière-plan d'un élément HTML

                                                            Syntaxe
                           background-color: Couleur ;

                 background-image

La propriété background-image permet d'afficher une image dans l'arrière-plan
d'un élément

                                                              Syntaxe
                              background-image: url("chemin-vers-image") ;

                 background-repeat

La propriété CSS background-repeat permet de définir si l’image en arrière-plan d’un
élément doit se répéter ou non si celle-ci ne couvre pas l’entièreté de la zone
d’arrière-plan.

                                                               no-repeat
                                                L’image d’arrière-plan ne sera pas

                                                                  répétée

                   repeat-x               Valeur                     repeat-y

répéter l’image d’arrière-plan sur l’axe          répéter l’image d’arrière-plan sur l’axe
                   horizontal                                          vertical

                     background-size

La propriété CSS background-size permet de définir la taille des images en arrière-plan
d’un élément.

   Mot-clé      Valeur  Valeur numérique ou pourcentage
cover, contain
                         Les dimensions de l’image peuvent être
                        modifiées par une valeur numérique ou en

                                            pourcentage.
```

## [Cours] connexion

```text
Connexion a une BDD

(A l’aide de l’extension MySQLi)

Site web dynamique  Extension
                     MySQLi

❑ Extension MySQL : Il s'agit de l'extension MySQL native au PHP. Pendant longtemps elle a été
   pratiquement la seule extension disponible, mais elle est rendue Dépassé depuis la version 5.5 de
   PHP, et a été supprimée en PHP7.

❑ Extension MySQLi: Il s'agit d'une extension un peu plus moderne. C'est d'ailleurs cette
   extension que l'on va traiter dans ce chapitre.

D'une manière générale l'accès à une base de données se réalise en 3 étapes:
         1) La connexion
         2) La requête SQL
         3) La déconnexion

1. Connexion au serveur et sélection d'une base de données

$NomCnx=mysqli_connect(Nom_Serveur, Nom_Utilisateur, Mot_Passe, Nom_BDD);

     ➢ Le nom du serveur de la base de données "localhost" (ou adresse IP 127.0.0.1)
     ➢ Le nom d'utilisateur "root"
     ➢ Le mot de passe ""
     ➢ Le nom de la base

  La fonction mysqli_connect() retourne un identifiant de connexion ($NomCnx dans notre cas)
  ou la valeur booléenne FALSE en cas d'échec.
```

## [Cours] creation d'une BDD en utilisant MySQL

```text
Créer une BDD avec
         MySQL

1. Créer une nouvelle base de données nommée "GestionNotes"

2. Dans cette base de données créez les tables suivantes :

        ELEVE (Num, NomPrenom, DateNais, Niveau)
        MATIERE (Code, Libelle)
        EXAMEN (Num#, Code#, Note)

Les champs des tables sont décrits dans le tableau ci-dessous :

          Champ                 Type                                               Description
Num              Chaîne de taille 5                              Numéro de l’élève
NomPrenom        Chaîne de taille 50                             Nom et prénom de l’élève
DateNais         Date                                            Date de naissance de l’élève
Niveau           Entier (1)                                      Niveau de l’élève
Code             Chaîne de taille 5
Libelle          Chaîne de taille 20                             Code de la matière
Note             Décimale (4,2)                                  Libelle de la matière
                                                                 Note Obtenue dans un matière

3. Insérer dans la table ELEVE la ligne suivant :

         Num      NomPrenom                              DateNais         Niveau
E105          Barhoumi Ahmed                       "2004-10-07"    4

4. Insérer dans la table MATIERE les lignes suivantes :

  Code                      Libelle
sti     Science Technologie de l’informatique
algo    Algorithme et programmation

5. Ajouter les contraintes référentielles entre les tables

6. Ajouter une contrainte de domaine au champ Note de la table « EXAMEN » afin que la valeur saisie
    soit >=0 et <=20

7. Exporter la base de données au format SQL sous le nom BdNotes.sql
```

## [Cours] date et heure

```text
Les fonctions de date et d’heure

                                                                                                                 1

1. La fonction checkdate()

        Cette fonction permet de vérifier si une date est valide. Elle prend trois arguments : le mois, le jour et l’année.
                                     checkdate($mois, $jour, $année ) : Booléen

                                                                                                                                        3

2. La fonction date()

        La fonction date() permet de formater la date et l’heure actuelles sous la forme d’une chaîne de caractères.

                                               date("Format" ) : chaine

                                         ▪ Y : Année sur 4 chiffres (ex. : 2025)
                                         ▪ m : Mois sur 2 chiffres (ex. : 03)
                                         ▪ d : Jour sur 2 chiffres (ex. : 13)
                                         ▪ H : Heures en format 24h (ex. : 14)
                                         ▪ i : Minutes (ex. : 30)
                                         ▪ s : Secondes (ex. : 45)

                                                                                                                                        4

3. La fonction time()

        La fonction time() retourne le timestamp actuel, c’est-à-dire le nombre de secondes écoulées depuis le 1er
        janvier 1970 à 00:00:00 UTC.

                                               time() : entier

                                                                                                                                        5

4. La fonction strtotime()

     La fonction strtotime() permet de convertir une chaîne contenant une date en timestamp (nombre de secondes
     écoulées depuis le 1er janvier 1970).

                                               strtotime(chaine) : entier | false

                                                                                                                                        6
```

## [Cours] Declaration (2)

```text
Déclaration des
variables en JS

                                                                                           1

façon explicite
             façon implicite

C’est quoi une variable ?

        En JavaScript, une variable est un conteneur qui va nous permettre de stocker des informations.

                                                                                                                                        3

Déclaration d’une variable   Déclaration   déclaration
                                d’une        implicite
                déclaration    variable
                  explicite               Sans mot-clé

               let ou const

                                                        4

Déclarer une variable avec le mot-clé let

                                          let Nom_Variable [= valeur ];

      ▪ le mot-clé let permet de déclarer une nouvelle variable

       ▪ Le nom d’une variable doit obligatoirement commencer par une lettre ou un underscore (_)
       ▪ Le nom d’une variable peut comporter des lettres, des chiffres et les caractères _ et $ (les espaces ne sont

           pas autorisés!)
       ▪ Les noms de variables sont sensibles à la casse. exemple, les variables test, TEST et Test sont bien deux

           variables distinctes

                                                                                                                                        5

Déclarer une variable avec le mot-clé let                                               let test = "Hello world !";

                                                           let Nom_Variable = valeur ;

Pour initialiser une variable en JavaScript

                                             let Nom_Variable ;                         let test;
                                             Nom_Variable=valeur ;                      test = "Hello world !";

                                                                                                                     6

Déclarer une variable avec le mot-clé let

      Dans le cas d'une déclaration de variable avec le mot-clé let, on ne peut pas redéclarer la même variable. Sinon,
      on obtient une erreur de syntaxe

let test = 'Hello world !';    Identifier 'test' has already been declared
let test = 'Goodbye world !';

                                                                                                                         7

Déclarer une variable avec le mot-clé let

      ❖ Une variable déclarée avec le mot let en dehors d'une fonction est une variable globale
      ❖ Une variable déclarée avec let dans une fonction a une portée locale dans le bloc ou elle a été déclarée.

                                                                                                                                        8

Les constantes                                               const Nom_Constante = valeur ;

      ❖ Le mot-clé const permet de déclarer une constante :

❖ Les variables déclarées à l’aide de const ne peuvent pas être réassignées:

                       const x = 20 ;
                       x=30 ; // erreur, on ne peut pas réaffecter la constante !

                                                                                             9

Les constantes

      ❖ Une variable déclarée avec le mot const en dehors d'une fonction est une variable globale
      ❖ Une variable déclarée avec const dans une fonction a une portée locale dans le bloc ou elle a été déclarée.

                                                                                                                                      10

Déclaration implicite des variables

      ❖ Déclaration implicite : déclarer une variable sans le mot-clé let ou const
                                            Nom_Variable = valeur ;

     ❖ Une variable déclarée d’une façon implicite a une portée globale dans tout le script, elle est accessible
         partout dans le script (n'importe quelle fonction du script peut faire appel à cette variable)

                                                                                                                                      11
```

## [Cours] Declaration

```text
Déclaration des
variables en JS

                                                                                           1

façon explicite
             façon implicite

C’est quoi une variable ?

        En JavaScript, une variable est un conteneur qui va nous permettre de stocker des informations.

                                                                                                                                        3

Déclaration d’une variable   Déclaration   déclaration
                                d’une        implicite
                déclaration    variable
                  explicite               Sans mot-clé

               let ou const

                                                        4

Déclarer une variable avec le mot-clé let

                                          let Nom_Variable [= valeur ];

      ▪ le mot-clé let permet de déclarer une nouvelle variable

       ▪ Le nom d’une variable doit obligatoirement commencer par une lettre ou un underscore (_)
       ▪ Le nom d’une variable peut comporter des lettres, des chiffres et les caractères _ et $ (les espaces ne sont

           pas autorisés!)
       ▪ Les noms de variables sont sensibles à la casse. exemple, les variables test, TEST et Test sont bien deux

           variables distinctes

                                                                                                                                        5

Déclarer une variable avec le mot-clé let                                               let test = "Hello world !";

                                                           let Nom_Variable = valeur ;

Pour initialiser une variable en JavaScript

                                             let Nom_Variable ;                         let test;
                                             Nom_Variable=valeur ;                      test = "Hello world !";

                                                                                                                     6

Déclarer une variable avec le mot-clé let

      Dans le cas d'une déclaration de variable avec le mot-clé let, on ne peut pas redéclarer la même variable. Sinon,
      on obtient une erreur de syntaxe

let test = 'Hello world !';    Identifier 'test' has already been declared
let test = 'Goodbye world !';

                                                                                                                         7

Déclarer une variable avec le mot-clé let

      ❖ Une variable déclarée avec le mot let en dehors d'une fonction est une variable globale
      ❖ Une variable déclarée avec let dans une fonction a une portée locale dans le bloc ou elle a été déclarée.

                                                                                                                                        8

Les constantes                                               const Nom_Constante = valeur ;

      ❖ Le mot-clé const permet de déclarer une constante :

❖ Les variables déclarées à l’aide de const ne peuvent pas être réassignées:

                       const x = 20 ;
                       x=30 ; // erreur, on ne peut pas réaffecter la constante !

                                                                                             9

Les constantes

      ❖ Une variable déclarée avec le mot const en dehors d'une fonction est une variable globale
      ❖ Une variable déclarée avec const dans une fonction a une portée locale dans le bloc ou elle a été déclarée.

                                                                                                                                      10

Déclaration implicite des variables

      ❖ Déclaration implicite : déclarer une variable sans le mot-clé let ou const
                                            Nom_Variable = valeur ;

     ❖ Une variable déclarée d’une façon implicite a une portée globale dans tout le script, elle est accessible
         partout dans le script (n'importe quelle fonction du script peut faire appel à cette variable)

                                                                                                                                      11
```

## [Cours] display

```text
Éléments block ou en
          ligne ?

                                                                                                   1

block VS en ligne

    ❑ Par défaut, les éléments de type block prennent toute la largeur de leur contenant et commencent sur
        de nouvelles lignes.

    Exemple : <p> , <ul>, <address>, <div>, ….

    ❑ Les éléments de type inline ne prennent pas toute la largeur possible. ils ne gardent que la largeur de
        leur contenu.
        De plus, ils ne se mettent pas les uns sous les autres, mais restent sur la même ligne

    Exemple : <a> , <img>, <span>, <mark>, ….
                RQ: On ne peut pas changer les dimensions (largeur et hauteur ) d’un élément inline

                                                                                                                                     2

Peut-on changer le type d’un élément en css ?

    ❑ Pour changer le type d’un élément HTML on peut utiliser la propriété CSS display

block  valeur        inline

       inline-block

                                                                                        3
```

## [Cours] do while

```text
Les structures de
contrôle itératives

❑ La boucle do … while (« faire … tant que » en algorithme) va nous
   permettre de répéter une série d’instructions un nombre de fois
   inconnu à l’avance (tant qu’une condition donnée est vraie)

❑ La grande différence entre les boucles while et do… while est que le
   traitement sera exécuté au moins une fois

do        instruction 1
{         .
          .
}         instruction N
while (
         Condition )
```

## [Cours] Environnement de travail

```text
Environnement de travail
d’un site web dynamique

Nous savons que PHP s’exécute sur le serveur et que son rôle est de générer des pages web. Cependant, seul un
serveur peut interpréter du PHP ; or, votre ordinateur n’est pas un serveur.

   Les outils de base pour créer un site dynamique

❑ Un éditeur de texte (NotePad, Vscode….)                                       Installez:
❑ Un navigateur web (Firefox, Chrome, …...)                                    XAMPP ou
❑ Apache :C'est ce qu'on appelle un serveur web local.                         EasyPHP
❑ PHP: langage de programmation permettant de générer des pages web dynamique
❑ MySQL: C'est le logiciel de gestion de bases de données

En résumé
✓ Pour créer des sites web dynamiques, nous devons installer des outils qui transforment notre ordinateur

   en serveur, afin de pouvoir tester notre site.
✓ Les principaux outils nécessaires sont :

      • Apache, le serveur web.
      • PHP, le programme qui permet au serveur web d'exécuter des pages PHP.
      • MySQL, le logiciel de gestion de bases de données.
✓ Bien qu’il soit possible d’installer ces outils séparément, il est plus simple d’installer un environnement
   préconfiguré tel que XAMPP ou EasyPHP.

Lien de téléchargement
https://drive.google.com/drive/folders/1A04vNzJ1_tg-F_qGpHZkfAVrr3iZbcw5?usp=drive_link
```

## [Cours] fieldset

```text
Les formulaires

Les éSleécmteionnts1::fiNeoldtsioent ceotmleptgaebnlde

La balise <fieldset> sert à regrouper                   fieldset
plusieurs champs d’un même
formulaire.                             fieldset

À l’intérieur du <fieldset>, on peut
ajouter la balise <legend> . Cette
balise affiche un titre pour le groupe
de champs
```

## [Cours] float

```text
Le flottement en CSS

                                                                                                   1

Qu’est-ce que le flux normal d’affichage dans une page web ?

    ❑ Le flux, c’est l’ordre d’affichage des éléments.
    ❑ Le flux d’un document pourrait se définir comme étant le comportement naturel d’affichage des

        éléments d’une page web. Ces éléments se succèdent dans l’ordre où ils sont déclarés dans le code
        HTML .

                                                                                                                                     2

C'est quoi le flux d’affichage d’une page web ?                                                             1
                                                                                                                     2
                                                                                                 3
                                                                                                         4                     3

                                                                                      56

Le flottement en CSS

    ❑ La propriété float permet de sortir un élément du flux puis de le placer du côté droit ou gauche de
        son conteneur.

left  valeur  right

                                                                                                           4

Exemple

         Pour que les deux éléments Menu et Contenu
         soient affichés sur la même ligne, on peut ajouter
         la propriété float :

         Menu{    float: left ;
               }

         Contenu{
                   float: left ;
                   }

                                                             5
```

## [Cours] fonctions predefinis sur les chaines

```text
Les fonctions prédéfinies
     sur les chaînes de
          caractères

❑ Une chaîne de caractères est une succession de caractères.

❑ Les chaînes de caractères doivent être placées entre guillemets simples (‘) ou doubles (")

❑ On peut accéder à un caractère grâce à son indice en utilisant les crochets [ ].
  $ch = " B o n j o u r " ;

               0123456

  $ch[0] ➔ " B"
  $ch[6] ➔ " r "

❖ Fonction chr() :                                     chr(int): string
     retourne un caractère à partir de son code ASCII

$c= chr(97);               $c= " a";

❖ Fonction ord() :                                                    ord(string): int
     retourne la valeur ASCII du premier caractère d’une chaîne.

<?php
         $ch = "Bonjour";

    echo ord($ch);                                                66
                                                                  106
    echo ord($ch[3]);
?>

❖ Fonction strlen() :                                                strlen(string): int
     Renvoie la longueur d’une chaîne (0 si la chaîne est vide).
                                                                  7
        <?php                                                     r
                 $ch = "Bonjour";
                 echo strlen($ch);                                substr(string, int, [int]): string
                 echo $ch[strlen($ch)-1];
                                                                  chaîne                              Nombre de
        ?>                                                                                            caractères
                                                                          Position de
 ❖ Fonction substr() :                                                         début
       Extrait une partie d’une chaîne
                                                                  jour
              <?php                                               jour
                       $ch = "Bonjour";
                       echo substr($ch,3,4);
                       echo substr($ch,3);

              ?>

❖ Fonction strpos() :

Renvoie la position de la première occurrence d’une chaîne dans une autre chaîne

                                                                                                       strpos(string, string, int): int

                                     la chaîne dans  la chaîne à  où commencer la
                                       laquelle on      trouver       recherche.
                                           cherche

<?php                                                   3
         $ch = "Bonjour";                               4
                                                     FALSE
         echo strpos($ch,"jour",0);
         echo strpos($ch,"o",3);
         echo strpos($ch,"N",0);
?>

❖ Fonction strcmp() :
       Renvoie le résultat de la comparaison de deux chaînes

strcmp(string1, string2): int                                                                Cette fonction renvoie :
                                                                                  0 : si les deux chaînes sont égales
<?php                            !== 0)  ".$ch2;              une valeur négative si la première chaîne est inférieure à
         $ch1 = "Bonjour";       égal à
         $ch2 = "bonjour";                                                                               la seconde
         if (strcmp($ch1, $ch2)                               une valeur positive si la première chaîne est supérieure à
          echo $ch1. "n'est pas
                                                                                                        la seconde.
?>
                                                                                           Bonjour n’est pas égal à bonjour

❖ Fonction str_replace() :
        Remplace certaines occurrences par d’autres dans une chaîne.

str_replace(string1, string2, string3, int): string

Valeur à                                            la chaîne dans        Facultatif : une
remplacer                                           laquelle on va    variable contenant le

             valeur de                                effectuer la           nombre de
           remplacement                             recherche et le       remplacements
                                                    remplacement.
                                                                              effectués
<?php
         $ch =str_replace("o","12","Bonjour",$x) ;                               Ch=B12nj12ur
          echo "Ch=". $ch;                                            Nombre de remplacements=2
          echo "Nombre de remplacements=". $x;

?>

❖ Fonction strtolower() :                          strtolower(string): string
           Convertit une chaîne en minuscules.                          la chaîne à
                                                                         convertir
❖ Fonction strtoupper() :
        Convertit une chaîne en majuscules.     strtoupper(string): string
                                                                    la chaîne à
     <?php                                                            convertir
               $ch ="Bonjour";
                echo strtolower($ch);                               bonjour
                echo strtoupper($ch);                               BONJOUR

     ?>

❖ Fonction trim() :                                             trim(string): string
       Supprime les espaces au début et à la fin d’une chaîne.            la chaîne à
                                                                              traiter

<?php                                                           Bonjour tout le monde
         $ch =" Bonjour tout le monde ";
          echo trim($ch);

?>
```

## [Cours] fondations du HTML

```text
Les bases du HTML

Element?                     Balise?

          Attribut?

Section 1 : NotioÉnlécmoemnpttable  Élément h1
                                     Élément p
Un élément permet de définir        Élément a
un objet dans une page web

Section 1 : Notaiotntrciboumtpstable

  Un attribut permet de compléter un élément en lui donnant des indications
  supplémentaires

                 <balise attribut="…" attribut="…" … > ………… </balise>

     <a href=" http://takiacademy.com" target=" _blank" … > Cliquez ici </a>

Les balises

                   Élément p

  balise                        balise
ouvrante                      fermante
```

## [Cours] for while

```text
Les structures de
contrôle itératives

for
                      while
                                  do … while

Une boucle for répète des instructions jusqu'à ce qu'une condition
donnée ne soit plus vérifiée.

for ( Initialisation; Condition;  Incrémentation)  1) Initialiser la valeur du compteur.
{                                                  2) Ecrire une condition pour fixer la

          instruction 1                                valeur maximale à ne pas dépasser.
          .                                        3) Faire évoluer la valeur du compteur
          .
          instruction N                                par incrémentation.
}
```

## [Cours] form

```text
Les formulaires

  Section 1 : NLoetsionfocrommuplatiarbelse

 Pour créer un formulaire, vous aurez besoin de la
 balise HTML <form> </form> , elle permet
 d'indiquer le début et la fin du formulaire.

Elle contient plusieurs attributs importants :
Action: qui indique l’adresse où les données seront
envoyées
Method: qui définit la manière dont elles seront
transmises (get ou post)
Target: indique où afficher la réponse.
```

## [Cours] Get Post

```text
Les méthodes
GET et POST

❑ Le HTML nous permet de créer nos formulaires.
❑ On peut récupérer et manipuler en PHP les données envoyées par un formulaire.

❑ La transmission de données peut se faire via un formulaire en utilisant deux méthodes : GET Ou POST

La méthode GET

                Inscription.html

Avec la méthode GET, les données envoyées au serveur sont ajoutées à l’URL sous forme de
paramètres.

➔Avec la méthode GET, les données sont visibles dans l’URL ; cette méthode ne convient donc
pas à l’envoi d’informations sensibles.

La méthode POST

Les données envoyées par la méthode POST ne sont pas visibles dans l’URL ; elles sont envoyées dans le corps
de la requête.

➔Avec la méthode POST, les données ne sont pas affichées dans l’URL. Elles sont envoyées dans le
corps de la requête.
```

## [Cours] getelEmentById

```text
Sélectionner des
éléments HTML

getElementById ()
                                 getElementsByName ()

Le DOM est une structure
arborescente qui représente le
document HTML sous la forme
d'une hiérarchie de nœuds.
Chaque nœud de l'arborescence
correspond à un élément, un attribut
ou un texte dans le document

       Pour accéder à un élément HTML on peut utiliser la méthode

                                           document . getElementById ()

document.getElementById("id") : retourne un objet HTML à partir de son id.
```

## [Cours] getelEmentsByName

```text
Sélectionner des
éléments HTML

getElementById ()
                                 getElementsByName ()

Le DOM est une structure
arborescente qui représente le
document HTML sous la forme
d'une hiérarchie de nœuds.
Chaque nœud de l'arborescence
correspond à un élément, un attribut
ou un texte dans le document

Pour accéder à un élément HTML on peut utiliser plusieurs méthodes

document . getElementById ()  document . getElementsByName ()

document.getElementById("id") : retourne un objet HTML à partir de son id.

La méthode javascript getElementsByName( name ) permet de récupérer des éléments
HTML à partir de leur nom.
Le résultat retourné est une liste (similaire à un tableau ), contenant tous les objets
HTML dont le name est passé en paramètre

<form >      type="checkbox"  name="fruit"     value="Fraise"> Fraise <BR>
     <input  type="checkbox"  name="fruit"     value="Banane"> Banane <BR>
     <input  type="checkbox"  name="fruit"     value="Pomme"> Pomme <BR>
     <input

</form>

             let case= document. getElementsByName("fruit")

             case = [ Objet Case 1, Objet Case 2, Objet Case 3]
                              0
                                            1  2
```

## [Cours] html5_titres_paragraphes

```text
HTML5

Les titres et
les paragraphes

                                                                                                                                                                                                                                                                 Vidéo 1

Pourquoi utiliser les bonnes balises ?

<strong>Mon site</strong>               →  Le texte peut s’afficher, mais son rôle reste ambigu.
Bienvenue dans mon cours HTML.

Règle simple : on choisit une balise selon le rôle du contenu, pas seulement selon son apparence.

                                                                                                                                                                                                                                                                                                                                         HTML5

HTML sert à structurer le contenu                                                           Exemple d’organisation

                                  Comme un document avec un titre, des parties et du texte      Titre principal

Une page web doit être lisible et organisée.                                                          Sous-titre

 Les titres indiquent les grandes parties de la page.                                              Paragraphe de texte
 Les paragraphes contiennent les phrases et les                                                 avec plusieurs phrases.
 explications.
 Une bonne structure aide le lecteur à comprendre                                                     Sous-titre
 rapidement.
                                                                                                     Autre paragraphe
                                                                                                        de contenu.

                                                                                                                         HTML5

Les titres en HTML5                                             Hiérarchie des titres

                                  Six niveaux : de <h1> à <h6>  <h1>         le plus important

  <h1>Titre principal</h1>                                      <h2>         sous-titre
  <h2>Sous-titre</h2>
  <h3>Titre de niveau 3</h3>                                    <h3> … <h6>              niveaux inférieurs
  <h4>Titre de niveau 4</h4>
  <h5>Titre de niveau 5</h5>
  <h6>Titre de niveau 6</h6>

                                                                Plus le chiffre est petit, plus le titre est
                                                                                   important.

                                                                                                              HTML5

La balise paragraphe : <p>

                                  Écrire du texte sous forme de blocs lisibles

Un paragraphe représente un bloc de texte.

  <p>Bienvenue sur mon site web.</p>

  <p>J'apprends à créer des pages web avec
  HTML5.</p>

          Affichage dans le navigateur                                          La balise <p> sépare automatiquement
           Bienvenue sur mon site web.                                              les paragraphes avec un espace.

J’apprends à créer des pages web avec HTML5.

                                                                                                                      HTML5

Démonstration dans VS Code                                            <body>
                                                                             <h1>Apprendre le HTML5</h1>
                                  Construire la page étape par étape
                                                                             <h2>Les titres</h2>
  1 Créer un fichier : index.html                                            <p>Les titres organisent le
  2 Ajouter la structure HTML5                                        contenu.</p>
  3 Écrire les titres et les paragraphes
  4 Enregistrer le fichier                                                   <h2>Les paragraphes</h2>
                                                                             <p>Les paragraphes affichent du
                                                                      texte.</p>
                                                                      </body>

                                                                                     VS Code

                                                                      Écrire → Enregistrer → Tester

                                                                                                              HTML5

Test dans le navigateur

                                  Observer le résultat affiché par le code HTML

Après l’enregistrement, ouvrir le fichier dans le navigateur.

                                                    index.html  <h1> apparaît comme le titre
                                                                principal
Apprendre le HTML5                                              <h2> apparaît comme un sous-titre
                                                                <p> affiche le texte normalement
Les titres

Les titres organisent le contenu.

Les paragraphes

Les paragraphes affichent du texte.

                                                                                                   HTML5

Points importants

                                  À signaler pendant l’explication

                                         Ne pas utiliser les titres uniquement pour agrandir le
                                         texte.
                                         Un titre doit indiquer une partie importante du contenu.

                                         Une page contient généralement un seul titre principal
                                         <h1>.
                                         Ensuite, on utilise <h2>, <h3>… pour organiser les sous-
                                         parties.

                                                                                                                                                                                                                                                                 HTML5

Retenons

          Résumé de la leçon

                              <h1> à <h6> servent à créer des titres
                              <h1> est le titre le plus important
                              <p> sert à écrire un paragraphe
                              HTML sert à structurer le contenu d’une page web

                              Règle simple : un contenu bien structuré est plus
                                                       facile à lire.

                                                                                 HTML5
```

## [Cours] if

```text
La structures de contrôle
     conditionnelle if

                                                                                                        1

1. La structure conditionnelle if

        La structure if permet d'exécuter un bloc de code seulement si une condition est vraie..

                                      if (Condition) {
                                         // Code à exécuter si la condition est (true).

                                      } else {
                                         // Code à exécuter si la condition est (false).

                                      }

                                                                                                                                        2

1. La structure conditionnelle if

        La structure if permet d'exécuter un bloc de code seulement si une condition est vraie..

                                        if (Condition1) {
                                           // Code à exécuter si la condition1 est vraie

                                        } elseif (Condition2) {
                                           // Code à exécuter si la condition2 est vraie

                                        }
                                        .
                                        .
                                        else {

                                           // Code à exécuter si aucune des conditions n'est vraie
                                        }

                                                                                                                                        3
```

## [Cours] innerHTML

```text
Modifier le contenu
d’un élément HTML

innerHTML

<élément > Contenu </élément>

                         <élément > Contenu </élément>

En JavaScript , Pour modifier le contenu d’un élément HTML on peut utiliser
                                 l’instruction suivante :

                       document . getElementById (id) . innerHTML = nouveau contenu ;

                                               OU

                 document . getElementsByName (name)[indice] . innerHTML = nouveau contenu;
```

## [Cours] Insertion

```text
Exécution d’une requête
   A l’aide de l’extension MySQLi

(Insertion des données dans une table)

 1. La première opération à faire si on veut exécuter une requête SQL dans une base de données
     c'est la connexion au serveur et la sélection de la BDD

$IdCnx=mysqli_connect(Nom_Serveur, Nom_Utilisateur, Mot_Passe, Nom_BDD);

 2. Afin d'exécuter une requête SQL via un script PHP on fait appel à la fonction mysqli_query().
                                     $res=mysqli_query($IdCnx, $req);

           $IdCnx= L’identifiant de la connexion au serveur
           $req= Une chaine contenant la requête à exécuter (INSERT, UPDATE, DELETE, SELECT )

Soit la base de données "gestionnotes" créer précédemment :

       ELEVE (Num, NomPrenom, DateNais, Niveau)
       MATIERE (Code, Libelle)
       EXAMEN (Num#, Code#, Note)

On va utiliser la page "ajout.html" pour ajouter un élève dans la table « ELEVE"

 Sachant que le clic sur le bouton « Confirmer" fait appel à un fichier intitulée "ajout.php" permettant :
             o D’afficher le message "Eléve déjà existant" dans le cas où la valeur saisie dans du champs
                 NUMERO existe déjà dans la base, ou bien,
             o D’insérer les données de l’élève dans la table ELEVE , puis afficher le message "Enregistrement
                 fait avec succès" OU un message qui indique l’échec de l’insertion dans le cas contraire.
```

## [Cours] Introduction au CSS

```text
Introduction au CSS3 ?

                                                                                                     1

C'est quoi le CSS ?
               Ou écrire le code CSS

C’est quoi le CSS ?  ▪ Le HTML sert à définir les différents
                         éléments d’une page, à leur donner du sens.
 C Cascading
 S Style             ▪ Le CSS va servir à mettre en forme les
 S Sheets                différents contenus définis par le HTML en
 L                       leur appliquant des styles..

                                                                      3

HTML  HTML  +  CSS

Ou écrire le code CSS ?

                                  1. Écrire le CSS au sein du fichier

                                  HTML, dans un élément style

3. Écrire le CSS dans un fichier                                       2. Écrire le CSS au sein du fichier
             séparé
                                                                       HTML, dans des attributs style
```

## [Cours] Introduction HTMLV2

```text
Introduction au
      HTML

                                                                                           1

Qu’est-ce que le HTML ?
                  Environnement de travail
                                                                                                                  2

Qu’est-ce que le HTML ?        1993

     HyperText                       1995
     Markup
     Language            2008        1997

                               1999

                                           3

Qu’est-ce que le HTML ?              HTML1
                                     1993
      HyperText
       Markup                                     HTML2
       Language
                                            1995

                         HTML5 2008         1997 HTML3

                                     1999

                                     HTML4

                                                                                       4

Environnement de travail                          Navigateur

                            Editeur                Google Chrome,
                                          Microsoft Edge. Mozilla Firefox,
           Editeurs de texte: NotePad++,
                        VsCode…                 Opera,Apple Safari …

           Editeur WYSIWYG: Dreamweaver,                                                       5
                        Bluegriffon…
```

## [Cours] introduction

```text
Introduction au JS

                                                                                               1

Pourquoi utiliser le JavaScript ?

        ✓ Le HTML est un langage descriptif. Il permet d’afficher des informations statiquement.
        ✓ Le JavaScript va, lui, permettre de modifier dynamiquement le comportement de cette page HTML.
        Exemple :
        ▪ Afficher/masquer un élément HTML
        ▪ Changer le style d’un élément HTML
        ▪ Valider les champs dans un formulaire
        ▪…

                                                                                                                                        2

Outils pour le développement ?

Éditeur de texte                Outils  Navigateur

                                                                      3

Comment intégrer du JavaScript à du HTML ?

      ➔Directement dans la page HTML
    ▪ Pour ajouter un script dans un document HTML on doit utiliser les balises : <script> </script>

                                                                                                                                     4

Comment intégrer du JavaScript à du HTML ?

      ➔Fichier séparé
  ▪ Nous pouvons insérer un code JavaScript dans un un fichier externe dont l’extension est .js
  ▪ Pour appeler un fichier externe, il suffit d’utiliser la balise :

                              <script src ="adresse_du_fichier_externe" > </script>

                                                                 Le fichier helloworld,js contient le code suivant :

                                                                                               alert(" Hello world ") ;

                                                                                                                                     5

Conventions en JS

❖ Les instructions dans un script sont séparées par ; ou retour à la ligne , Toutes les syntaxes suivantes sont
    donc correctes :

instructionA       instructionA; instructionB ;
instructionB

❖ Très souvent, il est conseillé de placer vos balises scripts dans l'entête du code HTML (head).

❖ L’insertion de commentaires aide à expliquer certaines instructions du code JavaScript :
ƒ Pour insérer une ligne de commentaire, utiliser // suivi du commentaire
ƒ Pour insérer un commentaire sur plusieurs lignes placer le entre /* et */

                                                                                                                 6
```

## [Cours] isset

```text
La fonction isset()

                                                                                             1

La fonction isset()

        La fonction isset() détermine si une variable est déclarée et est différente de null.
                                              isset($variable) : Booléen

                                                                                                                                       2

LLaaffoonnccttiioonniisssseett(())

<<??pphhpp

            $$xx==22002255;;

            $$cchh=;null ;

            eecchhoo((iissseett(($$xx)));;    true

            eecchhoo((iissseett(($$cchh)));;  false

            eecchhoo((iissseett(($$yy)));;    false

??>>

                                                     3
```

## [Cours] le type booleen

```text
Le type booléen en JS

                                                                                                    1

Le type booléen

        Une variable javascript de type booléen (Boolean) peut prendre la valeur true (vrai) ou false (faux) .

                                                Exemples de variables de type booléen:
                                                X= true ;
                                                Y= false ;
                                                Z= 10 >20 ;

                                                                                                                                        2

Le type boolean         x= 10 ;
                        y= 20 ;
  Z= x == y ; // false
  Z= x != y ; // true
  Z= x > y ; // false
  Z= x >= y ; // false
  Z= x < y ; // true
  Z= x <= y ; // true

                                 3

Le type boolean

                 x= 10 ; y= 20 ; z=30;

                 Test = !(x==y) ; // true
                 Test = (x<y) && (x>y) ; // false
                 Test = (x<y) || (x>y) ; // true

                                                                                                         4
```

## [Cours] le type chaine (2)

```text
Le type String en JS

                                                                                                 1

Le type String

        Une variable javascript de type String peut prendre une chaine de caractères .

                                                Exemples de variables de type String:
                                                ch1= "Bonjour" ;
                                                ch2= "a" ;
                                                ch3= "" ;

        Pour déclarer une chaîne de caractères, on utilise les guillemets (" ") ou apostrophes (' ').

                                                Exemple:
                                                ch1= "Bonjour" ; OU ch1= 'Bonjour’ ;

                                                                                                                                        2

Le type String

                ch1= "B o n j o u r" ;
                        0 1 2 3 4 5 6

❖ On peut accéder à un caractère dans une chaine à travers son indice.

                Exemple:
                ch1[0] // "B"
                ch1[1] // "o"

❖ Les chaînes de caractères JavaScript sont immuables

                                           Exemple:
                                           ch1= "Table" ;
                                           ch1[0] = "C" ; // erreur

                                                                        3

Le type String

        ❖ Pour concaténer des chaines de caractères on peut utiliser l’opérateur +.

                                        Exemple:
                                        ch1= "Taki" ; ch2= "academy" ;
                                        ch=ch1+ " " +ch2 ; // "Taki academy"
                                        ch=ch1+ch2 + 2025; // "Takiacademy2025"

                                                                                                                                        4

Le type String

                                                                                                                                        5

Le type String

        ❖ length: retourne le nombre de caractères contenus dans la chaîne.

                                          Exemple:
                                          ch1= "Taki" ; ch2= ""
                                          a=ch1.length ; // 4
                                          b=ch2.length ; // 0

                                                                                                                                        6

Le type String

        ❖ indexOf: permet de retourner la position d’une chaine passée en paramètre. Si la chaine existe alors sa
            position (comprise entre 0 et la longueur de la chaîne - 1) est retournée, sinon (la chaine ne figure pas
            dans la chaîne) alors la valeur -1 est retournée.

                                         Exemple:
                                         ch1= "Taki" ; ch2= "ki" , ch3= "ka"
                                         a=ch1.indexOf(ch2) ; // 2
                                         b=ch1.indexOf(ch3) ; // -1

         indexOf() peut accueillir un deuxième paramètre qui est un entier qui indique à partir de quelle position de
         la chaîne on commencera la recherche de la chaine passé en premier paramètre.

                                                              Exemple:
                                                              ch1= "Taki" ; ch2= "a"
                                                              a=ch1.indexOf(ch2) ; // 1
                                                              b=ch1.indexOf(ch2 , 2) ; // -1

                                                                                                                                        7

Le type String

      ❖ lastIndexOf: La méthode est similaire à indexOf(), à la différence que la recherche se fait de droite à gauche.

                                       Exemple:
                                       ch1= "Takiacademy" ; ch2= "a" , ch3= "kia", ch4= "s",
                                       a=ch1.lastIndexOf(ch2) ; // 6
                                       b=ch1.lastIndexOf(ch3) ; // 2
                                       b=ch1.lastIndexOf(ch4) ; // -1

                                                  ch1= "T a k i a c a d e m y" ;
                                                          0 1 2 3 4 5 6 7 8 9 10

                                                                                                                                        8

Le type String

           lastIndexOf() peut accueillir un deuxième paramètre qui est un entier qui indique à partir de quelle position
           de la chaîne on commencera la recherche de la chaine passée en premier paramètre.

                                                  Exemple:
                                                  ch1= "Takiacademy" ; ch2= "a"
                                                  a=ch1.lastIndexOf(ch2 , 5) ; // 4

                                                  ch1= "T a k i a c a d e m y" ;
                                                          0 1 2 3 4 5 6 7 8 9 10

                                                                                                                                        9

Le type String

           substring(d , f) : Extrait une sous-chaîne en partant de la position d et jusqu’à la position f (non incluse).
           Si la position f n'est pas précisée, la chaîne est extraite depuis la position d et jusqu’a sa fin.

Exemple:                              ch= "T a k i a c a d e m y" ;
ch= "Takiacademy" ;                          0 1 2 3 4 5 6 7 8 9 10
ch1=ch.substring( 2, 5 ) ; // "kia"
ch2=ch.substring( 4 ) ; // "academy"

                                                                                                                           10

Le type String

           replace(ch1 , ch2) : permet de remplacer la première occurrence de la chaine ch1 par la chaine ch2.

                                              Exemple:
                                              ch= "Takiacademy" ;
                                              ch1=ch.replace("a" , "A" ) ; /
                                               //ch1= "TAkiacademy"

                                                                                                                                      11

Le type String

           toLowerCase() : permet de transformer une chaine en minuscule.
           toUpperCase() : permet de transformer une chaine en majuscule.

                                Exemple:
                                ch= "Takiacademy" ;
                                ch1=ch.toLowerCase() ; //ch1= " takiacademy "
                                ch2=ch.toUpperCase() ; //ch2= " TAKIACADEMY"

                                                                                                                                      12

Le type String

           trim() : permet de supprimer tous les espaces existants au début et à la fin d’une chaine.
           N'a pas d'effet sur les caractères d'espacement à l'intérieur de la chaîne.

                                Exemple:
                                ch= " Bonjour tout le monde " ;
                                ch1=ch.trim() ; //ch1= "Bonjour tout le monde"

                                                                                                                                      13

Le type String

           String.fromCharCode(num1, num2, …. ,numN) : Crée une chaîne à partir d'une série de codes ASCII.

                                Exemple:
                                ch=String.fromCharCode(104, 101, 108, 108, 111) ;
                                //ch= "hello"

                                                                                                                                      14
```

## [Cours] le type chaine

```text
Le type String en JS

                                                                                                 1

Le type String

        Une variable javascript de type String peut prendre une chaine de caractères .

                                                Exemples de variables de type String:
                                                ch1= "Bonjour" ;
                                                ch2= "a" ;
                                                ch3= "" ;

        Pour déclarer une chaîne de caractères, on utilise les guillemets (" ") ou apostrophes (' ').

                                                Exemple:
                                                ch1= "Bonjour" ; OU ch1= 'Bonjour’ ;

                                                                                                                                        2

Le type String

                ch1= "B o n j o u r" ;
                        0 1 2 3 4 5 6

❖ On peut accéder à un caractère dans une chaine à travers son indice.

                Exemple:
                ch1[0] // "B"
                ch1[1] // "o"

❖ Les chaînes de caractères JavaScript sont immuables

                                           Exemple:
                                           ch1= "Table" ;
                                           ch1[0] = "C" ; // erreur

                                                                        3

Le type String

        ❖ Pour concaténer des chaines de caractères on peut utiliser l’opérateur +.

                                        Exemple:
                                        ch1= "Taki" ; ch2= "academy" ;
                                        ch=ch1+ " " +ch2 ; // "Taki academy"
                                        ch=ch1+ch2 + 2025; // "Takiacademy2025"

                                                                                                                                        4

Le type String

                                                                                                                                        5

Le type String

        ❖ length: retourne le nombre de caractères contenus dans la chaîne.

                                          Exemple:
                                          ch1= "Taki" ; ch2= ""
                                          a=ch1.length ; // 4
                                          b=ch2.length ; // 0

                                                                                                                                        6

Le type String

        ❖ indexOf: permet de retourner la position d’une chaine passée en paramètre. Si la chaine existe alors sa
            position (comprise entre 0 et la longueur de la chaîne - 1) est retournée, sinon (la chaine ne figure pas
            dans la chaîne) alors la valeur -1 est retournée.

                                         Exemple:
                                         ch1= "Taki" ; ch2= "ki" , ch3= "ka"
                                         a=ch1.indexOf(ch2) ; // 2
                                         b=ch1.indexOf(ch3) ; // -1

         indexOf() peut accueillir un deuxième paramètre qui est un entier qui indique à partir de quelle position de
         la chaîne on commencera la recherche de la chaine passé en premier paramètre.

                                                              Exemple:
                                                              ch1= "Taki" ; ch2= "a"
                                                              a=ch1.indexOf(ch2) ; // 1
                                                              b=ch1.indexOf(ch2 , 2) ; // -1

                                                                                                                                        7

Le type String

      ❖ lastIndexOf: La méthode est similaire à indexOf(), à la différence que la recherche se fait de droite à gauche.

                                       Exemple:
                                       ch1= "Takiacademy" ; ch2= "a" , ch3= "kia", ch4= "s",
                                       a=ch1.lastIndexOf(ch2) ; // 6
                                       b=ch1.lastIndexOf(ch3) ; // 2
                                       b=ch1.lastIndexOf(ch4) ; // -1

                                                  ch1= "T a k i a c a d e m y" ;
                                                          0 1 2 3 4 5 6 7 8 9 10

                                                                                                                                        8

Le type String

           lastIndexOf() peut accueillir un deuxième paramètre qui est un entier qui indique à partir de quelle position
           de la chaîne on commencera la recherche de la chaine passée en premier paramètre.

                                                  Exemple:
                                                  ch1= "Takiacademy" ; ch2= "a"
                                                  a=ch1.lastIndexOf(ch2 , 5) ; // 4

                                                  ch1= "T a k i a c a d e m y" ;
                                                          0 1 2 3 4 5 6 7 8 9 10

                                                                                                                                        9

Le type String

           substring(d , f) : Extrait une sous-chaîne en partant de la position d et jusqu’à la position f (non incluse).
           Si la position f n'est pas précisée, la chaîne est extraite depuis la position d et jusqu’a sa fin.

Exemple:                              ch= "T a k i a c a d e m y" ;
ch= "Takiacademy" ;                          0 1 2 3 4 5 6 7 8 9 10
ch1=ch.substring( 2, 5 ) ; // "kia"
ch2=ch.substring( 4 ) ; // "academy"

                                                                                                                           10

Le type String

           replace(ch1 , ch2) : permet de remplacer la première occurrence de la chaine ch1 par la chaine ch2.

                                              Exemple:
                                              ch= "Takiacademy" ;
                                              ch1=ch.replace("a" , "A" ) ; /
                                               //ch1= "TAkiacademy"

                                                                                                                                      11

Le type String

           toLowerCase() : permet de transformer une chaine en minuscule.
           toUpperCase() : permet de transformer une chaine en majuscule.

                                Exemple:
                                ch= "Takiacademy" ;
                                ch1=ch.toLowerCase() ; //ch1= " takiacademy "
                                ch2=ch.toUpperCase() ; //ch2= " TAKIACADEMY"

                                                                                                                                      12

Le type String

           trim() : permet de supprimer tous les espaces existants au début et à la fin d’une chaine.
           N'a pas d'effet sur les caractères d'espacement à l'intérieur de la chaîne.

                                Exemple:
                                ch= " Bonjour tout le monde " ;
                                ch1=ch.trim() ; //ch1= "Bonjour tout le monde"

                                                                                                                                      13

Le type String

           String.fromCharCode(num1, num2, …. ,numN) : Crée une chaîne à partir d'une série de codes ASCII.

                                Exemple:
                                ch=String.fromCharCode(104, 101, 108, 108, 111) ;
                                //ch= "hello"

                                                                                                                                      14
```

## [Cours] le type Number

```text
Le type Number en JS

                                                                                                    1

Le type Number
                L’objet Math

Le type Number

        Une variable javascript est de type Number si sa valeur est une valeur numérique (entier ou réel).

                                                Exemples de variables de type Number:
                                                X=123
                                                Y=1,25
                                                Z=-2,5

                                                                                                                                        3

Le type Number

        Il existe de nombreuses opérations pour les nombres :

                                                                                                                                        4

L’objet Math

        L'objet Math de JavaScript permet de réaliser plusieurs opérations mathématiques:

                                                                                                                                        5

L’objet Math

        L'objet Math de JavaScript permet de réaliser plusieurs opérations mathématiques:

                                                             Math.abs(-1) // 1
                                                             Math.abs(1) // 1

                                                                                                                                        6

L’objet Math

        L'objet Math de JavaScript permet de réaliser plusieurs opérations mathématiques:

                                                             Math.sqrt(4) // 2
                                                             Math.sqrt(2) // 1.414
                                                             Math.sqrt(-2) // NaN

                                                                                                                                        7

L’objet Math

        L'objet Math de JavaScript permet de réaliser plusieurs opérations mathématiques:

                                                               Math.round(75.2) // 75
                                                               Math.round(75.5) // 76
                                                               Math.round(75.7) // 76

                                                                                                                                        8

L’objet Math

        L'objet Math de JavaScript permet de réaliser plusieurs opérations mathématiques:

                                                             Math.trunc(75.2) // 75
                                                             Math.trunc(75.5) // 75
                                                              Math.trunc(75.7) // 75

                                                                                                                                        9

L’objet Math

        L'objet Math de JavaScript permet de réaliser plusieurs opérations mathématiques:

                                                             Math.random() // 0
                                                             Math.random() // 0.5
                                                             Math.random() // 0.001

                                                                                                                                      10
```

## [Cours] Les balises semantiques

```text
Les balises sémantiques

<header>            <section>

<nav>               <article>

<main>                   <aside>

          <footer>

         Section 1 :
Qu’est-ce qu’une balise sémantique ?
Notion comptable

Une balise sémantique est une balise qui donne une indication sur le
contenu qu’elle entoure, Elle permet de renseigner les robots des moteurs
de recherche sur l’importance et la nature des éléments d’une page

      Les balises sémantiques

❑ <header> </header>: contient l’en-tête de la page
❑ <nav> </nav>: contient le menu de navigation
❑ <main> </main>: représente le contenu principal
❑ <article> </article>: diviser le contenu principal en

    des contenus indépendants

      Les balises sémantiques

❑ <section> </section>: est utilisée pour regrouper des
   éléments différents, mais partageant le même thème

❑ <aside> </aside>: représente le contenu qui n’est pas
    lié directement au contenu principal

❑ <footer> </footer>: représente le pied de la page
```

## [Cours] Les bases de php

```text
Les bases du langage
            PHP

❑ Un script PHP doit être encadré par les balises <?php et ?>
❑ Le séparateur d'instructions est le point-virgule ( ; )

❑ La fonction echo affiche un ou plusieurs arguments. Si l’argument est une chaîne de caractères, il doit être
   placé entre guillemets simples ‘ ou doubles "

❑ Pour commenter le code, on utilise :
   ✓ Commentaire sur une ligne: //
   ✓ Commentaire sur plusieurs lignes: /* ... */

LES VARIABLES

  ❑ Les variables sont précédées du signe $, quels que soient leurs types. Ainsi pour déclarer une variable X :
              $X=1;

  ❑ Les variables PHP sont à typage faible. C'est PHP qui décide de leur type lors de l'affectation.
  Il existe six types de données :

       1.Entier (int, integer)
       2.Décimal (real, float, double)
       3.Chaîne de caractères (string)
       4.Tableau (array)
       5.Objet (object)
       6.Booléen (boolean )

   ❑ PHP permet de définir des constantes à l'aide de la fonction define.
               define("CONSTANTE", "rouge" );

❑ PHP dispose des opérateurs classiques de comparaison:
     ➢ == égalité
     ➢ < inférieur strict
     ➢ > supérieur strict
     ➢ <= inférieur ou égal
     ➢ >= supérieur ou égal
     ➢ != négation

❑ Les opérateurs logiques sont utilisés dans les tests:
     ➢ && et
     ➢ || ou
     ➢ xor ou exclusif
     ➢ ! négation

❑ Les opérateurs arithmétiques :
➢ + addition
➢ - soustraction
➢ / division
➢ * Multiplication
➢ % modulo
➢ ++ incrément
➢ -- décrément

Enregistrer et exécuter un fichier PHP
 ❑ À partir du moment où l’on ouvre une balise PHP dans un fichier HTML, nous devons enregistrer le fichier

    avec l’extension .php. C’est essentiel pour que le serveur comprenne que la page contient du code PHP
    qu’il devra exécuter.
 ❑ Dans notre cas, nous travaillons en local. Pour exécuter du code PHP, il va falloir utiliser le logiciel qu’on a
    installé précédemment (XAMPP ou EASYPHP). Pour cela, on doit enregistrer notre fichier dans le sous-
    dossier dédié du logiciel choisi (dans le sous-dossier « www » ou « htdocs » )

 ❑ Pour lancer l’exécution du fichier PHP , il suffit de cliquer sur le bouton « Admin » du module « Apache »

                                                                   Sélectionner
                                                                   le fichier PHP

                                                                    à exécuter
```

## [Cours] les bordures

```text
Les bordures

                                                                                       1

Border-width
                        Border-style
                                              Border-color
                                                                  Border-radius

Les bordures en CSS

            ❑ border-width gère l’épaisseur de la bordure
            ❑ border-color gère la couleur de la bordure

                                                                                                                                        3

Les bordures en CSS

             ❑ border-style gère le type de la bordure

                                                                                                                                        4

Les bordures en CSS

            ❑ border-radius permet d’arrondir les coins de la bordure

                                                                                                                                        5
```

## [Cours] les div et span

```text
Div et Span

   Section 1 : Notion comptDaibvle

<div> </div>: utiliser pour regrouper plusieurs éléments HTML de type block ou
inline afin de pouvoir ensuite appliquer les mêmes styles CSS à tous les éléments
contenus

   Section 1 : Notion compstpaabnle

<span> </span>: utiliser pour regrouper plusieurs éléments HTML de type inline
Span sert surtout à associer un style à une partie d'un texte

   Section 1 : Notion compstpaabnle

<span> </span>: utiliser pour regrouper plusieurs éléments HTML de type inline
Span sert surtout à associer un style à une partie d'un texte
```

## [Cours] les evenements

```text
Les événements HTML

   Événements                                                  Description
onblur         Se déclenche au moment où l’élément perd le focus.
onclick        Se déclenche lors d’un clic sur l’élément.
onfocus        Se déclenche au moment où l’élément obtient le focus.
oninput        Se déclenche dès que la valeur d’un élément a changé.
onload         Se déclenche lorsque la page est complètement chargée.
onmouseover    Se déclenche lorsque le pointeur de la souris survole l’élément.
onmouseout     Se déclenche lorsque le pointeur de la souris sort de l’élément.
onplay         Se déclenche lorsque la lecture d’un fichier audio/vidéo commence.
onpause        Se déclenche lorsqu’un élément audio/vidéo est mis en pause.
onsubmit       Se déclenche lorsqu’un formulaire est soumis.
onchange       Se déclenche lorsque la valeur d’un élément est modifiée.
onkeydown      Se déclenche lorsqu’une touche du clavier est pressée.
onkeyup        Se déclenche lorsqu’une touche est relâchée.
```

## [Cours] les filtres

```text
Les filtres

                                                                                  1

blur
                     grayscale
                                            invert

Qu’est-ce qu’un filtre ?

       ❑ Les filtres CSS permettent d'appliquer des effets visuels à un élément, souvent une image .

                                                                                                                                     3

L’effet blur

            ❑ Le filtre blur (Flou Gaussien) permet de rendre flou une image.

                                                          Flou Gaussien

                                                filter: blur( valeur en px)
                                                                                                                                        4

L’effet grayscale

            ❑ Le filtre grayscale permet d'afficher une image en niveaux de gris (ou en noir et blanc).

                                                          Niveaux de gris

                                             filter: grayscale( valeur en %)
                                                                                                                                        5

L’effet invert

            ❑ Le filtre invert permet d'afficher le négatif d'une image .

                                                             Le négatif

                                             filter: invert( valeur en %)
                                                                                                                                        6
```

## [Cours] les images

```text
Les images

Insérer une image

SeCcotmiomne1nt:inNsoétrieorn ucnoempimtabglee                     src
                                                cet attribut permet d'indiquer la
La balise qui permet
d'insérer une image est                                   source de l'image
une balise orpheline : <img>
                                                                Attributs
                                                               obligatoires

                                                                         Alt

                                                cet attribut permet de donner à l'image
                                                        une description alternative.
```

## [Cours] les keyframes en css (2)

```text
Les keyframes

                                                                                         1

transition VS animation

                                       Transition                         Animation

                         ❑ Permet à un élément de passer   ❑ Permet à un élément de passer d'un
                            d'un état A à un état B           état A à un état D avec des étapes
                                                              intermédiaires entre les deux
                         ❑ Nécessite un événement pour se
                            déclencher                     ❑ Peut se déclencher automatiquement

                                                                                                  2

Les animations

    ❑ Une animation est définie à l’aide de règles @keyframes, qui permettent de concevoir des animations
        comportant plusieurs étapes et de créer ainsi des animations plus complexes et dynamiques.

  ❑ Chaque règle @keyframes contient une liste de sélecteurs d'étapes dont chacun contient le pourcentage
      d'avancement de l'animation auquel il correspond ainsi que les informations de style qui correspondent
      à cette étape.

  ❑ Les étapes peuvent être listées dans n'importe quel ordre. Elles seront enchaînées dans l'ordre indiqué
      par le pourcentage d'avancement.

 ❑ Seules les propriétés qui sont définies sur les étapes de début (0%) et de fin (100%) seront animées.
     Toutes les propriétés qui ne sont pas incluses dans les descriptions de ces étapes conserveront leurs
     valeurs de départ au cours de l'animation.

                                                                                                                                     3

❑ La syntaxe générale de la propriété @keyframes est la suivante :

@keyframes nom_de_l'animation {
            0% {
                        propriété: valeur;
            }

             pourcentage {                                          ✓ nom_de_l'animation est le nom de
                          propriété: valeur;                            l'animation (il doit être unique)
                         }
                                                                    ✓ pourcentage : les propriétés CSS
   ...                                                                  appliquées à l'élément à chaque
                                                                        étape de l’animation(de 0% à
   100%{  propriété: valeur;                                            100%)
     }
                                                                                                                 4
}

Pour appliquer une animation à un élément, on utilise les propriétés css suivantes:
❑ animation-name: permet de définir le nom de l’animation à exécuter
❑ animation-duration : permet de définir le temps que doit durer une animation
❑ animation-delay : permet de définir le délai entre le moment où l'élément est chargé et le moment où

    l'animation commence.
❑ animation-direction : permet d’indiquer si l'animation doit alterner entre deux directions de

    progression (faire des allers-retours) ou recommencer au début à chaque cycle de répétition.
❑ animation-iteration-count : permet d’indiquer le nombre de fois que l'animation est répétée. On peut

    utiliser le mot-clé infinite afin de répéter une animation infiniment.
❑ animation-fill-mode : permet d’indiquer les valeurs qui doivent être appliquées aux propriétés avant et

    après l'exécution de l'animation.
❑ animation-timing-function :permet de configurer la fonction de minutage d'une animation, autrement

    dit comment celle-ci accélère entre l'état initial et l'état final notamment grâce à des fonctions décrivant
    des courbes d'accélération.
❑ animation-play-state : permet d'interrompre (« pause ») ou de reprendre l'exécution d'une animation.

                                                                                                                                 5
```

## [Cours] les keyframes en css

```text
Les keyframes

                                                                                         1

transition VS animation

                                       Transition                         Animation

                         ❑ Permet à un élément de passer   ❑ Permet à un élément de passer d'un
                            d'un état A à un état B           état A à un état D avec des étapes
                                                              intermédiaires entre les deux
                         ❑ Nécessite un événement pour se
                            déclencher                     ❑ Peut se déclencher automatiquement

                                                                                                  2

Les animations

    ❑ Une animation est définie à l’aide de règles @keyframes, qui permettent de concevoir des animations
        comportant plusieurs étapes et de créer ainsi des animations plus complexes et dynamiques.

  ❑ Chaque règle @keyframes contient une liste de sélecteurs d'étapes dont chacun contient le pourcentage
      d'avancement de l'animation auquel il correspond ainsi que les informations de style qui correspondent
      à cette étape.

  ❑ Les étapes peuvent être listées dans n'importe quel ordre. Elles seront enchaînées dans l'ordre indiqué
      par le pourcentage d'avancement.

 ❑ Seules les propriétés qui sont définies sur les étapes de début (0%) et de fin (100%) seront animées.
     Toutes les propriétés qui ne sont pas incluses dans les descriptions de ces étapes conserveront leurs
     valeurs de départ au cours de l'animation.

                                                                                                                                     3

❑ La syntaxe générale de la propriété @keyframes est la suivante :

@keyframes nom_de_l'animation {
            0% {
                        propriété: valeur;
            }

             pourcentage {                                          ✓ nom_de_l'animation est le nom de
                          propriété: valeur;                            l'animation (il doit être unique)
                         }
                                                                    ✓ pourcentage : les propriétés CSS
   ...                                                                  appliquées à l'élément à chaque
                                                                        étape de l’animation(de 0% à
   100%{  propriété: valeur;                                            100%)
     }
                                                                                                                 4
}

Pour appliquer une animation à un élément, on utilise les propriétés css suivantes:
❑ animation-name: permet de définir le nom de l’animation à exécuter
❑ animation-duration : permet de définir le temps que doit durer une animation
❑ animation-delay : permet de définir le délai entre le moment où l'élément est chargé et le moment où

    l'animation commence.
❑ animation-direction : permet d’indiquer si l'animation doit alterner entre deux directions de

    progression (faire des allers-retours) ou recommencer au début à chaque cycle de répétition.
❑ animation-iteration-count : permet d’indiquer le nombre de fois que l'animation est répétée. On peut

    utiliser le mot-clé infinite afin de répéter une animation infiniment.
❑ animation-fill-mode : permet d’indiquer les valeurs qui doivent être appliquées aux propriétés avant et

    après l'exécution de l'animation.
❑ animation-timing-function :permet de configurer la fonction de minutage d'une animation, autrement

    dit comment celle-ci accélère entre l'état initial et l'état final notamment grâce à des fonctions décrivant
    des courbes d'accélération.
❑ animation-play-state : permet d'interrompre (« pause ») ou de reprendre l'exécution d'une animation.

                                                                                                                                 5
```

## [Cours] les liens

```text
Les liens hypertextes

Les types de liens
             Comment créer un lien

                                                                                                                                                                      2

Section 1 : NoTtiyopnescodmeptliaebnlse

Sert à naviguer        Lien              Sert à ouvrir un
d’une page à une  Hypertexte               site externe

  autre dans le
   même site

                  Se déplacer à une
                    section précise
                    dans une page.

Création d’un lien

                                  Syntaxe
   <a href=" …………" target =" …………" > ancre </a>

                  Attribut target

    Valeur de target  Description / Effet                                                 Résultat attendu

_self                 Ouvre le lien dans le même onglet ou la même fenêtre (valeur par Le site s’ouvre dans le même onglet.
                      défaut).

_blank                Ouvre le lien dans un nouvel onglet ou une nouvelle fenêtre.        Le site s’ouvre dans un nouvel onglet.

_parent               Ouvre le lien dans la fenêtre ou le cadre parent (utile avec les    Le site s’ouvre dans la page parente.
                      <iframe>).

_top                  Ouvre le lien dans la fenêtre principale, même s’il y a des cadres  Brise les cadres et ouvre le site dans la fenêtre
                      imbriqués.                                                          principale.

nom_personnalisé      Ouvre le lien dans une <iframe> nommé, que tu définis toi-même. Si le <iframe name="f"> existe déjà, le lien s’y
                                                                                                           ouvre dans cette iframe.
```

## [Cours] les listes (2)

```text
Les propriétés des listes

                                                                                                       1

list-style-type
                      list-style-position
                                            list-style-image

Rappel

       ❑ En HTML pour créer une liste on utilise l’élément :
                  <ul> Pour les listes à puces
                  <ol> Pour les listes numérotées

                                                                                                                                        3

List-style-type

            ❑ La propriété list-style-type permet de définir le type de puces ou de numérotation à utiliser pour les
                listes (un cercle, un caractère, un compteur spécifique, etc.).

            none: Aucun marqueur n'est affiché.
                                                                                                                                        4

List-style-position

            ❑ La propriété list-style-position détermine si les puces (ou les numéros) doivent être affichés
                à l'intérieur ou à l'extérieur (en retrait négatif) de la liste.

                       inside             Valeur                outside

Les puces ou les numéros se positionnent           Les puces ou les numéros se
   dans le paragraphe, en repoussant la           positionnent dans la marge de
           première ligne de texte.
                                                         l’élément de la liste

                                                                                                              5

List-style-image

            ❑ La propriété list-style-image permet de mettre une image comme puce devant les éléments de la liste
                                       list-style-image: url( "adresse de l'image" )

                                                                                                                                        6
```

## [Cours] Les listes

```text
Les listes

                                                                              1

   Listes ordonnées
Listes non ordonnées

    Définition

une liste est un ensemble d’éléments regroupés dans un ordre logique. C’est une
manière d’organiser des informations pour les présenter plus clairement

liste non ordonnée:  Types de listes   liste ordonnée:

• HTML5                               1. HTML5
• CSS3                                2. CSS3
• JS                                  3. JS

                                                                                 3

       Syntaxe

       liste non ordonnée          liste ordonnée

<ul>   <li>Élément 1 </li>  <ol>   <li>Élément 1 </li>
</ul>  <li>Élément 2 </li>  </ol>  <li>Élément 2 </li>
       <li>Élément 3 </li>         <li>Élément 3 </li>

                                                        4
```

## [Cours] Les structures de controles itératives

```text
Les structures de contrôle
 itératives : for, while et

          do...while.

                                                                                                          1

1. La boucle for

       La boucle for en PHP est une structure répétitive qui permet de répéter plusieurs fois une ou plusieurs
       instructions un nombre de fois connu à l’avance .

                              For (initialisation, condition , incrémentation)
                               { // code à répéter }

                                 ▪ Initialisation est évaluée une fois
                                 ▪ Condition est évaluée avant chaque itération
                                 ▪ Incrémentation est évaluée après chaque itération

                                                                                                                                        2

2. La boucle for

   for ($i=0, $i < =nbr , $i++)
   { // code à répéter }

                                                                                                                                        3

2. La boucle while

La boucle while répète un bloc de code tant que la condition spécifiée est vraie. .

while (Condition)                                                                    do
{                                                                                    {
// code block                                                                        // code block
}                                                                                    } while (Condition)

▪ Le bloc de code peut                                                               ▪ Exécute toujours le
   être exécuté 0 fois.                                                                 bloc de code au moins
                                                                                        une fois.

                                                                                                               4
```

## [Cours] les tableaux (2)

```text
Les tableaux en PHP

UN TABLEAU, C'EST QUOI EN PHP ?

❑ En PHP, les tableaux sont de type array

❑ Les tableaux peuvent stocker une ou plusieurs valeurs de types différents..

T= Taki  2023 0,5 FALSE

❑ Lors de la déclaration d’un tableau, il n’est pas nécessaire de préciser sa taille ni le type des données qu’il
   contiendra.

               Le langage PHP propose également deux types distincts de tableaux :

Diapositive 4  Diapositive 5

Tableaux indexés

❑ Un tableau indexé contient des indices numériques
❑ Ces indices commencent par défaut à 0 et s’incrémentent de 1 à chaque élément.

T= Taki           2023  0,5 FALSE
           0        1
                        2  3         Indices

❑ Pour créer un tableau indexé en PHP il existe plusieurs méthodes:

                   Première méthode            Deuxième méthode
$T=array("Taki",2023,0.5,FALSE);
                                     $T=array();
                                     $T[0]="Taki";
                                     $T[1]=2023;
                                     $T[2]=0.5;
                                     $T[3]=FALSE;

Tableaux associatifs

❑ Un tableau associatif contient des clés.
❑ Ces clés sont des chaînes de caractères qui permettent d’identifier plus clairement le contenu des cases.

T= Taki  2023   FALSE

Nom      Année  Ouvert  Clés

❑ Pour créer un tableau associatif en PHP il existe plusieurs méthodes:

                           Première méthode       Deuxième méthode

$T=array("Nom" => "Taki", "Année" => 2023,   $T=array();
"Ouvert" => FALSE);                          $T["Nom"]="Taki";
                                             $T["Année"]=2023;
                                             $T["Ouvert"]=FALSE;

count($tab) : retourne un entier qui indique le nombre de cases d’un tableau.

Application
Créer un tableau indexé contenant 5 entiers aléatoires composés de deux chiffres
Puis afficher le contenu de chaque case
```

## [Cours] les tableaux (3)

```text
Propriétés des tableaux

                                                                                                       1

table-layout
                      border-collapse

table-layout

       ❑ La propriété table-layout définit si les largeurs des colonnes d'un tableau sont déterminées
           d'après leur contenu ou d'après un calcul prédéfini

                       auto               Valeur                           fixed

La largeur du tableau et de ses cellules          La largeur des colonnes n’est pas
              dépend du contenu.                  déterminée par leur contenu. Le
                                                  navigateur la calcule en fonction de la
                                                  largeur totale du tableau, des dimensions
                                                  éventuellement définies pour les colonnes
                                                  ou les premières cellules, ainsi que du
                                                  nombre de colonnes

                                                                                                       3

border-collapse

       ❑ La propriété border-collapse définit si les bordures des cellules d'un tableau sont fusionnées ou
           séparées par un espace

                    separate             Valeur                   collapse

Valeur par défaut , les bordures seront          Les bordures adjacentes vont être
           séparées et distinctes .                              fusionnées.

                                                                                                            4
```

## [Cours] Les tableaux

```text
Les tableaux peuvent servir de grille qui contient des données structurées en ligne
et en colonne. Comme par exemple une liste d'articles avec leurs prix. Mais ils
peuvent servir également de conteneurs qui renferment d'autres objet HTML afin
de structurer sa page Web sous forme de cellules et faciliter ainsi la mise en page.

Pour créer un tableau nous avons besoin, au moins, de trois balises de
base: <table>, <tr> et <td>.

   • Balise <table>

La balise <table> est le conteneur principal. Elle permet de déclarer un tableau et
peut accueillir de nombreux attributs dont les plus fréquents sont:

    ➢ border: définit l’épaisseur de la bordure du tableau (et de ses cellules). Elle
        est exprimée en pixels (px) mais nous nous contentons de déclarer la valeur
        sans l'unité. Celle-ci étant implicite et connue par le navigateur.

    ➢ width: définit la largeur du tableau. Elle est exprimée en pixel ou en
        pourcentage. Si on entend les pixels alors on met la valeur sans l'unité. Si
        c'est du pourcentage alors on met la valeur suivie du symbole %.

    ➢ height: définit la hauteur du tableau en pixel. Mais il vaut mieux ne pas
        déclarer cet attribut et laisser le tableau s'étirer en fonction de la taille de
        son contenu.

    ➢ bgcolor: désigne la couleur de l'arrière-plan du tableau. Cette couleur est
        exprimée en nom anglais ou en code de couleur.

    ➢ cellspacing: signifie l'espacement entre les différentes cellules du tableau.
        Sa valeur est exprimée en pixel (implicite).

   • Balise <tr>

Même si vous déclarez la balise <table> dans le code, rien ne s'affichera sur le
navigateur. En effet, ce qui peut être affiché ce sont les cellules d'un tableau, et
une cellule c'est au moins une ligne et une colonne.

La balise <tr> permet d'ajouter une ligne à un tableau. Elle est directement
déclarée dans la balise <table>. Il y a donc autant de balises <tr> que de lignes.

   • Balise <td>

La balise <td> représente une colonne. C'est elle en fait le vrai conteneur, car
c'est elle qui peut accueillir du contenu. Elle est déclarée dans la balise <tr>. Si
vous voulez avoir un tableau avec une ligne et deux colonnes, alors vous devez
déclarer une balise <tr> et dans celle-ci, deux balises <td>.

Si je vous ai conseillé de laisser la balise <tr> sans attributs, c'est parce que c'est la
balise <td> qui doit en avoir. Les principaux attributs qu'on peut déclarer sur la
balise <td> sont:

    ➢ width: définit la largeur de la colonne. Elle est exprimée en pixel ou en
        pourcentage par rapport à la largeur du tableau.

    ➢ height: définit la hauteur de la colonne en pixel.

    ➢ bgcolor: désigne la couleur de l'arrière-plan de la colonne. Cette couleur
        est exprimée en nom anglais ou en code de couleur. Si la couleur d'arrière-
        plan n'est pas déclarée, alors la colonne est transparente, et c'est la
        couleur de l'arrière-plan du tableau qui sera visible.

   • Fusionnement de cellules d'un tableau

On peut fusionner les cellules horizontalement ou verticalement grâce à
l'attribut colspan et rowspan.

   ✓ L'attribut colspan

L'attribut colspan est inclus dans la balise de colonne <td>. Il indique à celle-ci
combien de colonnes il faut fusionner pour en avoir qu'une seule à la fin.

Un exemple :
<table>

     <tr>
          <td>Cellule 1</td>
          <td>Cellule 2</td>

     </tr>
     <tr>

          <td>Cellule 3</td>
          <td>Cellule 4</td>
     </tr>
</table>
Ce code donne le résultat suivant:

 Cellule 1 Cellule 2

 Cellule 3 Cellule 4

Maintenant on ne veut fusionner les deux cellules dans la ligne 1 Voici le nouveau
code:
<table>

     <tr>
          <td colspan="2">Cellule 1</td>

     </tr>
     <tr>

          <td>Cellule 3</td>
          <td>Cellule 4</td>
     </tr>
</table>
Et voilà le résultat:

 Cellule 1

 Cellule 3 Cellule 4

   ✓ L'attribut rowspan

Si colspan fusionne les colonnes à l'horizontale, rowspan quant à elle, elle les
fusionne à la verticale. Le principe est le même: Enlevez-la (les) colonnes en plus,
et sur celle qui reste mettez rowspan="le nombre de colonnes à fusionner".

exemple, avant le fusionnement:
<table>

     <tr>
          <td>Cellule 1</td>
          <td>Cellule 2</td>

     </tr>
     <tr>

          <td>Cellule 3</td>
          <td>Cellule 4</td>
     </tr>
</table>
Le résultat est:

 Cellule 1 Cellule 2

 Cellule 3 Cellule 4

Après le fusionnement des cellules 1 et 3 le code devient:
<table>

     <tr>
          <td rowspan="2">Cellule 1</td>
          <td>Cellule 2</td>

     </tr>
     <tr>

          <td>Cellule 4</td>
     </tr>
</table>

Ce qui donne le résultat suivant:

               Cellule 2
 Cellule 1

               Cellule 4
```

## [Cours] Les transistions

```text
Les transitions

                                                                                         1

transition-property
                                  transition-duration
                                                                       transition-delay

C'est quoi une transition ?

        ❑ Une transition permet à un élément de passer d'un état A à un état B d'une manière progressive.

                                                                                                                                        3

C'est quoi une transition ?

        ❑ Une transition permet à un élément de passer d'un état A à un état B.

                  Pour créer une transition, vous aurez besoin de plusieurs informations :
                 ➢ une propriété CSS à modifier
                 ➢ une valeur initiale pour votre propriété CSS
                 ➢ une valeur finale pour cette même propriété
                 ➢ une durée
                 ➢ un événement pour déclencher votre transition

                                                                                                                                        4

transition-property

         ❑ La propriété transition-property permet de désigner les noms des propriétés CSS sur
             lesquelles un effet de transition devrait être appliqué.

                                                                                                                                        5

transition-duration

         ❑ La propriété transition-duration définit le nombre de secondes ou de millisecondes que doit
             durer une animation

                                                                                                                                        6

transition-delay

         ❑ La propriété transition-delay indique la durée à attendre avant de débuter la transition

                                                                                                                                        7
```

## [Cours] margin

```text
Les marges

                                                                                     1

margin
                     padding

Les marges

                                                                                                                                      3

La propriété padding

      ❑ Pour définir les marges intérieures en Css on utilise la propriété padding, cette dernière permet
          de spécifier une même marge interne de chaque côté d’un élément

       ❑ On peut aussi appliquer des marges intérieures de tailles différentes de chaque côté d’un
           élément. en utilisant une des propriétés suivantes :
           ➢padding-left : marge gauche du padding Css.
           ➢padding-right : marge droite du padding Css.
           ➢padding-top : marge haute du padding Css.
           ➢padding-bottom : marge basse du padding Css.

                                                                                                                                        4

La propriété margin

      ❑ Pour définir les marges extérieures en Css on utilise la propriété margin, cette dernière permet
          de spécifier une même marge externe de chaque côté d’un élément

                                                                                                                                        5

La propriété margin

      ❑ On peut aussi appliquer des marges extérieures de taille différentes de chaque côté d’un élément
          en utilisant l’une des propriétés suivantes :
          ➢margin-left : marge gauche .
          ➢margin-right : marge droite .
          ➢margin-top : marge haute .
          ➢margin-bottom : marge basse .

                                                                                                                                        6
```

## [Cours] Math

```text
Les fonctions mathématiques

                                                                                                               1

1. abs()

Cette fonction permet d'obtenir la valeur absolue d’un nombre. abs(Entier | Réel ) : Entier | Réel

          ▪ echo abs(-10); // Affiche 10

          ▪ echo abs(5);  // Affiche 5

          ▪ echo abs(-5,25); // Affiche 5,25

                                                                                                    3

2. sqrt()

Cette fonction permet de calculer la racine carrée d’un nombre positif.. sqrt(Entier | Réel ) : Réel

           ▪ echo sqrt(9);    // Affiche 3
           ▪ echo sqrt(10);  // Affiche 3,16227..
           ▪ echo sqrt(-5);  // NAN

                                                                                                      4

3. round()

Cette fonction permet d’arrondir un nombre décimal.  round(Réel ) : Entier

            ▪ echo round(3,6);   // Affiche 4
            ▪ echo round(3,2);  // Affiche 3
            ▪ echo round(3,5);  // Affiche 4
            ▪ echo round(2,5);  // Affiche 3

                                                                            5

4. rand()

Cette fonction permet de générer un nombre aléatoire. rand(Entier $min , Entier $max ) : Entier

           ▪ echo rand(1,100); // Affiche un nombre entre 1 et 100

           ▪ echo rand( );  // Affiche un nombre entre >=0

                                                                                                 6
```

## [Cours] modifier style (2)

```text
Modifier le style CSS
 d’un élément HTML

color
      background
                     border
                                   font
                                             width
                                                        height

En JavaScript , il est possible d’accéder et changer les propriétés Css d’un élément HTML

                               document . getElementById (id) . style . ProprieteCss = ‘valeur’ ;

                                                     OU

                       document . getElementsByName (name)[indice] . style . ProprieteCss = ‘valeur’ ;

     Lorsqu’une propriété CSS est composée de plusieurs mots, en JavaScript, il faut
     supprimer le tiret et mettre en majuscule la lettre qui le suit.

                                                  Exemple :
                         background-color (CSS) ➔ backgroundColor (JS)

1) Le clic sur le bouton color permet de modifier la couleur des textes dans les deux
sections

                      document.getElementById("s1").style.color="blue";
                      document.getElementById("s2").style.color="green";

 2) Le clic sur le bouton background permet de changer l’image d’arrière-plan de
 l’élément <header> ainsi que la couleur d’arrière-plan des deux sections.

     document.getElementById("z1").style.backgroundImage="url('image2.png’) »;
     document.getElementById("s1").style.backgroundColor="yellow";
     document.getElementById("s2").style.backgroundColor="yellow";

3) Le clic sur le bouton border permet d’ajouter une bordure aux deux sections

                 document.getElementById("s1").style.border="solid 3px blue";
                 document.getElementById("s2").style.border="dotted 3px green";

4) Le clic sur le bouton font permet de modifier le font utiliséé dans la section 1

             document.getElementById("s1").style.fontFamily="georgia" ;
             document.getElementById("s1").style.fontSize="20px";
             document.getElementById("s1").style.fontStyle="italic";
             document.getElementById("s1").style.fontWeight="bold";

5) Le clic sur le bouton width permet modifier la largeur des deux sections

                    document.getElementById("s1").style.width="30%";
                    document.getElementById("s2").style.width="60%";

6) Le clic sur le bouton height permet modifier la hauteur des deux sections

                   document.getElementById("s1").style.height="200px";
                   document.getElementById("s2").style.height="200px";
```

## [Cours] modifier style

```text
Modifier le style CSS
 d’un élément HTML

color
      background
                     border
                                   font
                                             width
                                                        height

En JavaScript , il est possible d’accéder et changer les propriétés Css d’un élément HTML

                               document . getElementById (id) . style . ProprieteCss = ‘valeur’ ;

                                                     OU

                       document . getElementsByName (name)[indice] . style . ProprieteCss = ‘valeur’ ;

     Lorsqu’une propriété CSS est composée de plusieurs mots, en JavaScript, il faut
     supprimer le tiret et mettre en majuscule la lettre qui le suit.

                                                  Exemple :
                         background-color (CSS) ➔ backgroundColor (JS)

1) Le clic sur le bouton color permet de modifier la couleur des textes dans les deux
sections

                      document.getElementById("s1").style.color="blue";
                      document.getElementById("s2").style.color="green";

 2) Le clic sur le bouton background permet de changer l’image d’arrière-plan de
 l’élément <header> ainsi que la couleur d’arrière-plan des deux sections.

     document.getElementById("z1").style.backgroundImage="url('image2.png’) »;
     document.getElementById("s1").style.backgroundColor="yellow";
     document.getElementById("s2").style.backgroundColor="yellow";

3) Le clic sur le bouton border permet d’ajouter une bordure aux deux sections

                 document.getElementById("s1").style.border="solid 3px blue";
                 document.getElementById("s2").style.border="dotted 3px green";

4) Le clic sur le bouton font permet de modifier le font utiliséé dans la section 1

             document.getElementById("s1").style.fontFamily="georgia" ;
             document.getElementById("s1").style.fontSize="20px";
             document.getElementById("s1").style.fontStyle="italic";
             document.getElementById("s1").style.fontWeight="bold";

5) Le clic sur le bouton width permet modifier la largeur des deux sections

                    document.getElementById("s1").style.width="30%";
                    document.getElementById("s2").style.width="60%";

6) Le clic sur le bouton height permet modifier la hauteur des deux sections

                   document.getElementById("s1").style.height="200px";
                   document.getElementById("s2").style.height="200px";
```

## [Cours] modifier un attribut

```text
Modifier l’attribut d’un
     élément HTML

value
         checked
                    disabled
                                readonly
                                                src
                                                         muted

    <élément attribut1="valeur" attribut2="valeur" … attributN="valeur" >

En JavaScript , Pour modifier l’attribut d’un élément HTML on peut utiliser
                                l’instruction suivante :

                         document . getElementById (id) . attribut = nouvelle valeur ;

                                              OU

                document . getElementsByName (name)[indice] . attribut = nouvelle valeur ;

1) Le clic sur le bouton valeur permet de mettre la chaine STI dans le champ de

saisie matière  document.getElementById("mat").value="STI"

2) Le clic sur le bouton Lecture permet de mettre le champ de saisie matière en
lecture seulement document.getElementById("mat").readOnly=true

3) Le clic sur le bouton Ecriture permet de rendre le champ de saisie matière en

écriture        document.getElementById("mat").readOnly=false

4) Le clic sur le bouton Cocher permet de cocher toutes les cases à cocher

                document.getElementById("html").checked=true
                document.getElementById("css").checked=true
                document.getElementById("js").checked=true

5) Le clic sur le bouton Décocher permet de décocher toutes les cases à cocher

                              document.getElementById("html").checked=false
                              document.getElementById("css").checked=false
                              document.getElementById("js").checked=false

6) Le clic sur le bouton Désactiver permet de désactiver le bouton Envoyer

                                 document.getElementById("bt").disabled=true

 7) Le clic sur le bouton Activer permet d’activer le bouton Envoyer

                                 document.getElementById("bt").disabled=false

8) Le clic sur le bouton Image permet de remplacer l’image par "js.png"

                              document.getElementById("i").src="js.png"

9) Le clic sur le bouton Muette permet de désactiver le son de la vidéo

                            document.getElementById("v").muted=true

10) Le clic sur le bouton Son permet d’activer le son de la vidéo

                            document.getElementById("v").muted=false
```

## [Cours] Modifier

```text
Exécution d’une requête
  A l’aide de l’extension MySQLi

(Modification des données dans une BDD)

 Soit la base de données "gestionnotes" créer précédemment :

ELEVE (Num, NomPrenom, DateNais, Niveau)
MATIERE (Code, Libelle)
EXAMEN (Num#, Code#, Note)

Sachant que le clic sur le bouton « Confirmer" fait appel à un fichier intitulée « update.php" permettant :
o D’afficher le message "Élève ne possède pas une note dans cette matière" dans le cas où les valeurs des

    champs NUMERO et NOTE n’existe pas dans la table EXAMEN, ou bien,
o De modifier la note de l’élève dans cette matière , puis afficher le message "Note modifiée avec succès"

    OU un message qui indique l’échec de la modification dans le cas contraire.

Connexion au     SELECT * FROM examen          mysqli_query()
  serveur et     WHERE num= $_POST[‘Numero’]
                 AND code=$_POST[‘matiere’]
sélection de la
      BDD

                 UPDATE examen                                                      mysqli_num_rows()
                 SET note=$_POST[‘note’]
                 WHERE num= $_POST[‘Numero’]                   Nombre des
                 AND code=$_POST[‘matiere’]                     lignes = 0

mysqli_query()              Nombre des lignes  echo()                       echo()
        echo()                  modifier = 0
                                                               Élève ne possède
                      mysqli_affected_rows()                   pas une note dans

                                                                  cette matière

Note modifiée                                    Erreur de
                                               modification
```

## [Cours] Objet Date

```text
L’objet Date en JS

                                                                                               1

getDate()
                    getMonth()
                                         getFullYear()
                                                                       toString
                                                                                                                         2

L’objet Date

    ▪ L’objet Date est un objet intégré en JavaScript qui stocke la date et l’heure.
    ▪ Pour créer un objet Date qui contient la date et l’heure actuelles :

                                        NomObjet = new Date( ) ;

    ▪ Pour transformer une chaine qui contient une date valide en un objet Date :

                                      NomObjet = new Date( Chaine) ;

d=new Date("2010-12-17");  Fri Dec 17 2010 01:00:00 GMT+0100 (UTC+01:00)

                                                                                      3

getFullYear()  Permet de retourner l’année dans un objet Date

                d=new Date();
                a= d.getFullYear() // a=2024

getMonth()     Permet de retourner le numéro du mois dans un objet Date (0: janvier, 1: février ... )
  getDate()
               d=new Date("2010-12-14");
               m= d.getMonth() // m=11

                Permet de retourner le numéro du jour dans un objet Date

               d=new Date("2010-12-14");
               j= d.getDate() // j=14

                                                                                                       4

toString()  Convertir un objet Date en chaine

d=new Date("2010-12-14"); // d=
ch= d.toString() // ch=
l=ch.length // l= 67

                                               5
```

## [Cours] onclick

```text
L’événement onclick
        en HTML

Cet événement est déclenché lorsqu'un utilisateur clique sur un élément HTML (bouton, image, vidéos...)

    Exemple :

       ❑ Afficher le message suivant "Bravo vous avez cliqué sur le bouton" lorsque l’utilisateur clique sur
          le bouton dans la page web

       ❑ Changer la couleur d’arrière-plan d’une division lorsque l’utilisateur clique sur un titre
```

## [Cours] onfocus et onblur

```text
Les événements HTML
   onfocus et onblur

   Section 1 : Notioonnfcoocmupstable          Le champ est actif: il prend
                                                   le focus (le curseur)
Cet événement se déclenche au moment où
l'élément HTML obtient le focus (le curseur).
Il est fréquemment utilisé avec <input>, et
<textaera>.

Syntaxe :

                  onfocus="Fonction()"

Section 1 : Notiononcbomluprtable

Cet événement se déclenche au moment où     Syntaxe : onblur="Fonction()"
l'élément HTML perd le focus (le curseur).
```

## [Cours] onload

```text
L’événement HTML
        onload

L’événement onload s’exécute lorsque la page (ou un élément spécifique, comme une image) est
complètement chargée.

Exemple:

<body onload="captcha()" >
    <form>
        <fieldset>
           <legend> Captcha </legend>

             <p>Nombre des chiffres pairs dans cet entier : <span id="cap"></span> </p>

             <label>Reponse: </label><input type="text" id="z1" > <input type="button"
value="valider">

             <br>
             <br>
   </body>

       function captcha()
       {

           let x= Math.round(Math.random() * 8999)+1000 ;
           document.getElementById("cap").innerHTML=x;

       }
```

## [Cours] onplay+onpause

```text
Les Événements HTML :
    onplay et onpause

Soenpctlaioyne1t :onNpaoutisoen comptable

 ❑onplay : est déclenché lorsqu’un élément multimédia commence à être lu.
 ❑onpause : est déclenché lorsqu’un élément multimédia est mis en pause.
```

## [Cours] onsubmit

```text
L’événement HTML
      onsubmit

QSue'cetsito-nce1 q:uNe ol'téiovnénceommepnttabolnesubmit ?

L'événement onsubmit est déclenché lorsqu'un formulaire HTML est soumis. Il est souvent utilisé pour
valider les données du formulaire avant leur envoi.

Syntaxe:

          <form onsubmit="return maFonction()">
                <!-- Champs du formulaire -->
                <input type="submit" value="Envoyer">

          </form>

▪ maFonction() est une fonction JavaScript exécutée lors de la soumission du formulaire.
▪ Si la fonction retourne false, le formulaire n’est pas soumis.
```

## [Cours] operations de sorties

```text
Les opérations de sortie

alert()
     document.write()

alert() affiche un texte dans une boîte simple (composée d'une fenêtre
et d'un bouton OK) .

                                           alert (texte)

document.write() affiche un texte dans le document, à la position de
l'appel du script.

                                  document.write (texte)
```

## [Cours] P4textarea

```text
Les formulaires

  Section 1 L:’éNléomtieonnt ctoemxpttaarbelae

L’élément <textarea> en HTML est utilisé pour créer une zone de
saisie de texte multi-lignes dans un formulaire

            Supporte plusieurs attributs pour contrôler son comportement, notamment :
            ➢ cols : nombre de colonnes .
            ➢ rows : nombre de lignes visibles dans la zone.
            ➢ maxlength : limite le nombre maximum de caractères que l’utilisateur peut

                saisir.
            ➢ placeholder : texte indicatif affiché quand la zone est vide.
            ➢ name et id : pour identifier la zone dans le formulaire .
            ➢ disabled : Rend la zone de texte désactivée
            ➢ Required: Rend la saisie obligatoire
            ➢ Readonly: Lecture seule, peut copier mais pas modifier.
```

## [Cours] P5Liste

```text
Les formulaires

     Section 1 : NLo’étliéomn ecnotmspetlaebclte

Une liste déroulante permet à l’utilisateur de choisir une option
parmi plusieurs .

<select>
          <option value=" …….."> Option 1 </option>
          <option value=" …….."> Option 2 </option>
          ……
          <option value=" …….."> Option N </option>

</select>

Section 1 : NLo’étliéomn ecnotmspetlaebclte
```

## [Cours] P6BoutonsVSCase

```text
Les formulaires

     Section 1 L:eNs octaisoenscàomcpotcahbelre

La case à cocher est généralement utilisée lorsque l'utilisateur a la
possibilité de choisir une ou plusieurs options parmi un ensemble

                       <input type="checkbox" >
Attributs importants :
➢ name : Le nom de la case à cocher.
➢ id : Identifiant unique pour associer le label à la case à cocher.
➢ value : La valeur envoyée si la case est cochée.
➢ checked : Pour pré-cocher la case par défaut.

  Section 1 :LNesotbioonutcoonms prtaadbiloe

Un bouton radio permet à l'utilisateur de sélectionner une seule
option parmi un groupe de plusieurs options.

                           <input type="radio">)
Attributs importants
➢ name : L'attribut name est la clé pour le regroupement. Tous les

    boutons radio qui partagent le même name sont considérés comme
    faisant partie du même groupe, et une seule option peut être
    sélectionnée dans ce groupe.
➢ id : Identifiant unique .
➢ value : La valeur envoyée si le bouton est sélectionné.
➢ checked : Pour présélectionner un bouton par défaut.
```

## [Cours] P7datalist

```text
Les formulaires

Comprendre à quoi sert la datalist
                          Comment créer une datalist

     Section 1 : NotioLnescodmapttaalibslte

La balise <datalist> permet d’associer une liste de suggestions à
un champ <input>. Contrairement à <select>, l’utilisateur n’est
pas obligé de choisir dans la liste ,il peut aussi taper autre chose

<input list="IdDataList">

<datalist id="IdDataList">
          <option>suggestion 1</option>
          <option>suggestion 2</option>
          <option>…..</option>

</datalist>

Section 1 : NotioLnescodmapttaalibslte
```

## [Cours] Padding

```text
Padding

                                                                                 1

Padding
                      Syntaxe

Padding

   ❑ Le padding est la marge interne d’un élément HTML ( espace entre le contenu et la bordure de
       l’élément)

                Bordure sur le h1

                Padding top

<h1> STI </h1>                     STI  Padding right

                Padding left

                                   Padding bottom

                                                                                                   3

Padding
      padding: [haut] [droite] [bas] [gauche];

                                                Padding: 20px 5px 10px 15px ;

                                                      20px

                                                            STI                5px

                                                15px

                                                                 10px

                                                                                    4

Padding
      padding: Valeur ;

                               Padding: 10px ;

                               10px

                                     STI        10px

                         10px

                                          10px

                                                      5

Padding
      padding: Valeur1 Valeur2 ;

                                        Padding: 10px 30px ;

                                        10px

                                              STI             30px

                                  30px

                                                   10px

                                                                    6

Padding
      padding: Valeur1 Valeur2 Valeur3;

                                               Padding: 10px 20px 30px;

                                               10px

                                                     STI                 20px

                                         20px

                                                          30px

                                                                               7

Padding

    ❑ On peut aussi appliquer des marges intérieures de tailles différentes de chaque côté d’un
        élément, en utilisant l’une des propriétés suivantes :
        ➢padding-left : marge gauche .
        ➢padding-right : marge droite .
        ➢padding-top : marge haute .
        ➢padding-bottom : marge basse.

padding-bottom: 15px;       10px
padding-left: 5px;
padding-top: 10px;                STI        20px
padding-right: 20px;
                       5px

                                       15px

                                                                                                 8

     <p>  60px
50px
                                  80px
          50px

                                        9
```

## [Cours] prompt

```text
La méthode prompt

La méthode prompt() affiche une boîte de dialogue qui invite l'utilisateur
à saisir un texte

              NomVariable = prompt (Message , [valeur par défaut ] ) ;

Ecrire un script qui permet de saisir deux entiers et qui calcule et affiche la somme
```

## [Cours] Propriétes du texte1

```text
Mise en forme du texte

font-family         font-weight

font-size                          font-style

             color

                            font-family

La propriété CSS font-family va nous permettre de définir la police de nos textes

                               font-size

La propriété CSS font-size va nous permettre de définir la taille des caractères utilisés
dans un texte

              Valeur numérique              Valeur        Un mot-clé
                                                    Large, small, medium…
Il existe de multiples unités pour définir
        une taille de texte : px, %, …

                             font-style

La propriété CSS font-style va nous permettre de définir le style de texte (normal,
oblique ou italique )

                                                                              normal

Italic  Valeur  oblique

                           font-weight

La propriété CSS font-weigth va nous permettre de définir le type de gras à utiliser
pour l'affichage du texte

                                                bold
                                        Le texte en gras

                     bolder             Valeur                               lighter

On augmente la graisse d’un niveau par                    On diminue la graisse d’un niveau par
        rapport à l’élément parent                               rapport à l’élément parent

                                      color

La propriété CSS color va nous permettre de changer la couleur d’un texte

                  Un nom de couleur (en anglais)

Une notation RGB  Valeur  Une notation hexadécimale
```

## [Cours] Propriétes du texte2

```text
Mise en forme du texte

text-align               text-transform

            text-shadow

                              text-align

La propriété CSS text-align va nous permettre d'aligner un texte selon une valeur
donnée

                                                                       center
                                                              le texte sera centré

                left           Valeur                                    right
le texte sera aligné à gauche                             le texte sera aligné à droite

                                         justify
                               le texte sera “justifié”.

                     text-transform

La propriété CSS text-transform va nous permettre de modifier la capitalisation
( Majuscule / Minuscule ) d’un texte

              uppercase          Valeur                lowercase
Le texte est forcé en majuscule          Le texte est forcé en minuscule

                           capitalize

La première lettre de chaque mot dans le texte est
                      forcée en majuscule

                          text-shadow

La propriété CSS text-shadow va nous permettre d’ajouter une ombre à un texte

                         text-shadow

                                                           Syntaxe
text-shadow: Décalage-Horizontal Décalage-Vertical Rayon-Flou Couleur ;
```

## [Cours] Régle CSS

```text
Règles CSS

                                                                                    1

Comment écrire une règle CSS ?
                 Les types de sélecteurs en CSS

Les règles CSS ?

                  Sélecteur {

                                   Propriété 1: valeur 1 ;
                                   Propriété 2: valeur 2 ;

                                              .
                                              .
                                              .
                                   Propriété N: valeur N ;
                               }

                  p {
                                       font-size: 15px ;
                                       font-family: Arial;

                    }

                                                                                              3

Les sélecteurs en CSS ?

        Les sélecteurs dans une règle CSS permettent de limiter la portée de la déclaration. On retrouve trois
        principaux types de sélecteurs :

                                                     1. Un élément HTML

3. Le nom d’une classe d’un  2. L’ID d’un élément HTML
        élément HTML                        (#)

              (.)                                                          4
```

## [Cours] select

```text
Exécution d’une requête
A l’aide de l’extension MySQLi

        (Afficher des enregistrements)

Connexion au     Select champ1,……, champN                                    $res
  serveur et     from liste des tables     mysqli_query()
                 where condition(s)
sélection de la  [Group by]                                               Tant que Fin tableau
      BDD        [Having]                                                           $res
                 [order by]
    $L=                                                                                  Non

                                                                  $L=mysqli_fetch_array($res)
                                                                          echo $L['champ1’]
                                                                                       .
                                                                                       .
                                                                          echo $L['champN’]

Soit la base de données "gestionnotes" créer précédemment :

 ELEVE (Num, NomPrenom, DateNais, Niveau)
 MATIERE (Code, Libelle)
 EXAMEN (Num#, Code#, Note)

Créer un fichier intitulée « afficher.php" permettant d’afficher pour chaque élève évalué le nom et prénom, le
niveau ainsi que la moyenne des ces notes sous le format suivant:
```

## [Cours] site web dynamique

```text
Site web dynamique

Qu’est-ce qu’un site web statique ?

❑ Un site web statique est un site internet dont les pages sont créées à l’aide des langages HTML, CSS
   et JavaScript.

❑ Chaque visiteur reçoit le même fichier statique dans son navigateur et voit exactement le même contenu.

Qu’est-ce qu’un site web dynamique ?

❑ Un site web dynamique est un site internet dont les pages sont créées à l’aide des langages HTML, CSS,
    JavaScript et PHP.

❑ Une page dynamique affiche différents types de contenu chaque fois qu’un utilisateur la consulte. Cet
   affichage change en fonction d’un certain nombre de facteurs tels que :

         ✓ Les données de l’utilisateur
         ✓ L’heure de la journée
         ✓ Le lieu
         ✓ Les paramètres linguistiques
         ✓ Etc.

               Statique Vs Dynamique

Diapositive 5  Diapositive 6

Comment fonctionne un site web statique ?  Demande de l’utilisateur
             Client

                                           Réponse du serveur

                                                 Code source

                                                     HTML
                                                      CSS
                                                       JS

Comment fonctionne un site web dynamique ?

Client  Demande de l’utilisateur

                                                             Interprétation
                                                             des parties PHP

                                                               de la page

        Réponse du serveur

          HTML

                   CSS
                               JS

                                            Interprétation
                                            des parties PHP

                                              de la page
```

## [Cours] Structuration texte

```text
Éléments de structuration
de texte en HTML5

<cite> • <mark> • <address> • <output>

                                                                                                                                                                                                                                                                                                                                           01

Les balises étudiées

Dans cette vidéo, nous allons découvrir le rôle et l’utilisation de ces 4 balises.

<cite>  <mark>                                                                      <address>  <output>

Idée principale : choisir la balise selon le sens du contenu.

                                                                                                         02

Activité de découverte

Un contenu qui fonctionne, mais qui manque de structure sémantique.

                                                                     Question : comment
                                                                     donner un rôle précis à
                                                                     chaque information ?

                                                                                              03

Mission : mieux structurer le contenu

On cherche la bonne balise pour chaque information.

        1. Le Petit Prince : titre d’une œuvre
        2. jeudi à 14h : information à mettre en évidence
        3. club@ecole.tn : information de contact
        4. 18 : résultat ou valeur calculée

                Objectif : améliorer le sens du code, pas seulement son apparence.

                                                                                                                                                                                                                                                                                                                                              04

La balise <cite>

Identifier le titre d’une œuvre ou d’une source créative.

                                                           À utiliser pour :
                                                           • un livre
                                                           • un film
                                                           • un article
                                                           • une chanson

Important : <cite> indique le titre de l’œuvre, pas la citation elle-même.

                                                                              05

La balise <mark>

Mettre en évidence une information importante dans le contexte.

                                                                              jeudi à 14h

                                                                 Le navigateur affiche souvent <mark>
                                                                 avec un surlignage jaune.

On ne choisit pas <mark> pour la couleur, mais pour signaler une information pertinente.

                                                                                                       06

La balise <address>

Fournir des informations de contact liées au document ou à une section.

                                                                              Contact du responsable :
                                                                              club@ecole.tn
                                                                              Tunis, Tunisie

      Attention : <address> ne signifie pas simplement “n’importe quelle adresse postale”.

                                                                                                                                                                                                                                                                                                                                              07

La balise <output>

Représenter une valeur ou un résultat affiché par la page.

                                                                Participants
                                                                inscrits : 18

                                                            Ici, 18 est présenté comme un
                                                            résultat avec <output>.

                                                                                                                                                                         08

Correction de l’activité

Le même contenu, mais mieux structuré en HTML5.

                                                                                                                                                                                                                                                                                                                                              09

Test dans le navigateur                           Le rendu visible change
                                                  un peu, mais le plus
Observer le comportement par défaut des balises.  important est le sens
                                                  ajouté au contenu.
     Club de lecture
                                                                                                                                             11
       Nous allons étudier Le Petit Prince.
       La séance aura lieu jeudi à 14h.
       Participants : 18
       Contact : club@ecole.tn

  Vidéo 2 • HTML5

Points importants et remarques

Ce qu’il faut éviter pendant l’utilisation de ces balises.

      <cite> : pour le titre d’une œuvre, pas pour toute citation.
      <mark> : pour une information pertinente, pas juste pour la couleur.
      <address> : pour les informations de contact.
      <output> : pour afficher un résultat.

       Toujours choisir la balise selon le rôle du contenu.

                                                                                                                                                                                                                                                                                                                                              12

Retenons

Les quatre balises à mémoriser.

<cite>                           titre d’une œuvre

<mark>                           information mise en évidence

<address>                        informations de contact

<output>                         résultat d’un calcul ou d’une action

HTML5 sert à donner une structure et un sens précis au contenu.

                                                                                                                                                                                                                                                                                                                              13
```

## [Cours] Supprimer

```text
Exécution d’une requête
   A l’aide de l’extension MySQLi

(Supprimer des enregistrements dans une table)

                   mysqli_query()  DELETE FROM NomTable          =0
                  >0               WHERE Condition(s) ;
                                                                                     Aucun
Enregistrement(s)                             Nombre des lignes               Enregistrement(s)
    Supprimer                                     Supprimer ?
                                                                                   Supprimer
                                      mysqli_affected_rows()

                                               False (-1)

                                   Erreur

 Soit la base de données "gestionnotes" créer précédemment :

ELEVE (Num, NomPrenom, DateNais, Niveau)
MATIERE (Code, Libelle)
EXAMEN (Num#, Code#, Note)

Sachant que le clic sur le bouton « Confirmer" fait appel à un fichier intitulée « delete.php" permettant :
o D’afficher le message « Pas des notes attribuées à cet élève" si l’élève ne possède aucune note dans la

    table EXAMEN, ou bien,
o De supprimer les notes de cet élève dans toutes les matières , puis afficher le message "Notes supprimer

    avec succès" OU un message qui indique l’échec de la suppression dans le cas contraire.
```

## [Cours] transform

```text
Les transformations

                                                                                                 1

translate()
                    rotate()
                                          scale()
                                                               skew()

translate()

        ❑ La fonction de translation CSS translate() permet de déplacer un élément HTML
            horizontalement et/ou verticalement par rapport à sa position d'origine.

                                                                            translate(x,y)
                                                             x : nombre représentant la translation

                                                                  horizontale suivi d'une unité de
                                                                             mesure ou de %

                                                              y : nombre représentant la translation
                                                                    verticale suivi d'une unité de
                                                                             mesure ou de %

               translateX(x)            Syntaxe                translateY(y)

x : nombre représentant la translation           y: nombre représentant la translation
    horizontale suivi d'une unité de                   verticale suivi d'une unité de
                mesure ou de %                                  mesure ou de %

                                                                                                      3
```

## [Cours] transform_rotate

```text
Les transformations

                                                                                                 1

rotate()

        ❑ La fonction rotate() permet de spécifier la rotation à effectuer sur un élément HTML.

                              ➢ rotate(a deg): Un angle positif indique une rotation appliquée dans le
                                   sens horaire, un angle négatif applique une rotation dans le sens
                                   antihoraire.

                           ➢ rotateX(a deg): Rotation autour de l'axe horizontal de l’élément.

                              ➢ rotateY(a deg):Rotation autour de l'axe vertical de l’élément.

                                                                                                                                        2
```

## [Cours] transform_scale

```text
Les transformations

                                                                                                 1

scale()

        ❑ La fonction CSS scale() permet de modifier la taille d’un élément HTML en l’agrandissant ou
            en le réduisant.

                                                                            scale(x)
                                                         La largeur et la hauteur de l’élément

                                                             HTML seront multipliées par x

                scaleX(x)           Syntaxe                   scaleY(y)

Seule la largeur de l’élément HTML           Seule la hauteur de l’élément HTML
          sera multipliée par x                        sera multipliée par y

                           scale(x,y)

La largeur de l’élément HTML sera multipliée par x
La hauteur de l’élément HTML sera multipliée par y

                                                                                                       2
```

## [Cours] transform_skew

```text
Les transformations

                                                                                                 1

skew()

        ❑ La fonction CSS skew() permet d’incliner un élément HTML
            horizontalement et/ou verticalement.

                                                                        skew(angle)
                                              permet d’incliner l’élément uniquement selon l’axe x

                    skewX(angle)              Syntaxe                      skewY(angle)
                                                       permet d’incliner l’élément uniquement selon
permet d’incliner l’élément uniquement selon
                           l’axe x                                                l’axe y

                skew(angle1,angle2)
permet d’incliner l’élément selon l’axe x et l’axe y

                                                                                                2
```

## [Cours] Transtypage

```text
Opérateurs de transtypage

                                                                                                           1

C’est quoi le transtypage ?

     En PHP, contrairement à d’autres langages de programmation, nous n’avons pas besoin de préciser le type d’une
     variable . (Son type dépend de la valeur stockée )
     Le transtypage, aussi appelé conversion de type, permet de transformer une variable d’un type à un autre.

                                              $variable = (operateur_typage) valeur;

                                                                                                                                        2

Règles de conversion en booléen en PHP

                                                                                                                                        4
```

## [Cours] Type d'objets

```text
Les types d’objets en PHP

                                                                                                      1

1. Le type entier

        En PHP, le type (int) entier représente des nombres sans partie décimale, comme 10, -5 ou 1000..

2. Le type réel

        En PHP, le type réel (float) représente des nombres à virgule, comme 3.14 ou 9.99..

                                                                                                                                        3

3. Le type chaine de caractères

        En PHP, le type chaine (string) permet de stocker zéro, un ou plusieurs caractères

  4. Le type booléen

          En PHP, le type booléen (bool) prend deux valeurs : vrai (true) ou faux (false)

                                                                                                                                        4

5. Le type tableau

        En PHP, le type tableau (array) permet de stocker plusieurs valeurs dans une seule variable

Il existe deux types principaux de tableaux :          12.75   11.33
Les tableaux indexés (numériques) :                       1        2

                                                15.25

                                                 0

Les tableaux associatifs  15.25                        12.75   11.33
                          "sti"                        "algo"  "math"

                                                                                                     5
```

## [Cours] variable super global

```text
Les variables superglobales
         $_POST et $_GET

❑ Une variable superglobale est une variable PHP particulière créée par le langage et non par le développeur

❑ La plupart du temps, elle commence par le symbole $_

❑ Le PHP possède deux variables superglobales $_GET et $_POST qui sont des variables tableaux
   (associatif) et dont le rôle c'est de stocker les données envoyées via des formulaires.

    Plus précisément, la superglobale $_GET va stocker les données envoyées via la méthode get et la
    variable $_POST va stocker les données envoyées via la méthode post.

$_POST =     Valeur     Valeur    Valeur de    Valeur saisie  Valeur de
              saisie     saisie     l’option   Champ Email     l’option
          Champ Nom   Champ Age  sélectionnée                  cochée

              Name       Name    Name de       Name Champ     Name Groupe
          Champ Nom   Champ Age    Liste            Email      des boutons

                                 Clés
```

## [Cours] while

```text
Les structures de
contrôle itératives

for
                      while
                                  do … while

La boucle while (« tant que » en français) va nous permettre de répéter
une série d’instructions tant qu’une condition donnée est vraie

while ( Condition )

{

   instruction 1     true  false

   .

   .

   instruction N

}
```

## [Exercices] Correction (11)

```text
STI

4 Sciences de l’informatique

                 Correction
Création d’un site web dynamique

               TakiAcademy

« index.html » :

<!DOCTYPE html>
<html>

   <head>
      <meta charset="utf-8" />
      <meta http-equiv="X-UA-Compatible" content="IE=edge" />
      <title>Page Title</title>
      <meta name="viewport" content="width=device-width, initial-

scale=1" />
      <link rel="stylesheet" type="text/css" media="screen"

href="messtyles.css" />
      <script src="main.js"></script>

   </head>
   <body>

      <header>
          <h1>Gestion des notes</h1>

      </header>
      <nav>

          <ul>
             <li><a href="ajout.html" target="f">Ajout des notes</a></li>
             <li><a href="supprimer.html" target="f">Supprimer des

notes</a></li>
             <li>
                <a href="consultation.php" target="f">Consultation des

moyennes</a>
             </li>

          </ul>
      </nav>

      <section>                     frameborder="0"  name="f"></iframe>
          <iframe src="ajout.html"

      </section>
   </body>
</html>

« messtyles.css »

header{                            label{
                                         display: inline-block;
      height: 150px;                     width: 150px;
      background-color: azure;           margin-top: 20px;
}
h1{text-align: center;}            }
                                   input[type="number"]
nav{                     azure;    {
      width: 30%;
      height: 600px;                     width: 50px;
      background-color:            }
      float: left;
                                   div{
}                                        text-align: center;
                                         margin-top: 50px;

                                   }

ul{

      list-style: none;
}

li{
      margin-top: 30px;

}
a{

      text-decoration: none;
}

section{
      width: 68%;
      height: 600px;
      float: right;

}
iframe{

      width: 90%;
      height: 90%;
}

form
{

      width: 500px;

      background-color: darkgray;
}

1) Ajout des notes :
    a) "ajout.html"

 <!DOCTYPE html>
 <html>
 <head>

        <meta charset='utf-8'>
        <meta http-equiv='X-UA-Compatible' content='IE=edge'>
        <title>Page Title</title>
        <meta name='viewport' content='width=device-width, initial-
 scale=1'>
        <link rel='stylesheet' type='text/css' media='screen'
 href='messtyles.css'>
        <script src='controle.js'></script>
 </head>
 <body>
        <form onsubmit="return verif1()" action="ajout.php"
 method="post" >

               <fieldset>
                     <legend>Ajout Notes Matiéres</legend>
                     <label>Numéro Eléve </label>
                     <input type="text" id="num" name="num"><br>
                     <label>Matiére </label>
                     <select name="mat" id="mat">
                            <option >Choisir une matiére</option>
                            <option value="algo">Algorithme</option>
                            <option value="sti">Systèmes et Technologies de

 l’Informatique </option>
                            <option value="math">Mathématique</option>
                            <option value="phy">Physique</option>

                     </select>

                     <label>DC = </label>
               <input type="number" step="0.25" id="dc" name="dc"><br>

                     <label>DS = </label>
               <input type="number" step="0.25" id="ds" name="ds">

                     <div>
                            <input type="submit" value="Valider">
                            <input type="reset" value="Annuler">

                     </div>

               </fieldset>
        </form>
 </body>
 </html>

   Verif1

function verif1()
{
let num=document.getElementById("num").value ;
if(isNaN(num)==true || !(Number(num)===Math.trunc(num)) ||
Number(num)<=0)
{

      alert("verifier le champ numero eleve ");
      return false ;
}

let mat=document.getElementById("mat").selectedIndex ;

if(mat<1)               d'une  matiere  obligatoire");
{

      alert("Selection
      return false ;
}

let dc=document.getElementById("dc").value ;
if(isNaN(dc)==true || Number(dc)<0 || Number(dc)>20 )
{

      alert("Dc n est pas valide ");
      return false ;
}

let ds=document.getElementById("ds").value ;
if(isNaN(ds)==true || Number(ds)<0 || Number(ds)>20 )
{

      alert("Ds n est pas valide ");
      return false ;
}

}

"ajout.php" :

 <?php

 // -1- Récuperation des données saisis dans le formulaire
 $num=$_POST['num'];
 $mat=$_POST['mat'];
 $dc=$_POST['dc'];
 $ds=$_POST['ds'];
 //mysqli_report(MYSQLI_REPORT_OFF);
 error_reporting(E_ALL ^ E_WARNING);
 //mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);

 mysqli_report(MYSQLI_REPORT_OFF);
 //-2- Ouvrire une connexion a MySQL et selection de la BD
 bd_Notes
 $cnx=mysqli_connect("localhost","root","","bd_notes");

 //-3- Elévé enregistré OU non ?
 $req1="select* from eleve where num='$num' ;" ;
 $res=mysqli_query($cnx,$req) ;
 if(mysqli_num_rows($res)==0)

       die("Eléve non enregistré ") ;

 //-4- Elévé posséde déja des notes dans cette matiére OU non ?
 $req2="select * from notes where num='$num' and code='$mat' ;" ;
 $res=mysqli_query($cnx,$req2);
 if(mysqli_num_rows($res)<>0)
 die("Notes deja enregistrées") ;

 //-5- Insertion des Notes de l'éléve dans la table notes
 $req3="insert into notes values('$num','$mat','$dc','$ds') ;" ;
 $res=mysqli_query($cnx,$req3) ;
 if(mysqli_affected_rows($cnx)<1)

       echo("insertion echoué ");
 else

       echo("insertion reussie");

 //-6- Fermeture de la connexion a MySQL
 mysqli_close($cnx) ;

 ?>

2) Supprimer des notes :
        « supprimer.html »

<!DOCTYPE html>
<html>
<head>

      <meta charset='utf-8'>
      <meta http-equiv='X-UA-Compatible' content='IE=edge'>
      <title>Page Title</title>
      <meta name='viewport' content='width=device-width,
initial-scale=1'>
      <link rel='stylesheet' type='text/css' media='screen'
href='messtyles.css'>
      <script src='controle.js'></script>
</head>
<body>
      <form onsubmit="return verif2()" action="supprimer.php"
method="post">

             <fieldset>
                    <legend>Supprimer Notes Matiére</legend>
                    <label >Numéro Eléve </label> <input type="text"

id="num" name="num"><br>
                    <label >Matiére </label>
                    <select name="mat" id="mat">
                          <option >Choisir une matiére</option>
                          <option value="algo">Algorithme</option>
                          <option value="sti">Systèmes et Technologies

de l’Informatique </option>
                          <option value="math">Mathématique</option>
                          <option value="phy">Physique</option>

                    </select>

                    <br>          type="submit" value="Supprimer">
                    <div>         type="reset" value="Annuler">

                          <input
                          <input
                    </div>
             </fieldset>
      </form>
</body>
</html>

   Verif2

function verif2()
{

      let num=document.getElementById("num").value ;
      if(isNaN(num)==true || !(Number(num)===Math.trunc(num)) ||
Number(num)<=0)
      {

             alert("verifier le champ numero eleve ");
             return false ;
      }

   let mat=document.getElementById("mat").selectedIndex ;

   if(mat<1)               d'une  matiere  obligatoire");
   {

         alert("Selection
         return false ;
   }

}

  "supprimer.php"

<?php

// -1- Récuperation des données saisis dans le formulaire
$num=$_POST['num'] ;
$mat=$_POST['mat'] ;

//-2- Ouvrire une connexion a MySQL et selection de la BD bd_Notes
$cnx=mysqli_connect("localhost","root","","bd_notes") ;

//-3- Elévé enregistré OU non ?
$req1="select * from eleve where num='$num' ;" ;
$res=mysqli_query($cnx,$req1) ;
if(mysqli_num_rows($res)==0)

      die("Eléve non enregistré") ;

//-4- Elévé posséde des notes dans cette matiére OU non ?
$req2="select * from notes where num='$num' and code='$mat' ;" ;
$res=mysqli_query($cnx,$req2) ;

if(mysqli_num_rows($res)==0)
      die ("Aucune notes attribuer a cet éléve dans cette matiere ");

//-5- Suppression des Notes de l'éléve dans la matiere séléctionner
$req3="delete from notes where num='$num' and code='$mat' ;" ;
$res=mysqli_query($cnx,$req3) ;

if(mysqli_affected_rows($cnx)==0)
      echo("Suppression echouée") ;

else
      echo("Notes supprimer avec succés") ;

//-6- Fermeture de la connexion a MySQL
      mysqli_close($cnx) ;

?>

       3) Consultation des moyennes
            "consultation.php"

<?php

$cnx=mysqli_connect("localhost","root","","bd_notes") ;

$req="select NomPrenom, libelle, (dc+2*ds)/3
          from eleve A, matiere B, notes C
           where A.num=C.num AND B.code=C.code ; " ;

$res=mysqli_query($cnx,$req) ;

echo" <table border=2>
             <tr>

<th>Nom et Prenom</th><th>Libelle Matiere</th> <th>Moyenne</th></tr>" ;

while($l=mysqli_fetch_row($res))
{

      echo("<tr> <td> $l[0]</td> <td>$l[1]</td> <td> $l[2]</td> </tr>") ;

}

echo "</table>" ;

mysqli_close($cnx) ;

?>
```

## [Exercices] Correction (2)

```text
STI

4 Sciences de l’informatique

                 Correction
Création d’un site web dynamique

               TakiAcademy

« index.html » :

<!DOCTYPE html>
<html>

   <head>
      <meta charset="utf-8" />
      <meta http-equiv="X-UA-Compatible" content="IE=edge" />
      <title>Page Title</title>
      <meta name="viewport" content="width=device-width, initial-

scale=1" />
      <link rel="stylesheet" type="text/css" media="screen"

href="messtyles.css" />
      <script src="main.js"></script>

   </head>
   <body>

      <header>
          <h1>Gestion des notes</h1>

      </header>
      <nav>

          <ul>
             <li><a href="ajout.html" target="f">Ajout des notes</a></li>
             <li><a href="supprimer.html" target="f">Supprimer des

notes</a></li>
             <li>
                <a href="consultation.php" target="f">Consultation des

moyennes</a>
             </li>

          </ul>
      </nav>

      <section>                     frameborder="0"  name="f"></iframe>
          <iframe src="ajout.html"

      </section>
   </body>
</html>

« messtyles.css »

header{                            label{
                                         display: inline-block;
      height: 150px;                     width: 150px;
      background-color: azure;           margin-top: 20px;
}
h1{text-align: center;}            }
                                   input[type="number"]
nav{                     azure;    {
      width: 30%;
      height: 600px;                     width: 50px;
      background-color:            }
      float: left;
                                   div{
}                                        text-align: center;
                                         margin-top: 50px;

                                   }

ul{

      list-style: none;
}

li{
      margin-top: 30px;

}
a{

      text-decoration: none;
}

section{
      width: 68%;
      height: 600px;
      float: right;

}
iframe{

      width: 90%;
      height: 90%;
}

form
{

      width: 500px;

      background-color: darkgray;
}

1) Ajout des notes :
    a) "ajout.html"

 <!DOCTYPE html>
 <html>
 <head>

        <meta charset='utf-8'>
        <meta http-equiv='X-UA-Compatible' content='IE=edge'>
        <title>Page Title</title>
        <meta name='viewport' content='width=device-width, initial-
 scale=1'>
        <link rel='stylesheet' type='text/css' media='screen'
 href='messtyles.css'>
        <script src='controle.js'></script>
 </head>
 <body>
        <form onsubmit="return verif1()" action="ajout.php"
 method="post" >

               <fieldset>
                     <legend>Ajout Notes Matiéres</legend>
                     <label>Numéro Eléve </label>
                     <input type="text" id="num" name="num"><br>
                     <label>Matiére </label>
                     <select name="mat" id="mat">
                            <option >Choisir une matiére</option>
                            <option value="algo">Algorithme</option>
                            <option value="sti">Systèmes et Technologies de

 l’Informatique </option>
                            <option value="math">Mathématique</option>
                            <option value="phy">Physique</option>

                     </select>

                     <label>DC = </label>
               <input type="number" step="0.25" id="dc" name="dc"><br>

                     <label>DS = </label>
               <input type="number" step="0.25" id="ds" name="ds">

                     <div>
                            <input type="submit" value="Valider">
                            <input type="reset" value="Annuler">

                     </div>

               </fieldset>
        </form>
 </body>
 </html>

   Verif1

function verif1()
{
let num=document.getElementById("num").value ;
if(isNaN(num)==true || !(Number(num)===Math.trunc(num)) ||
Number(num)<=0)
{

      alert("verifier le champ numero eleve ");
      return false ;
}

let mat=document.getElementById("mat").selectedIndex ;

if(mat<1)               d'une  matiere  obligatoire");
{

      alert("Selection
      return false ;
}

let dc=document.getElementById("dc").value ;
if(isNaN(dc)==true || Number(dc)<0 || Number(dc)>20 )
{

      alert("Dc n est pas valide ");
      return false ;
}

let ds=document.getElementById("ds").value ;
if(isNaN(ds)==true || Number(ds)<0 || Number(ds)>20 )
{

      alert("Ds n est pas valide ");
      return false ;
}

}

"ajout.php" :

 <?php

 // -1- Récuperation des données saisis dans le formulaire
 $num=$_POST['num'];
 $mat=$_POST['mat'];
 $dc=$_POST['dc'];
 $ds=$_POST['ds'];
 //mysqli_report(MYSQLI_REPORT_OFF);
 error_reporting(E_ALL ^ E_WARNING);
 //mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);

 mysqli_report(MYSQLI_REPORT_OFF);
 //-2- Ouvrire une connexion a MySQL et selection de la BD
 bd_Notes
 $cnx=mysqli_connect("localhost","root","","bd_notes");

 //-3- Elévé enregistré OU non ?
 $req1="select* from eleve where num='$num' ;" ;
 $res=mysqli_query($cnx,$req) ;
 if(mysqli_num_rows($res)==0)

       die("Eléve non enregistré ") ;

 //-4- Elévé posséde déja des notes dans cette matiére OU non ?
 $req2="select * from notes where num='$num' and code='$mat' ;" ;
 $res=mysqli_query($cnx,$req2);
 if(mysqli_num_rows($res)<>0)
 die("Notes deja enregistrées") ;

 //-5- Insertion des Notes de l'éléve dans la table notes
 $req3="insert into notes values('$num','$mat','$dc','$ds') ;" ;
 $res=mysqli_query($cnx,$req3) ;
 if(mysqli_affected_rows($cnx)<1)

       echo("insertion echoué ");
 else

       echo("insertion reussie");

 //-6- Fermeture de la connexion a MySQL
 mysqli_close($cnx) ;

 ?>

2) Supprimer des notes :
        « supprimer.html »

<!DOCTYPE html>
<html>
<head>

      <meta charset='utf-8'>
      <meta http-equiv='X-UA-Compatible' content='IE=edge'>
      <title>Page Title</title>
      <meta name='viewport' content='width=device-width,
initial-scale=1'>
      <link rel='stylesheet' type='text/css' media='screen'
href='messtyles.css'>
      <script src='controle.js'></script>
</head>
<body>
      <form onsubmit="return verif2()" action="supprimer.php"
method="post">

             <fieldset>
                    <legend>Supprimer Notes Matiére</legend>
                    <label >Numéro Eléve </label> <input type="text"

id="num" name="num"><br>
                    <label >Matiére </label>
                    <select name="mat" id="mat">
                          <option >Choisir une matiére</option>
                          <option value="algo">Algorithme</option>
                          <option value="sti">Systèmes et Technologies

de l’Informatique </option>
                          <option value="math">Mathématique</option>
                          <option value="phy">Physique</option>

                    </select>

                    <br>          type="submit" value="Supprimer">
                    <div>         type="reset" value="Annuler">

                          <input
                          <input
                    </div>
             </fieldset>
      </form>
</body>
</html>

   Verif2

function verif2()
{

      let num=document.getElementById("num").value ;
      if(isNaN(num)==true || !(Number(num)===Math.trunc(num)) ||
Number(num)<=0)
      {

             alert("verifier le champ numero eleve ");
             return false ;
      }

   let mat=document.getElementById("mat").selectedIndex ;

   if(mat<1)               d'une  matiere  obligatoire");
   {

         alert("Selection
         return false ;
   }

}

  "supprimer.php"

<?php

// -1- Récuperation des données saisis dans le formulaire
$num=$_POST['num'] ;
$mat=$_POST['mat'] ;

//-2- Ouvrire une connexion a MySQL et selection de la BD bd_Notes
$cnx=mysqli_connect("localhost","root","","bd_notes") ;

//-3- Elévé enregistré OU non ?
$req1="select * from eleve where num='$num' ;" ;
$res=mysqli_query($cnx,$req1) ;
if(mysqli_num_rows($res)==0)

      die("Eléve non enregistré") ;

//-4- Elévé posséde des notes dans cette matiére OU non ?
$req2="select * from notes where num='$num' and code='$mat' ;" ;
$res=mysqli_query($cnx,$req2) ;

if(mysqli_num_rows($res)==0)
      die ("Aucune notes attribuer a cet éléve dans cette matiere ");

//-5- Suppression des Notes de l'éléve dans la matiere séléctionner
$req3="delete from notes where num='$num' and code='$mat' ;" ;
$res=mysqli_query($cnx,$req3) ;

if(mysqli_affected_rows($cnx)==0)
      echo("Suppression echouée") ;

else
      echo("Notes supprimer avec succés") ;

//-6- Fermeture de la connexion a MySQL
      mysqli_close($cnx) ;

?>

       3) Consultation des moyennes
            "consultation.php"

<?php

$cnx=mysqli_connect("localhost","root","","bd_notes") ;

$req="select NomPrenom, libelle, (dc+2*ds)/3
          from eleve A, matiere B, notes C
           where A.num=C.num AND B.code=C.code ; " ;

$res=mysqli_query($cnx,$req) ;

echo" <table border=2>
             <tr>

<th>Nom et Prenom</th><th>Libelle Matiere</th> <th>Moyenne</th></tr>" ;

while($l=mysqli_fetch_row($res))
{

      echo("<tr> <td> $l[0]</td> <td>$l[1]</td> <td> $l[2]</td> </tr>") ;

}

echo "</table>" ;

mysqli_close($cnx) ;

?>
```

## [Exercices] Correction (5)

```text
STI

4 Sciences de l’informatique

                 Correction
Création d’un site web dynamique

               TakiAcademy

« index.html » :

<!DOCTYPE html>
<html>

   <head>
      <meta charset="utf-8" />
      <meta http-equiv="X-UA-Compatible" content="IE=edge" />
      <title>Page Title</title>
      <meta name="viewport" content="width=device-width, initial-

scale=1" />
      <link rel="stylesheet" type="text/css" media="screen"

href="messtyles.css" />
      <script src="main.js"></script>

   </head>
   <body>

      <header>
          <h1>Gestion des notes</h1>

      </header>
      <nav>

          <ul>
             <li><a href="ajout.html" target="f">Ajout des notes</a></li>
             <li><a href="supprimer.html" target="f">Supprimer des

notes</a></li>
             <li>
                <a href="consultation.php" target="f">Consultation des

moyennes</a>
             </li>

          </ul>
      </nav>

      <section>                     frameborder="0"  name="f"></iframe>
          <iframe src="ajout.html"

      </section>
   </body>
</html>

« messtyles.css »

header{                            label{
                                         display: inline-block;
      height: 150px;                     width: 150px;
      background-color: azure;           margin-top: 20px;
}
h1{text-align: center;}            }
                                   input[type="number"]
nav{                     azure;    {
      width: 30%;
      height: 600px;                     width: 50px;
      background-color:            }
      float: left;
                                   div{
}                                        text-align: center;
                                         margin-top: 50px;

                                   }

ul{

      list-style: none;
}

li{
      margin-top: 30px;

}
a{

      text-decoration: none;
}

section{
      width: 68%;
      height: 600px;
      float: right;

}
iframe{

      width: 90%;
      height: 90%;
}

form
{

      width: 500px;

      background-color: darkgray;
}

1) Ajout des notes :
    a) "ajout.html"

 <!DOCTYPE html>
 <html>
 <head>

        <meta charset='utf-8'>
        <meta http-equiv='X-UA-Compatible' content='IE=edge'>
        <title>Page Title</title>
        <meta name='viewport' content='width=device-width, initial-
 scale=1'>
        <link rel='stylesheet' type='text/css' media='screen'
 href='messtyles.css'>
        <script src='controle.js'></script>
 </head>
 <body>
        <form onsubmit="return verif1()" action="ajout.php"
 method="post" >

               <fieldset>
                     <legend>Ajout Notes Matiéres</legend>
                     <label>Numéro Eléve </label>
                     <input type="text" id="num" name="num"><br>
                     <label>Matiére </label>
                     <select name="mat" id="mat">
                            <option >Choisir une matiére</option>
                            <option value="algo">Algorithme</option>
                            <option value="sti">Systèmes et Technologies de

 l’Informatique </option>
                            <option value="math">Mathématique</option>
                            <option value="phy">Physique</option>

                     </select>

                     <label>DC = </label>
               <input type="number" step="0.25" id="dc" name="dc"><br>

                     <label>DS = </label>
               <input type="number" step="0.25" id="ds" name="ds">

                     <div>
                            <input type="submit" value="Valider">
                            <input type="reset" value="Annuler">

                     </div>

               </fieldset>
        </form>
 </body>
 </html>

   Verif1

function verif1()
{
let num=document.getElementById("num").value ;
if(isNaN(num)==true || !(Number(num)===Math.trunc(num)) ||
Number(num)<=0)
{

      alert("verifier le champ numero eleve ");
      return false ;
}

let mat=document.getElementById("mat").selectedIndex ;

if(mat<1)               d'une  matiere  obligatoire");
{

      alert("Selection
      return false ;
}

let dc=document.getElementById("dc").value ;
if(isNaN(dc)==true || Number(dc)<0 || Number(dc)>20 )
{

      alert("Dc n est pas valide ");
      return false ;
}

let ds=document.getElementById("ds").value ;
if(isNaN(ds)==true || Number(ds)<0 || Number(ds)>20 )
{

      alert("Ds n est pas valide ");
      return false ;
}

}

"ajout.php" :

 <?php

 // -1- Récuperation des données saisis dans le formulaire
 $num=$_POST['num'];
 $mat=$_POST['mat'];
 $dc=$_POST['dc'];
 $ds=$_POST['ds'];
 //mysqli_report(MYSQLI_REPORT_OFF);
 error_reporting(E_ALL ^ E_WARNING);
 //mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);

 mysqli_report(MYSQLI_REPORT_OFF);
 //-2- Ouvrire une connexion a MySQL et selection de la BD
 bd_Notes
 $cnx=mysqli_connect("localhost","root","","bd_notes");

 //-3- Elévé enregistré OU non ?
 $req1="select* from eleve where num='$num' ;" ;
 $res=mysqli_query($cnx,$req) ;
 if(mysqli_num_rows($res)==0)

       die("Eléve non enregistré ") ;

 //-4- Elévé posséde déja des notes dans cette matiére OU non ?
 $req2="select * from notes where num='$num' and code='$mat' ;" ;
 $res=mysqli_query($cnx,$req2);
 if(mysqli_num_rows($res)<>0)
 die("Notes deja enregistrées") ;

 //-5- Insertion des Notes de l'éléve dans la table notes
 $req3="insert into notes values('$num','$mat','$dc','$ds') ;" ;
 $res=mysqli_query($cnx,$req3) ;
 if(mysqli_affected_rows($cnx)<1)

       echo("insertion echoué ");
 else

       echo("insertion reussie");

 //-6- Fermeture de la connexion a MySQL
 mysqli_close($cnx) ;

 ?>

2) Supprimer des notes :
        « supprimer.html »

<!DOCTYPE html>
<html>
<head>

      <meta charset='utf-8'>
      <meta http-equiv='X-UA-Compatible' content='IE=edge'>
      <title>Page Title</title>
      <meta name='viewport' content='width=device-width,
initial-scale=1'>
      <link rel='stylesheet' type='text/css' media='screen'
href='messtyles.css'>
      <script src='controle.js'></script>
</head>
<body>
      <form onsubmit="return verif2()" action="supprimer.php"
method="post">

             <fieldset>
                    <legend>Supprimer Notes Matiére</legend>
                    <label >Numéro Eléve </label> <input type="text"

id="num" name="num"><br>
                    <label >Matiére </label>
                    <select name="mat" id="mat">
                          <option >Choisir une matiére</option>
                          <option value="algo">Algorithme</option>
                          <option value="sti">Systèmes et Technologies

de l’Informatique </option>
                          <option value="math">Mathématique</option>
                          <option value="phy">Physique</option>

                    </select>

                    <br>          type="submit" value="Supprimer">
                    <div>         type="reset" value="Annuler">

                          <input
                          <input
                    </div>
             </fieldset>
      </form>
</body>
</html>

   Verif2

function verif2()
{

      let num=document.getElementById("num").value ;
      if(isNaN(num)==true || !(Number(num)===Math.trunc(num)) ||
Number(num)<=0)
      {

             alert("verifier le champ numero eleve ");
             return false ;
      }

   let mat=document.getElementById("mat").selectedIndex ;

   if(mat<1)               d'une  matiere  obligatoire");
   {

         alert("Selection
         return false ;
   }

}

  "supprimer.php"

<?php

// -1- Récuperation des données saisis dans le formulaire
$num=$_POST['num'] ;
$mat=$_POST['mat'] ;

//-2- Ouvrire une connexion a MySQL et selection de la BD bd_Notes
$cnx=mysqli_connect("localhost","root","","bd_notes") ;

//-3- Elévé enregistré OU non ?
$req1="select * from eleve where num='$num' ;" ;
$res=mysqli_query($cnx,$req1) ;
if(mysqli_num_rows($res)==0)

      die("Eléve non enregistré") ;

//-4- Elévé posséde des notes dans cette matiére OU non ?
$req2="select * from notes where num='$num' and code='$mat' ;" ;
$res=mysqli_query($cnx,$req2) ;

if(mysqli_num_rows($res)==0)
      die ("Aucune notes attribuer a cet éléve dans cette matiere ");

//-5- Suppression des Notes de l'éléve dans la matiere séléctionner
$req3="delete from notes where num='$num' and code='$mat' ;" ;
$res=mysqli_query($cnx,$req3) ;

if(mysqli_affected_rows($cnx)==0)
      echo("Suppression echouée") ;

else
      echo("Notes supprimer avec succés") ;

//-6- Fermeture de la connexion a MySQL
      mysqli_close($cnx) ;

?>

       3) Consultation des moyennes
            "consultation.php"

<?php

$cnx=mysqli_connect("localhost","root","","bd_notes") ;

$req="select NomPrenom, libelle, (dc+2*ds)/3
          from eleve A, matiere B, notes C
           where A.num=C.num AND B.code=C.code ; " ;

$res=mysqli_query($cnx,$req) ;

echo" <table border=2>
             <tr>

<th>Nom et Prenom</th><th>Libelle Matiere</th> <th>Moyenne</th></tr>" ;

while($l=mysqli_fetch_row($res))
{

      echo("<tr> <td> $l[0]</td> <td>$l[1]</td> <td> $l[2]</td> </tr>") ;

}

echo "</table>" ;

mysqli_close($cnx) ;

?>
```

## [Exercices] Correction (7)

```text
STI

4 Sciences de l’informatique

                 Correction
Création d’un site web dynamique

               TakiAcademy

« index.html » :

<!DOCTYPE html>
<html>

   <head>
      <meta charset="utf-8" />
      <meta http-equiv="X-UA-Compatible" content="IE=edge" />
      <title>Page Title</title>
      <meta name="viewport" content="width=device-width, initial-

scale=1" />
      <link rel="stylesheet" type="text/css" media="screen"

href="messtyles.css" />
      <script src="main.js"></script>

   </head>
   <body>

      <header>
          <h1>Gestion des notes</h1>

      </header>
      <nav>

          <ul>
             <li><a href="ajout.html" target="f">Ajout des notes</a></li>
             <li><a href="supprimer.html" target="f">Supprimer des

notes</a></li>
             <li>
                <a href="consultation.php" target="f">Consultation des

moyennes</a>
             </li>

          </ul>
      </nav>

      <section>                     frameborder="0"  name="f"></iframe>
          <iframe src="ajout.html"

      </section>
   </body>
</html>

« messtyles.css »

header{                            label{
                                         display: inline-block;
      height: 150px;                     width: 150px;
      background-color: azure;           margin-top: 20px;
}
h1{text-align: center;}            }
                                   input[type="number"]
nav{                     azure;    {
      width: 30%;
      height: 600px;                     width: 50px;
      background-color:            }
      float: left;
                                   div{
}                                        text-align: center;
                                         margin-top: 50px;

                                   }

ul{

      list-style: none;
}

li{
      margin-top: 30px;

}
a{

      text-decoration: none;
}

section{
      width: 68%;
      height: 600px;
      float: right;

}
iframe{

      width: 90%;
      height: 90%;
}

form
{

      width: 500px;

      background-color: darkgray;
}

1) Ajout des notes :
    a) "ajout.html"

 <!DOCTYPE html>
 <html>
 <head>

        <meta charset='utf-8'>
        <meta http-equiv='X-UA-Compatible' content='IE=edge'>
        <title>Page Title</title>
        <meta name='viewport' content='width=device-width, initial-
 scale=1'>
        <link rel='stylesheet' type='text/css' media='screen'
 href='messtyles.css'>
        <script src='controle.js'></script>
 </head>
 <body>
        <form onsubmit="return verif1()" action="ajout.php"
 method="post" >

               <fieldset>
                     <legend>Ajout Notes Matiéres</legend>
                     <label>Numéro Eléve </label>
                     <input type="text" id="num" name="num"><br>
                     <label>Matiére </label>
                     <select name="mat" id="mat">
                            <option >Choisir une matiére</option>
                            <option value="algo">Algorithme</option>
                            <option value="sti">Systèmes et Technologies de

 l’Informatique </option>
                            <option value="math">Mathématique</option>
                            <option value="phy">Physique</option>

                     </select>

                     <label>DC = </label>
               <input type="number" step="0.25" id="dc" name="dc"><br>

                     <label>DS = </label>
               <input type="number" step="0.25" id="ds" name="ds">

                     <div>
                            <input type="submit" value="Valider">
                            <input type="reset" value="Annuler">

                     </div>

               </fieldset>
        </form>
 </body>
 </html>

   Verif1

function verif1()
{
let num=document.getElementById("num").value ;
if(isNaN(num)==true || !(Number(num)===Math.trunc(num)) ||
Number(num)<=0)
{

      alert("verifier le champ numero eleve ");
      return false ;
}

let mat=document.getElementById("mat").selectedIndex ;

if(mat<1)               d'une  matiere  obligatoire");
{

      alert("Selection
      return false ;
}

let dc=document.getElementById("dc").value ;
if(isNaN(dc)==true || Number(dc)<0 || Number(dc)>20 )
{

      alert("Dc n est pas valide ");
      return false ;
}

let ds=document.getElementById("ds").value ;
if(isNaN(ds)==true || Number(ds)<0 || Number(ds)>20 )
{

      alert("Ds n est pas valide ");
      return false ;
}

}

"ajout.php" :

 <?php

 // -1- Récuperation des données saisis dans le formulaire
 $num=$_POST['num'];
 $mat=$_POST['mat'];
 $dc=$_POST['dc'];
 $ds=$_POST['ds'];
 //mysqli_report(MYSQLI_REPORT_OFF);
 error_reporting(E_ALL ^ E_WARNING);
 //mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);

 mysqli_report(MYSQLI_REPORT_OFF);
 //-2- Ouvrire une connexion a MySQL et selection de la BD
 bd_Notes
 $cnx=mysqli_connect("localhost","root","","bd_notes");

 //-3- Elévé enregistré OU non ?
 $req1="select* from eleve where num='$num' ;" ;
 $res=mysqli_query($cnx,$req) ;
 if(mysqli_num_rows($res)==0)

       die("Eléve non enregistré ") ;

 //-4- Elévé posséde déja des notes dans cette matiére OU non ?
 $req2="select * from notes where num='$num' and code='$mat' ;" ;
 $res=mysqli_query($cnx,$req2);
 if(mysqli_num_rows($res)<>0)
 die("Notes deja enregistrées") ;

 //-5- Insertion des Notes de l'éléve dans la table notes
 $req3="insert into notes values('$num','$mat','$dc','$ds') ;" ;
 $res=mysqli_query($cnx,$req3) ;
 if(mysqli_affected_rows($cnx)<1)

       echo("insertion echoué ");
 else

       echo("insertion reussie");

 //-6- Fermeture de la connexion a MySQL
 mysqli_close($cnx) ;

 ?>

2) Supprimer des notes :
        « supprimer.html »

<!DOCTYPE html>
<html>
<head>

      <meta charset='utf-8'>
      <meta http-equiv='X-UA-Compatible' content='IE=edge'>
      <title>Page Title</title>
      <meta name='viewport' content='width=device-width,
initial-scale=1'>
      <link rel='stylesheet' type='text/css' media='screen'
href='messtyles.css'>
      <script src='controle.js'></script>
</head>
<body>
      <form onsubmit="return verif2()" action="supprimer.php"
method="post">

             <fieldset>
                    <legend>Supprimer Notes Matiére</legend>
                    <label >Numéro Eléve </label> <input type="text"

id="num" name="num"><br>
                    <label >Matiére </label>
                    <select name="mat" id="mat">
                          <option >Choisir une matiére</option>
                          <option value="algo">Algorithme</option>
                          <option value="sti">Systèmes et Technologies

de l’Informatique </option>
                          <option value="math">Mathématique</option>
                          <option value="phy">Physique</option>

                    </select>

                    <br>          type="submit" value="Supprimer">
                    <div>         type="reset" value="Annuler">

                          <input
                          <input
                    </div>
             </fieldset>
      </form>
</body>
</html>

   Verif2

function verif2()
{

      let num=document.getElementById("num").value ;
      if(isNaN(num)==true || !(Number(num)===Math.trunc(num)) ||
Number(num)<=0)
      {

             alert("verifier le champ numero eleve ");
             return false ;
      }

   let mat=document.getElementById("mat").selectedIndex ;

   if(mat<1)               d'une  matiere  obligatoire");
   {

         alert("Selection
         return false ;
   }

}

  "supprimer.php"

<?php

// -1- Récuperation des données saisis dans le formulaire
$num=$_POST['num'] ;
$mat=$_POST['mat'] ;

//-2- Ouvrire une connexion a MySQL et selection de la BD bd_Notes
$cnx=mysqli_connect("localhost","root","","bd_notes") ;

//-3- Elévé enregistré OU non ?
$req1="select * from eleve where num='$num' ;" ;
$res=mysqli_query($cnx,$req1) ;
if(mysqli_num_rows($res)==0)

      die("Eléve non enregistré") ;

//-4- Elévé posséde des notes dans cette matiére OU non ?
$req2="select * from notes where num='$num' and code='$mat' ;" ;
$res=mysqli_query($cnx,$req2) ;

if(mysqli_num_rows($res)==0)
      die ("Aucune notes attribuer a cet éléve dans cette matiere ");

//-5- Suppression des Notes de l'éléve dans la matiere séléctionner
$req3="delete from notes where num='$num' and code='$mat' ;" ;
$res=mysqli_query($cnx,$req3) ;

if(mysqli_affected_rows($cnx)==0)
      echo("Suppression echouée") ;

else
      echo("Notes supprimer avec succés") ;

//-6- Fermeture de la connexion a MySQL
      mysqli_close($cnx) ;

?>

       3) Consultation des moyennes
            "consultation.php"

<?php

$cnx=mysqli_connect("localhost","root","","bd_notes") ;

$req="select NomPrenom, libelle, (dc+2*ds)/3
          from eleve A, matiere B, notes C
           where A.num=C.num AND B.code=C.code ; " ;

$res=mysqli_query($cnx,$req) ;

echo" <table border=2>
             <tr>

<th>Nom et Prenom</th><th>Libelle Matiere</th> <th>Moyenne</th></tr>" ;

while($l=mysqli_fetch_row($res))
{

      echo("<tr> <td> $l[0]</td> <td>$l[1]</td> <td> $l[2]</td> </tr>") ;

}

echo "</table>" ;

mysqli_close($cnx) ;

?>
```

## [Exercices] Correction (9)

```text
STI

4 Sciences de l’informatique

                 Correction
Création d’un site web dynamique

               TakiAcademy

« index.html » :

<!DOCTYPE html>
<html>

   <head>
      <meta charset="utf-8" />
      <meta http-equiv="X-UA-Compatible" content="IE=edge" />
      <title>Page Title</title>
      <meta name="viewport" content="width=device-width, initial-

scale=1" />
      <link rel="stylesheet" type="text/css" media="screen"

href="messtyles.css" />
      <script src="main.js"></script>

   </head>
   <body>

      <header>
          <h1>Gestion des notes</h1>

      </header>
      <nav>

          <ul>
             <li><a href="ajout.html" target="f">Ajout des notes</a></li>
             <li><a href="supprimer.html" target="f">Supprimer des

notes</a></li>
             <li>
                <a href="consultation.php" target="f">Consultation des

moyennes</a>
             </li>

          </ul>
      </nav>

      <section>                     frameborder="0"  name="f"></iframe>
          <iframe src="ajout.html"

      </section>
   </body>
</html>

« messtyles.css »

header{                            label{
                                         display: inline-block;
      height: 150px;                     width: 150px;
      background-color: azure;           margin-top: 20px;
}
h1{text-align: center;}            }
                                   input[type="number"]
nav{                     azure;    {
      width: 30%;
      height: 600px;                     width: 50px;
      background-color:            }
      float: left;
                                   div{
}                                        text-align: center;
                                         margin-top: 50px;

                                   }

ul{

      list-style: none;
}

li{
      margin-top: 30px;

}
a{

      text-decoration: none;
}

section{
      width: 68%;
      height: 600px;
      float: right;

}
iframe{

      width: 90%;
      height: 90%;
}

form
{

      width: 500px;

      background-color: darkgray;
}

1) Ajout des notes :
    a) "ajout.html"

 <!DOCTYPE html>
 <html>
 <head>

        <meta charset='utf-8'>
        <meta http-equiv='X-UA-Compatible' content='IE=edge'>
        <title>Page Title</title>
        <meta name='viewport' content='width=device-width, initial-
 scale=1'>
        <link rel='stylesheet' type='text/css' media='screen'
 href='messtyles.css'>
        <script src='controle.js'></script>
 </head>
 <body>
        <form onsubmit="return verif1()" action="ajout.php"
 method="post" >

               <fieldset>
                     <legend>Ajout Notes Matiéres</legend>
                     <label>Numéro Eléve </label>
                     <input type="text" id="num" name="num"><br>
                     <label>Matiére </label>
                     <select name="mat" id="mat">
                            <option >Choisir une matiére</option>
                            <option value="algo">Algorithme</option>
                            <option value="sti">Systèmes et Technologies de

 l’Informatique </option>
                            <option value="math">Mathématique</option>
                            <option value="phy">Physique</option>

                     </select>

                     <label>DC = </label>
               <input type="number" step="0.25" id="dc" name="dc"><br>

                     <label>DS = </label>
               <input type="number" step="0.25" id="ds" name="ds">

                     <div>
                            <input type="submit" value="Valider">
                            <input type="reset" value="Annuler">

                     </div>

               </fieldset>
        </form>
 </body>
 </html>

   Verif1

function verif1()
{
let num=document.getElementById("num").value ;
if(isNaN(num)==true || !(Number(num)===Math.trunc(num)) ||
Number(num)<=0)
{

      alert("verifier le champ numero eleve ");
      return false ;
}

let mat=document.getElementById("mat").selectedIndex ;

if(mat<1)               d'une  matiere  obligatoire");
{

      alert("Selection
      return false ;
}

let dc=document.getElementById("dc").value ;
if(isNaN(dc)==true || Number(dc)<0 || Number(dc)>20 )
{

      alert("Dc n est pas valide ");
      return false ;
}

let ds=document.getElementById("ds").value ;
if(isNaN(ds)==true || Number(ds)<0 || Number(ds)>20 )
{

      alert("Ds n est pas valide ");
      return false ;
}

}

"ajout.php" :

 <?php

 // -1- Récuperation des données saisis dans le formulaire
 $num=$_POST['num'];
 $mat=$_POST['mat'];
 $dc=$_POST['dc'];
 $ds=$_POST['ds'];
 //mysqli_report(MYSQLI_REPORT_OFF);
 error_reporting(E_ALL ^ E_WARNING);
 //mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);

 mysqli_report(MYSQLI_REPORT_OFF);
 //-2- Ouvrire une connexion a MySQL et selection de la BD
 bd_Notes
 $cnx=mysqli_connect("localhost","root","","bd_notes");

 //-3- Elévé enregistré OU non ?
 $req1="select* from eleve where num='$num' ;" ;
 $res=mysqli_query($cnx,$req) ;
 if(mysqli_num_rows($res)==0)

       die("Eléve non enregistré ") ;

 //-4- Elévé posséde déja des notes dans cette matiére OU non ?
 $req2="select * from notes where num='$num' and code='$mat' ;" ;
 $res=mysqli_query($cnx,$req2);
 if(mysqli_num_rows($res)<>0)
 die("Notes deja enregistrées") ;

 //-5- Insertion des Notes de l'éléve dans la table notes
 $req3="insert into notes values('$num','$mat','$dc','$ds') ;" ;
 $res=mysqli_query($cnx,$req3) ;
 if(mysqli_affected_rows($cnx)<1)

       echo("insertion echoué ");
 else

       echo("insertion reussie");

 //-6- Fermeture de la connexion a MySQL
 mysqli_close($cnx) ;

 ?>

2) Supprimer des notes :
        « supprimer.html »

<!DOCTYPE html>
<html>
<head>

      <meta charset='utf-8'>
      <meta http-equiv='X-UA-Compatible' content='IE=edge'>
      <title>Page Title</title>
      <meta name='viewport' content='width=device-width,
initial-scale=1'>
      <link rel='stylesheet' type='text/css' media='screen'
href='messtyles.css'>
      <script src='controle.js'></script>
</head>
<body>
      <form onsubmit="return verif2()" action="supprimer.php"
method="post">

             <fieldset>
                    <legend>Supprimer Notes Matiére</legend>
                    <label >Numéro Eléve </label> <input type="text"

id="num" name="num"><br>
                    <label >Matiére </label>
                    <select name="mat" id="mat">
                          <option >Choisir une matiére</option>
                          <option value="algo">Algorithme</option>
                          <option value="sti">Systèmes et Technologies

de l’Informatique </option>
                          <option value="math">Mathématique</option>
                          <option value="phy">Physique</option>

                    </select>

                    <br>          type="submit" value="Supprimer">
                    <div>         type="reset" value="Annuler">

                          <input
                          <input
                    </div>
             </fieldset>
      </form>
</body>
</html>

   Verif2

function verif2()
{

      let num=document.getElementById("num").value ;
      if(isNaN(num)==true || !(Number(num)===Math.trunc(num)) ||
Number(num)<=0)
      {

             alert("verifier le champ numero eleve ");
             return false ;
      }

   let mat=document.getElementById("mat").selectedIndex ;

   if(mat<1)               d'une  matiere  obligatoire");
   {

         alert("Selection
         return false ;
   }

}

  "supprimer.php"

<?php

// -1- Récuperation des données saisis dans le formulaire
$num=$_POST['num'] ;
$mat=$_POST['mat'] ;

//-2- Ouvrire une connexion a MySQL et selection de la BD bd_Notes
$cnx=mysqli_connect("localhost","root","","bd_notes") ;

//-3- Elévé enregistré OU non ?
$req1="select * from eleve where num='$num' ;" ;
$res=mysqli_query($cnx,$req1) ;
if(mysqli_num_rows($res)==0)

      die("Eléve non enregistré") ;

//-4- Elévé posséde des notes dans cette matiére OU non ?
$req2="select * from notes where num='$num' and code='$mat' ;" ;
$res=mysqli_query($cnx,$req2) ;

if(mysqli_num_rows($res)==0)
      die ("Aucune notes attribuer a cet éléve dans cette matiere ");

//-5- Suppression des Notes de l'éléve dans la matiere séléctionner
$req3="delete from notes where num='$num' and code='$mat' ;" ;
$res=mysqli_query($cnx,$req3) ;

if(mysqli_affected_rows($cnx)==0)
      echo("Suppression echouée") ;

else
      echo("Notes supprimer avec succés") ;

//-6- Fermeture de la connexion a MySQL
      mysqli_close($cnx) ;

?>

       3) Consultation des moyennes
            "consultation.php"

<?php

$cnx=mysqli_connect("localhost","root","","bd_notes") ;

$req="select NomPrenom, libelle, (dc+2*ds)/3
          from eleve A, matiere B, notes C
           where A.num=C.num AND B.code=C.code ; " ;

$res=mysqli_query($cnx,$req) ;

echo" <table border=2>
             <tr>

<th>Nom et Prenom</th><th>Libelle Matiere</th> <th>Moyenne</th></tr>" ;

while($l=mysqli_fetch_row($res))
{

      echo("<tr> <td> $l[0]</td> <td>$l[1]</td> <td> $l[2]</td> </tr>") ;

}

echo "</table>" ;

mysqli_close($cnx) ;

?>
```

## [Exercices] Correction

```text
STI

4 Sciences de l’informatique

                 Correction
Création d’un site web dynamique

               TakiAcademy

« index.html » :

<!DOCTYPE html>
<html>

   <head>
      <meta charset="utf-8" />
      <meta http-equiv="X-UA-Compatible" content="IE=edge" />
      <title>Page Title</title>
      <meta name="viewport" content="width=device-width, initial-

scale=1" />
      <link rel="stylesheet" type="text/css" media="screen"

href="messtyles.css" />
      <script src="main.js"></script>

   </head>
   <body>

      <header>
          <h1>Gestion des notes</h1>

      </header>
      <nav>

          <ul>
             <li><a href="ajout.html" target="f">Ajout des notes</a></li>
             <li><a href="supprimer.html" target="f">Supprimer des

notes</a></li>
             <li>
                <a href="consultation.php" target="f">Consultation des

moyennes</a>
             </li>

          </ul>
      </nav>

      <section>                     frameborder="0"  name="f"></iframe>
          <iframe src="ajout.html"

      </section>
   </body>
</html>

« messtyles.css »

header{                            label{
                                         display: inline-block;
      height: 150px;                     width: 150px;
      background-color: azure;           margin-top: 20px;
}
h1{text-align: center;}            }
                                   input[type="number"]
nav{                     azure;    {
      width: 30%;
      height: 600px;                     width: 50px;
      background-color:            }
      float: left;
                                   div{
}                                        text-align: center;
                                         margin-top: 50px;

                                   }

ul{

      list-style: none;
}

li{
      margin-top: 30px;

}
a{

      text-decoration: none;
}

section{
      width: 68%;
      height: 600px;
      float: right;

}
iframe{

      width: 90%;
      height: 90%;
}

form
{

      width: 500px;

      background-color: darkgray;
}

1) Ajout des notes :
    a) "ajout.html"

 <!DOCTYPE html>
 <html>
 <head>

        <meta charset='utf-8'>
        <meta http-equiv='X-UA-Compatible' content='IE=edge'>
        <title>Page Title</title>
        <meta name='viewport' content='width=device-width, initial-
 scale=1'>
        <link rel='stylesheet' type='text/css' media='screen'
 href='messtyles.css'>
        <script src='controle.js'></script>
 </head>
 <body>
        <form onsubmit="return verif1()" action="ajout.php"
 method="post" >

               <fieldset>
                     <legend>Ajout Notes Matiéres</legend>
                     <label>Numéro Eléve </label>
                     <input type="text" id="num" name="num"><br>
                     <label>Matiére </label>
                     <select name="mat" id="mat">
                            <option >Choisir une matiére</option>
                            <option value="algo">Algorithme</option>
                            <option value="sti">Systèmes et Technologies de

 l’Informatique </option>
                            <option value="math">Mathématique</option>
                            <option value="phy">Physique</option>

                     </select>

                     <label>DC = </label>
               <input type="number" step="0.25" id="dc" name="dc"><br>

                     <label>DS = </label>
               <input type="number" step="0.25" id="ds" name="ds">

                     <div>
                            <input type="submit" value="Valider">
                            <input type="reset" value="Annuler">

                     </div>

               </fieldset>
        </form>
 </body>
 </html>

   Verif1

function verif1()
{
let num=document.getElementById("num").value ;
if(isNaN(num)==true || !(Number(num)===Math.trunc(num)) ||
Number(num)<=0)
{

      alert("verifier le champ numero eleve ");
      return false ;
}

let mat=document.getElementById("mat").selectedIndex ;

if(mat<1)               d'une  matiere  obligatoire");
{

      alert("Selection
      return false ;
}

let dc=document.getElementById("dc").value ;
if(isNaN(dc)==true || Number(dc)<0 || Number(dc)>20 )
{

      alert("Dc n est pas valide ");
      return false ;
}

let ds=document.getElementById("ds").value ;
if(isNaN(ds)==true || Number(ds)<0 || Number(ds)>20 )
{

      alert("Ds n est pas valide ");
      return false ;
}

}

"ajout.php" :

 <?php

 // -1- Récuperation des données saisis dans le formulaire
 $num=$_POST['num'];
 $mat=$_POST['mat'];
 $dc=$_POST['dc'];
 $ds=$_POST['ds'];
 //mysqli_report(MYSQLI_REPORT_OFF);
 error_reporting(E_ALL ^ E_WARNING);
 //mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);

 mysqli_report(MYSQLI_REPORT_OFF);
 //-2- Ouvrire une connexion a MySQL et selection de la BD
 bd_Notes
 $cnx=mysqli_connect("localhost","root","","bd_notes");

 //-3- Elévé enregistré OU non ?
 $req1="select* from eleve where num='$num' ;" ;
 $res=mysqli_query($cnx,$req) ;
 if(mysqli_num_rows($res)==0)

       die("Eléve non enregistré ") ;

 //-4- Elévé posséde déja des notes dans cette matiére OU non ?
 $req2="select * from notes where num='$num' and code='$mat' ;" ;
 $res=mysqli_query($cnx,$req2);
 if(mysqli_num_rows($res)<>0)
 die("Notes deja enregistrées") ;

 //-5- Insertion des Notes de l'éléve dans la table notes
 $req3="insert into notes values('$num','$mat','$dc','$ds') ;" ;
 $res=mysqli_query($cnx,$req3) ;
 if(mysqli_affected_rows($cnx)<1)

       echo("insertion echoué ");
 else

       echo("insertion reussie");

 //-6- Fermeture de la connexion a MySQL
 mysqli_close($cnx) ;

 ?>

2) Supprimer des notes :
        « supprimer.html »

<!DOCTYPE html>
<html>
<head>

      <meta charset='utf-8'>
      <meta http-equiv='X-UA-Compatible' content='IE=edge'>
      <title>Page Title</title>
      <meta name='viewport' content='width=device-width,
initial-scale=1'>
      <link rel='stylesheet' type='text/css' media='screen'
href='messtyles.css'>
      <script src='controle.js'></script>
</head>
<body>
      <form onsubmit="return verif2()" action="supprimer.php"
method="post">

             <fieldset>
                    <legend>Supprimer Notes Matiére</legend>
                    <label >Numéro Eléve </label> <input type="text"

id="num" name="num"><br>
                    <label >Matiére </label>
                    <select name="mat" id="mat">
                          <option >Choisir une matiére</option>
                          <option value="algo">Algorithme</option>
                          <option value="sti">Systèmes et Technologies

de l’Informatique </option>
                          <option value="math">Mathématique</option>
                          <option value="phy">Physique</option>

                    </select>

                    <br>          type="submit" value="Supprimer">
                    <div>         type="reset" value="Annuler">

                          <input
                          <input
                    </div>
             </fieldset>
      </form>
</body>
</html>

   Verif2

function verif2()
{

      let num=document.getElementById("num").value ;
      if(isNaN(num)==true || !(Number(num)===Math.trunc(num)) ||
Number(num)<=0)
      {

             alert("verifier le champ numero eleve ");
             return false ;
      }

   let mat=document.getElementById("mat").selectedIndex ;

   if(mat<1)               d'une  matiere  obligatoire");
   {

         alert("Selection
         return false ;
   }

}

  "supprimer.php"

<?php

// -1- Récuperation des données saisis dans le formulaire
$num=$_POST['num'] ;
$mat=$_POST['mat'] ;

//-2- Ouvrire une connexion a MySQL et selection de la BD bd_Notes
$cnx=mysqli_connect("localhost","root","","bd_notes") ;

//-3- Elévé enregistré OU non ?
$req1="select * from eleve where num='$num' ;" ;
$res=mysqli_query($cnx,$req1) ;
if(mysqli_num_rows($res)==0)

      die("Eléve non enregistré") ;

//-4- Elévé posséde des notes dans cette matiére OU non ?
$req2="select * from notes where num='$num' and code='$mat' ;" ;
$res=mysqli_query($cnx,$req2) ;

if(mysqli_num_rows($res)==0)
      die ("Aucune notes attribuer a cet éléve dans cette matiere ");

//-5- Suppression des Notes de l'éléve dans la matiere séléctionner
$req3="delete from notes where num='$num' and code='$mat' ;" ;
$res=mysqli_query($cnx,$req3) ;

if(mysqli_affected_rows($cnx)==0)
      echo("Suppression echouée") ;

else
      echo("Notes supprimer avec succés") ;

//-6- Fermeture de la connexion a MySQL
      mysqli_close($cnx) ;

?>

       3) Consultation des moyennes
            "consultation.php"

<?php

$cnx=mysqli_connect("localhost","root","","bd_notes") ;

$req="select NomPrenom, libelle, (dc+2*ds)/3
          from eleve A, matiere B, notes C
           where A.num=C.num AND B.code=C.code ; " ;

$res=mysqli_query($cnx,$req) ;

echo" <table border=2>
             <tr>

<th>Nom et Prenom</th><th>Libelle Matiere</th> <th>Moyenne</th></tr>" ;

while($l=mysqli_fetch_row($res))
{

      echo("<tr> <td> $l[0]</td> <td>$l[1]</td> <td> $l[2]</td> </tr>") ;

}

echo "</table>" ;

mysqli_close($cnx) ;

?>
```

## [Exercices] Exercice (10)

```text
STI

4 Sciences de l’informatique

                  Exercice
Création d’un site web dynamique

               TakiAcademy

Important :
• Créer, dans le répertoire du serveur web local (www ou htdocs), un dossier de

    travail en le nommant "Gestion_Notes" où seront enregistrés tous les documents
    à réaliser.

Les élèves du 4émé sciences de l’informatique propose de créer un site web dynamique pour
suivre leurs notes dans les matières suivantes : Algorithme, STI , Math , Physique
Le site web offre les services suivants :

    ✓ Enregistrer des notes d’un élève dans une matière
    ✓ Supprimer des notes d’un élève dans une matière
    ✓ Consulter les moyennes des élèves dans toutes les matières

Travail demandé
Partie A : Création d’une base de données
Soit la base de données "BD_Notes" décrite par la représentation textuelle simplifiée
suivante :

Eleve (Num, NomPrenom, DateNais, Tel, Classe)
Matiere (Code, Libellé, Coef)
Notes (Num#, Code#, DC, DS)

                        N.B. : ci-dessous la description des champs

Champ           Type                                Description

Num       Entier – auto incrémenté Numéro d’un élève

NomPrenom Chaine de 50 caractères Nom et prénom d’un élève

DateNais  Date                    Date de naissance d’un élève

Tel       Chaine de 8 caractères  Numéro de téléphone d’un élève

Classe    Chaine de 10 caractères Classe d’un élève

Code      Chaine de 6 caractères  Code d’une matière

Libellé   Chaine de 30 caractères Libellé d’une matière

Coef      Decimal (3,2)           Coefficient d’une matière

DC        Decimal (4,2)           Note devoir de contrôle

DS        Decimal (4,2)           Note devoir de synthèse

1) Créer une base de données intitulée "BD_Notes".

2) Apporter à cette base de données les modifications suivantes :

     ➢ Ajouter une contrainte de domaine au champ "DC" de la table "Notes" qui doit être
        compris entre 0 et 20.

     ➢ Ajouter une contrainte de domaine au champ "DS" de la table "Notes" qui doit être
        compris entre 0 et 20.

3) Ajouter les contraintes d’intégrité référentielle entre les différentes tables de la base de
    données.

4) Insérer dans la table "Matiere" les lignes suivantes :

        Code            Table Matiere                      Coef
        Algo                       Libellé                 3
         STI                                               3
        Math  Algorithme                                   2
         Phy  Systèmes et Technologies de l’Informatique   2
              Mathématique
              Physique

5) Exporter la base de données au format SQL

Partie B : Création des documents web
 Consignes :

     a) Toutes les fonctions JavaScript doivent être enregistrées dans le fichier
         "controle.js".

     b) Toutes les règles CSS définissant des styles de mise en forme doivent être
         enregistrées dans le fichier "mesStyles.css".

     c) Pour tous les formulaires à créer, le clic sur le bouton "Annuler" permettra
         l’initialisation de leurs champs.

1) Soit la page web « index.html » suivante :

                                                                                      Zone 1

Zone 2

                                                                                      Zone 3

Sachant que :

    • Zone1 : un élément <header> qui représente l’entête du site et contient le titre
        "Gestion des Notes" de niveau1 et aligné au centre.

    • Zone2: un élément <nav> qui représente le volet de navigation et contient les
        liens hypertextes suivants :
        ✓ Ajout des notes : servira de lien vers la page "ajout.html".
        ✓ Supprimer des notes : servira de lien vers la page "Supprimer.html"
        ✓ Consultation des Moyennes : servira de lien vers la page "consultation.php"

    • Zone3 : un élément <section> où se fait l’affichage des pages web. Elle contient
        par défaut la page "ajout.html" et servira aussi à l’affichage des autres pages du
        site.

a) Créer la page web "Index.html" en respectant la disposition décrite ci-dessus.

    b) Établir une liaison entre la page "index.html" et le fichier "mesStyles.css".
    c) Ajouter au fichier "mesStyles.css" les propriétés nécessaires afin d’appliquer à la

        page "index.html" la disposition indiquée précédemment.

2) Ajout des notes :
    a) Créer la page "ajout.html" permettant d’ajouter une note DC et une note DS a un
        élève dans une matière via le formulaire suivant :

N.B. :

    • Le champ Numéro Elève est de type "text"
    • Les champs DC et DS sont de type "number" avec un pas de 0.25

Sachant que le clic sur le bouton "Valider" fait appel à :

            ✓ Une fonction JavaScript intitulée "verif1"
            ✓ Un fichier intitulé "ajout.php"
    b) Compléter la fonction "verif1" du fichier "controle.js" afin de s’assurer de la validité
        des champs du formulaire tout en respectant les contrôles suivants :

    Champ                                     Contrôle
Numéro Elève  Un entier > 0
Matière       La sélection d’une matière est obligatoire
Dc            Un nombre compris entre 0 et 20
DS            Un nombre compris entre 0 et 20

    c) Créer le fichier "ajout.php" permettant :
        o d'afficher le message "Elève non enregistrée" dans le cas où la valeur saisie dans
            le champ "Numéro Eléve " n’existent pas dans la table "Eleve",
        ou bien,

        o d'afficher le message "Notes déjà enregistrées" dans le cas où les valeurs des
            champs "Numéro Eléve " et "Matiere" existent dans la table "Notes",

        ou bien,

        o d’insérer les données dans la table "Notes", puis afficher le message "Notes
            enregistrée avec succès"

3) Supprimer des notes :
    a) Créer la page "supprimer.html" permettant la suppression des notes d’un élève dans
        une matière via le formulaire suivant :

Sachant que le clic sur le bouton "Supprimer" fait appel à :

✓ Une fonction JavaScript intitulée "verif2"

✓ Un fichier intitulé "supprimer.php"

b) Compléter la fonction "verif2" du fichier "controle.js" afin de s’assurer de la validité

des champs du formulaire tout en respectant les contrôles suivants :

Champ                       Contrôle

Numéro Elève Un entier > 0

Matière  La sélection d’une matière est obligatoire

c) Créer le fichier "supprimer.php" permettant :

o d'afficher le message "Elève non enregistrée" dans le cas où la valeur saisie dans
    le champ "Numéro Eléve " n’existent pas dans la table "Eleve",

ou bien,

o d'afficher le message "Aucune Notes attribuer à cet élève dans cette matière"
    dans le cas où les valeurs des champs "Numéro Eléve " et "Matiere" n’existent
    pas dans la table "Notes",

ou bien,

o de supprimer les données dans la table "Notes", puis afficher le message "Notes
    supprimer avec succès"

4) Consultation des moyennes
    Créer la page "consultation.php" permettant d’afficher les moyennes de tous les élèves
    (dans chaque matières) tout en respectant le format suivant:

NomPrénom  Libellé Matiere  Moyenne
     ……      …………….         …………..
```

## [Exercices] exercice (11)

```text
STI

Bac Sciences de l’informatique

                     Exercice
(Contrôle des champs d’un formulaire)

                  TakiAcademy

Soit le formulaire suivant :

Développer une fonction javascript nommée "verif" afin de s’assurer de la validité des
champs du formulaire tout en respectant les contrôles suivants :

Champs                         contrôle

Numéro          Une chaine de 8 caractères qui respecte le format
CIN             suivant :XXX/YYYY
                Ou X est une lettre alphabétique et Y est un chiffre

                Chaine de 8 chiffres

Nom et prénom   Chaine différente de vide formé uniquement par des lettres
Date Naissance  alphabétiques et des espaces

                Année de naissance <= Année actuelle

Solde           Un nombre > 0

Agence          Le choix d’une agence est obligatoire

Type de compte Le choix d’un type de compte est obligatoire
```

## [Exercices] Exercice (12)

```text
STI

4 Sciences de l’informatique

                  Exercice
Création d’un site web dynamique

               TakiAcademy

Important :
• Créer, dans le répertoire du serveur web local (www ou htdocs), un dossier de

    travail en le nommant "Gestion_Notes" où seront enregistrés tous les documents
    à réaliser.

Les élèves du 4émé sciences de l’informatique propose de créer un site web dynamique pour
suivre leurs notes dans les matières suivantes : Algorithme, STI , Math , Physique
Le site web offre les services suivants :

    ✓ Enregistrer des notes d’un élève dans une matière
    ✓ Supprimer des notes d’un élève dans une matière
    ✓ Consulter les moyennes des élèves dans toutes les matières

Travail demandé
Partie A : Création d’une base de données
Soit la base de données "BD_Notes" décrite par la représentation textuelle simplifiée
suivante :

Eleve (Num, NomPrenom, DateNais, Tel, Classe)
Matiere (Code, Libellé, Coef)
Notes (Num#, Code#, DC, DS)

                        N.B. : ci-dessous la description des champs

Champ           Type                                Description

Num       Entier – auto incrémenté Numéro d’un élève

NomPrenom Chaine de 50 caractères Nom et prénom d’un élève

DateNais  Date                    Date de naissance d’un élève

Tel       Chaine de 8 caractères  Numéro de téléphone d’un élève

Classe    Chaine de 10 caractères Classe d’un élève

Code      Chaine de 6 caractères  Code d’une matière

Libellé   Chaine de 30 caractères Libellé d’une matière

Coef      Decimal (3,2)           Coefficient d’une matière

DC        Decimal (4,2)           Note devoir de contrôle

DS        Decimal (4,2)           Note devoir de synthèse

1) Créer une base de données intitulée "BD_Notes".

2) Apporter à cette base de données les modifications suivantes :

     ➢ Ajouter une contrainte de domaine au champ "DC" de la table "Notes" qui doit être
        compris entre 0 et 20.

     ➢ Ajouter une contrainte de domaine au champ "DS" de la table "Notes" qui doit être
        compris entre 0 et 20.

3) Ajouter les contraintes d’intégrité référentielle entre les différentes tables de la base de
    données.

4) Insérer dans la table "Matiere" les lignes suivantes :

        Code            Table Matiere                      Coef
        Algo                       Libellé                 3
         STI                                               3
        Math  Algorithme                                   2
         Phy  Systèmes et Technologies de l’Informatique   2
              Mathématique
              Physique

5) Exporter la base de données au format SQL

Partie B : Création des documents web
 Consignes :

     a) Toutes les fonctions JavaScript doivent être enregistrées dans le fichier
         "controle.js".

     b) Toutes les règles CSS définissant des styles de mise en forme doivent être
         enregistrées dans le fichier "mesStyles.css".

     c) Pour tous les formulaires à créer, le clic sur le bouton "Annuler" permettra
         l’initialisation de leurs champs.

1) Soit la page web « index.html » suivante :

                                                                                      Zone 1

Zone 2

                                                                                      Zone 3

Sachant que :

    • Zone1 : un élément <header> qui représente l’entête du site et contient le titre
        "Gestion des Notes" de niveau1 et aligné au centre.

    • Zone2: un élément <nav> qui représente le volet de navigation et contient les
        liens hypertextes suivants :
        ✓ Ajout des notes : servira de lien vers la page "ajout.html".
        ✓ Supprimer des notes : servira de lien vers la page "Supprimer.html"
        ✓ Consultation des Moyennes : servira de lien vers la page "consultation.php"

    • Zone3 : un élément <section> où se fait l’affichage des pages web. Elle contient
        par défaut la page "ajout.html" et servira aussi à l’affichage des autres pages du
        site.

a) Créer la page web "Index.html" en respectant la disposition décrite ci-dessus.

    b) Établir une liaison entre la page "index.html" et le fichier "mesStyles.css".
    c) Ajouter au fichier "mesStyles.css" les propriétés nécessaires afin d’appliquer à la

        page "index.html" la disposition indiquée précédemment.

2) Ajout des notes :
    a) Créer la page "ajout.html" permettant d’ajouter une note DC et une note DS a un
        élève dans une matière via le formulaire suivant :

N.B. :

    • Le champ Numéro Elève est de type "text"
    • Les champs DC et DS sont de type "number" avec un pas de 0.25

Sachant que le clic sur le bouton "Valider" fait appel à :

            ✓ Une fonction JavaScript intitulée "verif1"
            ✓ Un fichier intitulé "ajout.php"
    b) Compléter la fonction "verif1" du fichier "controle.js" afin de s’assurer de la validité
        des champs du formulaire tout en respectant les contrôles suivants :

    Champ                                     Contrôle
Numéro Elève  Un entier > 0
Matière       La sélection d’une matière est obligatoire
Dc            Un nombre compris entre 0 et 20
DS            Un nombre compris entre 0 et 20

    c) Créer le fichier "ajout.php" permettant :
        o d'afficher le message "Elève non enregistrée" dans le cas où la valeur saisie dans
            le champ "Numéro Eléve " n’existent pas dans la table "Eleve",
        ou bien,

        o d'afficher le message "Notes déjà enregistrées" dans le cas où les valeurs des
            champs "Numéro Eléve " et "Matiere" existent dans la table "Notes",

        ou bien,

        o d’insérer les données dans la table "Notes", puis afficher le message "Notes
            enregistrée avec succès"

3) Supprimer des notes :
    a) Créer la page "supprimer.html" permettant la suppression des notes d’un élève dans
        une matière via le formulaire suivant :

Sachant que le clic sur le bouton "Supprimer" fait appel à :

✓ Une fonction JavaScript intitulée "verif2"

✓ Un fichier intitulé "supprimer.php"

b) Compléter la fonction "verif2" du fichier "controle.js" afin de s’assurer de la validité

des champs du formulaire tout en respectant les contrôles suivants :

Champ                       Contrôle

Numéro Elève Un entier > 0

Matière  La sélection d’une matière est obligatoire

c) Créer le fichier "supprimer.php" permettant :

o d'afficher le message "Elève non enregistrée" dans le cas où la valeur saisie dans
    le champ "Numéro Eléve " n’existent pas dans la table "Eleve",

ou bien,

o d'afficher le message "Aucune Notes attribuer à cet élève dans cette matière"
    dans le cas où les valeurs des champs "Numéro Eléve " et "Matiere" n’existent
    pas dans la table "Notes",

ou bien,

o de supprimer les données dans la table "Notes", puis afficher le message "Notes
    supprimer avec succès"

4) Consultation des moyennes
    Créer la page "consultation.php" permettant d’afficher les moyennes de tous les élèves
    (dans chaque matières) tout en respectant le format suivant:

NomPrénom  Libellé Matiere  Moyenne
     ……      …………….         …………..
```

## [Exercices] exercice (13)

```text
STI

Bac Sciences de l’informatique

                     Exercice
(Contrôle des champs d’un formulaire)

                  TakiAcademy

Soit le formulaire suivant :

Développer une fonction javascript nommée "verif" afin de s’assurer de la validité des
champs du formulaire tout en respectant les contrôles suivants :

Champs                         contrôle

Numéro          Une chaine de 8 caractères qui respecte le format
CIN             suivant :XXX/YYYY
                Ou X est une lettre alphabétique et Y est un chiffre

                Chaine de 8 chiffres

Nom et prénom   Chaine différente de vide formé uniquement par des lettres
Date Naissance  alphabétiques et des espaces

                Année de naissance <= Année actuelle

Solde           Un nombre > 0

Agence          Le choix d’une agence est obligatoire

Type de compte Le choix d’un type de compte est obligatoire
```

## [Exercices] exercice (14)

```text
STI

Bac Sciences de l’informatique

                     Exercice
(Contrôle des champs d’un formulaire)

                  TakiAcademy

Soit le formulaire suivant :

Développer une fonction javascript nommée "verif" afin de s’assurer de la validité des
champs du formulaire tout en respectant les contrôles suivants :

Champs                         contrôle

Numéro          Une chaine de 8 caractères qui respecte le format
CIN             suivant :XXX/YYYY
                Ou X est une lettre alphabétique et Y est un chiffre

                Chaine de 8 chiffres

Nom et prénom   Chaine différente de vide formé uniquement par des lettres
Date Naissance  alphabétiques et des espaces

                Année de naissance <= Année actuelle

Solde           Un nombre > 0

Agence          Le choix d’une agence est obligatoire

Type de compte Le choix d’un type de compte est obligatoire
```

## [Exercices] Exercice (2)

```text
STI

4 Sciences de l’informatique

                  Exercice
Création d’un site web dynamique

               TakiAcademy

Important :
• Créer, dans le répertoire du serveur web local (www ou htdocs), un dossier de

    travail en le nommant "Gestion_Notes" où seront enregistrés tous les documents
    à réaliser.

Les élèves du 4émé sciences de l’informatique propose de créer un site web dynamique pour
suivre leurs notes dans les matières suivantes : Algorithme, STI , Math , Physique
Le site web offre les services suivants :

    ✓ Enregistrer des notes d’un élève dans une matière
    ✓ Supprimer des notes d’un élève dans une matière
    ✓ Consulter les moyennes des élèves dans toutes les matières

Travail demandé
Partie A : Création d’une base de données
Soit la base de données "BD_Notes" décrite par la représentation textuelle simplifiée
suivante :

Eleve (Num, NomPrenom, DateNais, Tel, Classe)
Matiere (Code, Libellé, Coef)
Notes (Num#, Code#, DC, DS)

                        N.B. : ci-dessous la description des champs

Champ           Type                                Description

Num       Entier – auto incrémenté Numéro d’un élève

NomPrenom Chaine de 50 caractères Nom et prénom d’un élève

DateNais  Date                    Date de naissance d’un élève

Tel       Chaine de 8 caractères  Numéro de téléphone d’un élève

Classe    Chaine de 10 caractères Classe d’un élève

Code      Chaine de 6 caractères  Code d’une matière

Libellé   Chaine de 30 caractères Libellé d’une matière

Coef      Decimal (3,2)           Coefficient d’une matière

DC        Decimal (4,2)           Note devoir de contrôle

DS        Decimal (4,2)           Note devoir de synthèse

1) Créer une base de données intitulée "BD_Notes".

2) Apporter à cette base de données les modifications suivantes :

     ➢ Ajouter une contrainte de domaine au champ "DC" de la table "Notes" qui doit être
        compris entre 0 et 20.

     ➢ Ajouter une contrainte de domaine au champ "DS" de la table "Notes" qui doit être
        compris entre 0 et 20.

3) Ajouter les contraintes d’intégrité référentielle entre les différentes tables de la base de
    données.

4) Insérer dans la table "Matiere" les lignes suivantes :

        Code            Table Matiere                      Coef
        Algo                       Libellé                 3
         STI                                               3
        Math  Algorithme                                   2
         Phy  Systèmes et Technologies de l’Informatique   2
              Mathématique
              Physique

5) Exporter la base de données au format SQL

Partie B : Création des documents web
 Consignes :

     a) Toutes les fonctions JavaScript doivent être enregistrées dans le fichier
         "controle.js".

     b) Toutes les règles CSS définissant des styles de mise en forme doivent être
         enregistrées dans le fichier "mesStyles.css".

     c) Pour tous les formulaires à créer, le clic sur le bouton "Annuler" permettra
         l’initialisation de leurs champs.

1) Soit la page web « index.html » suivante :

                                                                                      Zone 1

Zone 2

                                                                                      Zone 3

Sachant que :

    • Zone1 : un élément <header> qui représente l’entête du site et contient le titre
        "Gestion des Notes" de niveau1 et aligné au centre.

    • Zone2: un élément <nav> qui représente le volet de navigation et contient les
        liens hypertextes suivants :
        ✓ Ajout des notes : servira de lien vers la page "ajout.html".
        ✓ Supprimer des notes : servira de lien vers la page "Supprimer.html"
        ✓ Consultation des Moyennes : servira de lien vers la page "consultation.php"

    • Zone3 : un élément <section> où se fait l’affichage des pages web. Elle contient
        par défaut la page "ajout.html" et servira aussi à l’affichage des autres pages du
        site.

a) Créer la page web "Index.html" en respectant la disposition décrite ci-dessus.

    b) Établir une liaison entre la page "index.html" et le fichier "mesStyles.css".
    c) Ajouter au fichier "mesStyles.css" les propriétés nécessaires afin d’appliquer à la

        page "index.html" la disposition indiquée précédemment.

2) Ajout des notes :
    a) Créer la page "ajout.html" permettant d’ajouter une note DC et une note DS a un
        élève dans une matière via le formulaire suivant :

N.B. :

    • Le champ Numéro Elève est de type "text"
    • Les champs DC et DS sont de type "number" avec un pas de 0.25

Sachant que le clic sur le bouton "Valider" fait appel à :

            ✓ Une fonction JavaScript intitulée "verif1"
            ✓ Un fichier intitulé "ajout.php"
    b) Compléter la fonction "verif1" du fichier "controle.js" afin de s’assurer de la validité
        des champs du formulaire tout en respectant les contrôles suivants :

    Champ                                     Contrôle
Numéro Elève  Un entier > 0
Matière       La sélection d’une matière est obligatoire
Dc            Un nombre compris entre 0 et 20
DS            Un nombre compris entre 0 et 20

    c) Créer le fichier "ajout.php" permettant :
        o d'afficher le message "Elève non enregistrée" dans le cas où la valeur saisie dans
            le champ "Numéro Eléve " n’existent pas dans la table "Eleve",
        ou bien,

        o d'afficher le message "Notes déjà enregistrées" dans le cas où les valeurs des
            champs "Numéro Eléve " et "Matiere" existent dans la table "Notes",

        ou bien,

        o d’insérer les données dans la table "Notes", puis afficher le message "Notes
            enregistrée avec succès"

3) Supprimer des notes :
    a) Créer la page "supprimer.html" permettant la suppression des notes d’un élève dans
        une matière via le formulaire suivant :

Sachant que le clic sur le bouton "Supprimer" fait appel à :

✓ Une fonction JavaScript intitulée "verif2"

✓ Un fichier intitulé "supprimer.php"

b) Compléter la fonction "verif2" du fichier "controle.js" afin de s’assurer de la validité

des champs du formulaire tout en respectant les contrôles suivants :

Champ                       Contrôle

Numéro Elève Un entier > 0

Matière  La sélection d’une matière est obligatoire

c) Créer le fichier "supprimer.php" permettant :

o d'afficher le message "Elève non enregistrée" dans le cas où la valeur saisie dans
    le champ "Numéro Eléve " n’existent pas dans la table "Eleve",

ou bien,

o d'afficher le message "Aucune Notes attribuer à cet élève dans cette matière"
    dans le cas où les valeurs des champs "Numéro Eléve " et "Matiere" n’existent
    pas dans la table "Notes",

ou bien,

o de supprimer les données dans la table "Notes", puis afficher le message "Notes
    supprimer avec succès"

4) Consultation des moyennes
    Créer la page "consultation.php" permettant d’afficher les moyennes de tous les élèves
    (dans chaque matières) tout en respectant le format suivant:

NomPrénom  Libellé Matiere  Moyenne
     ……      …………….         …………..
```

## [Exercices] Exercice (3)

```text
STI

4 Sciences de l’informatique

                  Exercice
Création d’un site web dynamique

               TakiAcademy

Important :
• Créer, dans le répertoire du serveur web local (www ou htdocs), un dossier de

    travail en le nommant "Gestion_Notes" où seront enregistrés tous les documents
    à réaliser.

Les élèves du 4émé sciences de l’informatique propose de créer un site web dynamique pour
suivre leurs notes dans les matières suivantes : Algorithme, STI , Math , Physique
Le site web offre les services suivants :

    ✓ Enregistrer des notes d’un élève dans une matière
    ✓ Supprimer des notes d’un élève dans une matière
    ✓ Consulter les moyennes des élèves dans toutes les matières

Travail demandé
Partie A : Création d’une base de données
Soit la base de données "BD_Notes" décrite par la représentation textuelle simplifiée
suivante :

Eleve (Num, NomPrenom, DateNais, Tel, Classe)
Matiere (Code, Libellé, Coef)
Notes (Num#, Code#, DC, DS)

                        N.B. : ci-dessous la description des champs

Champ           Type                                Description

Num       Entier – auto incrémenté Numéro d’un élève

NomPrenom Chaine de 50 caractères Nom et prénom d’un élève

DateNais  Date                    Date de naissance d’un élève

Tel       Chaine de 8 caractères  Numéro de téléphone d’un élève

Classe    Chaine de 10 caractères Classe d’un élève

Code      Chaine de 6 caractères  Code d’une matière

Libellé   Chaine de 30 caractères Libellé d’une matière

Coef      Decimal (3,2)           Coefficient d’une matière

DC        Decimal (4,2)           Note devoir de contrôle

DS        Decimal (4,2)           Note devoir de synthèse

1) Créer une base de données intitulée "BD_Notes".

2) Apporter à cette base de données les modifications suivantes :

     ➢ Ajouter une contrainte de domaine au champ "DC" de la table "Notes" qui doit être
        compris entre 0 et 20.

     ➢ Ajouter une contrainte de domaine au champ "DS" de la table "Notes" qui doit être
        compris entre 0 et 20.

3) Ajouter les contraintes d’intégrité référentielle entre les différentes tables de la base de
    données.

4) Insérer dans la table "Matiere" les lignes suivantes :

        Code            Table Matiere                      Coef
        Algo                       Libellé                 3
         STI                                               3
        Math  Algorithme                                   2
         Phy  Systèmes et Technologies de l’Informatique   2
              Mathématique
              Physique

5) Exporter la base de données au format SQL

Partie B : Création des documents web
 Consignes :

     a) Toutes les fonctions JavaScript doivent être enregistrées dans le fichier
         "controle.js".

     b) Toutes les règles CSS définissant des styles de mise en forme doivent être
         enregistrées dans le fichier "mesStyles.css".

     c) Pour tous les formulaires à créer, le clic sur le bouton "Annuler" permettra
         l’initialisation de leurs champs.

1) Soit la page web « index.html » suivante :

                                                                                      Zone 1

Zone 2

                                                                                      Zone 3

Sachant que :

    • Zone1 : un élément <header> qui représente l’entête du site et contient le titre
        "Gestion des Notes" de niveau1 et aligné au centre.

    • Zone2: un élément <nav> qui représente le volet de navigation et contient les
        liens hypertextes suivants :
        ✓ Ajout des notes : servira de lien vers la page "ajout.html".
        ✓ Supprimer des notes : servira de lien vers la page "Supprimer.html"
        ✓ Consultation des Moyennes : servira de lien vers la page "consultation.php"

    • Zone3 : un élément <section> où se fait l’affichage des pages web. Elle contient
        par défaut la page "ajout.html" et servira aussi à l’affichage des autres pages du
        site.

a) Créer la page web "Index.html" en respectant la disposition décrite ci-dessus.

    b) Établir une liaison entre la page "index.html" et le fichier "mesStyles.css".
    c) Ajouter au fichier "mesStyles.css" les propriétés nécessaires afin d’appliquer à la

        page "index.html" la disposition indiquée précédemment.

2) Ajout des notes :
    a) Créer la page "ajout.html" permettant d’ajouter une note DC et une note DS a un
        élève dans une matière via le formulaire suivant :

N.B. :

    • Le champ Numéro Elève est de type "text"
    • Les champs DC et DS sont de type "number" avec un pas de 0.25

Sachant que le clic sur le bouton "Valider" fait appel à :

            ✓ Une fonction JavaScript intitulée "verif1"
            ✓ Un fichier intitulé "ajout.php"
    b) Compléter la fonction "verif1" du fichier "controle.js" afin de s’assurer de la validité
        des champs du formulaire tout en respectant les contrôles suivants :

    Champ                                     Contrôle
Numéro Elève  Un entier > 0
Matière       La sélection d’une matière est obligatoire
Dc            Un nombre compris entre 0 et 20
DS            Un nombre compris entre 0 et 20

    c) Créer le fichier "ajout.php" permettant :
        o d'afficher le message "Elève non enregistrée" dans le cas où la valeur saisie dans
            le champ "Numéro Eléve " n’existent pas dans la table "Eleve",
        ou bien,

        o d'afficher le message "Notes déjà enregistrées" dans le cas où les valeurs des
            champs "Numéro Eléve " et "Matiere" existent dans la table "Notes",

        ou bien,

        o d’insérer les données dans la table "Notes", puis afficher le message "Notes
            enregistrée avec succès"

3) Supprimer des notes :
    a) Créer la page "supprimer.html" permettant la suppression des notes d’un élève dans
        une matière via le formulaire suivant :

Sachant que le clic sur le bouton "Supprimer" fait appel à :

✓ Une fonction JavaScript intitulée "verif2"

✓ Un fichier intitulé "supprimer.php"

b) Compléter la fonction "verif2" du fichier "controle.js" afin de s’assurer de la validité

des champs du formulaire tout en respectant les contrôles suivants :

Champ                       Contrôle

Numéro Elève Un entier > 0

Matière  La sélection d’une matière est obligatoire

c) Créer le fichier "supprimer.php" permettant :

o d'afficher le message "Elève non enregistrée" dans le cas où la valeur saisie dans
    le champ "Numéro Eléve " n’existent pas dans la table "Eleve",

ou bien,

o d'afficher le message "Aucune Notes attribuer à cet élève dans cette matière"
    dans le cas où les valeurs des champs "Numéro Eléve " et "Matiere" n’existent
    pas dans la table "Notes",

ou bien,

o de supprimer les données dans la table "Notes", puis afficher le message "Notes
    supprimer avec succès"

4) Consultation des moyennes
    Créer la page "consultation.php" permettant d’afficher les moyennes de tous les élèves
    (dans chaque matières) tout en respectant le format suivant:

NomPrénom  Libellé Matiere  Moyenne
     ……      …………….         …………..
```

## [Exercices] exercice (4)

```text
STI

Bac Sciences de l’informatique

                     Exercice
(Contrôle des champs d’un formulaire)

                  TakiAcademy

Soit le formulaire suivant :

Développer une fonction javascript nommée "verif" afin de s’assurer de la validité des
champs du formulaire tout en respectant les contrôles suivants :

Champs                         contrôle

Numéro          Une chaine de 8 caractères qui respecte le format
CIN             suivant :XXX/YYYY
                Ou X est une lettre alphabétique et Y est un chiffre

                Chaine de 8 chiffres

Nom et prénom   Chaine différente de vide formé uniquement par des lettres
Date Naissance  alphabétiques et des espaces

                Année de naissance <= Année actuelle

Solde           Un nombre > 0

Agence          Le choix d’une agence est obligatoire

Type de compte Le choix d’un type de compte est obligatoire
```

## [Exercices] exercice (5)

```text
STI

Bac Sciences de l’informatique

                     Exercice
(Contrôle des champs d’un formulaire)

                  TakiAcademy

Soit le formulaire suivant :

Développer une fonction javascript nommée "verif" afin de s’assurer de la validité des
champs du formulaire tout en respectant les contrôles suivants :

Champs                         contrôle

Numéro          Une chaine de 8 caractères qui respecte le format
CIN             suivant :XXX/YYYY
                Ou X est une lettre alphabétique et Y est un chiffre

                Chaine de 8 chiffres

Nom et prénom   Chaine différente de vide formé uniquement par des lettres
Date Naissance  alphabétiques et des espaces

                Année de naissance <= Année actuelle

Solde           Un nombre > 0

Agence          Le choix d’une agence est obligatoire

Type de compte Le choix d’un type de compte est obligatoire
```

## [Exercices] Exercice (6)

```text
STI

4 Sciences de l’informatique

                  Exercice
Création d’un site web dynamique

               TakiAcademy

Important :
• Créer, dans le répertoire du serveur web local (www ou htdocs), un dossier de

    travail en le nommant "Gestion_Notes" où seront enregistrés tous les documents
    à réaliser.

Les élèves du 4émé sciences de l’informatique propose de créer un site web dynamique pour
suivre leurs notes dans les matières suivantes : Algorithme, STI , Math , Physique
Le site web offre les services suivants :

    ✓ Enregistrer des notes d’un élève dans une matière
    ✓ Supprimer des notes d’un élève dans une matière
    ✓ Consulter les moyennes des élèves dans toutes les matières

Travail demandé
Partie A : Création d’une base de données
Soit la base de données "BD_Notes" décrite par la représentation textuelle simplifiée
suivante :

Eleve (Num, NomPrenom, DateNais, Tel, Classe)
Matiere (Code, Libellé, Coef)
Notes (Num#, Code#, DC, DS)

                        N.B. : ci-dessous la description des champs

Champ           Type                                Description

Num       Entier – auto incrémenté Numéro d’un élève

NomPrenom Chaine de 50 caractères Nom et prénom d’un élève

DateNais  Date                    Date de naissance d’un élève

Tel       Chaine de 8 caractères  Numéro de téléphone d’un élève

Classe    Chaine de 10 caractères Classe d’un élève

Code      Chaine de 6 caractères  Code d’une matière

Libellé   Chaine de 30 caractères Libellé d’une matière

Coef      Decimal (3,2)           Coefficient d’une matière

DC        Decimal (4,2)           Note devoir de contrôle

DS        Decimal (4,2)           Note devoir de synthèse

1) Créer une base de données intitulée "BD_Notes".

2) Apporter à cette base de données les modifications suivantes :

     ➢ Ajouter une contrainte de domaine au champ "DC" de la table "Notes" qui doit être
        compris entre 0 et 20.

     ➢ Ajouter une contrainte de domaine au champ "DS" de la table "Notes" qui doit être
        compris entre 0 et 20.

3) Ajouter les contraintes d’intégrité référentielle entre les différentes tables de la base de
    données.

4) Insérer dans la table "Matiere" les lignes suivantes :

        Code            Table Matiere                      Coef
        Algo                       Libellé                 3
         STI                                               3
        Math  Algorithme                                   2
         Phy  Systèmes et Technologies de l’Informatique   2
              Mathématique
              Physique

5) Exporter la base de données au format SQL

Partie B : Création des documents web
 Consignes :

     a) Toutes les fonctions JavaScript doivent être enregistrées dans le fichier
         "controle.js".

     b) Toutes les règles CSS définissant des styles de mise en forme doivent être
         enregistrées dans le fichier "mesStyles.css".

     c) Pour tous les formulaires à créer, le clic sur le bouton "Annuler" permettra
         l’initialisation de leurs champs.

1) Soit la page web « index.html » suivante :

                                                                                      Zone 1

Zone 2

                                                                                      Zone 3

Sachant que :

    • Zone1 : un élément <header> qui représente l’entête du site et contient le titre
        "Gestion des Notes" de niveau1 et aligné au centre.

    • Zone2: un élément <nav> qui représente le volet de navigation et contient les
        liens hypertextes suivants :
        ✓ Ajout des notes : servira de lien vers la page "ajout.html".
        ✓ Supprimer des notes : servira de lien vers la page "Supprimer.html"
        ✓ Consultation des Moyennes : servira de lien vers la page "consultation.php"

    • Zone3 : un élément <section> où se fait l’affichage des pages web. Elle contient
        par défaut la page "ajout.html" et servira aussi à l’affichage des autres pages du
        site.

a) Créer la page web "Index.html" en respectant la disposition décrite ci-dessus.

    b) Établir une liaison entre la page "index.html" et le fichier "mesStyles.css".
    c) Ajouter au fichier "mesStyles.css" les propriétés nécessaires afin d’appliquer à la

        page "index.html" la disposition indiquée précédemment.

2) Ajout des notes :
    a) Créer la page "ajout.html" permettant d’ajouter une note DC et une note DS a un
        élève dans une matière via le formulaire suivant :

N.B. :

    • Le champ Numéro Elève est de type "text"
    • Les champs DC et DS sont de type "number" avec un pas de 0.25

Sachant que le clic sur le bouton "Valider" fait appel à :

            ✓ Une fonction JavaScript intitulée "verif1"
            ✓ Un fichier intitulé "ajout.php"
    b) Compléter la fonction "verif1" du fichier "controle.js" afin de s’assurer de la validité
        des champs du formulaire tout en respectant les contrôles suivants :

    Champ                                     Contrôle
Numéro Elève  Un entier > 0
Matière       La sélection d’une matière est obligatoire
Dc            Un nombre compris entre 0 et 20
DS            Un nombre compris entre 0 et 20

    c) Créer le fichier "ajout.php" permettant :
        o d'afficher le message "Elève non enregistrée" dans le cas où la valeur saisie dans
            le champ "Numéro Eléve " n’existent pas dans la table "Eleve",
        ou bien,

        o d'afficher le message "Notes déjà enregistrées" dans le cas où les valeurs des
            champs "Numéro Eléve " et "Matiere" existent dans la table "Notes",

        ou bien,

        o d’insérer les données dans la table "Notes", puis afficher le message "Notes
            enregistrée avec succès"

3) Supprimer des notes :
    a) Créer la page "supprimer.html" permettant la suppression des notes d’un élève dans
        une matière via le formulaire suivant :

Sachant que le clic sur le bouton "Supprimer" fait appel à :

✓ Une fonction JavaScript intitulée "verif2"

✓ Un fichier intitulé "supprimer.php"

b) Compléter la fonction "verif2" du fichier "controle.js" afin de s’assurer de la validité

des champs du formulaire tout en respectant les contrôles suivants :

Champ                       Contrôle

Numéro Elève Un entier > 0

Matière  La sélection d’une matière est obligatoire

c) Créer le fichier "supprimer.php" permettant :

o d'afficher le message "Elève non enregistrée" dans le cas où la valeur saisie dans
    le champ "Numéro Eléve " n’existent pas dans la table "Eleve",

ou bien,

o d'afficher le message "Aucune Notes attribuer à cet élève dans cette matière"
    dans le cas où les valeurs des champs "Numéro Eléve " et "Matiere" n’existent
    pas dans la table "Notes",

ou bien,

o de supprimer les données dans la table "Notes", puis afficher le message "Notes
    supprimer avec succès"

4) Consultation des moyennes
    Créer la page "consultation.php" permettant d’afficher les moyennes de tous les élèves
    (dans chaque matières) tout en respectant le format suivant:

NomPrénom  Libellé Matiere  Moyenne
     ……      …………….         …………..
```

## [Exercices] exercice (7)

```text
STI

Bac Sciences de l’informatique

                     Exercice
(Contrôle des champs d’un formulaire)

                  TakiAcademy

Soit le formulaire suivant :

Développer une fonction javascript nommée "verif" afin de s’assurer de la validité des
champs du formulaire tout en respectant les contrôles suivants :

Champs                         contrôle

Numéro          Une chaine de 8 caractères qui respecte le format
CIN             suivant :XXX/YYYY
                Ou X est une lettre alphabétique et Y est un chiffre

                Chaine de 8 chiffres

Nom et prénom   Chaine différente de vide formé uniquement par des lettres
Date Naissance  alphabétiques et des espaces

                Année de naissance <= Année actuelle

Solde           Un nombre > 0

Agence          Le choix d’une agence est obligatoire

Type de compte Le choix d’un type de compte est obligatoire
```

## [Exercices] Exercice (8)

```text
STI

4 Sciences de l’informatique

                  Exercice
Création d’un site web dynamique

               TakiAcademy

Important :
• Créer, dans le répertoire du serveur web local (www ou htdocs), un dossier de

    travail en le nommant "Gestion_Notes" où seront enregistrés tous les documents
    à réaliser.

Les élèves du 4émé sciences de l’informatique propose de créer un site web dynamique pour
suivre leurs notes dans les matières suivantes : Algorithme, STI , Math , Physique
Le site web offre les services suivants :

    ✓ Enregistrer des notes d’un élève dans une matière
    ✓ Supprimer des notes d’un élève dans une matière
    ✓ Consulter les moyennes des élèves dans toutes les matières

Travail demandé
Partie A : Création d’une base de données
Soit la base de données "BD_Notes" décrite par la représentation textuelle simplifiée
suivante :

Eleve (Num, NomPrenom, DateNais, Tel, Classe)
Matiere (Code, Libellé, Coef)
Notes (Num#, Code#, DC, DS)

                        N.B. : ci-dessous la description des champs

Champ           Type                                Description

Num       Entier – auto incrémenté Numéro d’un élève

NomPrenom Chaine de 50 caractères Nom et prénom d’un élève

DateNais  Date                    Date de naissance d’un élève

Tel       Chaine de 8 caractères  Numéro de téléphone d’un élève

Classe    Chaine de 10 caractères Classe d’un élève

Code      Chaine de 6 caractères  Code d’une matière

Libellé   Chaine de 30 caractères Libellé d’une matière

Coef      Decimal (3,2)           Coefficient d’une matière

DC        Decimal (4,2)           Note devoir de contrôle

DS        Decimal (4,2)           Note devoir de synthèse

1) Créer une base de données intitulée "BD_Notes".

2) Apporter à cette base de données les modifications suivantes :

     ➢ Ajouter une contrainte de domaine au champ "DC" de la table "Notes" qui doit être
        compris entre 0 et 20.

     ➢ Ajouter une contrainte de domaine au champ "DS" de la table "Notes" qui doit être
        compris entre 0 et 20.

3) Ajouter les contraintes d’intégrité référentielle entre les différentes tables de la base de
    données.

4) Insérer dans la table "Matiere" les lignes suivantes :

        Code            Table Matiere                      Coef
        Algo                       Libellé                 3
         STI                                               3
        Math  Algorithme                                   2
         Phy  Systèmes et Technologies de l’Informatique   2
              Mathématique
              Physique

5) Exporter la base de données au format SQL

Partie B : Création des documents web
 Consignes :

     a) Toutes les fonctions JavaScript doivent être enregistrées dans le fichier
         "controle.js".

     b) Toutes les règles CSS définissant des styles de mise en forme doivent être
         enregistrées dans le fichier "mesStyles.css".

     c) Pour tous les formulaires à créer, le clic sur le bouton "Annuler" permettra
         l’initialisation de leurs champs.

1) Soit la page web « index.html » suivante :

                                                                                      Zone 1

Zone 2

                                                                                      Zone 3

Sachant que :

    • Zone1 : un élément <header> qui représente l’entête du site et contient le titre
        "Gestion des Notes" de niveau1 et aligné au centre.

    • Zone2: un élément <nav> qui représente le volet de navigation et contient les
        liens hypertextes suivants :
        ✓ Ajout des notes : servira de lien vers la page "ajout.html".
        ✓ Supprimer des notes : servira de lien vers la page "Supprimer.html"
        ✓ Consultation des Moyennes : servira de lien vers la page "consultation.php"

    • Zone3 : un élément <section> où se fait l’affichage des pages web. Elle contient
        par défaut la page "ajout.html" et servira aussi à l’affichage des autres pages du
        site.

a) Créer la page web "Index.html" en respectant la disposition décrite ci-dessus.

    b) Établir une liaison entre la page "index.html" et le fichier "mesStyles.css".
    c) Ajouter au fichier "mesStyles.css" les propriétés nécessaires afin d’appliquer à la

        page "index.html" la disposition indiquée précédemment.

2) Ajout des notes :
    a) Créer la page "ajout.html" permettant d’ajouter une note DC et une note DS a un
        élève dans une matière via le formulaire suivant :

N.B. :

    • Le champ Numéro Elève est de type "text"
    • Les champs DC et DS sont de type "number" avec un pas de 0.25

Sachant que le clic sur le bouton "Valider" fait appel à :

            ✓ Une fonction JavaScript intitulée "verif1"
            ✓ Un fichier intitulé "ajout.php"
    b) Compléter la fonction "verif1" du fichier "controle.js" afin de s’assurer de la validité
        des champs du formulaire tout en respectant les contrôles suivants :

    Champ                                     Contrôle
Numéro Elève  Un entier > 0
Matière       La sélection d’une matière est obligatoire
Dc            Un nombre compris entre 0 et 20
DS            Un nombre compris entre 0 et 20

    c) Créer le fichier "ajout.php" permettant :
        o d'afficher le message "Elève non enregistrée" dans le cas où la valeur saisie dans
            le champ "Numéro Eléve " n’existent pas dans la table "Eleve",
        ou bien,

        o d'afficher le message "Notes déjà enregistrées" dans le cas où les valeurs des
            champs "Numéro Eléve " et "Matiere" existent dans la table "Notes",

        ou bien,

        o d’insérer les données dans la table "Notes", puis afficher le message "Notes
            enregistrée avec succès"

3) Supprimer des notes :
    a) Créer la page "supprimer.html" permettant la suppression des notes d’un élève dans
        une matière via le formulaire suivant :

Sachant que le clic sur le bouton "Supprimer" fait appel à :

✓ Une fonction JavaScript intitulée "verif2"

✓ Un fichier intitulé "supprimer.php"

b) Compléter la fonction "verif2" du fichier "controle.js" afin de s’assurer de la validité

des champs du formulaire tout en respectant les contrôles suivants :

Champ                       Contrôle

Numéro Elève Un entier > 0

Matière  La sélection d’une matière est obligatoire

c) Créer le fichier "supprimer.php" permettant :

o d'afficher le message "Elève non enregistrée" dans le cas où la valeur saisie dans
    le champ "Numéro Eléve " n’existent pas dans la table "Eleve",

ou bien,

o d'afficher le message "Aucune Notes attribuer à cet élève dans cette matière"
    dans le cas où les valeurs des champs "Numéro Eléve " et "Matiere" n’existent
    pas dans la table "Notes",

ou bien,

o de supprimer les données dans la table "Notes", puis afficher le message "Notes
    supprimer avec succès"

4) Consultation des moyennes
    Créer la page "consultation.php" permettant d’afficher les moyennes de tous les élèves
    (dans chaque matières) tout en respectant le format suivant:

NomPrénom  Libellé Matiere  Moyenne
     ……      …………….         …………..
```

## [Exercices] exercice (9)

```text
STI

Bac Sciences de l’informatique

                     Exercice
(Contrôle des champs d’un formulaire)

                  TakiAcademy

Soit le formulaire suivant :

Développer une fonction javascript nommée "verif" afin de s’assurer de la validité des
champs du formulaire tout en respectant les contrôles suivants :

Champs                         contrôle

Numéro          Une chaine de 8 caractères qui respecte le format
CIN             suivant :XXX/YYYY
                Ou X est une lettre alphabétique et Y est un chiffre

                Chaine de 8 chiffres

Nom et prénom   Chaine différente de vide formé uniquement par des lettres
Date Naissance  alphabétiques et des espaces

                Année de naissance <= Année actuelle

Solde           Un nombre > 0

Agence          Le choix d’une agence est obligatoire

Type de compte Le choix d’un type de compte est obligatoire
```

## [Exercices] exercice

```text
STI

Bac Sciences de l’informatique

                     Exercice
(Contrôle des champs d’un formulaire)

                  TakiAcademy

Soit le formulaire suivant :

Développer une fonction javascript nommée "verif" afin de s’assurer de la validité des
champs du formulaire tout en respectant les contrôles suivants :

Champs                         contrôle

Numéro          Une chaine de 8 caractères qui respecte le format
CIN             suivant :XXX/YYYY
                Ou X est une lettre alphabétique et Y est un chiffre

                Chaine de 8 chiffres

Nom et prénom   Chaine différente de vide formé uniquement par des lettres
Date Naissance  alphabétiques et des espaces

                Année de naissance <= Année actuelle

Solde           Un nombre > 0

Agence          Le choix d’une agence est obligatoire

Type de compte Le choix d’un type de compte est obligatoire
```

## [Exercices] P1HTML

```text
STI

4 Sciences de l’informatique

                      STI
 Exercice (HTML , CSS, JS, PHP)

               TakiAcademy

Partie HTML

     Ecrire le code HTML d’une page web contenant un formulaire d'inscription . Ce
     formulaire comprendra :

             ➢ Un champ texte pour le nom (obligatoire).
             ➢ Un champ email pour l'adresse e-mail (obligatoire).
             ➢ Un champ mot de passe pour l'inscription sécurisée (obligatoire).
             ➢ Une liste déroulante permettant de sélectionner le genre.
             ➢ Une case à cocher pour s'abonner à une newsletter.
             ➢ Un bouton de soumission permettant d'envoyer le formulaire.
```

## [Exercices] P2CSS

```text
STI

4 Sciences de l’informatique

                      STI
 Exercice (HTML , CSS, JS, PHP)

               TakiAcademy

Partie CSS

                                                 /* Style des labels */
      label {

         display: block; /* Affiche le label comme un bloc pour qu'il occupe toute la largeur
                               disponible */

         margin-bottom: 10px; /* Ajoute un espace sous chaque label */
         font-weight: bold; /* Rend le texte du label en gras */
      }

                                              /* Style du formulaire */
      form {

         background-color: ghostwhite; /* Définit un fond gris clair pour le formulaire */
         width: 400px; /* Fixe une largeur de 400 pixels pour le formulaire */
         margin: auto; /* Centre le formulaire horizontalement */
      }

                              /* Style des champs de saisie avec la classe .c1 */
      .c1 {

         width: 98%; /* Définit la largeur à 98% de l'élément parent */
         height: 35px; /* Fixe une hauteur de 35 pixels */
         margin-bottom: 15px; /* Ajoute un espace sous chaque champ */
         border: 1px solid #ccc; /* Ajoute une bordure gris clair */
         border-radius: 5px; /* Arrondit les coins du champ */
      }

                                 /* Style du bouton de soumission */
input[type='submit'] {

   width: 98%; /* Définit la largeur à 98% du parent */
   height: 35px; /* Fixe une hauteur de 35 pixels */
   background-color: #45a049; /* Définit un fond vert */
   color: white; /* Change la couleur du texte en blanc */
   font-size: 16px; /* Augmente la taille du texte */
   border-radius: 5px; /* Arrondit les coins du bouton */
}

                          /* Effet au survol du bouton de soumission */
input[type='submit']:hover {

   background-color: darkred; /* Change la couleur de fond en rouge foncé au survol */
transition: background-color 2s; /* Ajoute une transition de 2 secondes pour le changement

                                         de couleur */
}

                           /* Style général du texte sur toute la page */
body {

   font-family: Arial, Helvetica, sans-serif; /* Police des caractères l */
}
```

## [Exercices] P3JS

```text
STI

4 Sciences de l’informatique

                      STI
 Exercice (HTML , CSS, JS, PHP)

               TakiAcademy

Partie JS

Le clic sur le bouton "réserver" fait appel à une fonction JavaScript "verif()"
permettant de vérifier la validité des éléments du formulaire en respectant les
contrôles ci-dessous

           Elément  Contrôle

Nom                 Chaine formée uniquement par des lettres alphabétiques
Mot de passe        et de longueur compris entre 3 et 20
Genre
                    Longueur > 5 et doit contenir au moins une lettre
                    majuscule

                    Sélection d’un genre Obligatoire

function verif()
{
let ch1=document.getElementById("name").value ;
if( ch1.length<3 || ch1.length>20 || alpha(ch1)==false)
{

      alert("Nom invalide") ;
      return false ;
}
let mp=document.getElementById("mp").value ;
if(mp.length <= 5 || nbMajus(mp)==0 )
{
      alert("Mot de passe invalide");
      return false ;
}

let choix=document.getElementById("genre").selectedIndex;
if(choix==0)
{

      alert(" Genre est obligatoire");
      return false ;
}

}

function alpha(ch)                && ch[i]<="Z")
{

 let i=0 ;
 ch=ch.toUpperCase() ;
 while(i<ch.length && ch[i]>="A"

      i++ ;
 if(i==ch.length)

      return true;
else

      return false ;

}

function nbMajus(ch)
{

   let nb=0;
   for(let i=0;i<ch.length;i++)

      if(ch[i]>="A" && ch[i]<="Z")
             nb++ ;

 return (nb);
}
```

## [Exercices] P4PHP

```text
STI

4 Sciences de l’informatique

                      STI
 Exercice (HTML , CSS, JS, PHP)

               TakiAcademy

Partie PHP

Soit la représentation textuelle de la table compte :

compte (email, nom, password, genre , lettre)

     Champ                    Type                                  Description
email       Chaine de 100 caractères                   Adresse email de l’utilisateur
nom         Chaine de 50 caractères                    Nom de l’utilisateur
password    Chaine de 50 caractères                    Mot de passe de l’utilisateur
genre       Chaine de 10 caractères                    Genre de l’utilisateur
lettre      Chaine de 3 caractères

<?php
$email=$_POST['email'];
$nom=$_POST['name'];
$mp=$_POST['mp'];
$genre=$_POST['genre'];

if(isset($_POST['lettre']))
      $lettre="OUI";

else
      $lettre="Non" ;

$con=mysqli_connect("localhost","root","","BDcomptes") ;

$req1="select * from compte where email='$email' ;" ;
$res=mysqli_query($con,$req1) ;
if(mysqli_num_row($res)>0)

      die("Erreur: Compte existant") ;

$req2="insert into compte values
('$email','$nom','$mp','$genre','$lettre' ;" ;
mysqli_query($con,$req2) ;
if(mysqli_affected_rows($con)>0)

 echo("Ajout d'un nouveau compte avec succès") ;

mysqli_close($con) ;

?>
```

## [Magazines] Centre de formation

```text
STI

  4 Sciences de L’informatique

Série : Création d’un site web
                (Formation STI )
                  TakiAcademy

Consignes :

✓ Télécharger, puis décompresser les ressources nécessaires pour ce TP depuis le lien
   suivant :
   https://drive.google.com/drive/folders/1o27GfM30dkWrObH93DVOTllvphK5Rzoh?usp=shar
   ing

                                                                    ✓

Exercice 1   20 min

Un centre de formation veut créer un site web , Pour ce faire, on vous demande de :
    1. créer la page index du site Web en respectant la disposition suivante :

                                                                                     Zone 1

Zone 2

Zone 3                                                                              Zone 4

Zone 5

Sachant que :
 ➢ Zone 1 : représente l’entête de la page et qui contient le formulaire suivant :

    • Créer nouveau compte : lien hypertexte vers la page inscription.html (l’affichage de la
                                 page destination sera dans une nouvelle onglet )

➢ Zone 2 : représente le contenu principal de la page elle contient la zone 3 et la zone 4

➢ Zone3 : représente le menu de navigation contenant les liens hypertexte suivants :
          • Accueil : servira de lien vers la page "accueil.html"
          • STI: Pointant vers "sti.html"

➢ Zone 4 : Une section qui contient une iframe où se fait l’affichage des pages web. Elle
     contient par défaut la page "accueil.html"

➢ Zone 5 : représente le pied de la page elle contient :
          • Titre niveau 3 "2024/2025-TakiAcademy-Tous droits réservés"
          • Image "taki.png"

Exercice 2 30 min

2

 ➢ Attacher une feuille de style nommée "style1.css» à la page "index.html".

➢ Ajouter les règles de mise en forme suivantes :

        Élément                                         Mise en forme

Body                     Largeur : 1000 pixels, centré

Zone 1                   Hauteur : 170 pixels
                         Image d'arrière-plan : logo.jpg, sans répétition , largeur :70% et
                         hauteur :100%
                         Bordure d’épaisseur 2px de type « outset »

Formulaire dans la       Largeur : 300px , couleur d’arrière-plan :silver, marges externe de 10px
zone 1

Champs de saisie dans Largeur : 90%, bordure arrondie de 5px, marge externe haut de 10px
le formulaire

Les boutons dans le      Largeur :70px, couleur d’arrière-plan : marron, texte de couleur
formulaire               « oldlace », marge externe haut de 10px

Lien hypertexte dans le  Pas de soulignement, texte : verdana, italique, centré
formulaire

Zone 2                   Hauteur : 600px , Couleur d’arrière-plan :silver, Marges externe haut et
                         bas de 10px

Zone 3                   Largeur :30%, hauteur 600px, Bordure d’épaisseur 2px de type
                         « outset » , Couleur d’arrière-plan :bleu

Liste dans la zone 3     Sans puces

Éléments de la liste     Largeur : 120px, hauteur : 25px, Couleur d’arrière-plan :marron, marge
                         externe haut de 10px, texte centré

Les liens Hypertexte     Aucun trait, couleur « oldlace »
dans la zone 3

Zone 4                   Largeur :67%, hauteur :500px, Bordure d’épaisseur 2px de type
                         « outset » , couleur d’arrière-plan : blanc

Iframe                   Sans bordure , hauteur et largeur 100%

Zone 5                   Hauteur : 70px, , Bordure d’épaisseur 2px de type « outset »

Image dans la zone 5 Hauteur et largeur :70px

Ajouter les propriétés CSS pour avoir la même disposition indiquée dans la figure ci-
                                                   dessous

Page Index.html

  Exercice 3 20 min
  2

Dans le fichier « style2.css » Ajouter une transition sur l’élément div dans la page
« chatgement.html » : translation horizontale de 350 px plus une rotation de 360 degrés ,
durée de l’animation 2 secondes

  Exercice 4 30 min

Créer la page inscription qui contient le formulaire suivant :

➢ La liste déroulante contient les options suivantes :
  • Choisir votre classe
  • 3 Année
  • 4 Année

• Attacher une feuille de style nommée "style4.css» à la page "ticket.html".

• Ajouter les règles de mise en forme suivantes :

       Élément                                     Mise en forme

formulaire      Largeur : 900 pixels, couleur d’arrière-plan :azur , centré

label           Largeur :230px, police : "Lucida Sans ", marge externe haut de 20px

Les boutons     largeur fixe de 100px, marge externe haut de 20px,centré

Ajouter les propriétés CSS pour avoir la même disposition indiquée dans la figure ci-dessus

  Exercice 5 30 min

Le clic sur le bouton "Confirmer" fait appel à Une fonction JavaScript intitulée "Verif".
Développer la fonction "Verif" qui permet de vérifier la validité des champs du formulaire en
respectant les contrôles ci-dessous :

  • Téléphone : chaine formé par 8 chiffres
  • Email : chaine de caractères respectant le format suivant : Nom_Utlisateur@Domaine.suffixe

       Où :
           ✓ Nom_utilisateur et Domaine sont des chaines non vide
           ✓ Suffixe : chaine de longueur égale a 2 ou 3

  • Le nom et prénom est chaine de longueur compris entre 3 et 20 et formée uniquement
       par des lettres alphabétiques et des espaces

  • L’ année de naissance doit être supérieur à 2000 .

  • Choix d’un niveau est obligatoire

  • Choix d’un genre est obligatoire

  • Le mot de passe de longueur >=6 et doit contenir au moins une lettre majuscule

  • Les chaines dans les champs mot de passe et confirmer mot de passe doivent être
       identiques
```

## [Magazines] DATE ET CAPTCHA

```text
Informatique

Systèmes & Technologies de l'Informatique

Classe : 4ème Sciences de l'Informatique

                    JavaScript
                Dates-Captcha

             TakiAcademy

   Exercice 1 30 min 10 pts

                                                          La zone captcha est utilisée pour sécuriser
le site web contre les robots. Elle sera emplie par l'appel de la fonction captcha
automatiquement dès le chargement de la page web ou sera actualiser lorsque la zone
captcha obtient le curseur. Le clique sur le bouton tester vérifie l'utilisateur en faisant appel
à la fonction verif()

Exemple :

Développer une fonction captcha permettant de générer une chaine de dix lettres
aléatoires majuscules.
NB : les codes ascii de "A" est 65 et "Z"=90;
Une fonction verif permettant de vérifier si la valeur saisie dans la zone de texte Réponse
est égale au nombre des voyelles qui figurent dans la zone Captcha, on affiche soit le
message "Bienvenue" en cas de réponse correcte, soit le message "Désolé vous êtes un
robot" dans le cas contraire.

   Exercice 2 30 min 10 pts

Un message de félicitions est affiché dans une boite de dialogue comme le montre la
figure qui suit si le jour et le mois de la date de naissance correspond au jour et au mois de
la date du système.
Le message sera affiché dès que le champ date de naissance perd le focus.

Exemple :

   1. Ecrire LE CODE HTML ainsi que l’événement correspondant qui permet d’appeler
       la fonction anniv()

   2. Développer la fonction anniv()
```

## [Magazines] dev synth n°1 T1 2025 4si Corr

```text
Informatique

               4ème SI (STI)

Série : Devoir de Synthèse N°1
          HTML – CSS – JAVASCRIPT

               Correction

                  TakiAcademy

Exercice 1      10 min 3pts

Pour chacune des questions suivantes, Mettez une croix (X) dans la case correspondante à la

proposition correcte. Toute réponse comportant plus qu’une croix est considéré erronée.

Quel attribut permet d’ouvrir un lien dans un nouvel onglet ?

   open="_blank"

   new="_blank "

X  target="_blank"

Quelle balise crée la plus grande taille de titre ?

X  <h1>

   <h6>

   <title>

Que fait position: absolute; ?

X  Fixe l’élément par rapport à la fenêtre

   Le positionne par rapport à son parent positionné

   Le centre automatiquement

Que retourne Math.round(4.9) ?

   4

X  5

   NaN

Que fait "Hello".toUpperCase ?

   HELLO

   hello

X  Erreur

Que fait parseInt("10px") ?

   Retourne NaN

X  Retourne 10

   Retourne "10"

Exercice 2                20 min 6pts

Compléter le tableau suivant par le terme convenable à chaque description :

Evènement qui se déclenche lorsque la page  O N                    L        O         A     D

est complètement chargée

Balise HTML qui définit le pied d’un tableau < T F O                           O         T >

Balise HTML qui définit une légende pour    < L                    E G E N D>
l’élément <fieldset>

Attribut global qui renseigne la visibilité d’un                   D        D         E     N
                                                           H I

élément

En CSS, elle cible un lien activé a : …………  A                   C     T     I         V     E

En CSS, elle définit le niveau de           O                   P A      C        I      T  Y
transparence.

Exercice 3                10 min 3pts

Pour chacune des situations suivantes répondre par V si la déclaration répond à la situation
donnée, et F dans le cas contraire.
Important : Toute case vide ou comportant une réponse autre que V ou F est considérée
erronée.

Quel sera le résultat des exécutions suivantes en javascript :

function test1() {                             F                      5
                                                                      10
var x = 5                                                             N’affiche rien

if(x>0) {

         var x = 10                            V

}

alert(x)

}                                              F

test1()

function test2() {             F  Affiche 3 puis 5
     let y = 3
     if (y>0) {                V  Affiche 5 puis 3
           let y = 5
           alert(y)            F  N’affiche rien
     }
     alert(y)                  F  5 puis 10
     }
                               V  5 puis rien
test2()
                               F  N’affiche rien
function test3() {
     const x = 5               F  0 1 2 3 4
     alert(x)
     x = 10
     alert(x)
     }

test3()

for (const i = 0; i < 5; i++)
 document.write(i+ " ")

                               F  0 0 0 0 0

                               V  0

Exercice 4                20 min 4pts

On donne le programme javascript suivant qui permet de calculer la somme des chiffres
cubiques d’un nombre formé de 3 chiffres.
Exemple : n=123 Le programme affiche 13+23+33 = 36
Trouver les 8 erreurs dans ce programme (une seule erreur dans une ligne).

                      JS               N° Ligne      Correction
                                           1           lecture()
1) function Lecture() {                    3           Number
                                           4
2)   do{                                   6     (n<100 && n>999)
                                           8           function
3)        n=number(prompt("donner          12
                                           13        Math.trunc
          n"))                                   // prog p ou bien
                                           15
4)   }while(n<100 && n>999)                          /* prog p */
                                                     n=lecture()
5)   return n }
                                                 document.write(s)
6) Function cubique(x) {

7)   c=Math.trunc(x/100)

8)   d=Math.Trunc(x % 100 /10)

9)   u= x % 10

10)  s=c*c*c + d*d*d+ u*u*u

11)  return s }

12) < !-- prog p -->

13) N = lecture()
14) s = cubique(n)

15) document.alert(s)

Exercice 5  60 min 24pts

On donne le formulaire ci-contre :
Compléter le code HTML ci-dessous pour créer ce
formulaire
<h1>Formulaire d'inscription</h1>

  <form action="p2.html" method="post"
onsubmit="return controle()">

     <label for="nom">Nom complet :</label>
     <input type="text" id="nom" name="nom" required>
     <br><br>
     <label for="mdp">Mot de passe :</label>
     <input type="password" id="mdp" name="mdp">
     <br><br>
     <label for="email">Adresse e-mail :</label>
     <input type="email" id="email" name="email">
     <br><br>
     <label for="age">Âge :</label>
     <input type="number" id="age" name="age" min ="1"

       min="1" max="120">
     <br><br>
     <label for="dateNaissance">Date de naissance :</label>
     <input type="date" id="dt" name="dt">
     <br><br>
     <label for="couleur">Couleur préférée :</label>
     <input type="color" id="cou" name="cou">
     <br><br>
     <span>Sexe :</span>
     <input type="radio" id="h" name="sexe" value="H">
     <label for="homme">Homme</label>

  <input type="radio" id="f" name="sexe" value="F">
  <label for="femme">Femme</label>
  <br><br>
  <span>Centres d'intérêt :</span><br>
  <input type="checkbox" id="sport" name="sport" value="sport"> <label
  for="sport">Sport</label>
  <input type="checkbox" id="musique" name="sport" value="musique">
  <label for="musique">Musique</label>
  <input type="checkbox" id="informatique" name="sport" value="informatique">
  <label for="informatique">Informatique</label>
  <br><br>
  <label for="pays">Pays :</label>
  <select id="pays" name="pays">

     <option value="">-- Sélectionnez un pays --</option>
     <option value="tn">Tunisie</option>
     <option value="fr">France</option>
     <option value="dz">Algérie</option>
     <option value="ma">Maroc</option>
  </select >
  <br><br>
  <label for="message">Message :</label><br>
  <textarea id="message" name="message" rows="4" cols="40" placeholder="Votre
    message..." value=""></textarea>
  <br><br>
  <input type="submit" value="Envoyer le formulaire">
  <input type="reset" value="Réinitialiser">
</form>

Questions :
    a) Remplir les pointillés par les mots convenables : (3pts)

1) Si tous les champs sont corrects la page "p2.html" s’ouvre.
       Le clique sur le bouton "Envoyer le formulaire" permet d’appeler la fonction
       "controle".

2) Le champ "nom" est obligatoire.
3) Le champ "Age" est compris entre 1et 120.
4) Liste déroulante qui permet de sélectionner le pays.
5) Afficher le message "Votre message..." dans l’espace de texte.
6) Bouton envoyé et bouton annulé.

    b) Ecrire le code Javascript qui permet de vérifier la validité des champs du formulaire
         précédent : (18pts)

    • Nom complet : non vide qui contient des espaces à l’intérieur de la chaine ni au
        début ni à la fin et qui ne doivent pas être successives.

    • Mot de passe : Commence par un caractère alphabétique suivi par un tiret "-", se
        termine par 3 chiffres entre 100 et 999 et de longueur 5.

    • Adresse email : non vide et se termine par ".com".
    • Age : non vide, entre 1 et 120.
    • Date de naissance : non vide et l’année doit être entre 1990 et 2015.
    • Couleur : ne doit pas être de couleur noir "#000000" ni blanche "#FFFFFF".
    • Sexe : il doit choisir une option.
    • Centre d’intérêt : doivent être cochés (les 3 options).
    • Pays : il doit sélectionner un pays
    • Message : non vide et contient au minimum 20 caractères.

function controle() {
     nc=document.getElementById("nom").value
     if(nc = = "" || nc.indexOf(" ")= = -1 || nc[0] = = " " || nc[nc.length-1] = = " " ||
     nc.indexOf(" ") ! = -1)
       {
         alert("Nom complet incorrect")
         return false }
     mp=document.getElementById("mdp").value
     if(mp=="" || mp[0].toUpperCase() < "A" || mp[0].toUpperCase() > "Z" || mp[1] !="-" ||
     mp.substring(2,5) < 100 ||
     mp.substring(2,5) > 999 || mp.length !=5)
     {
         alert("Mot de passe incorrect")
         return false }
     mail=document.getElementById("email").value
     if(mail="" || mail.substring(mail.length-4, mail.length).toUpperCase() != ".COM" )
     {
         alert("Email incorrect")
         return false }
     age= document.getElementById("age").value
     if(age=="" || age<1 || age>120)
     {
         alert("Age incorrect")
        return false
     }
     dt= document.getElementById("dt").value
     a = dt.substring(0,4) // Déterminer l’année
     if(dt=="" || a<"1990" || a>"2015")
     {
         alert("Date de naissance incorrect")
        return false
     }

  cou= document.getElementById("cou").value
  if(cou=="#ffffff" || cou=="#000000")
  {

     alert("Couleur incorrect")
     return false
  }
  // test homme ou femme
if(document.getElementById("h").checked==false &&

          document.getElementById("f").checked==false)
  {

     alert("choisir votre sexe")
     return false
  }
  // test centres d’intérêt
  if(document.getElementById("sport").checked==false ||
  document.getElementById("musique").checked== false ||
  document.getElementById("informatique").checked==false)
  {
     alert("Cochés tous les options d'intérêt")
     return false
  }
  // test pays
  if(document.getElementById("pays").selectedIndex==0)
  {
     alert("Choisir votre pays")
     return false
  }
  msg= document.getElementById("message").value
  if(msg=="" || msg.length<20)
  {
     alert("Message incorrect")
     return false
   }}

c) Ecrire une seule fonction qui permet de rendre le champ "Nom complet" et "Mot
    de passe" de couleur d’arrière-plan "jaune" en mettant le curseur dans ces deux
    champs : (3pts)
     1. Comment appeler la fonction "jaune" dans les deux balises ?
         onfocus = "jaune(‘nom’)" ou bien onfocus = "jaune(‘mdp’)"
     2. Ecrire la fonction

function jaune(ch) {
document.getElementById(ch).style.background="yellow"
}
```

## [Magazines] dev synth n°1 T1 2025 4si Enoncé

```text
Informatique

               4ème SI (STI)

Série : Devoir de Synthèse N°1
          HTML – CSS – JAVASCRIPT

                  Enoncé

                  TakiAcademy

Exercice 1  10 min 3pts

Pour chacune des questions suivantes, Mettez une croix (X) dans la case correspondante à la
proposition correcte. Toute réponse comportant plus qu’une croix est considéré erronée.
 Quel attribut permet d’ouvrir un lien dans un nouvel onglet ?

            open="_blank"
            new="_blank "
            target="_blank"
 Quelle balise crée la plus grande taille de titre ?
            <h1>
            <h6>
            <title>
 Que fait position: absolute; ?
            Fixe l’élément par rapport à la fenêtre
            Le positionne par rapport à son parent positionné
            Le centre automatiquement
 Que retourne Math.round(4.9) ?
            4
            5
            NaN
 Que fait "Hello".toUpperCase ?
            HELLO
            hello
            Erreur
 Que fait parseInt("10px") ?
            Retourne NaN
            Retourne 10
            Retourne "10"

Exercice 2                20 min 6pts

Compléter le tableau suivant par le terme convenable à chaque description :

Evènement qui se déclenche lorsque la page  … …                    …     …         …  …

est complètement chargée

Balise HTML qui définit le pied d’un tableau < … … …                     …            … >

Balise HTML qui définit une légende pour    < …                    … …… … …>
l’élément <fieldset>

Attribut global qui renseigne la visibilité d’un                   …     …         …  …
                                                           … …

élément

En CSS, elle cible un lien activé a : …………  …                   …     …  …         …  …

En CSS, elle définit le niveau de           … …………… …
transparence.

Exercice 3                10 min 3pts

Pour chacune des situations suivantes répondre par V si la déclaration répond à la situation
donnée, et F dans le cas contraire.
Important : Toute case vide ou comportant une réponse autre que V ou F est considérée
erronée.

Quel sera le résultat des exécutions suivantes en javascript :

function test1() {                             …                   5
                                                                   10
var x = 5                                                          N’affiche rien

if(x>0) {

         var x = 10                            …

}

alert(x)

}                                              …

test1()

function test2() {             …  Affiche 3 puis 5
     let y = 3
     if (y>0) {                …  Affiche 5 puis 3
           let y = 5
           alert(y)            …  N’affiche rien
     }
     alert(y)                  …  5 puis 10
     }
                               …  5 puis rien
test2()
                               …  N’affiche rien
function test3() {
     const x = 5               …  0 1 2 3 4
     alert(x)
     x = 10
     alert(x)
     }

test3()

for (const i = 0; i < 5; i++)
 document.write(i+ " ")

                               …  0 0 0 0 0

                               …  0

Exercice 4                20 min 4pts

On donne le programme javascript suivant qui permet de calculer la somme des chiffres
cubiques d’un nombre formé de 3 chiffres.
Exemple : n=123 Le programme affiche 13+23+33 = 36
Trouver les 8 erreurs dans ce programme (une seule erreur dans une ligne).

                      JS               N° Ligne  Correction

1) function Lecture() {                …         …………………………………………

2)   do{

3)        n=number(prompt("donner      …         …………………………………………

          n"))

4)   }while(n<100 && n>999)            …         …………………………………………

5)   return n }                        …         …………………………………………

6) Function cubique(x) {

7)   c=Math.trunc(x/100)               …         …………………………………………

8)   d=Math.Trunc(x % 100 /10)

9)   u= x % 10                         …         …………………………………………

10)  s=c*c*c + d*d*d+ u*u*u

11)  return s }                        …         …………………………………………

12) < !-- prog p -->

13) N = lecture()                      …         …………………………………………
14) s = cubique(n)

15) document.alert(s)

Exercice 5  60 min 24pts

On donne le formulaire ci-contre :
Compléter le code HTML ci-dessous pour créer ce
formulaire
<h1>Formulaire d'inscription</h1>

  <form action="………………" method="post"
…………………………………………………….>

     <label for="nom">Nom complet :</label>
     <input type="text" id="nom" name="nom"
…………………>
     <br><br>
     <label for="mdp">Mot de passe :</label>
     <input type="password" id="mdp" name="mdp">
     <br><br>
     <label for="email">Adresse e-mail :</label>
     <input type="email" id="email" name="email">
     <br><br>
     <label for="age">Âge :</label>
     <input type="number" id="age" name="age"

       ……………="1" ……………………="120">
     <br><br>
     <label for="dateNaissance">Date de naissance :</label>
     <input type="date" id="dt" name="dt">
     <br><br>
     <label for="couleur">Couleur préférée :</label>
     <input type="color" id="cou" name="cou">
     <br><br>
     <span>Sexe :</span>
     <input type="radio" id="h" name="sexe" value="H">
     <label for="homme">Homme</label>

  <input type="radio" id="f" name="sexe" value="F">
  <label for="femme">Femme</label>
  <br><br>
  <span>Centres d'intérêt :</span><br>
  <input type="checkbox" id="sport" name="sport" value="sport"> <label
  for="sport">Sport</label>
  <input type="checkbox" id="musique" name="sport" value="musique">
  <label for="musique">Musique</label>
  <input type="checkbox" id="informatique" name="sport" value="informatique">
  <label for="informatique">Informatique</label>
  <br><br>
  <label for="pays">Pays :</label>
  <………………………… id="pays" name="pays">

     <option value="">-- Sélectionnez un pays --</option>
     <option value="tn">Tunisie</option>
     <option value="fr">France</option>
     <option value="dz">Algérie</option>
     <option value="ma">Maroc</option>
  </…………………………….>
  <br><br>
  <label for="message">Message :</label><br>
  <textarea id="message" name="message" rows="4" cols="40"
    ……………………………...="Votre message..." value=""></textarea>
  <br><br>
  <input type="……………………" value="Envoyer le formulaire">
  <input type="……………………" value="Réinitialiser">
</form>

Questions :
    a) Remplir les pointillés par les mots convenables : (3pts)

1) Si tous les champs sont corrects la page "p2.html" s’ouvre.
       Le clique sur le bouton "Envoyer le formulaire" permet d’appeler la fonction
       "controle".

2) Le champ "nom" est obligatoire.
3) Le champ "Age" est compris entre 1et 120.
4) Liste déroulante qui permet de sélectionner le pays.
5) Afficher le message "Votre message..." dans l’espace de texte.
6) Bouton envoyé et bouton annulé.

    b) Ecrire le code Javascript qui permet de vérifier la validité des champs du formulaire
         précédent : (18pts)

    • Nom complet : non vide qui contient des espaces à l’intérieur de la chaine ni au
        début ni à la fin et qui ne doivent pas être successives.

    • Mot de passe : Commence par un caractère alphabétique suivi par un tiret "-", se
        termine par 3 chiffres entre 100 et 999 et de longueur 5.

    • Adresse email : non vide et se termine par ".com".
    • Age : non vide, entre 1 et 120.
    • Date de naissance : non vide et l’année doit être entre 1990 et 2015.
    • Couleur : ne doit pas être de couleur noir "#000000" ni blanche "#FFFFFF".
    • Sexe : il doit choisir une option.
    • Centre d’intérêt : doivent être cochés (les 3 options).
    • Pays : il doit sélectionner un pays
    • Message : non vide et contient au minimum 20 caractères.

function …………………………………………………… {
     nc=……………………………………………………………………………………………………….
     if(…………………………………………………………………………………………………………
     ……………………………………………………………………………………………………………
     ……………………………………………………………………………………………………………)
     {
         …………………………………………………………………………………………
         ………………………………………………………………………………………… }
     mp=……………………………………………………………………………………………………….
     if(…………………………………………………………………………………………………………
     ……………………………………………………………………………………………………………
     ……………………………………………………………………………………………………………)
     {
         …………………………………………………………………………………………
         ………………………………………………………………………………………… }
     mail=……………………………………………………………………………………………………….
     if(…………………………………………………………………………………………………………
     ……………………………………………………………………………………………………………)
     {
         …………………………………………………………………………………………
         ………………………………………………………………………………………… }
     age=……………………………………………………………………………………………………….
     if(…………………………………………………………………………………………………………
     ……………………………………………………………………………………………………………)
     {
         …………………………………………………………………………………………
         ………………………………………………………………………………………… }
     dt=……………………………………………………………………………………………………….
     a = ……………………………………………………………………………… // Déterminer l’année
     if(…………………………………………………………………………………………………………
     ……………………………………………………………………………………………………………)
     {
         …………………………………………………………………………………………
         ………………………………………………………………………………………… }

cou=……………………………………………………………………………………………………….
if(…………………………………………………………………………………………………………
……………………………………………………………………………………………………………)
{

   …………………………………………………………………………………………
   ………………………………………………………………………………………… }
// test homme ou femme
if(…………………………………………………………………………………………………………
……………………………………………………………………………………………………………)
{
   …………………………………………………………………………………………
   ………………………………………………………………………………………… }
// test centres d’intérêt
if(…………………………………………………………………………………………………………
……………………………………………………………………………………………………………
……………………………………………………………………………………………………………)
{
   …………………………………………………………………………………………
   ………………………………………………………………………………………… }

// test pays
if(…………………………………………………………………………………………………………
……………………………………………………………………………………………………………)
{

   …………………………………………………………………………………………
   ………………………………………………………………………………………… }
msg=……………………………………………………………………………………………………….
if(…………………………………………………………………………………………………………
……………………………………………………………………………………………………………)
{
   …………………………………………………………………………………………
   ………………………………………………………………………………………… }
}

c) Ecrire une seule fonction qui permet de rendre le champ "Nom complet" et "Mot
    de passe" de couleur d’arrière-plan "jaune" en mettant le curseur dans ces deux
    champs : (3pts)
     1. Comment appeler la fonction "jaune" dans les deux balises ?

on……………………. = …………………………………….
     2. Ecrire la fonction

function jaune( ……………) {
…………………………………………………………………………………………………...
…………………………………………………………………………………………………...
…………………………………………………………………………………………………...
…………………………………………………………………………………………………...
…………………………………………………………………………………………………...
…………………………………………………………………………………………………...
…………………………………………………………………………………………………...
…………………………………………………………………………………………………...
…………………………………………………………………………………………………...
}
```

## [Magazines] devoir 4STI HTML+CSS+JS+BD correction

```text
Systèmes & Technologies de

          l’Informatique

Bac Sciences de l’informatique

Série : Exercice HTML – CSS – Javascript –

Base de données théorique correction

                  TakiAcademy

Exercice 1            15 min 3 pts

Pour chacune des questions suivantes, Mettez une croix (X) dans la case correspondante à la

proposition correcte. Toute réponse comportant plus qu’une croix est considéré erronée.

En CSS, que représente #forme dans la règle : #forme {color : blue ;}

   Une valeur

X  Un sélecteur

   Une propriété

En JavaScript, qu’affiche l’instruction suivante : document.write(parseInt("5"+"6"))

   11

X  56

   Erreur

En JavaScript, quelle instruction permet d’afficher le jour d’un objet d de type date :

X  alert(d.getDate())

   alert(d.getDay())

   alert(d.new Date())

En Javascript, l’instruction qui permet de convertir le nombre 2024 de la base 16 vers la base 10 est :

   parseInt ("2024",10)

X  parseInt ("2024",16)

   parseInt ("2024",16,10)

En Javascript, l’expression qui détermine le résultat de la division euclidienne d’un entier a par un

entier b non nul est

X  Math.trunc (a/b)

   Number (a / b)

   a // b

En HTML, quel est l’élément qui permet à un utilisateur de sélectionner plusieurs réponses :

   <input type = "email" />

   <input type = "radio" />

X  <input type = "checkbox" />

Exercice 2 10 min 3 pts

Compléter le tableau suivant par le terme convenable à chaque description :

Evènement qui se déclenche dès que le           O  N     B     L             U  R
champ perd le focus.

Fonction JavaScript qui permet de supprimer

tous les espaces au début et à la fin d’une     T  R     I     M

chaîne de caractères.

Fonction JavaScript qui permet de donner le     L  E     N     G             T  H

nombre d’élément dans un tableau.

En CSS, elle cible un lien non visité a : …………  L  I     N     K

En CSS, Une propriété qui spécifie le           OV E R F L OW
comportement du contenu lorsqu’il déborde
une boîte d’un élément.                         M     A     R     K
En HTML, une balise qui définit le texte qui
doit être marqué ou mis en surbrillance.

Exercice 3 30 min 2.5 pts

On présente deux éléments relatifs à un site web permettant la gestion des élèves.
    • 1er élément : un aperçu de la page "Page1.html" contenant un formulaire pour l’ajout
         d’un élève à la base de données, sachant que :
        ➢ La largeur des zones de saisie des champs Code et N° téléphone est égale à 20px,
        ➢ La largeur des zones de saisie des champs Nom et prénom et Email est égale à
             50px,
        ➢ Le style de bordure de toutes les zones de texte est solid.
    • 2ème élément : un contenu d’une feuille de style nommée "Style.css", liée à la page
         "Page1.html".

          "Page1.html"                                                  "Style.css"
                                                            .bordure {border-style : solid ; }
                                                            .saisie {width : 50px ; border-
                                                         style : solid ;}
                                                            #Nom {width : 50px ;}
                                                            #eleve, #tele {width : 20px ;}

    1. Pour chacune des situations suivantes répondre par V si la déclaration répond à la
         situation donnée, et F dans le cas contraire.

Important : Toute case vide ou comportant une réponse autre que V ou F est considérée
erronée.

Mettre en forme la zone de saisie relative au champ téléphone conformément à l’aperçu

V         <input type="tel" id="tele" name="tele" class="bordure" />

V         <input type="tel" id="tele" name="tele" class="saisie" />

F         <input type="tel" id="tele" name="tele" />

Mettre en forme la zone de saisie relative au champ Nom et Prénom conformément à

l’aperçu

F         <input type="text" id="np" name="np" class="bordure" />

V         <input type="text" id="Nom" name="np" class="bordure" />

V         <input type="text" id="np" name="np" class="saisie" />

Mettre en forme la zone de saisie relative au champ Code conformément à l’aperçu

V         <input type="text" id="eleve" name="eleve" class="bordure" />

V         <input type="text" id="eleve" name="eleve" class="saisie" />

F         <input type="text" id="eleve" name="eleve" />

   2. On présente un script incomplet d’une fonction intitulé verif permettant de vérifier
       que la valeur saisie du code d’un élève, passée comme paramètre est une chaîne
       alphabétique, pour chaque ligne contenant des pointillés du script de la fonction verif,
       on donne trois propositions d’expressions dont une seule est correcte pour répondre
       à la question indiquée.

function verif (a) { // a est une chaîne non vide

a = …………………….                                      //Q1 : Convertir a en majuscule

b = "ABCDEFGHIJKLMNOPKRSTUVWXYZ"                   //Q2 : Initialiser ok à Vrai
                                                   //Q3 : Utiliser l’opérateur logique ET
i = 0
                                                           //Q4 : Utiliser une méthode
ok = …………………….

while ( i< a.length ……….. ok)

{      if (b.indexOf (a[i] , 0) < 0)

       { ok = !ok

       ………………("code non valide")}

d’affichage

       else

       i = i + 1

}

return ok

}

   • Compléter les tableaux suivants, en cochant la bonne expression correcte
       correspondante à chaque question indiquée dans la fonction verif.

             Réponse  Q1                           Réponse  Q2
                  X                                    X
                         Expression                           Expression
                          a.upper()                               True
                      a.toupperCase()                             TRUE
                      a.toUpperCase()                             true

Réponse     Q3            Réponse  Q4
     X                         X
              Expression             Expression
                   &&                    print
                    ET                   alert
                  AND                    write

Exercice 4  65 min 31.5 pts

Soit la base de données "Agence" dont la représentation graphique est la suivante :

             N                            1
                                   N
                      1
            1

                      N

Les champs de la table sont décrits dans le tableau ci-dessous :

    Champs         Description          Champs                       Description

Refh          Référence horaire    Numvol                         Numéro de vol
Villedepart   Ville de départ      Datevol                        Date vol
Villearrivee  Ville d’arrivée      Prixvol                        Prix d’un vol
Heuredepart   Heure de départ      Numpass                        Numéro passager
Heurearrivee  Heure d’arrivée      Nom                            Nom du Passenger
Numav         Numéro avion         Prenom                         Prénom du passager
Compagnie     Nom de la Compagnie  Datnaiss                       Date de naissance
Modèle        Modèle de l’avion    Nationnalite                   Nationalité
Capacité      Nombre de places

1. En se référant à la représentation graphique de la base, donner la représentation
    textuelle correspondante tout en indiquant les clés primaires et les clés étrangères.
    (3pts)
         Passager (Numpass, Nom, Prenom, Datnaiss, Nationnalite, Numvol#)

Avion (Numav, Compagnie, Modele, Capacite)

Vol (Numvol, Datevol, Prixvol, RefH#, Numav#)

Horaire (RefH, Villedepart, Villearrivee, Heuredepart, Heurearrivee)

2. Remplir le tableau suivant en indiquant les tables mères et les tables filles. (2pts)

              Tables Mères                                        Table filles

              Vol                                                 Passager

              Avion                                               Vol

              Horaire

3. Ecrire les requêtes SQL permettant de répondre aux questions suivantes :
a) Ajouter 10% aux prix des avions dont la date de vol est comprise entre 01/12/2024 et

    31/12/2024. (2pts)
         upadte vol set prixvol=prixvol*1.1 where datevol between ("2024-12-01" and
         "2024-12-31") ou bien
         upadte vol set prixvol=prixvol+(prixvol*10/100) where datevol ≥ "2024-12-01"
         and datevol ≤ "2024-12-31")

b) Supprimer les passagers dont le nom commence par "a" et se termine par "e".
    (Utiliser le caractère %). (2pts)
         Delete from passager where nom like "a%e"

c) Modifier le champ "Heuredepart" de la table "horaire" du type "TIME" à
    "DATETIME". (2pts)
         Alter table horaire modifiy heuredepart datetime ou bien
         Alter table horaire change heuredepart heuredepart datetime

d) Modifier le nom du champ "DatNaiss" de la table "passager" à "DateNaissance".
    (2pts)
         Alter table passager change datnaiss dateNaissance date

e) Modifier la table "avion" pour que le champ "Capacite" soit supérieur à 100. (2pts)
         Alter table avion add constraint cc check (capacite >100)

f) Créer la table "vol" en reliant les clés étrangères avec les autres tables. (4,5pts)
         Create table vol (
             Numvol varchar(4) primary key,
             Datevol date,
             Prixvol decimal (8,3),
             Refh varchar (5) references (refh) on delete cascade on update cascade,
             Numav varchar (4) references (numav) on delete cascade on update cascade)

4. La base de données est gérée par les règles suivante :
                   R1 Un vol est réservé par plusieurs passagers
                   R2 Un passager peut réserver dans plusieurs vols
                   R3 Un avion effectue plusieurs vols
                   R4 Un vol est effectué par un avion
                   R5 Un vol possède un seul horaire
                   R6 Plusieurs vols ont le même horaire

Q1 : On s’intéresse à la règle R2, on remarque que d’après la représentation graphique, cette
règle n’est pas respectée, proposer une correction sous forme de représentation textuelle
pour respecter cette règle. (3pts)

              Passager (Numpass, Nom, Prenom, Datnaiss, Nationnalite)

Reserver (Numpass#, Numvol#)

Vol (Numvol, Datevol, Prixvol, RefH#, Numav#)

Q2 : Afin d’éviter la redondance des données dans le champ "Nationnalite" de la table
"passager", on se propose de créer une nouvelle table "Nationnalite" contenant les champs
"idNat" et "NomNat", proposer une représentation textuelle pour ajouter cette table. (3pts)

              Passager (Numpass, Nom, Prenom, Datnaiss, Nationnalite, idNat#)

Nationnalite (idNat, NomNat)

5. Le tableau suivant contient un extrait de données de la table "avion" et de la table

"vol".

                              Avion

        Numav Compagnie Modele Capacite

        A001 Emirates                A320      180

        A002  Etihad Airways B777              369

        A003 Tunisair                A330      268

Numvol          Vol  Numav refh
V001                 A001 R1
V002      Datevol    B001 R1
V003    2024-12-20   A001 R2
        2024-12-20
        2024-12-22

a) Donner le nom de la table et le nom de la colonne contenant une anomalie. (2pts)
         Anomalie dans la table Vol au niveau du champ Numav

b) Expliquer la cause de cette anomalie et donner son nom. (2pts)
         B001 n’existe pas dans la table mère avion, contrainte d’intégrité référentielle
         non respectée

c) Donner la ou les requête(s) permettant de corriger cette anomalie. (2pts)
         Solution1 :
         Insert into avion values ("B001", "societe", "B777", 369)
         Alter table vol add constraint s1 foreign key (numav) references avion (Numav)
         on update cascade on delete cascade
         Solution2 :
         Delete from vol where Numav ="B001"
         Alter table vol add constraint s1 foreign key (numav) references avion (Numav)
         on update cascade on delete cascade
         Solution3 :
         Upadte vol set Numav = "A002" where Numav = "B001"
         Alter table vol add constraint s1 foreign key (numav) references avion (Numav)
         on update cascade on delete cascade
```

## [Magazines] devoir 4STI HTML+CSS+JS+BD

```text
Systèmes & Technologies de

          l’Informatique

Bac Sciences de l’informatique

Série : Exercice HTML – CSS – Javascript –

Base de données théorique

                  TakiAcademy

Exercice 1  15 min 3 pts

Pour chacune des questions suivantes, Mettez une croix (X) dans la case correspondante à la
proposition correcte. Toute réponse comportant plus qu’une croix est considéré erronée.
 En CSS, que représente #forme dans la règle : #forme {color : blue ;}

            Une valeur
            Un sélecteur
            Une propriété
 En JavaScript, qu’affiche l’instruction suivante : document.write(parseInt("5"+"6"))
            11
            "56"
            Erreur
 En JavaScript, quelle instruction permet d’afficher le jour d’un objet d de type date :
            alert(d.getDate())
            alert(d.getDay())
            alert(d.new Date())
 En Javascript, l’instruction qui permet de convertir le nombre 2024 de la base 16 vers la base 10 est :
            parseInt ("2024",10)
            parseInt ("2024",16)
            parseInt ("2024",16,10)
 En Javascript, l’expression qui détermine le résultat de la division euclidienne d’un entier a par un
 entier b non nul est
            Math.trunc (a/b)
            Number (a / b)
            a // b
 En HTML, quel est l’élément qui permet à un utilisateur de sélectionner plusieurs réponses :
            <input type = "email" />
            <input type = "radio" />
            <input type = "checkbox" />

  Exercice 2 10 min 3 pts

Compléter le tableau suivant par le terme convenable à chaque description :
 Evènement qui se déclenche dès que le champ
 perd le focus.
 Fonction JavaScript qui permet de supprimer
 tous les espaces au début et à la fin d’une
 chaîne de caractères.
 Fonction JavaScript qui permet de donner le
 nombre d’élément dans un tableau.

 En CSS, elle cible un lien non visité a : …………

 En CSS, Une propriété qui spécifie le
 comportement du contenu lorsqu’il déborde
 une boîte d’un élément.
 En HTML, une balise qui définit le texte qui
 doit être marqué ou mis en surbrillance.

Exercice 3 30 min 2.5 pts

On présente deux éléments relatifs à un site web permettant la gestion des élèves.
    • 1er élément : un aperçu de la page "Page1.html" contenant un formulaire pour l’ajout
         d’un élève à la base de données, sachant que :
        ➢ La largeur des zones de saisie des champs Code et N° téléphone est égale à 20px,
        ➢ La largeur des zones de saisie des champs Nom et prénom et Email est égale à
             50px,
        ➢ Le style de bordure de toutes les zones de texte est solid.
    • 2ème élément : un contenu d’une feuille de style nommée "Style.css", liée à la page
         "Page1.html".

"Page1.html"                 "Style.css"
                 .bordure {border-style : solid ; }
                 .saisie {width : 50px ; border-
              style : solid ;}
                 #Nom {width : 50px ;}
                 #eleve, #tele {width : 20px ;}

    1. Pour chacune des situations suivantes répondre par V si la déclaration répond à la
         situation donnée, et F dans le cas contraire.

Important : Toute case vide ou comportant une réponse autre que V ou F est considérée
erronée.

 Mettre en forme la zone de saisie relative au champ téléphone conformément à l’aperçu
            <input type="tel" id="tele" name="tele" class="bordure" />
            <input type="tel" id="tele" name="tele" class="saisie" />
            <input type="tel" id="tele" name="tele" />

 Mettre en forme la zone de saisie relative au champ Nom et Prénom conformément à
 l’aperçu

            <input type="text" id="np" name="np" class="bordure" />
            <input type="text" id="Nom" name="np" class="bordure" />
            <input type="text" id="np" name="np" class="saisie" />
 Mettre en forme la zone de saisie relative au champ Code conformément à l’aperçu
            <input type="text" id="eleve" name="eleve" class="bordure" />
            <input type="text" id="eleve" name="eleve" class="saisie" />
            <input type="text" id="eleve" name="eleve" />

   2. On présente un script incomplet d’une fonction intitulé verif permettant de vérifier
       que la valeur saisie du code d’un élève, passée comme paramètre est une chaîne
       alphabétique, pour chaque ligne contenant des pointillés du script de la fonction verif,
       on donne trois propositions d’expressions dont une seule est correcte pour répondre
       à la question indiquée.

function verif (a) { // a est une chaîne non vide

a = …………………….                                      //Q1 : Convertir a en majuscule

b = "ABCDEFGHIJKLMNOPKRSTUVWXYZ"                   //Q2 : Initialiser ok à Vrai
                                                   //Q3 : Utiliser l’opérateur logique ET
i = 0
                                                           //Q4 : Utiliser une méthode
ok = …………………….

while ( i< a.length ……….. ok)

{      if (b.indexOf (a[i] , 0) < 0)

       { ok = !ok

       ………………("code non valide")}

d’affichage

       else

       i = i + 1

}

return ok

}

   • Compléter les tableaux suivants, en cochant la bonne expression correcte
       correspondante à chaque question indiquée dans la fonction verif.

             Réponse  Q1                           Réponse  Q2

                         Expression                           Expression
                          a.upper()                               True
                      a.toupperCase()                             TRUE
                      a.toUpperCase()                             true

Réponse     Q3            Réponse  Q4

              Expression             Expression
                   &&                    print
                    ET                   alert
                  AND                    write

Exercice 4  65 min 31.5 pts

Soit la base de données "Agence" dont la représentation graphique est la suivante :

             N                            1
                                   N
                      1
            1

                      N

Les champs de la table sont décrits dans le tableau ci-dessous :

     Champs      Description          Champs                         Description

Refh          Référence horaire  Numvol                           Numéro de vol
Villedepart   Ville de départ    Datevol                          Date vol
Villearrivee  Ville d’arrivée    Prixvol                          Prix d’un vol
Heuredepart   Heure de départ    Numpass                          Numéro passager
Heurearrivee  Heure d’arrivée    Nom                              Nom du Passenger
Numav         Numéro avion       Prenom                           Prénom du passager
Compagnie     Nom de la          Datnaiss                         Date de naissance
              Compagnie
Modèle        Modèle de l’avion  Nationnalite                     Nationalité
Capacité      Nombre de places

1. En se référant à la représentation graphique de la base, donner la représentation
    textuelle correspondante tout en indiquant les clés primaires et les clés étrangères.
    (3pts)
         …………………………………………………………………………………………………………………

…………………………………………………………………………………………………………………

…………………………………………………………………………………………………………………

…………………………………………………………………………………………………………………

2. Remplir le tableau suivant en indiquant les tables mères et les tables filles. (2pts)

              Tables Mères                                        Table filles

3. Ecrire les requêtes SQL permettant de répondre aux questions suivantes :
a) Ajouter 10% aux prix des avions dont la capacité et comprise entre 400 et 600

    passagers. (2pts)
         …………………………………………………………………………………………………………………
         …………………………………………………………………………………………………………………

b) Supprimer les passagers dont le nom commence par "a" et se termine par "e".
    (Utiliser le caractère %). (2pts)
         …………………………………………………………………………………………………………………
         …………………………………………………………………………………………………………………

c) Modifier le champ "Heuredepart" de la table "horaire" du type "TIME" à
    "DATETIME". (2pts)
         …………………………………………………………………………………………………………………
         …………………………………………………………………………………………………………………

d) Modifier le nom du champ "DatNaiss" de la table "passager" à "DateNaissance".
    (2pts)
         …………………………………………………………………………………………………………………
         …………………………………………………………………………………………………………………

e) Modifier la table "avion" pour que le champ "Capacite" soit supérieur à 100. (2pts)
         …………………………………………………………………………………………………………………
         …………………………………………………………………………………………………………………

f) Créer la table "vol" en reliant les clés étrangères avec les autres tables. (4,5pts)
         …………………………………………………………………………………………………………………
         …………………………………………………………………………………………………………………
         …………………………………………………………………………………………………………………
         …………………………………………………………………………………………………………………
         …………………………………………………………………………………………………………………

4. La base de données est gérée par les règles suivante :
                   R1 Un vol est réservé par plusieurs passagers
                   R2 Un passager peut réserver dans plusieurs vols
                   R3 Un avion effectue plusieurs vols
                   R4 Un vol est effectué par un avion
                   R5 Un vol possède un seul horaire
                   R6 Plusieurs vols ont le même horaire

Q1 : On s’intéresse à la règle R2, on remarque que d’après la représentation graphique, cette
règle n’est pas respectée, proposer une correction sous forme de représentation textuelle
pour respecter cette règle. (3pts)

…………………………………………………………………………………………………………………

…………………………………………………………………………………………………………………

…………………………………………………………………………………………………………………

Q2 : Afin d’éviter la redondance des données dans le champ "Nationnalite" de la table
"passager", on se propose de créer une nouvelle table "Nationnalite" contenant les champs
"idNat" et "NomNat", proposer une représentation textuelle pour ajouter cette table. (3pts)

…………………………………………………………………………………………………………………

…………………………………………………………………………………………………………………

5. Le tableau suivant contient un extrait de données de la table "avion" et de la table

"vol".

                       Avion

        Numav Compagnie Modele Capacite

        A001 Emirates         A320  180

        A002  Etihad Airways B777   369

        A003 Tunisair         A330  268

Numvol          Vol  Numav refh
V001                 A001 R1
V002      Datevol    B001 R1
V003    2024-12-20   A001 R2
        2024-12-20
        2024-12-22

a) Donner le nom de la table et le nom de la colonne contenant une anomalie. (2pts)
         …………………………………………………………………………………………………………………
         …………………………………………………………………………………………………………………

b) Expliquer la cause de cette anomalie et donner son nom. (2pts)
         …………………………………………………………………………………………………………………
         …………………………………………………………………………………………………………………

c) Donner la ou les requête(s) permettant de corriger cette anomalie. (2pts)
         …………………………………………………………………………………………………………………
         …………………………………………………………………………………………………………………
```

## [Magazines] devoir controle2 2024 T1 correction

```text
Systèmes & Technologies de

         l’Informatique

Bac Sciences de l’informatique

              Série : Correction
          Devoir de contrôle N°2

              M. Zaouali Mohamed
                   TakiAcademy

Devoir  120 min

1. Créer la page suivante avec HTML et CSS (2pts)

        <HEADER>                                   <NAV>

                  <ARTICLE>

• Header : contient le mot "JEU", ce mot subi une animation qui consiste à déplacer
    le mot du gauche vers la droite et vice versa. (4pts)

• Nav : Contient 2 liens vers 2 pages HTML qui s’ouvrent dans un iframe placé dans
    le cadre article. (2pts)
                          ▪ Exercice1.html
                          ▪ Exercice2.html

• Article : Contient un iframe qui sert à afficher les trois pages cités précédemment,
    par défaut on affiche aucune page (2pts)

    2. Appliquer CSS pour mettre en forme cette page comme ci-dessus : ajouter des
         couleurs, des mises en forme simples de votre choix, des liens sous forme de boutons.
         (4pts)

    3. Contenus des pages

Exercice1.html

       Ecrire un code JavaScript qui permet de saisir une chaîne CH non vide de longueur
minimale 5, puis d’afficher si cette chaîne est numérique ou non sans utiliser une fonction
prédéfinie. (6pts)

Exercice2.html

Créer le formulaire suivant (20pts= 8pts+12pts)

Le clique sur le bouton "Enregistrer" permet de tester les champs de la manière suivante :
    • Pseudo : Non vide, de longueur minimal 4, accepte seulement les caractères
         alphabétiques ou le signe "_".
    • Mot de passe : Non vide, commence impérativement par une majuscule, et contient
         au moins un chiffre.
    • Confirmation mot de passe : non vide égal à Mot de passe.
    • Genre : Il doit choisir un genre.
    • Pays : il doit choisir un pays (Tunisie, Algérie, Maroc, Autre).

Si tous les champs sont corrects, la page "jeu.html" s’ouvre dans le même iframe.

    1. Ce jeu consiste à générer un chiffre entre 10 et 99 qui ne sera pas divulguer (caché),
         afficher l’heure du début du jeu dans le champ "Heure de départ" à l’ouverture de la
         page de la manière suivante HH:MM:SS (Exemple : 15:30:28)

    2. L’utilisateur sera amené à trouver ce chiffre caché en proposant un chiffre dans le
         champ "proposition",

    3. Le nombre de tentative diminue de 1 à chaque essai (l’utilisateur clique sur le bouton
         "Confirmer"),

    4. Si le nombre proposé est supérieur au nombre à trouver, on affiche "SUPERIEUR" et
         on affiche "INFERIEUR" dans le cas contraire.
                Remarque : l’affichage se fait devant le champ "Proposition",

    5. Si le nombre est trouvé, on affiche "BRAVO", le bouton "Confirmer" se désactive ainsi
         que le champ "Proposition" et on affiche le chiffre cherché dans le champ "Nombre à
         trouver".

    6. Si le nombre de tentative arrive à 0 sans trouver le nombre caché, le bouton
         "Confirmer" se désactive ainsi que le champ "Proposition" et on affiche "Vous avez
         perdu".

    7. Afficher l’heure de la fin du jeu dans les deux cas chiffre trouvé ou non.

                              Index.html

<!DOCTYPE html>
<html lang="en">
<head>

   <meta charset="UTF-8">
   <meta name="viewport" content="width=device-width, initial-scale=1.0">
   <title>Document</title>
   <link rel="stylesheet" href="style.css">
</head>
<body>
   <header><div>JEU</div>
   <nav>
<a href="exercice1.html" target="fram">Exercice1</a>
<a href="exercice2.html" target="fram">Exercice2</a>
   </nav>
   </header>
   <article>

       <iframe src="" name="fram"></iframe>
   </article>
</body>
</html>

                               Style.css

header{
   width:90%;
   height: 150px;
   border: 1px solid black;
   background-color: chocolate;
   border-radius: 20px;
   margin:auto;
   margin-bottom:20px;
   text-align: center;

}
article{

width:90%;                     159,  125);
   height: 650px;
   border: 1px solid black;
   background-color: rgb(207,
   border-radius: 20px;
   margin:auto;

}
nav{

   width:500px;
   height:100%;
   float:right;
   font-size:50px;
   border: 0px solid black;
}

div{
   float:left;
   font-size:120px;
   animation: deplace 3s infinite alternate;
   position:relative;

}
@keyframes deplace{

   0% {left:0px;}
   100% {left:30%;}
}

body{
   background-color: rgb(248, 86, 4);

}
a{
top:20%;
position:relative;
border: 0px solid black;
background-color: orangered;
border-radius: 20px;
padding: 10px;
color:white;
text-decoration: none;
}

iframe{
   width:100%;
   height:100%;
   border: 0px solid black;
   border-radius: 20px;

}

              Exercice1.html

<!DOCTYPE html>                                        initial-scale=1.0">
<html lang="en">
<head>

   <meta charset="UTF-8">
   <meta name="viewport" content="width=device-width,
   <title>Document</title>
</head>
<body>
   <script>

       do{
          ch=prompt("donner ch");

         }while(ch=="" || ch.length<5);
         ok=true;
         for(i=0;i<ch.length;i++)
         if(ch[i]<"0" || ch[i]>"9")
         ok=false;

if(ok) document.write("chaine numérique");
else
document.write("chaine non numérique");

   </script>
</body>
</html>

                           Exercice2.html

<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN"
"http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<html xmlns="http://www.w3.org/1999/xhtml">
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8" />
<title>Document sans nom</title>
<script src="code.js"></script>
</head>

<body>
<form id="form1" name="form1" method="post" action="jeu.html" onsubmit="return
verif()" target="_self">

 <p>
   <label>Pseudo
     <input type="text" name="pseudo" id="pseudo" />
   </label>

 </p>

<p>
  <label>Mot de passe

<input type="text" name="mp" id="mp" />
   </label>

 </p>
 <p>

   <label>Confirmation mot de passe
     <input type="text" name="cmp" id="cmp" />

   </label>
 </p>
 <p>genre

   <label>
     <input type="radio" name="g" id="h" value="h" />
     Homme</label>

   <label>
     <input type="radio" name="g" id="f" value="f" />
     Femme</label>

 </p>
 <p>

   <label>pays
     <select name="pays" size="1" id="pays">
       <option>Choisir Votre pays</option>
       <option>Tunisie</option>
       <option>Maroc</option>
       <option>Agérie</option>
       <option>Autre</option>
     </select>

   </label>
 </p>
 <p>

   <label>
     <input type="submit" name="bt1" id="bt1" value="Enregistrer" />

   </label>
   <input type="reset" name="bt2" id="bt2" value="Annuler" />
 </p>
</form>
</body>
</html>

                                Code.js

function chiffre(mp)
{

   s=0;
   for(i=0;i<mp.length;i++)

       if(mp[i]>="0" && mp[i]<="9")
          s++;

       return s; }

function alpha(ch){
  var b=true;
   for(i=0;i<ch.length;i++)
   if((ch[i].toUpperCase()<"A" || ch[i].toUpperCase()>"Z") && ch[i]!="_")
          b=false;
       return b;

}
function verif(){

   pseudo=document.getElementById("pseudo").value;
   if(pseudo=="" || pseudo.length<4 || alpha(pseudo)==false)
   {

       alert("pseudo incorrect");
       return false;
   }
   mp=document.getElementById("mp").value;
   if(mp=="" || mp[0]<"A" || mp[0]>"Z" || chiffre(mp)==0){
       alert("mot de passe incorrect");
       return false;
   }
   cmp=document.getElementById("cmp").value;
   if(mp!=cmp){
       alert("confirmation incorrect");
       return false;
   }
   if(document.getElementById("h").checked==false &&
document.getElementById("f").checked==false )
       {alert(" choisir votre genre");

          return false;}

          if(document.getElementById("pays").selectedIndex==0)
          {

              alert("choisir votre pays");
              return false;
          }

}

                               Jeu.html

<!DOCTYPE html>
<html lang="en">
<head>

   <meta charset="UTF-8">
   <meta http-equiv="X-UA-Compatible" content="IE=edge">
   <meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Document</title>
   <script src="controle.js"></script>

</head>
<body onload="bodyLoad()">

   <form>

<div>
   <label for="">Heure de depart</label>
   <input type="text" id="date" readonly>

</div>
<div>

   <label for="">Nombre a trouver</label>
   <input readonly type="text" id="nombre" value="--">
</div>
<div>
   <label for="">Proposition</label>
   <input type="text" id="prop">
   <span id="res"></span>
</div>
<div>
   <label for="">Nombre de tentative</label>
   <input type="number" readonly id="tentative">
</div>

   <div>
       <input type="button" id="btn" onclick="verifier()" value="Confirmer">

   </div>
   <h3><span id="heurearrivee"></span></h3>
</form>

   <style>                     Helvetica,  sans-serif;
       body {
          font-family: Arial,
       }
       input {
          margin: 10px;
       }

   </style>
</body>
</html>

                              Controle.js

function bodyLoad(){
   t = new Date();
   document.getElementById("date").value = t.getHours() + ":" + t.getMinutes() + ":" +

t.getSeconds();

   do{
       n = Math.trunc(Math.random() * 101);

   }while(n<10 || n>99)

   document.getElementById("tentative").value = 10;
}
function desactive(){

   document.getElementById("btn").disabled = true;
   document.getElementById("prop").disabled = true;
   document.getElementById("nombre").value = n;
   document.getElementById("heurearrivee").innerHTML = "Vous avez terminé votre
jeu à :"+t2.getHours() + ":" + t2.getMinutes() + ":" + t2.getSeconds();

}
function resultat(tentative){

          if (tentative==1){
          document.getElementById("res").innerHTML="Vous avez perdu";

              desactive();
          } else
          if (prop==n){

                  document.getElementById("res").innerHTML="BRAVO";
                  desactive();
                  } else
          if (prop>n){
                  document.getElementById("res").innerHTML="SUPERIEUR";
                  tentative = tentative-1;
                  document.getElementById("tentative").value=tentative;

                         } else
          if (prop<n){

                  document.getElementById("res").innerHTML="INFERIEUR";
                  tentative=tentative-1;
                  document.getElementById("tentative").value=tentative;

                         }
              }
function verifier(){
   t2=new Date();
   prop=document.getElementById("prop").value;
   tentative = document.getElementById("tentative").value;
   if(document.getElementById("prop").value=="")
       alert("vous devez donner votre proposition");
   else{
       resultat(tentative); }}
```

## [Magazines] devoir controle2 2024 T1

```text
Systèmes & Technologies de

         l’Informatique

Bac Sciences de l’informatique

     Série : Devoir de contrôle N°2
            STI 2024 Trimestre1
              M. Zaouali Mohamed
                   TakiAcademy

Devoir  120 min

1. Créer la page suivante avec HTML et CSS (2pts)

        <HEADER>                                   <NAV>

                  <ARTICLE>

• Header : contient le mot "JEU", ce mot subi une animation qui consiste à déplacer
    le mot du gauche vers la droite et vice versa. (4pts)

• Nav : Contient 2 liens vers 2 pages HTML qui s’ouvrent dans un iframe placé dans
    le cadre article. (2pts)
                          ▪ Exercice1.html
                          ▪ Exercice2.html

• Article : Contient un iframe qui sert à afficher les trois pages cités précédemment,
    par défaut on affiche aucune page (2pts)

    2. Appliquer CSS pour mettre en forme cette page comme ci-dessus : ajouter des
         couleurs, des mises en forme simples de votre choix, des liens sous forme de boutons.
         (4pts)

    3. Contenus des pages

Exercice1.html

       Ecrire un code JavaScript qui permet de saisir une chaîne CH non vide de longueur
minimale 5, puis d’afficher si cette chaîne est numérique ou non sans utiliser une fonction
prédéfinie. (6pts)

Exercice2.html

Créer le formulaire suivant (20pts= 8pts+12pts)

Le clique sur le bouton "Enregistrer" permet de tester les champs de la manière suivante :
    • Pseudo : Non vide, de longueur minimal 4, accepte seulement les caractères
         alphabétiques ou le signe "_".
    • Mot de passe : Non vide, commence impérativement par une majuscule, et contient
         au moins un chiffre.
    • Confirmation mot de passe : non vide égal à Mot de passe.
    • Genre : Il doit choisir un genre.
    • Pays : il doit choisir un pays (Tunisie, Algérie, Maroc, Autre).

Si tous les champs sont corrects, la page "jeu.html" s’ouvre dans le même iframe.

    1. Ce jeu consiste à générer un chiffre entre 10 et 99 qui ne sera pas divulguer (caché),
         afficher l’heure du début du jeu dans le champ "Heure de départ" à l’ouverture de la
         page de la manière suivante HH:MM:SS (Exemple : 15:30:28)

    2. L’utilisateur sera amené à trouver ce chiffre caché en proposant un chiffre dans le
         champ "proposition",

    3. Le nombre de tentative diminue de 1 à chaque essai (l’utilisateur clique sur le bouton
         "Confirmer"),

    4. Si le nombre proposé est supérieur au nombre à trouver, on affiche "SUPERIEUR" et
         on affiche "INFERIEUR" dans le cas contraire.
                Remarque : l’affichage se fait devant le champ "Proposition",

    5. Si le nombre est trouvé, on affiche "BRAVO", le bouton "Confirmer" se désactive ainsi
         que le champ "Proposition" et on affiche le chiffre cherché dans le champ "Nombre à
         trouver".

    6. Si le nombre de tentative arrive à 0 sans trouver le nombre caché, le bouton
         "Confirmer" se désactive ainsi que le champ "Proposition" et on affiche "Vous avez
         perdu".

    7. Afficher l’heure de la fin du jeu dans les deux cas chiffre trouvé ou non.
```

## [Magazines] evennements

```text
Informatique

Systèmes & Technologies de l'Informatique

Classe : 4ème Sciences de l'Informatique

                    JavaScript
                Les événements

             TakiAcademy

             Evènements en JavaScript

    onblur   Se déclenche au moment où l'élément perd le focus.
    onclick  Se déclenche lors d’un clic sur l’élément.
    onfocus  Se déclenche au moment où l'élément prend le focus.
    oninput
    onload   Se déclenche dès que la valeur d'un élément a changé.
onmouseover
             Se déclenche lorsque la page est complètement chargée.
onmouseout
    onplay   Se déclenche lorsque le pointeur de la souris survole
             l’élément.
   onpause   Se déclenche lorsque le pointeur de la souris sort de l’élément.

  onsubmit   Se déclenche lorsque la lecture d’un fichier audio/vidéo
  onchange   commence.
 onkeydown   Se déclenche lorsqu’un élément audio/vidéo est mis en
   onkeyup   pause.
             Se déclenche lorsqu'un formulaire est soumis.
             Se déclenche lorsque la valeur d’un élément est modifiée.

             se déclenche lorsqu'une touche du clavier est pressée.

             Se déclenche lorsqu'une touche est relâchée.

Exercice 1  15 min 5 pts

Ecrire un code « JavaScript » permettant d’afficher la somme de deux nombres saisis dans
deux zones de textes en cliquant sur le bouton « somme », le résultat sera affiché dans la
zone résultat.

    Exercice 2 20 min 5 pts

. Créez une page web nommée « evenement.html » contenant le formulaire suivant

1. La zone du nombre de caractère est en lecture seulement, elle prend 0 par défaut
2. Au chargement de la page le message « Soyez le bienvenu » est affiché ;

   Nom de l’événement…………………………………………………………
3. Au fur et à mesure que le texte est saisi dans la première zone, le texte est modifié en

   majuscule.
   Nom de l’événement…………………………………………………………
4. Modifier l’événement par onkeyup, puis par onkeydown. Que remarquez-vous ?
5. Lorsque le curseur quitte la première zone la deuxième zone indique le nombre de
   caractères tapés.
   Nom de l’événement…………………………………………………………
6. Modifier l’événement lorsque la deuxième zone obtient le curseur elle indique le nombre
   de caractères tapés.
   Nom de l’événement…………………………………………………………
7. Modifier l’événement lorsque le curseur survole la deuxième zone obtient le curseur elle
   indique le nombre de caractères tapés.
   Nom de l’événement…………………………………………………………
8. Si l’utilisateur n’a pas choisie une ville, en quittant la sélection un message d’erreur
   dans une boite d’alerte est affiché
   Nom de l’événement…………………………………………………………
9. En cliquant sur le bouton cliquer un message indiquant le nom +Mr ou Mme + la ville
   devant le mot bonjour.
   Nom de l’événement…………………………………………………………

10. Colorer en rouge la phrase

   Exercice 3 15 min 5 pts

Soit la page suivante contenant une vidéo et 2 paragraphes

   Développer la fonction videoPause() qui permet après avoir cliqué sur le bouton pause :
           • Afficher un nombre aléatoire entre 0 et 100 devant le mot remise coloré en
               rouge
           • De désactiver l’attribut controls dans la balise vidéo.
```

## [Magazines] exercice js ex+ form 1 correction

```text
Systèmes & Technologies de

          l’Informatique

 Bac Sciences de l’informatique

Série : Exercices JAVASCRIPT – Partie1
                   TakiAcademy

Exercice 1  40 min

Soit l’algorithme du programme principal suivant :
 Début apparition
     Ecrire (‘’ Saisir un mot : ’’)
     Lire (M)
     Ecrire (‘’Saisir une phrase :’’)
     Lire (PH)
     M  Majuscule (M)
     PH  Majuscule (PH)
     Ecrire (‘’le nombre d’apparitions est :’’, Freq(M, PH))
 Fin apparition

1. Traduire cet algorithme en JavaScript.

<script>
             M=prompt("saisir un mot");
             PH=prompt("saisir une phrase");
             M=M.toUpperCase();
             PH=PH.toUpperCase();
             document.write("le nombre d'apparition est :"+

FREQ(M,PH));
 </script>

2. Ajouter le contrôle nécessaire pour que le mot M soit alphabétique.

<script>
function alpha(ch){

      b=true;
      i=0;
      do{
     if(ch.charAt(i).toUpperCase()<"A" ||
ch.charAt(i).toUpperCase()>"Z")

             b=false;
     else

             i++;
      }while(i<ch.length && b);
      return b;

          } </script>

<script>
   do{
       M=prompt("saisir un mot");
       }while(alpha(M)==false);

</script>

 3. Ajouter le contrôle nécessaire pour que le mot PH soit de longueur minimal 10
      et ne contient pas deux espaces successifs.

 <script>
      do{
         PH=prompt("saisir une phrase");
       }while(PH.indexOf(" ")!=-1 || PH.length<10);

 </script>

 4. Ajouter la fonction FREQ pour tester la fréquence d’apparition de M dans PH.
 <script>

               function FREQ(ch1,ch2)
               {

                    s=0;
                    i=0;
                    do{

                     ch3=ch2.substring(i,ch2.length);
                     if(ch3.indexOf(ch1)!=-1)

                            {
                            s++;
                            i+=ch3.indexOf(ch1)+1;}
                     else
                            i++;
                     }while(i<ch2.length);
                     return s;
               } </script>

Exercice 2 20 min

Ecrire un code JavaScript qui permet de remplir un tableau T de 10 éléments par des
entiers à partir du clavier, chercher et afficher la valeur maximale et la valeur minimale
du tableau T.

<script>
      T=new Array();
      for(i=0;i<10;i++)
      {
            do{
            T[i]=parseInt(prompt("donner T[" + parseInt(i+1) +"]"));
            }while(isNaN(T[i]));
      }
      min=T[0];
      max=T[0];
      for(i=1;i<10;i++)
      {
            if(T[i]>max)
                   max=T[i];
            if(T[i]<min)
                   min=T[i];
      }

 document.write("Valeur maximale="+ max +"<br>valeur minimale=" +min);
</script>

Exercice 3 60 min

Créer le formulaire suivant :

NB
    • Le bouton "Créer un compte" doit être désactivé.
    • Le champ né le : le mois doit contenir les mois entre janvier et décembre

    • Le champ sexe doit avoir les valeurs HOMME et FEMME
    • Le champ pays doit être une DATALIST dont les valeurs sont : TUNISIE, FRANCE,

         ITALIE, MAROC, EGYPTE, ALGERIE, AUTRE.

Questions
Le clique sur le bouton "Créer un compte" permet de vérifier les champs en respectant
les règles suivantes :

    1. Vous devez accepter le contrat pour activer le bouton "Créer Compte".
    2. Nom : Non vide, alphabétique et peut contenir des espaces non successifs.
    3. Prénom : Non vide, alphabétique et peut contenir des espaces non successifs.
    4. Identifiant : Non vide, de longueur comprise entre 4 et 20 et ne contient pas

         d’espace.
    5. Mot de passe : Non vide et contient au moins une majuscule et un chiffre.
    6. Confirmation : Non vide égal à la valeur du mot de passe.
    7. Il doit choisir un mois.
    8. Le jour doit être non vide et un chiffre entre 1 et 31.
    9. L’année doit être non vide et c’est un chiffre >1950.
    10.La date doit être valide.
    11. Il doit choisir son sexe.
    12.Il doit choisir un pays.
    13.Numéro de téléphone doit commencer par 9 ou 2 ou 5, non vide de longueur 8

         et c’est un chiffre.
    14.Le code doit être générer automatiquement à l’ouverture de la page de longueur

         5 et contient des caractères alphabétiques majuscules et numériques.
    15. Vérifier que le code est égal au code généré.
    16.Si tous les champs sont corrects une page bravo.html s’ouvre pour indiquer la

         réussite de la création du compte.
    17.Le bouton réinitialiser permet d’effacer le formulaire.
    18.Tout le code JavaScript doit être écrit dans un fichier externe code.js

Partie HTML

<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml">
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8" />
<title>Document sans nom</title>
<script src="code.js"></script>
<style>

   output{
       border: 1px solid black;
       height:30px;
       width:200px;
       font-weight: bold;
       padding:5px;

   }
</style>
</head>
<body onload="generer()">
<form name="f" method="post" action="bravo.html" onsubmit="return verif()">

 <h1><strong>Yahoo Mail</strong></h1>
 <p>Quelques informations pour commencer</p>
 <hr />
 <p>

   <label>NOM
     <input type="text" name="nom" id="nom" />

   </label>
   <label>PRENOM

     <input type="text" name="pre" id="pre" />
   </label>
 </p>

<p>
 <label>IDENTIFIANT YAHOO
   <input type="text" name="idy" id="idy" />
 </label>

</p>
<p>

 <label>MOT DE PASSE
   <input type="text" name="mp" id="mp" />

 </label>
</p>
<p>

 <label>CONFIRMATION MOT DE PASSE
   <input type="text" name="cmp" id="cmp" />

 </label>
</p>
<p>Quelques informations personnelles</p>
<hr />
<p>NE(E) LE

 <label>
   <input type="number" name="j" id="j" placeholder="JJ"/>

 </label>
 <label>

   <select name="mois" id="mois">
     <option>Choisissez</option>
     <option value="">Janvier</option>
     <option value="">Février</option>
     <option value="">Mars</option>
     <option value="">Avril</option>
     <option value="">Mai</option>
     <option value="">Juin</option>
     <option value="">Juillet</option>

      <option value="">Aout</option>
     <option value="">Septembre</option>
     <option value="">Octobre</option>
     <option value="">Novembre</option>
     <option value="">Décembre</option>
   </select>
 </label>
 <label>
   <input type="number" id="a" name="a" placeholder="AAAA"/>
 </label>
</p>
<p>
 <label>SEXE
   <select name="sex" id="sex">
     <option>Choisissez</option>
     <option>HOMME</option>
     <option>FEMME</option>
   </select>
 </label>
</p>
<p>
 <label>PAYS DE RESIDENCE</label>
     <input type="text" name="pays" id="pays" list="liste">
   <datalist id="liste">
     <option value="Tunisie"></option>
     <option value="France"></option>
     <option value="Italie"></option>
     <option value="Maroc"></option>
     <option value="Egypte"></option>
     <option value="Algerie"></option>

     <option value="Autre"></option>
     </datalist>
   </p>
 <p>Quelques informations secondaires</p>
 <hr />
 <p>NUMERO MOBILE TUNISIE(+216)
   <label>
     <input type="tel" name="tel" id="tel" />
   </label>
 </p>
 <p>CAPATCHA <output id="code">Capatcha générée ici</output></p>
 <p>TAPER CE CODE
   <label>
     <input type="text" name="cod" id="cod" />
   </label> </p> <p>
   <label>
     <input type="checkbox" name="acc" id="acc" oninput="activer()" />
   </label> J'accepte les termes du contrat </p>
 <p>
   <label>
     <input type="submit" name="bt" id="bt" value="Créer Compte" disabled />
   </label>
   <label>
     <input type="reset" name="button2" id="button2" value="Réinitialiser" />
   </label>
 </p>
 <p>&nbsp;</p>
</form>
</body>
</html>

Code.js

function activer(){
   if(document.getElementById("acc").checked)
   document.getElementById("bt").disabled=false;
   else
   document.getElementById("bt").disabled=true;

}
function alpha(ch){

   b=true;
   i=0;
   do{

       if(ch.charAt(i).toUpperCase()<"A" || ch.charAt(i).toUpperCase()>"Z")
           b=false;

       else
           i++;

        }while(i<ch.length && b);
        return b;
}
function majus(c){
   s=0;
   for(i=0;i<c.length;i++)
       if(c.charAt(i)>"A" && c.charAt(i)<"Z")

          s++ ;
       return s;
}

function chiffre(n){
   p=0;
   for(i=0;i<n.length;i++)
       if(n.charAt(i)>"0" && n.charAt(i)<"9")
          p++;
   return p;

}
function valider(jj,mm,aa){

       ok=true;
       if((mm==4 || mm==6 || mm==9 || mm==11) && jj>30)

          ok=false;
       if(mm==2 && aa%4==0 && jj>29)

          ok=false;
       if(mm==2 && aa%4!=0 && jj>28)

          ok=false;
   return ok;
   }
function generer(){
   var ch="";
   for(i=0;i<5;i++){

       do{
          x=Math.trunc(Math.random()*91);
          x=String.fromCharCode(x);

       }while((x<"0" || x>"9") && (x<"A" || x>"Z"));
       ch+=x;}
   document.getElementById("code").innerHTML=ch;
}

function verif()
{

   nom=document.getElementById("nom").value;
   if(nom=="" || alpha(nom)==false)
   {

       alert("Nom incorrect");
       return false;
   }
   pre=document.getElementById("pre").value;
   if(pre=="" || alpha(pre)==false)
   {
       alert("Prénom incorrect");
       return false;
   }
   idy=document.getElementById("idy").value;
   if(idy=="" || idy.length <4 || idy.length>20 || idy.indexOf(" ")!=-1)
   {
       alert("Identifiant yahoo incorrect");
       return false;
   }
   mp=document.getElementById("mp").value;
   if(mp=="" || majus(mp)==0 || chiffre(mp)==0)
   {
       alert("Mot de passe incorrect");
       return false;
   }

cmp=document.getElementById("cmp").value;
   if(cmp=="" || cmp!=mp)
   {
       alert("Confirmation mot de passe incorrect");
       return false;
   }
   m=document.getElementById("mois").selectedIndex;
   if(m==0)
   {
       alert("Veuillez choisir un mois");
       return false;
   }
   j=document.getElementById("j").value;
   if(j=="" || j<1 || j>31)
   {
       alert("Valeur jour incorrect");
       return false;
   }
   a=document.getElementById("a").value;
   if(a=="" || a<=1950)
   {
       alert("Année doit être > 1950");
       return false;
   }
   if(valider(j,m,a)==false)
   {
       alert("La date est invalide");
       return false;
   }

sex=document.getElementById("sex").selectedIndex;
   if(sex==0)
   {
       alert("Veuillez choisir votre sexe");
       return false;
   }
   pays=document.getElementById("pays").value;
   if(pays=="")
   {
       alert("Veuillez choisir votre pays");
       return false;
   }
   tel=document.getElementById("tel").value;
   if(tel=="" || tel.length!=8 || isNaN(tel) || (tel.charAt(0)!="9" && tel.charAt(0)!="2"

&& tel.charAt(0)!="5" ))
   {
       alert("Numéro téléphone incorrect");
       return false;
   }
   cod=document.getElementById("cod").value;
   if(cod.toUpperCase()!=document.getElementById("code").value)
   {
       alert("Captcha incorrect");
       return false;
   }

}
```

## [Magazines] exercice js ex+ form 1

```text
Systèmes & Technologies de

          l’Informatique

 Bac Sciences de l’informatique

Série : Exercices JAVASCRIPT – Partie1
                   TakiAcademy

Exercice 1  40 min

    Soit l’algorithme du programme principal suivant :
     Début apparition
         Ecrire (‘’ Saisir un mot : ’’)
         Lire (M)
         Ecrire (‘’Saisir une phrase :’’)
         Lire (PH)
         M  Majuscule (M)
         PH  Majuscule (PH)
         Ecrire (‘’le nombre d’apparitions est :’’, Freq(M, PH))
     Fin apparition

    1. Traduire cet algorithme en JavaScript.
    2. Ajouter le contrôle nécessaire pour que le mot M soit alphabétique.
    3. Ajouter le contrôle nécessaire pour que le mot PH soit de longueur minimal 10

        et ne contient pas deux espaces successifs.
    4. Ajouter la fonction FREQ pour tester la fréquence d’apparition de M dans PH.
    Exemple
    Soit PH = "’Bonjour ! Ce bonbon est très bon, on va acheter une bonne quantité"
    Si M = "Bon" le code affichera :
    Le nombre d’apparition est : 5

Exercice 2 20 min

Ecrire un code JavaScript qui permet de remplir un tableau T de 10 éléments par des
entiers à partir du clavier, chercher et afficher la valeur maximale et la valeur minimale
du tableau T.

Exercice 3 60 min

Créer le formulaire suivant :

NB
    • Le bouton "Créer un compte" doit être désactivé.
    • Le champ né le : le mois doit contenir les mois entre janvier et décembre

    • Le champ sexe doit avoir les valeurs HOMME et FEMME
    • Le champ pays doit être une DATALIST dont les valeurs sont : TUNISIE, FRANCE,

         ITALIE, MAROC, EGYPTE, ALGERIE, AUTRE.

Questions
Le clique sur le bouton "Créer un compte" permet de vérifier les champs en respectant
les règles suivantes :

    1. Vous devez accepter le contrat pour activer le bouton "Créer Compte".
    2. Nom : Non vide, alphabétique et peut contenir des espaces non successifs.
    3. Prénom : Non vide, alphabétique et peut contenir des espaces non successifs.
    4. Identifiant : Non vide, de longueur comprise entre 4 et 20 et ne contient pas

         d’espace.
    5. Mot de passe : Non vide et contient au moins une majuscule et un chiffre.
    6. Confirmation : Non vide égal à la valeur du mot de passe.
    7. Il doit choisir un mois.
    8. Le jour doit être non vide et un chiffre entre 1 et 31.
    9. L’année doit être non vide et c’est un chiffre >1950.
    10.La date doit être valide.
    11.Il doit choisir son sexe.
    12.Il doit choisir un pays.
    13.Numéro de téléphone doit commencer par 9 ou 2 ou 5, non vide de longueur 8

         et c’est un chiffre.
    14.Le code doit être générer automatiquement à l’ouverture de la page de longueur

         5 et contient des caractères alphabétiques majuscules et numériques.
    15. Vérifier que le code est égal au code généré.
    16.Si tous les champs sont corrects une page bravo.html s’ouvre pour indiquer la

         réussite de la création du compte.
    17.Le bouton réinitialiser permet d’effacer le formulaire.
    18.Tout le code JavaScript doit être écrit dans un fichier externe code.js
```

## [Magazines] exercice js ex+ form 2 correction

```text
Systèmes & Technologies de

          l’Informatique

 Bac Sciences de l’informatique

Série : Exercices JAVASCRIPT – Partie 2
                   TakiAcademy

Exercice  60 min

Soit le formulaire "Nbcaracteres.html" suivant :

1. Compléter le corps de la page "Nbcaracteres.html" par les éléments html et CSS
    manquants.

<html>
<head>

        <title>Exercice3</title>
        <style type="text/css">

                 fieldset {
                 …………: 30%;
                 …….………:2px …………… blue;

                        }
                 legend {

                         font-weight: ……………...;
                         ……………………...: italic;
                      } </style>
</head> <body> <form>
        <fieldset> <legend>Nombre des carcatères</legend>
 <p>Votre texte:<input type="text" id="txt" size="20"></p>
 <p>Nbre caractères saisis:<input type="text" id="nb" ……………="0" …………="10"
size="10"></p>
        </fieldset>
</form>
</body>
</html>

<style  type="text/css">
         fieldset {

                       width: 30%;
                       border:2px solid blue;

                      }
         legend {

                       font-weight: bold;
                       font-style: italic;

                   } </style>

2. Ecrire le code d’une fonction JavaScript intitulée Nbcar( ) qui affiche à chaque touche saisi
    par le clavier, la longueur du texte saisi dans la zone de texte "Nombre de caractères
    saisis".

       <script>
                    function affiche(){
                           document.getElementById("nb").value=document.getElementById("

       txt").value.length;
                    }

             </script>
       <input type="text" id="txt" size="23" onkeyup="affiche()">

3. Ecrire un code JavaScript permettant d’afficher tous les nombres premiers compris entre
    deux entiers a et b saisis au clavier avec (a>1 et a<b et b<1001). Un nombre est dit premier
    s’il n’est divisible que par 1 et par lui-même.

<script>                           entier: ",""));
do                                 autre entier:",""));
{
a=Number(window.prompt("donner un
b=Number(window.prompt("donner un
}while(a<=1||a>=b||b>=1001);
for (n=a;n<=b;n++)
{i=1;

 do
   {i=i+1;
   }while (n%i!=0 && i<=n/2);

if (i>n/2) document.writeln(n);}
</script>

Devoir  60 min

Recommandations :

    • Toutes les fonctions JavaScript devront être développées dans un fichier intitulé
         "script.js".

---------------------------------------------------------------------------------------------------------------------------
1. Créer la page "assistance.html" contenant le formulaire ci-dessous qui permet de

    contacter le service client d’un opérateur mobile et internet « HexaCom ».

N.B : Le champ "Objet" une « datalist ».

 Le clic sur le bouton "Annuler" permet d'initialiser les champs du formulaire.
 Le clic sur le bouton "Valider" fait appel à une fonction JavaScript permettant de contrôler

    le remplissage du formulaire en s'assurant la sélection des champs « Genre », « Service »
    et « Veuillez cocher la case pour continuer » et en respectant les contraintes suivantes :

  Zone de saisie                  Tableau de contrôle
       Nom                                                Contrôle

      Prénom       Une chaîne alphabétique non vide.
                   Chaîne non vide et composée uniquement par des lettres majuscules et
       Email       des espaces.

         Tél       Non vide, ayant une longueur maximale de 100 caractères et respecte le
Type d’assistance  format suivant :

    demandée               utilisateur@domaine-complet
       Objet
                   Avec :
   N° concerné
    Référence          ➢ Utilisateur est une chaine de longueur maximale de 64
 Votre message              caractères.

                       ➢ domaine_complet est une chaine de longueur maximale de 30
                            caractères.

                   Un nombre de 8 chiffres et ne commence pas par "0"

                   Le choix d'un "Type d’assistance demandée" est obligatoire.

                   Il doit choisir une valeur de la liste.
                   Un nombre de 8 chiffres et doit commencer par "7" ou "9"

                   Une lettre majuscule comprise entre "A" et "F" suivie par une valeur
                   numérique d'au moins 5 chiffres.

                   Une chaîne ayant une longueur comprise entre 10 et 255.

<script>
 function alpha(ch){
  var b=true;
  for(i=0;i<ch.length;i++)

     if(ch[i].toUpperCase()<"A" || ch[i].toUpperCase()>"Z")
        b=false;

  return b;
 }
 function valide(ch){
  var b=true;
  for(i=0;i<ch.length;i++)

     if((ch[i]<"A" || ch[i]>"Z") && ch[i]!=" ")
        b=false;

  return b;
 }
 function nombre(ch){
  var s=0;
  for(i=0;i<ch.length;i++)

   if(ch[i]=="@")
   s++;
  return s;
 }

function verif(){
  nom=document.getElementById("nom").value;
 if(nom=="" || alpha(nom)==false)

    {
      alert("Nom incorrect");
      return false;
    }
  pre=document.getElementById("pre").value;
 if(pre=="" || valide(pre)==false || pre.indexOf(" ")!=-1)
    {
      alert("Prénom incorrect");
      return false;
    }
if(document.getElementsByName("g")[0].checked== false &&

                                          document.getElementsByName("g")[1].checked== false)
    {

      alert("Choisir votre genre");
      return false;
    }

m=document.getElementById("mail").value;
user=m.substring(0,m.indexOf("@"));
dom=m.substring(m.indexOf("@")+1,m.length);
if(m=="" || m[0]=="@" || m[m.length-1]=="@" || user.length>64 || dom.length>30 ||
nombre(m)!=1)

     {
      alert("Email incorrect");
      return false;
     }
  tel=document.getElementById("tel").value;
  if(tel=="" || isNaN(tel) || tel.length!=8 || tel[0]=="0")
     {
      alert("Téléphone incorrect");
      return false;
     }
  if(document.getElementById("tad").selectedIndex==0)
    {
      alert("Choisir type d'assistance");
      return false;
     }

if(document.getElementsByName("ser")[0].checked== false &&
                                document.getElementsByName("ser")[1].checked== false)

  {
    alert("Choisir votre service");
    return false; }

if(document.getElementById("obj").value=="")
  {
    alert("choisir un objet");
    return false;
  }

nc=document.getElementById("nc").value;
if(nc=="" || isNaN(nc) || nc.length!=8 || (nc[0]!="7" && nc[0]!="9"))

  {
    alert("N° concerné incorrect");
    return false;
  }
ref=document.getElementById("ref").value;
num=ref.substring(1,ref.length);
if(ref=="" || ref[0]<"A" || ref[0]>"F" || isNaN(num) || num.length<5)
  {
    alert("Référence incorrect");
    return false;
  }

msg=document.getElementById("msg").value;
  if(msg=="" || msg.length<10 || msg.length>255)
     {
      alert("Message incorrect");
      return false;
     }
  if(document.getElementById("cc").checked==false)
  {
    alert("Veuillez coché la case");
    return false;
  }

}
</script>

<body>
<fieldset>
 <legend>Formulaire de demande d'assistance</legend>
 <fieldset>

  <legend>Informations sur le demandeur</legend>
  <form id="form1" name="form1" method="post" action="" onsubmit="return verif()">
    <table width="414" border="0">

     <tr>
      <td width="176"><label>
        <input type="text" name="nom" id="nom" placeholder="Nom *"/>
      </label></td>

    <td width="228"><input type="text" name="pre" id="pre" placeholder="Prénom *" /></td>
  </tr>
  <tr>
    <td colspan="2"><label>Genre *:

      <input type="radio" name="g" id="gen"/>
    Féminin
    <input type="radio" name="g" id="mas"/>
    Masculin</label></td>
  </tr>
  <tr>
    <td><input type="text" name="mail" id="mail" placeholder="Email *" /></td>
    <td><input type="text" name="tel" id="tel" placeholder="Tél *"/></td>
  </tr>
</table>
</fieldset>
<fieldset>
  <legend>Informations sur la demande</legend>
  <table width="410" border="0">
    <tr>
     <td width="186">Type d'assistance demandée</td>
     <td width="214"><label>

      <select name="tad" size="1" id="tad">
        <option selected="selected">-Sélectionner-</option>
        <option>Réclamation</option>
        <option>Reseignements</option>
        <option>suivi</option>
      </select>
     </label></td>
    </tr>

  <tr>
   <td colspan="2"><label>Service *:

      <input type="radio" name="ser" id="com" value="gen" />
    Commercial
    <input type="radio" name="ser" id="tech" value="mas" />
    Technique</label></td>
  </tr>
  <tr>
   <td>Objet *:</td>
   <td><input type="text" name="obj" id="obj" list="objet" />
   <datalist id="objet">
    <option value="Ma facture"></option>
    <option value="Offres et promotions"></option>
    <option value="Dérangement"></option>
    <option value="Transfert ligne"></option>
    <option value="Résiliation ligne"></option>
   </datalist></td>
  </tr>
  <tr>
   <td><input type="text" name="nc" id="nc" placeholder="N° concerné *"/></td>
   <td><input type="text" name="ref" id="ref" placeholder="Référence *" /></td>
  </tr>
</table>
<p>
  <label>
<textarea name="msg" id="msg" cols="48" rows="5" placeholder="Votre message *">
    </textarea>
  </label>
</p>

     <p>
      <label>
      Veuillez cocher la case pour continuer : *</label>
      <label>
        <input type="checkbox" name="cc" id="cc" />
      </label>
     </p>
     <table width="406" border="0">
      <tr>
        <td width="153">&nbsp;</td>
        <td width="243"><label>

         <input type="reset" name="bt1" id="bt1" value="Annuler" />
         <input type="submit" name="bt2" id="bt2" value="Valider" />
        </label></td>
      </tr>
     </table>
     </fieldset>
  </form>
</fieldset>
</body>
```

## [Magazines] exercice js ex+ form 2

```text
Systèmes & Technologies de

          l’Informatique

 Bac Sciences de l’informatique

Série : Exercices JAVASCRIPT – Partie 2
                   TakiAcademy

Exercice  60 min

Soit le formulaire "Nbcaracteres.html" suivant :

1. Compléter le corps de la page "Nbcaracteres.html" par les éléments html et CSS
    manquants.

<html>
<head>

        <title>Exercice3</title>
        <style type="text/css">

                 fieldset {
                 …………: 30%;
                 …….………:2px …………… blue;

                        }
                 legend {

                         font-weight: ……………...;
                         ……………………...: italic;
                      } </style>
</head> <body> <form>
        <fieldset> <legend>Nombre des carcatères</legend>
 <p>Votre texte:<input type="text" id="txt" size="20"></p>
 <p>Nbre caractères saisis:<input type="text" id="nb" ……………="0" …………="10"
size="10"></p>
        </fieldset>
</form>
</body>
</html>

2. Ecrire le code d’une fonction JavaScript intitulée Nbcar( ) qui affiche à chaque touche saisi
    par le clavier, la longueur du texte saisi dans la zone de texte "Nombre de caractères
    saisis".
        …………………………………………………………………………………………………
        …………………………………………………………………………………………………
        …………………………………………………………………………………………………
        …………………………………………………………………………………………………
        …………………………………………………………………………………………………
        …………………………………………………………………………………………………
        …………………………………………………………………………………………………
        …………………………………………………………………………………………………
        …………………………………………………………………………………………………

3. Ecrire un code JavaScript permettant d’afficher tous les nombres premiers compris entre
    deux entiers a et b saisis au clavier avec (a>1 et a<b et b<1001). Un nombre est dit premier
    s’il n’est divisible que par 1 et par lui-même.

        …………………………………………………………………………………………
        …………………………………………………………………………………………
        …………………………………………………………………………………………
        …………………………………………………………………………………………
        …………………………………………………………………………………………
        …………………………………………………………………………………………
        …………………………………………………………………………………………
        …………………………………………………………………………………………
        …………………………………………………………………………………………
        …………………………………………………………………………………………
        …………………………………………………………………………………………
        …………………………………………………………………………………………
        …………………………………………………………………………………………
        …………………………………………………………………………………………

Devoir  60 min

Recommandations :

    • Toutes les fonctions JavaScript devront être développées dans un fichier intitulé
         "script.js".

---------------------------------------------------------------------------------------------------------------------------
1. Créer la page "assistance.html" contenant le formulaire ci-dessous qui permet de

    contacter le service client d’un opérateur mobile et internet « HexaCom ».

N.B : Le champ "Objet" une « datalist ».

 Le clic sur le bouton "Annuler" permet d'initialiser les champs du formulaire.
 Le clic sur le bouton "Valider" fait appel à une fonction JavaScript permettant de contrôler

    le remplissage du formulaire en s'assurant la sélection des champs « Genre », « Service »
    et « Veuillez cocher la case pour continuer » et en respectant les contraintes suivantes :

  Zone de saisie                  Tableau de contrôle
       Nom                                                Contrôle

      Prénom       Une chaîne alphabétique non vide.
                   Chaîne non vide et composée uniquement par des lettres majuscules et
       Email       des espaces.

         Tél       Non vide, ayant une longueur maximale de 100 caractères et respecte le
Type d’assistance  format suivant :

    demandée               utilisateur@domaine-complet
       Objet
                   Avec :
   N° concerné
    Référence          ➢ Utilisateur est une chaine de longueur maximale de 64
 Votre message              caractères.

                       ➢ domaine_complet est une chaine de longueur maximale de 30
                            caractères.

                   Un nombre de 8 chiffres et ne commence pas par "0"

                   Le choix d'un "Type d’assistance demandée" est obligatoire.

                   Il doit choisir une valeur de la liste.
                   Un nombre de 8 chiffres et doit commencer par "7" ou "9"

                   Une lettre majuscule comprise entre "A" et "F" suivie par une valeur
                   numérique d'au moins 5 chiffres.

                   Une chaîne ayant une longueur comprise entre 10 et 255.
```

## [Magazines] exercice js ex+ form 3 correction 

```text
Systèmes & Technologies de

          l’Informatique

 Bac Sciences de l’informatique

Série : Exercices JAVASCRIPT – Partie 3
                   TakiAcademy

Exercice 1  60 min

1. Créer le formulaire présenté ci-dessous et en enregistrer votre travail dans le fichier
    "eval.html".

2. Le clique sur le bouton "Générer 1" permet de remplir le champ du premier chiffre par
    un chiffre entier aléatoire avec 50 ≤ N1 ≤ 100.

3. Le clique sur le bouton "Générer 2" permet de remplir le champ du deuxième chiffre
    par un chiffre entier aléatoire avec 50 ≤ N2 ≤ 100.

4. Le clique sur le bouton "Evaluer" permet de vérifier si :
              ▪ Nom et prénom : une chaine alphabétique comportant un seul espace entre
                  les mots.
              ▪ Classe : il doit choisir sa classe dans une liste qui contient 4SI et 3SI.
              ▪ N1 ne doit pas être vide.
              ▪ N2 ne doit pas être vide.
              ▪ Il doit répondre aux deux questions

5. Si les deux réponses sont correctes on affiche "Vos réponses sont correctes", sinon on
    affiche "Vous n’avez pas répondu correctement".

6. Une fois terminé une page "felecit.html" s’ouvre contenant le message "Bravo, vous
    avez terminé l’évaluation".

<body>
<form name="f" method="post" action="felecit.html" onsubmit="return verif()">
<p style="text-align: center; font-weight: bold; font-size:36px;">EVALUATION </p>
<center>
<table width="553" border="0">

   <tbody>
   <tr>
    <td align="center" valign="middle" style="text-align: left">
<label for="np">

     Nom et Prénom :</label> </td>
     <td colspan="2" align="center" valign="middle" style="text-align: left">
     <input name="np" type="text" id="np" size="40"> </td> </tr>
   <tr>
    <td align="center" valign="middle" style="text-align: left"> Classe : </td>
    <td colspan="2" align="center" valign="middle" style="text-align: left">
     <select name="cl" id="cl">
      <option> Choisissez Votre Classe </option>
      <option> 4 SI </option>
      <option>4 SC </option>
    </select> </td> </tr>
   <tr>
    <td width="290" align="center" valign="middle" style="text-align: left">
     Premier chiffre N1 </td>
    <td width="86" align="center" valign="middle" style="text-align: left">
     <input name="n1" type="text" id="n1" size="10"> </td>
    <td width="163" align="center" valign="middle" style="text-align: left">
     <input type="button" name="button" id="button" value="Générer 1" onclick=

       "gen1()"> </td> </tr>

    <tr>
    <td align="center" valign="middle" style="text-align: left"> Deuxième chiffre N2 </td>
    <td align="center" valign="middle" style="text-align: left">
    <input name="n2" type="text" id="n2" size="10"> </td>
     <td align="center" valign="middle" style="text-align: left">
    <input type="button" name="button2" id="button2" value="Générer 2" onclick=
    "gen2()"> </td>
 </tr>
 <tr>
  <td align="center" valign="middle" style="text-align: left"> Question1 : est ce que N1
  &gt; N2 ? </td>
 <td colspan="2" align="center" valign="middle" style="text-align: left">
 <input type="radio" name="q1" id="radio" value="radio">
   Oui
   <input type="radio" name="q1" id="radio2" value="radio2">
   Non </td> </tr>
<tr>
   <td align="center" valign="middle" style="text-align: left"> Question 2 : Donner le
    résultat de N1 x N2 </td>
 <td colspan="2" align="center" valign="middle" style="text-align: left">
 <input name="q2" type="text" id="q2" size="10"> </td> </tr>
<tr>
 <td align="center" valign="middle" style="text-align: left">&nbsp; </td>
 <td colspan="2" align="center" valign="middle" style="text-align: left">
 <input type="submit" name="bt" id="bt" value="Evaluer">
   <input type="reset" name="reset" id="reset" value="Réinitialiser"> </td>
 </tr>
   </tbody>
  </table> </center>
  </form> </body>
  </html>

<script>
function gen1()
{

   do{
   n1=Math.round(Math.random()*100);
   }while(n1<50 || n1>100);
document.getElementById("n1").value=n1;
}
function gen2()
{ do{
   n2=Math.round(Math.random()*100);
   }while(n2<50 || n2>100 || n2==n1);
document.getElementById("n2").value=n2;
   }
function alphab(ch)
   {
   b=true;
   for(i=0;i<ch.length;i++)

      if((ch[i].toUpperCase()<="A" || ch[i].toUpperCase()>="Z") && ch[i]!=" ")
         b=false;

   return b;
   }
function verif()
{
np=document.getElementById("np").value;
ok=alphab(np);
if (np=="" || ok==false)
   {
   alert("Nom et Prénom incorrecte");
   return false;
   }

if(document.getElementById("cl").selectedIndex==0)
  {
     alert("Veuillez choisir une classe");
     return false;
     }
  if(document.getElementById("n1").value=="")
    {
    alert("Veuillez génerer chiffre 1");
    return false;
     }
   if(document.getElementById("n2").value=="")
  {
     alert("Veuillez génerer chiffre2");
     return false;
     }
  if(document.getElementsByName("q1")[0].checked == false &&
  document.getElementsByName("q1")[1].checked == false)
  {
     alert("Veuillez répondre au question 1");
     return false;
  }
  if(document.getElementById("q2").value=="")
     {
        alert("Veuillez répondre au question 2");
        return false;
     }

   n1=document.getElementById("n1").value;
   n2=document.getElementById("n2").value;
   rep=document.getElementById("q2").value;
   p=n1*n2;
   if(n1>n2 && document.getElementsByName("q1")[0].checked && p==rep)

      alert("Vos réponses sont correctes ");
   else

      if(n1<n2 && document.getElementsByName("q1")[1].checked && p==rep)
         alert("Vos réponses sont correctes ");

      else
         {
         alert("Vous n’avez pas répondu correctement ");
            return false;
         }

}
</script>

Exercice 2 60 min

 1. Soit la page "p1.html" crée et reliée avec la page "style.css"
        • Le premier cadre contient la date d’aujourd’hui (Utiliser JavaScript pour l’affichée).
        • Les 3 cadres dessus contiennent respectivement l’heure actuelle tout en affichant les
           heures, les minutes et les secondes chacune dans un cadre (Utiliser JavaScript pour les
           affichées).
        • Le cadre du bas contient un formulaire contenant :
               - Nom et prénom : non vide et alphabétique.
               - Région : sélection obligatoire.
               - Genre : sélection obligatoire.

2. L’appui sur le bouton "Enregistrer" vérifie la validité des champs puis ouvre une deuxième
     page intitulé "p2.html" reliée avec la page "style1.css".
       • Au moment du chargement de la page on met le temps du début de l’exercice de calcul
          dans une variable "t1".
       • Dans chaque ligne on génère deux chiffres aléatoires entre 10 et 99 qu’on affiche
          respectivement dans les deux premières cases.
       • Laisser l’utilisateur faire ses calculs pour trouver le résultat d’addition des deux chiffres
          dans chaque ligne.
       • L’appui sur le bouton "Valider" permet de mettre le temps de la fin de l’exercice de
          calcul dans une autre variable "t2" puis on affiche le temps du jeu écoulé en secondes
          égal à t2-t1 ainsi que le nombre de réponse correcte.

3. Changer le code CSS pour améliorer la mise en forme des deux pages en ajoutant des
     couleurs, des arrières plans, agrandir les zones de texte, colorier les boutons …

<script>
 function alpha(ch){
   b=true;
 ch=ch.toUpperCase();
 for(i=0;i<ch.length;i++)
 if(ch.charAt(i)<"A" || ch.charAt(i)>"Z")
 b=false;
 return b; }
function verif(){
   nom=document.getElementById("nom").value;
   if(nom=="" || alpha(nom)==false){
    alert("Nom incorrecte");
    return false;}
    prenom=document.getElementById("pre").value;
    if(prenom=="" || alpha(prenom)==false){
      alert("Prénom incorrecte");
      return false;}
      if(document.getElementById("reg").selectedIndex==0){
       alert("Vous devez choisir votre région");
       return false;}
     if(document.getElementById("H").checked==false &&
             document.getElementById("F").checked==false ){
         alert("Vous devez choisir votre genre");
         return false;} }

</script>

<link rel="stylesheet" href="style.css">
<body >
<div class="date" ><script> t = new Date() ; m = t.getMonth() + 1 ; document.write(
t.getDate() + "-" + m + "-" + t.getFullYear()) </script> </div>

 <main>
 <div class="heure"> <script>document.write(t.getHours());</script> </div> <span>:</span>
  <div class="minute"> <script>document.write(t.getMinutes()) ; </script>

   </div><span>:</span>
 <div class="seconde"> <script> document.write(t.getSeconds()); </script> </div>
 <div class="form">
 <form id="form1" name="form1" method="post" action="p2.html" onsubmit="return verif()">

      <table border="0">
       <tr> <td> <label>NOM</label> </td>
         <td> <input type="text" name="nom" id="nom" /> </td> </tr>
       <tr> <td> <label> PRENOM</label> </td>
         <td> <input type="text" name="pre" id="pre" /> </td> </tr>
       <tr> <td><label>REGION</label></td>
         <td><select name="reg" size="1" id="reg">

                      <option> Choisir Votre Région </option>
                      <option> Mahdia </option>
                      <option> Sousse </option>
                      <option> Monastir </option>
                    </select></td> </tr>

<tr>
         <td><label>GENRE</label></td>
         <td>
          <input type="radio" name="radio" id="H" value="H" />
         Homme
         <input type="radio" name="radio" id="F" value="F" />
         Femme</td>
       </tr>
       <tr>
         <td>&nbsp;</td>
         <td>
          <input type="submit" name="sub" id="sub" value="Enregistrer" />
          <input type="reset" name="Annuler" id="annuler" value="Réinitialiser" />
         </td>
       </tr>

      </table>
    </form>
   </div>
   </main>
</body>
</html>

<script>
 function calcul(){
 t2=new Date();
 nbr=0;
 if(Number(document.getElementById("x11").value) +

Number(document.getElementById("x12").value) == document.getElementById("x13").value)
 nbr++;
 if(Number(document.getElementById("x21").value) +

Number(document.getElementById("x22").value) == document.getElementById("x23").value)
 nbr++;
 if(Number(document.getElementById("x31").value) +

Number(document.getElementById("x32").value) == document.getElementById("x33").value)
 nbr++;
 document.getElementById("nbrc").value=nbr;
 document.getElementById("tc").value=Math.trunc((t2-t1)/1000);
  }
function temps(){
 t1=new Date();
 document.getElementById("x11").value=gen();
 document.getElementById("x12").value=gen();
 document.getElementById("x21").value=gen();
 document.getElementById("x22").value=gen();
 document.getElementById("x31").value=gen();
 document.getElementById("x32").value=gen();
 }
 function gen(){
   do{
    nb=Math.trunc(Math.random()*100);
   }while (nb<10 || nb>99);
    return nb;}
</script>

<link rel="stylesheet" href="style1.css">
<body onload="temps()">

   <main>
    <form id="form1" name="form1" method="post" action="">
      <div>
    <table border="0">
    <tr>

         <td width="25%"><label>
          <input type="text" name="x11" id="x11" readonly />

         </label></td>
         <td width="12%">+</td>
         <td width="25%"><input type="text" name="x12" id="x12" readonly /></td>
         <td width="13%">=</td>
         <td width="25%"><input type="text" name="x13" id="x13" /></td>
       </tr>
       <tr>
         <td><input type="text" name="x21" id="x21" readonly /></td>
         <td>+</td>
         <td><input type="text" name="x22" id="x22" readonly /></td>
         <td>=</td>
         <td><input type="text" name="x23" id="x23" /></td>
       </tr>
       <tr>
         <td><input type="text" name="x31" id="x31" readonly /></td>
         <td>+</td>
         <td><input type="text" name="x32" id="x32" readonly /></td>
         <td>=</td>
         <td><input type="text" name="x33" id="x33" /></td>
       </tr>

<tr>
         <td>&nbsp;</td>
         <td>&nbsp;</td>
         <td>&nbsp;</td>
         <td>&nbsp;</td>
         <td><label>
          <input type="button" name="btv" id="btv" value="Afficher" onclick="calcul()" />
         </label></td>
       </tr>

      </table>
   </div>
<div>

         <table border="0">
      <tr>
       <td><label>Temps de jeu en secondes</label></td>
       <td><input type="text" name="tc" id="tc" /></td>
      </tr>
      <tr>
       <td><label>Nombre de réponses correctes</label></td>
       <td><input type="text" name="nbrc" id="nbrc" /></td>
      </tr>
    </table>
   </div>
 </form>
   </main>
</body>
</html>

Style.css

       div{
          border:solid 2px black;
          border-radius: 20px;
          margin:5px;
          background-color: rgba(38, 38, 46, 0.171);
          padding:5px;
          font-size: 100px;
          font-weight: bold;
          color:white;

       }
       .heure,.minute,.seconde{

          width:200px;
          height:150px;
          display:inline-block;
          margin-left: auto;
          margin-right: auto;
       }
       .date{
          width:635px;
          height:150px;
          margin-left: auto;
          margin-right: auto;
          text-align: center;
       }
       main{
          text-align:center;
       }

.form
{

   width:800px;
   height: 240px;
   margin-left: auto;
   margin-right: auto;
   padding:5px;
   text-align: left;
}
body{
   background-color: rgb(218, 130, 15);
}
table{
   width:50%;
   margin:auto;
   color:rgb(20, 18, 18);
   font-size: x-large;
}
 #sub,#annuler{
   background-color: darkcyan;
   color: azure;
   font-size: medium;
   font-weight: bold;
 }
 span{
   font-size: 100px;
 }

       input,select,option{
          border-radius: 20px;
          border:solid 1px black;
          width:auto;
          height: auto;
          padding:10px;
          font-weight: bold;
          text-align: center;
          font-size: 20px;
         }
         #H, #F
         {
          width:20px;
          height:20px;
         }

Style1.css

       div{
          border:solid 2px black;
          border-radius: 20px;
          margin:5px;
          background-color: rgba(38, 38, 46, 0.171);
          padding:5px;
          font-size: 100px;
          font-weight: bold;
          width:600px;
          margin-left: auto;
          margin-right: auto;

        }

main{
   text-align:center;

}
.form {

   width:800px;
   height: 300px;
   margin-left: auto;
   margin-right: auto;
   text-align: left;
}
body {
  background-color: rgb(218, 130, 15);
}
table{
   margin-left: auto;
   margin-right: auto;
   color:rgb(20, 18, 18);
   font-size: x-large;
   text-align: left;
   width:80%;
}
input,select,option {
  border-radius: 20px;
  border:solid 1px black;
  width:50px;
  height: auto;
  padding:10px;
  font-weight: bold;
  text-align: center;
  font-size: 20px;
  background-color: #cccdd6; }

#btv
{

  width:100px;
  background-color: darkcyan;
  color: azure;
  font-size: medium;
  font-weight: bold;
}
#tc,#nbrc
{
  width:120px;
}
label{
  width: 200px;
}
td{
  margin-left: auto;
  margin-right: auto;
}
```

## [Magazines] exercice js ex+ form 3

```text
Systèmes & Technologies de

          l’Informatique

 Bac Sciences de l’informatique

Série : Exercices JAVASCRIPT – Partie 3
                   TakiAcademy

Exercice 1  60 min

1. Créer le formulaire présenté ci-dessous et en enregistrer votre travail dans le fichier
    "eval.html".

2. Le clique sur le bouton "Générer 1" permet de remplir le champ du premier chiffre par
    un chiffre entier aléatoire avec 50 ≤ N1 ≤ 100.

3. Le clique sur le bouton "Générer 2" permet de remplir le champ du deuxième chiffre
    par un chiffre entier aléatoire avec 50 ≤ N2 ≤ 100.

4. Le clique sur le bouton "Evaluer" permet de vérifier si :
              ▪ Nom et prénom : une chaine alphabétique comportant un seul espace entre
                  les mots.
              ▪ Classe : il doit choisir sa classe dans une liste qui contient 4SI et 3SI.
              ▪ N1 ne doit pas être vide.
              ▪ N2 ne doit pas être vide.
              ▪ Il doit répondre aux deux questions

5. Si les deux réponses sont correctes on affiche "Vos réponses sont correctes", sinon on
    affiche "Vous n’avez pas répondu correctement".

6. Une fois terminé une page "felecit.html" s’ouvre contenant le message "Bravo, vous
    avez terminé l’évaluation".

Exercice 2 60 min

 1. Soit la page "p1.html" crée et reliée avec la page "style.css"
        • Le premier cadre contient la date d’aujourd’hui (Utiliser JavaScript pour l’affichée).
        • Les 3 cadres dessus contiennent respectivement l’heure actuelle tout en affichant les
           heures, les minutes et les secondes chacune dans un cadre (Utiliser JavaScript pour les
           affichées).
        • Le cadre du bas contient un formulaire contenant :
               - Nom et prénom : non vide et alphabétique.
               - Région : sélection obligatoire.
               - Genre : sélection obligatoire.

2. L’appui sur le bouton "Enregistrer" vérifie la validité des champs puis ouvre une deuxième
     page intitulé "p2.html" reliée avec la page "style1.css".
       • Au moment du chargement de la page on met le temps du début de l’exercice de calcul
          dans une variable "t1".
       • Dans chaque ligne on génère deux chiffres aléatoires entre 10 et 99 qu’on affiche
          respectivement dans les deux premières cases.
       • Laisser l’utilisateur faire ses calculs pour trouver le résultat d’addition des deux chiffres
          dans chaque ligne.
       • L’appui sur le bouton "Valider" permet de mettre le temps de la fin de l’exercice de
          calcul dans une autre variable "t2" puis on affiche le temps du jeu écoulé en secondes
          égal à t2-t1 ainsi que le nombre de réponse correcte.

3. Changer le code CSS pour améliorer la mise en forme des deux pages en ajoutant des
     couleurs, des arrières plans, agrandir les zones de texte, colorier les boutons …
```

## [Magazines] Exercices HTML-CSS taki correction

```text
Informatique

               4ème SI (STI)

Série :
 Devoir de contrôle N°2 HTML-CSS-JS

          Trimestre 1 (correction)
                  TakiAcademy

Exercice 1      90 min 25pts

➢ Créer la page web ci-dessous, en se basant sur les questions qui suivent. (25pts)

Questions.

Balises                                Détails
 body
                • Marge extérieure 20 pixels
                • Marge intérieure 20 pixels
                • Couleur arrière-plan #f7f7f7
                • Police Arial

header          Emplacement : en haut de la page

                     • Couleur arrière-plan #5b8f08
                     • Couleur texte #fff
                     • Marge intérieure 10 pixels horizontale 0 pixels verticale
                     • Alignement texte au centre
                     • Ombre 0px 2px 4px rgba(36,76,134,0.08)
                     • Arrondi bordure 20 pixels en haut et 0 pixels en bas

titre niveau 1  (Devoir de conrôle)

                     • En gras
                     • En majuscule

nav            Emplacement : Dans header

                    • Contient 3 liens vers 3 pages différentes "Ex1.html", "Ex2.html" et "Ex3.html"
                    • Marge extérieure haut 10 pixels
                    • Alignement texte au centre

               3 liens Exercice1, Exercice2 et Exercice3

               les liens s’ouvrent dans l’iframe

               Emplacement : Dans nav

a              • Chaque lien dans une balise paragraphe

               • Couleur texte #fff

               • Taille texte 16 pixels

               • Sans soulignement

3 paragraphes       • Affichage inline bloc
   des liens        • Marge extérieure 0 pixels horizontale 8 pixels verticale
                    • Marge intérieure 10 pixels horizontale 24 pixels verticale
                    • Couleur arrière-plan #305803
                    • Sans bordure
                    • Arrondi bordure 6 pixels
                    • Transition 0.7 secondes
                    • Largeur 70 pixels
                    • Gras

               En survolant le lien appliquer :

               un filtre de gris de 0.93 et un ombre de 2 pixels 2 pixels 3pixels noir

section        Emplacement : au-dessous de header

                    • Marge extérieure 30 pixels horizontale, verticale automatique
                    • Largeur 80%
                    • Hauteur 550 pixels
                    • Alignement texte au centre
                    • Contient un iframe

iframe         Emplacement : Dans section

                    • Largeur 90%
                    • Hauteur 520 pixels
                    • Bordure 1 pixel en continu #5b8f08
                    • Arrondi bordure 10 pixels
                    • Ombre 10px 10px 10px #9feebd44

                    • Marge extérieure haut 10 pixels
                    • Couleur arrière-plan #fff
               En survolant l’iframe :
               Couleur arrière-plan #c6c2c2

footer         Emplacement : Sous balise section

                    • Couleur arrière-plan #5b8f08
                    • Couleur texte #fff
                    • Marge intérieure 12 pixels horizontale 0 pixels verticale
                    • Taille texte 15 pixels
                    • Marge extérieure haut 40 pixels
                    • Arrondi bordure 0 pixels en haut et 20 pixels en bas

adresse        • Flotter à gauche
               • Largeur 60%
               • Taille texte 20 pixels
               • En gras

  liens sous   Vers facebook, instagram et twitter
forme d’image
                    • Flotter à droite
                    • Les liens s’ouvrent dans une nouvelle fenêtre
                    • Largeur 80 pixels
                    • Hauteur 80 pixels
                    • Arrondi bordure 50%
                    • Marge extérieure droite 10 pixels
                    • Filtre niveau de gris de 30%
                    • Bordure 0 pixels en continu #fff
                    • Ombre 0 pixels 2 pixels 6 pixels #18325b66
                    • Transition 0.2 secondes

               En survolant l’image :

                    • Filtre niveau de gris de 80%
                    • Augmentation de la taille de 1.1

Remarque : Vous pouvez intervenir sur quelques balises pour avoir un meilleur résultat sans changer
la structure de la page Web.

Exercice 2  30 min 15pts

    ➢ Javascript. (15pts)

   Ex1.html

    Ecrire un code Javascript qui permet de lire deux entiers a et b puis de calculer et d’afficher
    le résultat de la somme, de la soustraction, de la multiplication et de la division de a et b.
    Remarque : b doit être positif.

   Ex2.html

         1. Traduire cet algorithme en Javascript
         2. L’affichage de chr(x) doit avoir une taille de 40 pixels, en gras, couleur rouge.
         0. Début
         1. répéter

                 Ecrire ("donner x")
                 Lire (x)
         2. Jusqu’à (x dans [65 .. 90 ] );
         3. Pour i de 0 à 10 pas=2 faire
                 Ecrire (chr(x))
                 x  x + 5
             Fin pour
         4. Fin

   Ex3.html

         1. Afficher les caractère majuscules et minuscules dont le code ASCII est pair.
         2. Appliquer un ombre quelconque vert aux caractères affichés.
         3. Le premier caractère sera affiché de taille 50 pixels puis chaque caractères va

             avoir une taille + 5 pixels.
         4. Les caractères doivent être affichés sur la même ligne.
Exemple :

Correction

Accueil.html

<!DOCTYPE html>
<html lang="fr">
<head>
 <meta charset="UTF-8">
 <title>Exemple page web HTML/CSS</title>
 <link rel="stylesheet" href="style.css">
</head>
<body>
 <header>

  <h1>Devoir de contrôle</h1>
  <nav>
    <a href="ex1.html" target="fr"><p>Exercice1</p></a>
    <a href="ex2.html" target="fr"><p>Exercice2</p></a>
    <a href="ex3.html" target="fr"><p>Exercice3</p></a>
   </nav>
 </header>
 <section>
  <iframe id="coursframe" src="" title="Contenu du cours" name="fr"></iframe>
 </section>
 <footer>
  <div class="f">
    <div class="adresse">

     12 rue des Codeurs, 2050 Mahdia<br>
     Téléphone : 98 456 123<br>
     Amar Habib

    </div>

<div class="reseaux">
     <a href="https://www.facebook.com/" target="_blank"><img src="fb.png"

alt="Facebook"></a>
     <a href="https://instagram.com" target="_blank"><img src="Instagram_.png"

alt="Instagram"></a>
     <a href="https://twitter.com" target="_blank"><img src="twitter.jpg"

alt="Twitter"></a>
    </div>
  </div>

 </footer>
</body>
</html>

Style.css

body {
    font-family: Arial, sans-serif;
    margin:20px;
    padding:20px;
    background:#f7f7f7;
  }
  header {
    background: #5b8f08;
    color: #fff;
    padding: 10px 0px;
    text-align: center;
    box-shadow: 0 2px 4px rgba(36,76,134,0.08);
    border-radius: 20px 20px 0px 0px;
  }

h1{
   font-weight: bold;
   text-transform: uppercase;
  }
  nav {
   margin-top: 10px;
   text-align: center;
  }
  p {
   display: inline-block;
   margin: 0px 8px;
   padding: 10px 24px;
   background: #305803;
   border: none;
   border-radius: 6px;
   transition: all 0.7s;
   width:70px;
   font-weight: bolder;
    }

 p:hover {
   filter:grayscale(0.93);
   box-shadow:2px 2px 3px #000000;
  }
  a{
    color: #fff;
    font-size: 16px;
    text-decoration: none;
  }
  section {
   margin: 30px auto;

 width: 80%;
  height: 550px;
  text-align: center;
}
iframe {
  width: 90%;
  height: 520px;
  border: 1px solid #5b8f08;
  border-radius:10px;
  margin-top: 10px;
  background-color: #fff;
  box-shadow:10px 10px 10px #9feebd44;
}
 iframe:hover {
 background-color: #c6c2c2;
}
footer {
  background: #5b8f08;
  color: #fff;
  padding: 12px 0px;
  font-size: 15px;
  margin-top: 40px;
  border-radius: 0px 0px 20px 20px;
}
.f {
  width: 80%;
  height:80px;
  margin: 0px auto;
}

.adresse {
    float: left;
    width: 60%;
    font-size: 20px;
    font-weight: bold;
  }

  img {
   float:right;
    width:80px;
    height:80px;
    border-radius: 50%;
    margin-right: 10px;
    filter: grayscale(30%);
    border:0px solid #fff;
    box-shadow:0 2px 6px #18325b66;
    transition: filter 0.2s, transform 0.2s;
  }
  img:hover {
    filter: grayscale(80%);
    transform: scale(1.1);
  }

Ex1.html

<!DOCTYPE html>
<html lang="en">
<head>

  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Document</title>

</head>
<body>

  <script>
     a=Number(prompt("donner la valeur de a"));
     do{
       b=Number(prompt("donner la valeur de b"));
     }while(b<=0);
     s=a+b;
     so=a-b;
     m=a*b;
     d=a/b;
     document.write(a+ "+" +b+"= "+ s+"<br>");
     document.write(a+ "-" +b+"= "+ so+"<br>");
     document.write(a+ "*" +b+"= "+ m+"<br>");
     document.write(a+ "/" +b+"= "+ d+"<br>");

  </script>
</body>
</html>

Ex2.html

<!DOCTYPE html>
<html lang="en">
<head>

  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Document</title>
</head>
<body>
  <script>

do{
       x=Number(prompt("donner la valeur de x"));

     }while(x<65 || x>90);
     for(i=0;i<=10;i+=2)
     {

        document.write(String.fromCharCode(x)+" ");
        x+=5;
     }
  </script>
</body>
</html>

Ex3.html

<!DOCTYPE html>
<html lang="en">
<head>

  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Document</title>
  <style>

     span{
        text-shadow: 10px 10px 10px green;

     }
  </style>
</head>
<body>
  <script>
  t=50;
  for(i=65;i<=90;i+=2)

{
document.write("<span style='font-size:"+t+"px;'>"+String.fromCharCode(i) + "
</span>" );

        t+=5;
     }
  </script>
</body>
</html>

  ➢ Ces trois images peuvent être téléchargé à partir de votre navigateur, il est
       recommandé de télécharger des images png.

       FIN
```

## [Magazines] Exercices HTML-CSS taki Enoncé

```text
Informatique

               4ème SI (STI)

Série :
 Devoir de contrôle N°2 HTML-CSS-JS

             Trimestre 1(Enoncé)
                  TakiAcademy

Exercice 1      90 min 25pts

➢ Créer la page web ci-dessous, en se basant sur les questions qui suivent.

Questions.

Balises                                Détails
 body
                • Marge extérieure 20 pixels
                • Marge intérieure 20 pixels
                • Couleur arrière-plan #f7f7f7
                • Police Arial

header          Emplacement : en haut de la page

                     • Couleur arrière-plan #5b8f08
                     • Couleur texte #fff
                     • Marge intérieure 10 pixels horizontale 0 pixels verticale
                     • Alignement texte au centre
                     • Ombre 0px 2px 4px rgba(36,76,134,0.08)
                     • Arrondi bordure 20 pixels en haut et 0 pixels en bas

titre niveau 1  (Devoir de conrôle)

                     • En gras
                     • En majuscule

nav            Emplacement : Dans header

                    • Contient 3 liens vers 3 pages différentes "Ex1.html", "Ex2.html" et "Ex3.html"
                    • Marge extérieure haut 10 pixels
                    • Alignement texte au centre

               3 liens Exercice1, Exercice2 et Exercice3

               les liens s’ouvrent dans l’iframe

               Emplacement : Dans nav

a              • Chaque lien dans une balise paragraphe

               • Couleur texte #fff

               • Taille texte 16 pixels

               • Sans soulignement

3 paragraphes       • Affichage inline bloc
   des liens        • Marge extérieure 0 pixels horizontale 8 pixels verticale
                    • Marge intérieure 10 pixels horizontale 24 pixels verticale
                    • Couleur arrière-plan #305803
                    • Sans bordure
                    • Arrondi bordure 6 pixels
                    • Transition 0.7 secondes
                    • Largeur 70 pixels
                    • Gras

               En survolant le lien appliquer :

               un filtre de gris de 0.93 et un ombre de 2 pixels 2 pixels 3pixels noir

section        Emplacement : au-dessous de header

                    • Marge extérieure 30 pixels horizontale, verticale automatique
                    • Largeur 80%
                    • Hauteur 550 pixels
                    • Alignement texte au centre
                    • Contient un iframe

iframe         Emplacement : Dans section

                    • Largeur 90%
                    • Hauteur 520 pixels
                    • Bordure 1 pixel en continu #5b8f08
                    • Arrondi bordure 10 pixels
                    • Ombre 10px 10px 10px #9feebd44

                    • Marge extérieure haut 10 pixels
                    • Couleur arrière-plan #fff
               En survolant l’iframe :
               Couleur arrière-plan #c6c2c2

footer         Emplacement : Sous balise section

                    • Couleur arrière-plan #5b8f08
                    • Couleur texte #fff
                    • Marge intérieure 12 pixels horizontale 0 pixels verticale
                    • Taille texte 15 pixels
                    • Marge extérieure haut 40 pixels
                    • Arrondi bordure 0 pixels en haut et 20 pixels en bas

adresse        • Flotter à gauche
               • Largeur 60%
               • Taille texte 20 pixels
               • En gras

  liens sous   Vers facebook, instagram et twitter
forme d’image
                    • Flotter à droite
                    • Les liens s’ouvrent dans une nouvelle fenêtre
                    • Largeur 80 pixels
                    • Hauteur 80 pixels
                    • Arrondi bordure 50%
                    • Marge extérieure droite 10 pixels
                    • Filtre niveau de gris de 30%
                    • Bordure 0 pixels en continu #fff
                    • Ombre 0 pixels 2 pixels 6 pixels #18325b66
                    • Transition 0.2 secondes

               En survolant l’image :

                    • Filtre niveau de gris de 80%
                    • Augmentation de la taille de 1.1

Remarque : Vous pouvez intervenir sur quelques balises pour avoir un meilleur résultat sans changer
la structure de la page Web.

Exercice 2  30 min 15pts

    ➢ Javascript.

   Ex1.html

    Ecrire un code Javascript qui permet de lire deux entiers a et b puis de calculer et d’afficher
    le résultat de la somme, de la soustraction, de la multiplication et de la division de a et b.
    Remarque : b doit être positif.

   Ex2.html

         1. Traduire cet algorithme en Javascript
         2. L’affichage de chr(x) doit avoir une taille de 40 pixels, en gras, couleur rouge.
         0. Début
         1. répéter

                 Ecrire ("donner x")
                 Lire (x)
         2. Jusqu’à (x dans [65 .. 90 ] );
         3. Pour i de 0 à 10 pas=2 faire
                 Ecrire (chr(x))
                 x  x + 5
             Fin pour
         4. Fin

   Ex3.html

         1. Afficher les caractère majuscules et minuscules dont le code ASCII est pair.
         2. Appliquer un ombre quelconque vert aux caractères affichés.
         3. Le premier caractère sera affiché de taille 50 pixels puis chaque caractère va avoir

             une taille + 5 pixels.
         4. Les caractères doivent être affichés sur la même ligne.
Exemple :
```

## [Magazines] html (3)

```text
Informatique

Systèmes & Technologies de l'Informatique

Classe : 4ème Sciences de l'Informatique
               HTML-CSS

                   TRANSITION

             TakiAcademy

Exercice              Pratique

          60 min 20 pts

Enregistrer votre travail dans un dossier qui porte votre nom dans le bureau

Créer les différents éléments représentés dans la maquette de la page index.html
CSS du body : couleur arrière :planlightcyan ; largeur 1100px ;

 L'entête

CSS : marge externe : 20px 0 10px 100px;

Image "bannière.png"

CSS : largeur: 900px, hauteur:200px

Zone de navigation                            Une section qui affiche les différentes page
                                              web(iframe)
CSS : marge externe gauche: 100px;            iframe

Largeur 15%, position à gauche                     • largeur: 60%;
Les liens de navigations(puces)                    • hauteur:400px;
Le lien accueil est un lien vers la page           • marge externe: 20px;
accueil.html

Le lien réservation est un lien vers la page
reservation.html

CSS

La liste(ul)

• Couleur d'arrière-plan: lightpink;

• Hauteur:400PX

• Position : inline-block

Les puces(li)
• Masquer les puces
• Centrés
• Marge exterieur:20px 25px 30px 0px
• Largeur: 100px
• Text-shadow:
• 1px 1px 2px bleu
• Couleur de l'arrière plan:#3498DB
• Police :Gill Sans MT
• Bordure jaune tiret

Les liens hypertexte (a)
• Centré
• Pas de soulignement
• Style:Gras
• Couleur:basique
• Changer la couleur lors du survol d la

    souris en rouge

Le pied de page
    ✓ Cité: <cite>R.W restaurant: le meilleur restaurant de la Tunisie</cite>

CSS

     • Centré
     • Marge externe : 10px 203px 10px 203px

Créer les différents éléments représentés dans la maquette de la page acceuil.html

Article contenant

     ✓   Titre : Restaurant
     ✓   Une liste ordonnée
     ✓   Un paragraphe Nous sommes heureux de vous retrouver !
     ✓   Image"creuvette.jpg"

CSS

Article

• Couleur de l'arrière-plan: au choix
• Police: 'Helvetica Neue'
• Italique
•
Titre

• text-shadow: 1px 1px 2px rgb(255, 0, 43),
• Couleur de l'arrire plan: #dbca34;
• Couleur: rgb(71, 51, 51)
• Centré,
• italique,
• taille 30px

 Phrase

•Gras ,
•couleur :rgb(196, 183, 8)

image:

• centré,marge:auto
• largeur:300PX
• hauteur:130px
• bordure coin 30px
• marge externe gauche 150px

en cliquant sur l’image une transition qui se déclenche après 0.5s et dure 2s double sa
taille de 1.5 fois

Créer les différents éléments représentés dans la maquette de la page reservation.html

   Body
  • Couleur rgb(241, 226, 216)
   Titre important

  CSS

  • Text sahdow: 1px 1px 2px rgb(0, 255, 34);
  • Arriere plan: rgb(245, 206, 201)
  • Italique
  • Gras
  • Taille :30px
  • Centré
   Légende

  CSS

  • Italic
  • Gras
  • Couleur: rgb(121, 12, 194)
  • Taille 20px
   Les ligne du tableau (td)

  CSS

  • Taille 20px
  • Italique
  • Gras
  • Couleur: rgb(89, 100, 41)
```

## [Magazines] html (4)

```text
Informatique

Systèmes & Technologies de l'Informatique

Classe : 4ème Sciences de l'Informatique
               HTML-CSS

                       iframe

             TakiAcademy

Exercice              Pratique

          60 min 20 pts

Il est demandé au candidat de :
Dans le but de favoriser les interactions sociales et de soutenir la préservation de
l’environnement, la municipalité d’une ville envisage de réaliser un projet qui
permettrait à un groupe d’habitants de participer d’une manière collaborative à
l’entretien des jardins publics. Chaque jardin est composé de 4 parcelles et chaque
habitant participant au projet sera chargé de l’entretien d’une ou de plusieurs
parcelles.

                                               Ressource

Copier les codes suivants dans les pages adéquates :

Dossier image contient les images suivantes :

La page stade.html

<body>
      <img src="stade.jpg"height="400"" width="400">

<body>

La page rose.html

<body>
      <img src="rose.jfif" height="400"" width="400">

</body>

La page resto.html

<body>                       height="400" width="400">
      <img src="resto.jfif"

</body>

La page Jardin.html

<body>
      <img src="jardin.jpeg" height="400"" width="400">

</body>

La page enfant.html

<body>
      <img src="enfant.jfif" height="400"" width="400">

</body>

La page affection.html contient

<body>

<fieldset>                                               "Jardin"><br><br>
<legend>Affectation</legend>
<div class="unJardin">

      <div class = "parcelles" id = "p1" >1</div>
      <div class = "parcelles" id = "p2" >2</div>
      <div class = "parcelles" id = "p3" >3</div>
      <div class = "parcelles" id = "p4" >4</div>
      <img id ="img1" src="parcelles.jpeg" alt =
</div>
</fieldset>

</body>

La page style.css contient

nav { width : 100%;
height : 30%;
background-color: #f2f6f7;}

section { width : 70%;
height : 450px;
float:left;
background-color : #e9f1f5;}

aside { width : 30%;
height : 450px;
float:right;
background-color : #e9f1f5; }

fieldset { width : 95%;
height : 97%; }

#img1 { width : 97%;
   height : 97%;}

.unJardin{ position: relative;}
#img1{height : 300px;}

        Création des documents Web

        a. Toutes les règles CSS doivent être enregistrées dans le fichier "mesStyles.css".
        b. Toutes les pages HTML doivent être reliées au fichier
        "mesStyles.css".

        Création de la page index du site

        a) Créer la page "index.html" tout en la reliant au fichier
        "mesStyles.css" afin de respecter la disposition ci-contre.

        Sachant que :
        ✓ L’élément <h1> contient le texte : "Jardinons
        ensemble"
        ✓ L’élément <nav> représente le volet de navigation et
        contient les liens hypertextes suivants(puces) :
        ▪ Inscription d’un membre (servira de lien vers "inscription.html").
        ▪ Affectation d’une parcelle (servira de lien vers "affectation.html").
        ✓ L’élément <section> représente la zone d’affichage des différentes pages web et
        contient par défaut la page "inscription.html".
        ✓ L’élément <aside> représente la zone d’affichage des différentes images et contient par
        défaut "jardin.html".
        ✓ L’élément <footer> représente le pied de page et contient les 2 paragraphes suivants

        Ajouter au fichier "mesStyles.css", les règles permettant d’appliquer aux éléments de cette
        page, les mises en forme spécifiées dans le tableau suivant :

Elément         Mise en forme

header, footer  Couleur arrière-plan :gris ; coueur :blanc
Les 2 iframes   largeur : 96%; hauteur : 97%;
image jardin    Filtre : inversement total des couleurs (100 %)

liste à puces (ul) Style de marqueur de la liste : masqué , Style du texte : italique

Liens(a)        Pas de soulignement

li              En survolant les liens une transition de 2s permet de doubler la taille des

                liens.

h1,nav          centré

2) Inscription d’un membre
a) Créer la page "inscription.html" qui permet la

saisie des données relatives à un nouveau

membre via le formulaire suivant :

b) Ajouter au fichier "mesStyles.css", les règles permettant d’appliquer aux éléments
de cette page, les mises en forme spécifiées dans le tableau suivant :

             Elément                           Mise en forme
             Les champs de saisie relatifs au  Couleur du texte : #009933
             nom, adresse email et les deux    Couleur de l’arrière-plan :
             mots de passe.                    #FFFFD8
                                               Marge intérieur des 4 côtés : 4px
3) la page affectation

Resto

Modifier a page affectation.html de tel sorte que chaque division servira un lien vert
une image qui s’affiche dans la zone qui se trouve dans aside :

En cliquant sur la division 1 : on affiche la page stade.html dans la zone aide avec un
titre contenant le mot ‘stade’

En cliquant sur la division 2 : on affiche la page rose.html dans la zone aide avec un
titre contenant le mot ‘rose’

En cliquant sur la division 3 : on affiche la page resto.html dans la zone aide avec un
titre contenant le mot ‘resto

En cliquant sur la division 4 : on affiche la page enant.html dans la zone aide avec un
titre contenant le mot ‘enfant’

Elément             Mise en forme
Parscrelle1         haut: 115px; gauche: 150px;
Parscrelle2         haut: 32px;gauche: 455px;
Parscrelle3         haut: 210px;gauche: 450px;
Parscrelle4         haut: 115px;gauche: 755px;
Les div 1 ,2 ,3 ,4  Position : absoute
                    Bordure coins 50%
                    Largeur :25px
                    Hauteur :25px
                    Centré, gras
                    Marge interne haut :5px
                    Couleur arrière-plan : rgba(255, 255, 0, 1)
```

## [Magazines] html

```text
Informatique

Systèmes & Technologies de l'Informatique

Classe : 4ème Sciences de l'Informatique

                         HTML-CSS

               Transform et filter

             TakiAcademy

Exercice               Pratique

          60 min 20 pts

Partie HTML                                                    Zone 1
   1) Créer la page "Index.html" comme illustrée ci-dessous  (iframe 1)

       Zone 2
     (iframe 2)

       • Zone1 contiendra la page "Menu.html" de largeur de 100% et hauteur de
               150px.

       • Zone2 contiendra par défaut la page "Accueil.html" de largeur de 100% et
               hauteur de 600px.et servira aussi à l’affichage des autres pages du site.

2) Créer la page "Menu.html" contenant les liens hypertextes suivants dans une
       division <nav>
            ▪ Accueil : servira de lien vers la page "Accueil.html" qui s'affiche dans la zone 2
            ▪ Galerie : servira de lien vers la page "Galerie.html" qui s'affiche dans la zone 2
            ▪ Inscription : servira le lien vers la page "Formulaire.html qui s'affiche dans la
                    zone 2

3) Créer la page "Accueil.html" :

        header

section  nav                             Article
                                   div
                                                  aside

footer

➢ Header contient un titre de niveau 1 : "Achat vêtements en ligne"

➢ Section contient :
  ✓ Article contient :
      • Div qui contient 2 paragraphes.
         Paragraphe1 "Trouvez la meilleure qualité des vêtements pour elle et lui dans
         notre boutique en ligne."
         Paragraphe2 Découvrez notre collection pour vos occasions.
      • Aside : qui contient l'image "achat"
  ✓ Nav: qui contient une liste avec les 3 éléments suivants : homme, femme et
     enfant.
➢ footer qui contient le paragraphe "Copyright Prénom et Nom 2026"

4) Dans la page Galerie :
  ➢ Une division main qui contient :
  ➢ Un titre de niveau 1: "Galerie"
  ➢ Un titre de niveau 3: "voici notre nouvelle collection"
  ➢ Insérer 4 figures avec figcaption pour chacune des images suivantes :
           ✓ Image "robe.jpg" avec figcaption"Robe"
           ✓ Image "veste.jpg" avec figcaption"veste"
           ✓ Image "pull.jpg" avec figcaption"pull"
           ✓ Image "chemise.jpg" avec figcaption"chemise"

5) Créer la page formulaire.html

Partie CSS de la page menu.html

    ✓ Body image d'arrière-plan "im2.jfif"
    ✓ Nav taille:xx-large, centré, marge interne 25px.
    ✓ Les liens hypertexte marge interne :15px,non souligné, couleur: noir
    ✓ Lorsqu'on clique sur le lien la couleur devient en rouge.

Partie CSS de la page galerie.html

    ✓ Body centré
    ✓ Le titre de niveau 1 couleur blue
    ✓ Toutes images qui se trouve dans les figures : hauteur : 300px et largeur :300px.
    ✓ Les figures display : inline-block, marge interne : 20px, arrière-plan : fuchsia.
    ✓ Les figcaption : 150%;
    ✓ Lors du survol de la souris sur l'image Robe, un filtre qui inverse les couleurs à 80% est

        émis.
    ✓ Lors du survol de la souris sur l'image veste, diminuer l'opacité de 70%
    ✓ Lors du survol de la souris sur l'image pull, un zoom de 1.5 est effectué.
    ✓ Lors du survol de la souris sur l'image chemise, une déformation de 20deg est effectuée.

Partie CSS de la page accueil.html

    ✓ Image position absolue, droite :50px, haut:70px, bordure coin:50% 0;
    ✓ header : position absolue, largeur : 100%, hauteur:100px, couleur arrière plan: salmon,

        couleur:blanc.
    ✓ Section : position absolue de haut :100px, largeur 100%, hauteur:500px, couleur arrière

        plan: rgb(241,234,225).
    ✓ Nav: position absolue de haut : 20%, hauteur:200px, largeur:20%, couleur arrière plan:

        lightslategrey, bordure coins: 0px 50% 50% 0px
    ✓ footer : position absolue de bas :0px, hauteur:50px, largeur:100% couleur arrière plan:

        rgb(202,177,226)
    ✓ article : position absolue de droite:10px, hauteur:300px, largeur:69% marge externe

        haut:10px; couleur arrière-plan: rgb(202,177,226)
    ✓ div: position:abolue, hauteur:300px, largeur: 65%,marge externe haut: 80px, taille:

        1.5em, gras.

Partie CSS de la inscription.html

    ✓ body{ariere plan: lightslategrey}
    ✓ tableau{largeur: 100%; bordure: 0px; border-collapse: collapse;}
    ✓ legend{couleur:purple;taille: x-large;style: italic;}
    ✓ bouton{largeur: 150px; hauteur: 30px; bordure coins: 10px; border-width:1px; couleur:

        blue;}
    ✓ En survolant les boutons, la couleur de l’arriere plan change en lightcoral
    ✓ fieldset{couleur arrière plan: lightgrey; couleur de la bordure: blue; bordure coin: 10px;}
```

## [Magazines] introduction - Correction

```text
Informatique

   Systèmes & Technologies de l'Informatique

   Classe : 4ème Sciences de l'Informatique

                       JavaScript
Boite de saisie et les fonctions prédéfinies

               TakiAcademy

Exercice 1  15 min 5 pts

x=Number(prompt("DONNER UN NOMBRE"));
c=x*x;
alert("le carre:"+c);
document.write("le carre de x ="+c);

    Exercice 2 10 min 5 pts

let x=Number(prompt("DONNER UN NOMBRE"));
if(x%2==0)

 {
        alert("pair");

 }
 else
 {

        alert("impair");
 }

document.write("bonjour ")
 }

  Exercice 3 10 min 5 pts

                                                         .

c=prompt("Donner un caractère");
if ((c>="A" && c<="Z") ||(c>="a" && c<="z"))
{

      alert("lettre")
}
else if((c>="0" && c<="9"))
{

      alert("chiffre")
}
else
{

      alert("symbole")
}

     Exercice 4 10 min 5 pts

 x=Number(prompt("x="));
 p=1;
 for(i=1;i<=x;i++)
 {

        p=p*i;
 }
 alert(p);

    Exercice 5 10 min 5 pts

do{
      x=Number(prompt("x="))

} while(x<=0) /* le contraire */

x=Number(prompt("x="))
while (!(x>0))
{

      x=Number(prompt("x="))
}

Exercice 6 30 min 10 pts

1. Les méthodes prédéfinies sur l’objet « Number »

        Nom                        Rôle                                Exemple
Number(ch)      Convertir une chaine en nombre
                                                            Number("10") = 10
isNaN(x)        Retourne « Vrai » si la valeur de x         Number("10.33")= 10.33
                n’est pas numérique et « Faux » si          Number("15a") = NaN
String(X)       elle est numérique.                         isNaN("ahmed") = true
parseInt(ch)    Convertir un nombre en chaine               isNaN("25") = false

parseFloat(ch)  Convertie une chaine en entier              x = 123
                                                            String(x) = "123"
                Convertie une chaine en réel                parseInt ("4") 4
                                                            parseInt ("4B") = 4
                                                            parseInt ("B4") = NaN
                                                            parseFloat ("10.33") =10.33
                                                            parseFloat ("1.6T") =1.6

2. Les méthodes prédéfinies sur l’objet « Str »

           Nom                          Rôle                          Exemple
ch.length
Ch[i]                  retourne la longueur d’une           ch="javascript"
Ch1.indexOf(ch2,p)     chaîne de caractères ch ou 0 si      ch.length = 10
                       elle est vide
Ch.lastIndexOf(ch1,p)  Retourne le caractère d’une          ch="javascript"
ch.substring(d, f)     chaîne ch dont le rang i Ch[i]       ch[3] = "a"
                                                            ch="javascript"
                       Retourne la première position        ch.indexOf("a",0) = 1
                       d’une chaîne2 dans une chaîne1       ch.indexOf("a") = 1
                       de caractères donnée si elle         ch.indexOf("a",3)=3
                       existe ou -1 dans le cas contraire.
                       La recherche commence par            Ch="javascript"
                       l'indice p                           Ch.lastIndexOf("a")=3
                       Retourne la position de la           Ch.lastIndexOf("a",2)=1
                       dernière occurrence de ch1 dans      ch="08/03/2021"
                       ch a partir de p                     ch.substr(3,2) = "03"

                       Retourne une sous-chaîne de ch
                       de la position d à la position f
                       (non incluse).

ch.replace(v1,v2)    Permet de remplacer une valeur     ch="Bonjour"
                     spécifiée v1 par une autre valeur  ch=ch.replace("jour","soir")
ch.toUpperCase()     v2 dans une chaîne ch.             ch ="Bonsoir"
ch.toLowerCase()                                        ch="Jour"
Ch.trim()            Permet de convertir une chaîne     ch.toUpperCase() = "JOUR"
                     ch en majuscule.ch.upper()         ch="JOUR"
String.fromCharCode                                     ch.toLowerCase() = "jour"
(num1, num2…numN)    Permet de convertir une chaîne     Ch=" jour "
                     ch en minuscule. ch.lower()        Ch.trim() = "jour"

                     Supprimer tous les espaces au      String.fromCharCode(65,66,97)
                     début et a la fin de ch
                                                        ABa
                     Retourne une chaine formée par
                     la concaténation des résultats de
                     convention des codes ASCII

3. Les méthodes prédéfinies sur l’objet « Math »

Nom                  Rôle                                           Exemple

Math.round(x)  Retourne l’arrondi (entier) du réel  y = Math.round(3.7)
               x passé en paramètre.                y = 4
                                                    y = Math.round(2.5)
Math.trunc(x) Retourne la partie entière de x       y =3
                                                    x = Math.trunc (2,3) ➔
Math.sqrt(x)   Retourne la racine carrée du réel x  x = 2
Math.abs(x)    (x≥0).                               y = Math.sqrt(9) ➔ y = 3
Math.random()  Retourne la valeur absolue du réel
               x.                                   y = Math.abs(-5) ➔ y = 5
               Retourne un nombre aléatoire
                                                    y = Math.random()
               compris entre 0 et 1 (1 exclus)      y = 0.235

4. Les méthodes prédéfinies sur l’objet « Date »

        Nom                              Rôle                                  Exemple
new Date()       Crée un nouvel objet date avec la date et
new Date(ch)     l'heure actuelles.                            d = new Date()
d.toString()                                                   d = Mon Mar 08 2024
d.getFullYear()  Retourne un objet Date à partir d'une chaîne  11:20:58 GMT+0100
d.getMonth()     de caractères ch représentant une date.       ch="2024-11-10 22:12:09"
d.getDate()                                                    d=new Date(ch)
d.getHours()
                 Convertit la date en une chaîne.              y = d.toString()
                                                               y = " Mon Mar 08 2024
                 Renvoie l'année (quatre chiffres) de la date  11:20:58 GMT+0100"
                 spécifiée.                                    d = new Date()
                                                               y = d.getFullYear() ➔ 2026

                 Renvoie le mois (de 0 à 11) pour la date d = new Date()
                 spécifiée (janvier est 0, février est 1, …). m = d.getMonth() ➔ 00

                 Renvoie le jour du mois (de 1 à 31) pour la   d = new Date()
                 date spécifiée.                               jm = d.getDate() ➔ 31

                 Renvoie l'heure (de 0 à 23) de la date et de  d = new Date()
                 l'heure spécifiées.                           h = d.getHours() ➔ 12
```

## [Magazines] introduction

```text
Informatique

   Systèmes & Technologies de l'Informatique

   Classe : 4ème Sciences de l'Informatique

                       JavaScript
Boite de saisie et les fonctions prédéfinies

               TakiAcademy

Exercice 1  15 min 5 pts

          1) Créer une page web nommé calcul.html
          2) Créer une page Java Script nommé calcul.js
          3) Relier la page html avec la page Java Script
          4) Ecrire un script Java Script qui permet de saisir dans une boite d’alerte un

              nombre x.
          5) Afficher dans une boite d’alerte le carré de x.
          6) Afficher dans la page web calcul.html le double de x.

    Exercice 2 10 min 5 pts

Ecrire un code « JavaScript » permettant de saisir un entier puis de déterminer s’il est
pair ou impair.

    Exercice 3 10 min 5 pts

Ecrire un code « JavaScript » permettant d’affiche la nature d’un caractère (Lettre, Chiffre
ou Symbole) correspondant à une touche saisie.

     Exercice 4 10 min 5 pts

Ecrire un code « JavaScript » permettant d’afficher la factoriel d’un entier saisie par le
clavier.

     Exercice 5 10 min 5 pts

Ecrire un code « JavaScript » permettant de lire un nombre >0.
Utiliser la structure itérative Répéter puis la structure itérative tant que.

Exercice 6 30 min 10 pts

1. Les méthodes prédéfinies sur l’objet « Number »

          Nom                                Rôle                                Exemple
Number(ch)           Convertir une chaine en nombre
                                                                    Number("10") = ………….
isNaN(x)             Retourne « Vrai » si la valeur de x n’est pas  Number("10.33")= ………….
                     numérique et « Faux » si elle est numérique.   Number("15a") = ………….
                                                                    isNaN("ahmed") = ………….
                                                                    isNaN(“25”) = ………….

String(X)            Convertir un nombre en chaine                  x = 123
parseInt(ch)         Convertie une chaine en entier                 String(X) = ………….
parseFloat(ch)       Convertie une chaine en réel
                                                                    parseInt ("4") = ………….
                                                                    parseInt ("4B") = ………….
                                                                    parseInt ("B4") = ………….
                                                                    parseFloat ("10.33") = …….
                                                                    parseFloat ("1.6T") = …….

2. Les méthodes prédéfinies sur l’objet « Str »

          Nom                               Rôle                                Exemple
ch.length
Ch[i]                retourne la longueur d’une chaîne de           ch="javascript"
Ch1.indexOf(ch2,p)   caractères ch ou 0 si elle est vide            ch.length = ………….
                     Retourne le caractère d’une chaîne ch dont le  ch="javascript"
Ch.lastIndexOf(ch1,  rang i Ch[i]                                   ch[3] = ………….
p)                   Retourne la première position d’une chaîne2    ch="javascript"
ch.substring(d, f)   dans une chaîne1 de caractères donnée si elle  ch.indexOf("a",0) = ………….
ch.replace(v1,v2)    existe ou -1 dans le cas contraire.            ch.indexOf("a") = ………….
                     La recherche commence par l'indice p           ch.indexOf("a",3)= ………….
ch.toUpperCase()     Retourne la position de la dernière            Ch="javascript"
ch.toLowerCase()     occurrence de ch1 dans ch a partir de p        Ch.lastIndexOf("a")=………….
Ch.trim()                                                           Ch.lastIndexOf("a",2)= ………
String.fromCharCode  Retourne une sous-chaîne de ch de la           ch="08/03/2021"
(num1, num2…numN)    position d à la position f (non incluse).      ch.substring(3, 5)………….
                     Permet de remplacer une valeur spécifiée v1    ch="Bonjour"
                     par une autre valeur v2 dans une chaîne ch.    ch=ch.replace("jour","soir")
                                                                    ch =………….
                     Permet de convertir une chaîne ch en           ch="Jour"
                     majuscule.ch.upper()                           ch.toUpperCase() =………….
                     Permet de convertir une chaîne ch en           ch="JOUR"
                     minuscule. ch.lower()                          ch.toLowerCase() = ………….
                     Supprimer tous les espaces au début et a la    Ch=" jour "
                     fin de ch                                      Ch.trim() = ………….
                     Retourne une chaine formée par la              String.fromCharCode(65,66,97)
                     concaténation des résultats de convention      =………….
                     des codes ASCII

3. Les méthodes prédéfinies sur l’objet « Math »

Nom                                   Rôle                                Exemple

Math.round(x)    Retourne l’arrondi (entier) du réel x         y = Math.round(3.7)
                 passé en paramètre.                           y = ………….
Math.trunc(x)                                                  y = Math.round(2.5)
Math.sqrt(x)     Retourne la partie entière de x               y =………….
                 Retourne la racine carrée du réel x (x≥0).    x = Math.trunc (2,3) ➔
                                                               x = ………….
                                                               y = Math.sqrt(9) ➔ y = ………….

Math.abs(x)      Retourne la valeur absolue du réel x. y = Math.abs(-5) ➔ y = ………….

Math.random()    Retourne un nombre aléatoire compris y = Math.random()

                 entre 0 et 1 (1 exclus)                       y = ………….

4. Les méthodes prédéfinies sur l’objet « Date »

        Nom                              Rôle                                  Exemple
new Date()       Crée un nouvel objet date avec la date et
new Date(ch)     l'heure actuelles.                            d = new Date()
d.toString()                                                   d = Mon Mar 08 2024 11:20:58
d.getFullYear()  Retourne un objet Date à partir d'une chaîne  GMT+0100
d.getMonth()     de caractères ch représentant une date.       ch="2024-11-10 22:12:09"
d.getDate()                                                    d=new Date(ch)
d.getHours()
                 Convertit la date en une chaîne.              y = d.toString()
                                                               y = " Mon Mar 08 2024 11:20:58
                 Renvoie l'année (quatre chiffres) de la date  GMT+0100"
                 spécifiée.                                    d = new Date()
                                                               y = d.getFullYear() ➔ ………….

                 Renvoie le mois (de 0 à 11) pour la date d = new Date()

                 spécifiée (janvier est 0, février est 1, …).  m = d.getMonth() ➔ ………….

                 Renvoie le jour du mois (de 1 à 31) pour la d = new Date()

                 date spécifiée.                               jm = d.getDate() ➔ ………….

                 Renvoie l'heure (de 0 à 23) de la date et de d = new Date()

                 l'heure spécifiées.                           h = d.getHours() ➔ ………….
```

## [Magazines] Magazine HTML& CSS exercices d'application correction (2)

```text
Systèmes & Technologies de

                l’Informatique

       Bac Sciences de l’informatique

Série : HTML, CSS & JS Exercices d’applications
                    Avancés (Correction)
                          TakiAcademy

Exercice 1  30 min

Ecrire un code JavaScript qui permet de générer une chaîne alphabétique ch de 10
caractères aléatoirement.

Ajouter le code HTML, CSS et JAVASCRIPT nécessaire pour avoir l’affichage de la chaine
de l’exercice précédent comme suit :

                                                    Code JavaScript

<script>
   for(i=0; i<10; i++)
   { /*genration d'un caractère */
       do{
          x=Math.trunc(Math.random()*150);
       }while ((x<65 || x>90) && (x<97 || x>122));
          /*chr de x*/
          c=String.fromCharCode(x);
          /* generation du'un code couleur*/
          couleur="";
           for(j=0;j<6;j++)
              {

            do{ y=Math.trunc(Math.random()*100);
                    }while ((y<48 || y>56) && (y<65 || y>70));
                     a=String.fromCharCode(y);
                     couleur+=a; }

              /*affichage du caractère avec un code couleur différent*/
      document.write("<div style='background-color:#"+couleur+";'>"+c+"</div>"); }
</script>

                                                            CSS

<!--code css sans fichier externe-->
   <style>
   div{
   border:2px solid black;
   display: inline-block;
   border-radius: 20px;
   margin:20px;
   width:120px;
   height:120px;
   font-size: 90px;
   text-align: center;
   color:white; }
   </style>

   Exercice 2 60 min

   Ecrire les codes HTML et CSS qui permettent de réaliser le tableau suivant en se
référant à la question proposée ci-dessous

    1. Créer le formulaire ci-dessous.
    2. Initialement les champs à calculer et le bouton "valider" doivent être désactiver.
    3. Les champs X et Y doivent être initialement en lecture seule.
    4. Si l’utilisateur clique sur le bouton "Commencer" sans remplir le nom, le prénom et

         la classe, un message d’erreur apparait.
    5. Si l’utilisateur clique sur le bouton "Commencer" et tous les champs sont remplis,

         on affiche le temps de commencement du jeu, les champs à calculer et le bouton
         "valider" s’activent et on génère deux valeurs aléatoires entre 1 et 40 dans X et Y.
    6. L’utilisateur prend son temps pour calculer les opérations demandées.
    7. Une fois terminé, l’utilisateur clique sur le bouton "Valider" alors :

                        • On affiche le temps final
                        • On affiche le nombre bonnes réponses
                        • On désactive le bouton "Valider"
                        • On affiche le temps de jeu en secondes.

                                                          HTML

<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN"
"http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<html xmlns="http://www.w3.org/1999/xhtml">
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8" />
<title>Document sans nom</title>
<link rel="stylesheet" href="style.css">
<script src="page.js"></script>
</head>

<body>
<main>

 <form id="form1" name="form1" method="post" action="">
   <p id="titre">Jeu de calcul mental

 </p>
   <fieldset>

<legend>JEU</legend>
 <p>
   <label>Nom
     <input type="text" name="nom" id="nom" />
   </label>
   <label>Prénom
     <input type="text" name="pre" id="pre" />
   </label>
   <label>Classe
     <select name="cl" size="1" id="cl">
       <option>Choisir Votre Classe</option>
       <option>4SI</option>
       <option>4Math</option>
       <option>4Sc</option>
       <option>4Eco</option>
       <option>4Lettre</option>
       <option>4Tech</option>
     </select>
   </label>
 </p>
 <p>
   <div class="commence">
     <input type="button" name="bt2" id="bt2" value="Commencer" onclick="jouer()" />
   </div>
 </p>

 <section>
   <p>
     <label>X
       <input type="text" name="x" id="x" readonly/>
     </label>
     <label>Y

   <input type="text" name="y" id="y" readonly/>
         </label>

       </p>
       <p id="msg">Calculer</p>
       <p><label for="">X+Y=</label>

         <input type="text" name="som" id="som" disabled/>
       </p>
       <p><label for="">X-Y =</label>

         <input type="text" name="sou" id="sou" disabled />
       </p>
       <p><label for="">X*Y=</label>

         <input type="text" name="mul" id="mul" disabled />
       </p>
     </section>
     <section>
       <p class="lab">Vous avez commencé votre jeu</p>
       <div id="h"></div><div id="m"></div><div id="s"></div>
       <p class="lab">Vous avez terminé votre jeu</p>
       <div id="hh"></div><div id="mm"></div><div id="ss"></div>
       <p class="lab">Vos bonnes réponses /3</p>
       <div id="reponse"></div>
       <div id="difference" hidden></div>

     </section>
          <div>
            <input type="button" name="bt1" id="bt1" value="Valider" class="commence"

onclick="resultat()" disabled />
          </div>

   </fieldset>
 </form>
</main>
</body>
</html>

                                                       Javascript

function generer(){
   do{
       n=Math.trunc(Math.random()*50);
   }while(n<1 || n> 40);
   return n;

}
function jouer(){

   nom=document.getElementById("nom").value;
   pre=document.getElementById("pre").value;
   c=document.getElementById("cl").selectedIndex;

   if(nom=="" || pre=="" || c==0)

       alert("les champs ne doivent pas être vide");

          else
          {

              t1=new Date();
              document.getElementById("h").innerHTML=t1.getHours();
              document.getElementById("m").innerHTML=t1.getMinutes();
              document.getElementById("s").innerHTML=t1.getSeconds();
              document.getElementById("som").disabled=false;
              document.getElementById("sou").disabled=false;
              document.getElementById("mul").disabled=false;

              document.getElementById("x").value=generer();
              document.getElementById("y").value=generer();
              document.getElementById("bt1").disabled=false;
              }
}

function resultat(){
   t2=new Date();
   document.getElementById("hh").innerHTML=t2.getHours();
   document.getElementById("mm").innerHTML=t2.getMinutes();
   document.getElementById("ss").innerHTML=t2.getSeconds();

   x=document.getElementById("x").value;
   y=document.getElementById("y").value;
   r1=parseInt(x)+parseInt(y);
   r2=parseInt(x)-parseInt(y);
   r3=parseInt(x)*parseInt(y);
   var s=0;
   if(document.getElementById("som").value==r1)

       s++;
   if(document.getElementById("sou").value==r2)

       s++;
   if(document.getElementById("mul").value==r3)

       s++;

   document.getElementById("reponse").innerHTML=s;
   document.getElementById("difference").hidden=false;
   document.getElementById("difference").innerHTML="Vous avez jouez pendant:"+
Math.trunc((t2-t1)/1000)+" Secondes";
   document.getElementById("bt1").disabled=true;
   document.getElementById("som").disabled=false;
   document.getElementById("bt1").style.backgroundColor="#d2d2d8";

}

                                                           CSS

body{
   background-image: url("fumé.gif");

}
main{

   width:60%;
   height:500px;
   margin:auto;
   }
#titre{
   font-size: 75px;
   background-color:rgb(7, 125, 36);
   color:white;
   width: 100%;
   height:90px;
   border: solid 3px black;
   text-align: center;
   border-radius: 20px;
   text-transform: uppercase;
   box-shadow: 3px 3px 30px 3px white;
}
#msg{
   font-size: 40px;
   color:white;
   font-weight: bold;
   margin-left: 10px;
  }
fieldset{
   border: solid 3px black;
   background-color:rgb(99, 201, 16);
   border-radius: 20px;
   box-shadow: 3px 3px 30px 3px white;}

legend{
   font-size: 75px;
   color: white;
   background-color:rgb(99, 201, 16);
   width:350px;
   text-align: center;
   border-radius: 30% 30% 0px 0px;
   border: 3px rgb(8, 73, 5) solid;
   box-shadow: 3px 3px 20px 3px black;

}
label{

   color: black;
   font-size: 30px;
   margin-left: 10px;
}
input{
   width:200px;
   height:40px;
   border-radius: 10px;
   text-align: center;
   font-size: 25px;
   font-weight: bold;
}
select{
   width:300px;
   height:40px;
   border-radius: 10px;
   text-align: center;
   font-size: 25px;
   font-weight: bold;
}

.commence{

margin-left: 40%;
}
#bt1{

   background-color: navy;
   color:white;
}
#bt2{
   background-color:rgb(21, 121, 215);
   color:white;
}
section{
   border: solid 1px black;
   width:45%;
   height:400px;
   border-radius: 20px;
   margin-bottom: 10px;
   margin-left: 35px;
   display: inline-block;
   vertical-align: top;
   box-shadow: 3px 3px 30px 3px black;
}
#x,#y{
   width:120px;
}
.lab{
   font-size: 30px;
   margin-left:20px;
   font-weight: bold;
   margin-top: 10px;
   margin-bottom: 10px;
   color: white;}

#h,#m,#s,#hh,#mm,#ss,#reponse
{

   border: 2px solid black;
   width:20%;
   height:60px;
   display: inline-block;
   margin-left: 20px;
   border-radius: 20px;
   background-color:darkgreen;
   margin-top: 5px;
   color:white;
   text-align: center;
   font-size:50px ;
}
#difference{
   position: absolute;
   left: 650px;
   top:175px;
   border: 2px solid rgb(226, 10, 10);
   background-color: rgb(226, 10, 10);
   text-align: center;
   width:800px;
   height:60px;
   border-radius: 20px;
   color:white;
   font-weight: bold;
   font-size: 40px;
}
```

## [Magazines] Magazine HTML& CSS exercices d'application correction

```text
Systèmes & Technologies de

              l’Informatique

    Bac Sciences de l’informatique

Série : HTML&CSS Exercices d’application
                        (Correction)
                       TakiAcademy

Exercice 1  60 min

On se propose de créer la page ci-dessous en se basant sur les questions décrites
dans le tableau qui suit :

Questions                                       Descriptions

       Objets        Bordure 2 pixels noir, Hauteur 150 pixels, Largeur 90%, Angle bordure
                     20 pixels, Couleur arrière-plan #44739E, Marge externe gauche 5%,
 Header              Marge externe droit 5%, Marge externe bas 40 pixels, Marge externe
 Texte dans header   haut 100 pixels, Marge interne 20 pixels.
                     Alignement centré, taille 100 pixels, couleur blanche, gras, en
 Carrés dans header  majuscule, Flotter le mot "HTML" à gauche et le mot "CSS" à droite.
                     Taille 100 pixels en largeur et hauteur, arrière-plan de couleur
                     #020928, bordure blanche de taille 2 pixels, une rotation de 45
                     degrés, position 150 pixels haut, gauche de 48% et 52 % respective
                     avec une position absolue.
                     En survolant chacun des deux carrés une rotation de 360 degrés
                     s’effectue.

      Objets                                      Descriptions

Section               Bordure 2 pixels noir, Hauteur 340 pixels, Largeur 90%, Angle
                      bordure 20 pixels, Couleur arrière-plan #44739E, Marge externe
Aside (bloc gauche)   gauche 5%, Marge externe droit 5%, Marge externe bas 20 pixels,
Article (bloc droit)  Marge interne 20 pixels.
Figure                Bordure 2 pixels noir, Hauteur 330 pixels, Angle bordure 20 pixels,
Image                 Largeur 35%, Couleur arrière-plan #A3B4C8, Marge externe droit 10
                      pixels, Alignement vertical haut.
Figcaption            Bordure 2 pixels noir, Hauteur 330 pixels, Angle bordure 20 pixels,
                      Largeur 63%, Couleur arrière-plan #022E51, Alignement vertical
Paragraphe dans       haut.
article               L’image : image de votre choix
Image arrière-plan    Largeur 95%, Hauteur 200px, Marge externe gauche 10 pixels, Marge
page                  externe droit 10 pixels, Marge externe bas 10 pixels, Angle bordure
                      5 pixels, Bordure 2 pixels noir ridge, Opacité 20%.
                      En survolant l'images avec le pointeur de la souris, ils gardent les
                      mêmes propriétés sauf l’opacité qui devient 100%.
                      Remplacer Nom Prénom par votre nom et prénom.
                      Largeur 95%, Hauteur 80 pixels, Marge externe gauche 10 pixels,
                      Marge externe droit 10 pixels, Bordure 2 pixels noir ridge, Angle
                      bordure 5 pixels, Alignement texte centré, Couleur arrière-plan
                      #094ebd, Couleur texte blanc, en gras, police "Georgia".
                      Largeur 93%, Hauteur 250 pixels, Marge interne 20 pixels,
                      Alignement texte justifié, Couleur blanche, Taille police 25 pixels,
                      dépassement texte auto, indentation texte 40 pixels, texte de droite
                      à gauche.
                      Insérer une image de votre choix
                      Image en plein écran
                      Sans répétition

Correction
Page.HTML

<!DOCTYPE html>
<html lang="en">
<head>

   <meta charset="UTF-8">
   <meta http-equiv="X-UA-Compatible" content="IE=edge">
   <meta name="viewport" content="width=device-width, initial-scale=1.0">
   <title>Document</title>
   <link rel="stylesheet" href="forme.css" />
</head>
<body>
   <header id="tete">

       <p id="titre">
       <span class="html">HTML</span>
       <span class="css">CSS</span></p>
       <div id="d1"></div><div id="d2"></div></header>
       <section id="sect">

          <aside id="as">
          <figure>

                 <img src="TakiAcademy.png">
                  <figcaption><p>TAKI ACADEMY</p>

                     <p>NOM ET PRENOM</p></figcaption></figure></aside>

       ‫>"‪<article id="art‬‬

         ‫تقي أكاديمي هي أوّل منصّة تعليميّة عبر الإنترنت في تونس )منذ ‪ )2013‬موجّهة لتلامذة الابتدائي >"‪<p id="par‬‬
‫والأساسي والثّانوي، نقدّم دروس دعم في شكل فيديوهات مسجّلة لشرح كلّ دروس البرنامج الدّراسي وحصصا مباشرة تفاعليّة تحت‬
‫>‪.<br‬إشراف ثلّة من الأساتذة والمربّين من ذوي الخبرة من كامل أنحاء الجمهورية‬

       ‫>‪.<br‬توفّر منصّة تقي أكاديمي عروضا متنوّعة للأقسام كافّة )ابتدائي وأساسي وثانوي( ولجميع المستويات بأسعار مناسبة‬

       ‫>‪<br‬كيف أسجّل في المنصّة ؟‬

       ‫أدخل للصفحة الرئيسية من الموقع ثمّ اضغط على "ابدأ الآن". أضِف بياناتك الخاصة مع ‪ Taki Academy‬للتسجيل في‬
‫كتابة رقم الهاتف الخاص بك )سوف نرسل لك رسالة على رقمك لاستكمال التسجيل, احرص على أن يكون الرقم صحيحا‪ .)‬ثم اضغط‬
‫>‪. </p‬على "تسجيل" وابدأ رحلتك نحو النجاح‬

       ‫>‪</article></section‬‬

‫>‪</body‬‬

‫>‪</html‬‬

‫‪Correction‬‬
‫‪Forme.css‬‬

‫‪#tete‬‬                          ‫}‪#titre‬‬
‫}‬                                 ‫;‪text-align: center‬‬
                                  ‫;‪color: white‬‬
   ‫;‪border: 2px black solid‬‬       ‫;‪font-weight:bold‬‬
   ‫;‪height:150px‬‬                  ‫{ ;‪text-transform: uppercase‬‬
   ‫;‪width:90%‬‬
   ‫;‪border-radius:20px‬‬         ‫} ‪.html‬‬
   ‫;‪background-color: #44739e‬‬        ‫;‪float:left‬‬
   ‫;‪margin-left: 5%‬‬                  ‫;‪font-size: 100px‬‬
   ‫;‪margin-right: 5%‬‬
   ‫;‪margin-bottom: 40px‬‬        ‫{‬
   ‫;‪margin-top: 100px‬‬          ‫} ‪.css‬‬
   ‫;‪padding: 20px‬‬
‫{‬                                 ‫;‪float:right‬‬
                                  ‫;‪font-size: 100px‬‬
                               ‫{‬

div{                              #sect
   width:100px;                   {
   height: 100px;
   background: #020928;              border: 2px black solid;
   border: 2px white solid;          height:340px;
   transform: rotate(45deg);         width:90%;
   top:150px;                        border-radius:20px;
   transition: 3s all;               background-color: #44739e;
                                     margin-left: 5%;
}                                    margin-right: 5%;
#d1{                                 margin-bottom: 15px;
                                     padding: 20px;
   position:absolute;             }
   left:48%;                      #as
}                                 {
#d1:hover{                           border: 2px black solid;
                                     height:330px;
       transform:rotate(360deg);     border-radius:20px;
}                                    width:35%;
#d2{                                 background-color: #A3B4C8;
                                     margin-right: 10px;
   position:absolute;                vertical-align: top;
   left:52%;                         display: inline-block;
}                                 }
#d2:hover{
   transform:rotate(360deg);
}

#art                               figcaption
{                                  {

   border: 2px black solid;           width: 95%;
   height:330px;                      height:80px;
   border-radius:20px;                margin-left: 10px;
   width:63%;                         margin-right: 10px;
   background-color: #022E51;         border: 2px black ridge;
   vertical-align: top;               border-radius:5px;
   display: inline-block;             text-align: center;
}                                     background-color: #094ebd;
img{                                  color: white;
   width:95%;                         font-weight: bold;
   height:200px;                      font-family: Georgia;
   margin-left: 10px;                  }
   margin-right: 10px;             #par
   margin-bottom: 10px;                {
   border-radius:5px;
   border: 2px black ridge;               width:93%;
   opacity:20%;                           height:250px;
}                                         padding: 20px;
img:hover                                 text-align: justify;
{                                         color:white;
opacity:100%; }                           font-size: 25px;
body                                      overflow: auto;
{                                         text-indent: 40px;
background-image: url("bkg.jpg");         direction: rtl;
background-size: cover;               }
background-repeat: no-repeat;}

   Exercice 2 60 min

Ecrire les codes HTML et CSS qui permettent de réaliser le tableau suivant en se
référant à la question proposée ci-dessous

      ➢ Tableau (sans entête) : bordure 1pixel couleur noir solid, alignement centré
           des cellules

      ➢ Bordures : fusionnées (collapse)

table width="50%">                     <tr>
 <tr>                                     <td height="100" >boutons</td>
   <td height="100" colspan="4">HTML      <td rowspan="2">insérer un

&amp; CSS</td>                         formulaire</td>
 </tr>                                  </tr>
 <tr>                                   <tr>
<td width="24%" height="64">Menu</td>     <td><p>téléphone</p>
   <td colspan="2" rowspan="2"            <p>(+216) 99 99 88 77</p></td>
                                          <td width="22%"><p>Adresse</p>
>images</td>                              <p>Sousse</p>
   <td width="32%">Formulaire</td>        <p>Monasti</p>
                                          <p>Mahdia</p></td>
 </tr>                                    <td width="22%">Video</td>
                                        </tr></table>

Utiliser le tableau ci-dessus pour créer une page Web comme présenté ci-dessous

Indications pour réaliser cette page  Descriptions
          Objets

Boutons     Changent de couleur de fond en les survolant,
            Ajouter des liens aux boutons vers des cours intéressants sur le Web.

Vidéo       Contient un IFRAME qui affiche soit un vidéo importer ou un lien vers
            un vidéo sur YouTube.
Formulaire  Utiliser un formulaire quelconque déjà crée auparavant, appliquer
L’image     quelques mises en forme sur les champs.
Téléphone   Utiliser une image importée depuis Internet ou autre source.
            Doit être un URL vers le service téléphonique.

Adresse     Doit être une liste, améliorer les puces en insérant des puces sous
            forme d’icônes significatives (une petite maison par exemple).

Tableau     Eliminer les bordures du tableau et des cellules déjà créer
Titre       auparavant.
            Agrandir le titre "HTML & CSS" pour qu’il soit bien lisible et centré
            dans le cadre de haut

Résultat final

Correction
Pagetab.HTML

<!DOCTYPE html>                               <tr>
<html>
<head>                                          <td width="24%" height="100px"
<meta http-equiv="Content-Type"              class="menu">Menu</td>
content="text/html; charset=utf-8" />
<title>Document sans nom</title>                <td colspan="2" rowspan="2"
<link rel="stylesheet" href="tabstyle.css">  id="image"><img src="logo-html5-
</head>                                      css3.png"></td>
<body>
<table class="milieu">                       <td width="32%"
                                             class="menu">Formulaire</td>
 <tr>
   <td height="117" colspan="4"               </tr>

id="entete">HTML &amp;                       <td height="134" id="bouton">
CSS</td> </tr>
                                             <a
                                             href="https://developer.mozilla.org/fr
                                             /docs/Learn/Getting_started_with_th
                                             e_web/HTML_basics">

                                             <div class="bt">HTML</div></a>

<a                                                    <ul>
href="https://developer.mozilla.org/fr/doc
s/Learn/Getting_started_with_the_web/C                   <li>Sousse</li>
SS_basics">
                                                         <li>Monastir</li>
         <div class="bt">CSS</div>
                                                         <li>Mahdia</li>
       </a>
                                                      </ul>
<a
href="https://developer.mozilla.org/fr/doc        </td>
s/Learn/Getting_started_with_the_web/Ja
vaScript_basics">                              <td width="22%"><iframe
                                               src="https://www.youtube.com/embed/
       <div class="bt">JAVASCRIPT</div>        Y80juYcu3ZI" title="COURS
                                               COMPLET HTML ET CSS [1/71] -
     </a></td>                                 Présentation du cours"
                                               frameborder="0" allow="accelerometer;
<td rowspan="2"><iframe                        autoplay; clipboard-write; encrypted-
src="formulaire.html"></iframe></td>           media; gyroscope; picture-in-picture;
                                               web-share" referrerpolicy="strict-origin-
 </tr>                                         when-cross-origin"
                                               allowfullscreen></iframe></td>
 <tr id="bas">
                                                </tr>
   <td id="tel">Téléphone
                                               </table>
   <p><a href="tel:(+216) 99 99 88 77">(+216)
99 99 88 77</a></p></td>                       </body>

   <td width="22%" id="adr">Adresse            </html>

Correction                                     tr,td{
Tabstyle.css                                      border: 0px solid black;

<.milieu {                                     }
   text-align: center;
   width:100%;
   height:100%;

border-collapse: collapse; }

#entete{                                  .bt:hover{
                                             background-color: rgb(237, 151, 80);
   background-color: rgb(226, 123, 13);
                                          }
   font-size: 100px;                      #bouton
                                          {
   color: white;
                                             text-align: center;
   font-weight: bold;                        background-color: rgb(246, 197, 144);
                                             height: 550px;
}                                         }
                                          iframe{
.menu{                                       width: 100%;
                                             height:100%;
   background-color: rgb(244, 179, 109);     background-color: rgb(246, 197, 144);
                                             border: 0px;
   font-size: 50px;                       }
                                          #bas{
   color: white;                             background-color: rgb(226, 123, 13);
                                             text-align: left;
   font-weight: bold;                        font-weight: bold;
                                          }
}                                         #tel{
                                             padding: 20px;
#img{                                     }
   width: 100%;                           a, li{
   height:100%;                              text-decoration: none;
                                             color: white;
}                                            list-style-image: url("maison.png");
.bt{                                      }

   width: 250px;
   height:50px;
   background-color: coral;
   color:white;
   font-weight: bold;
   margin-left: auto;
   margin-right: auto;
   margin-top: 15px;
   margin-bottom: 15px;
   font-size: 40px;
   padding: 5px;
   border-radius: 10px;

}
#adr{

   font-size: 25px;

}
```

## [Magazines] Magazine HTML& CSS exercices d'application Enoncé

```text
Systèmes & Technologies de

                l’Informatique

       Bac Sciences de l’informatique

Série : HTML, CSS & JS Exercices d’applications
                      Avancés (Enoncé)
                          TakiAcademy

Exercice 1  30 min

Ecrire un code JavaScript qui permet de générer une chaîne alphabétique ch de 10
caractères aléatoirement.

Ajouter le code HTML, CSS et JAVASCRIPT nécessaire pour avoir l’affichage de la chaine
de l’exercice précédent comme suit :

                                                    Code JavaScript

<script>

……………………………………………………….……………………………………………………….
……………………………………………………….……………………………………………………….
……………………………………………………….……………………………………………………….
……………………………………………………….……………………………………………………….
……………………………………………………….……………………………………………………….
……………………………………………………….……………………………………………………….
……………………………………………………….……………………………………………………….
……………………………………………………….……………………………………………………….
……………………………………………………….……………………………………………………….
……………………………………………………….……………………………………………………….
……………………………………………………….……………………………………………………….

</script>

                                                           CSS

………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….

   Exercice 2 60 min

   Ecrire les codes HTML et CSS qui permettent de réaliser le tableau suivant en se
référant à la question proposée ci-dessous

    1. Créer le formulaire ci-dessous.
    2. Initialement les champs à calculer et le bouton "valider" doivent être désactiver.
    3. Les champs X et Y doivent être initialement en lecture seule.
    4. Si l’utilisateur clique sur le bouton "Commencer" sans remplir le nom, le prénom et

         la classe, un message d’erreur apparait.
    5. Si l’utilisateur clique sur le bouton "Commencer" et tous les champs sont remplis,

         on affiche le temps de commencement du jeu, les champs à calculer et le bouton
         "valider" s’activent et on génère deux valeurs aléatoires entre 1 et 40 dans X et Y.
    6. L’utilisateur prend son temps pour calculer les opérations demandées.
    7. Une fois terminé, l’utilisateur clique sur le bouton "Valider" alors :

                        • On affiche le temps final
                        • On affiche le nombre bonnes réponses
                        • On désactive le bouton "Valider"
                        • On affiche le temps de jeu en secondes.

                                                          HTML

………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….

                                                       Javascript

………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….

                                                           CSS

………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
………………………………………………………………………………………………………….
…………………………………………………………………………………………………………
```

## [Magazines] Magazine HTML& CSS exercices d'application

```text
Systèmes & Technologies de

              l’Informatique

    Bac Sciences de l’informatique

Série : HTML&CSS Exercices d’application
                          (Enoncé)

                       TakiAcademy

Exercice 1          60 min

On se propose de créer la page ci-dessous en se basant sur les questions décrites
dans le tableau qui suit :

Questions                                     Descriptions

       Objets       Bordure 2 pixels noir, Hauteur 150 pixels, Largeur 90%, Angle
                    bordure 20 pixels, Couleur arrière-plan #44739E, Marge externe
 Header             gauche 5%, Marge externe droit 5%, Marge externe bas 40 pixels,
                    Marge externe haut 100 pixels, Marge interne 20 pixels.
 Texte dans header  Alignement centré, taille 100 pixels, couleur blanche, gras, en
                    majuscule, Flotter le mot "HTML" à gauche et le mot "CSS" à
 Carrés dans        droite.
 header             Taille 100 pixels en largeur et hauteur, arrière-plan de couleur
                    #020928, bordure blanche de taille 2 pixels, une rotation de 45
                    degrés, position 150 pixels haut, gauche de 48% et 52 %
                    respective avec une position absolue.
                    En survolant chacun des deux carrés une rotation de 360 degrés
                    s’effectue.

      Objets                                    Descriptions

Section               Bordure 2 pixels noir, Hauteur 340 pixels, Largeur 90%, Angle
                      bordure 20 pixels, Couleur arrière-plan #44739E, Marge externe
Aside (bloc gauche)   gauche 5%, Marge externe droit 5%, Marge externe bas 20
Article (bloc droit)  pixels, Marge interne 20 pixels.
Figure                Bordure 2 pixels noir, Hauteur 330 pixels, Angle bordure 20
Image                 pixels, Largeur 35%, Couleur arrière-plan #A3B4C8, Marge
                      externe droit 10 pixels, Alignement vertical haut.
Figcaption            Bordure 2 pixels noir, Hauteur 330 pixels, Angle bordure 20
                      pixels, Largeur 63%, Couleur arrière-plan #022E51, Alignement
Paragraphe dans       vertical haut.
article               L’image : image de votre choix
Image arrière-plan    Largeur 95%, Hauteur 200px, Marge externe gauche 10 pixels,
page                  Marge externe droit 10 pixels, Marge externe bas 10 pixels,
                      Angle bordure 5 pixels, Bordure 2 pixels noir ridge, Opacité 20%.
                      En survolant l'images avec le pointeur de la souris, ils gardent
                      les mêmes propriétés sauf l’opacité qui devient 100%.
                      Remplacer Nom Prénom par votre nom et prénom.
                      Largeur 95%, Hauteur 80 pixels, Marge externe gauche 10 pixels,
                      Marge externe droit 10 pixels, Bordure 2 pixels noir ridge, Angle
                      bordure 5 pixels, Alignement texte centré, Couleur arrière-plan
                      #094ebd, Couleur texte blanc, en gras, police "Georgia".
                      Largeur 93%, Hauteur 250 pixels, Marge interne 20 pixels,
                      Alignement texte justifié, Couleur blanche, Taille police 25
                      pixels, dépassement texte auto, indentation texte 40 pixels,
                      texte de droite à gauche.
                      Insérer une image de votre choix
                      Image en plein écran
                      Sans répétition

   Exercice 2 60 min

Ecrire les codes HTML et CSS qui permettent de réaliser le tableau suivant en se
référant à la question proposée ci-dessous

      ➢ Tableau (sans entête) : bordure 1pixel couleur noir solid, alignement centré
           des cellules

      ➢ Bordures : fusionnées (collapse)

 Utiliser le tableau ci-dessus pour créer une page Web comme présenté ci-dessous

Indications pour réaliser cette page

       Objets                                 Descriptions
Boutons        Changent de couleur de fond en les survolant,
               Ajouter des liens aux boutons vers des cours intéressants sur le
               Web.

Vidéo          Contient un IFRAME qui affiche soit un vidéo importer ou un lien
               vers un vidéo sur YouTube.

Formulaire     Utiliser un formulaire quelconque déjà crée auparavant,
               appliquer quelques mises en forme sur les champs.

L’image        Utiliser une image importée depuis Internet ou autre source.

Téléphone      Doit être un URL vers le service téléphonique.
Adresse
Tableau        Doit être une liste, améliorer les puces en insérant des puces
Titre          sous forme d’icônes significatives (une petite maison par
               exemple).
               Eliminer les bordures du tableau et des cellules déjà créer
               auparavant.

               Agrandir le titre "HTML & CSS" pour qu’il soit bien lisible et
               centré dans le cadre de haut
```

## [Magazines] Magazine translation css correction

```text
Systèmes & Technologies de

          l’Informatique

Bac Sciences de l’informatique

Série : HTML&CSS Transition et QCM
                  TakiAcademy

Exercice 1 30 min 10 pts

        En se basant sur l’image ci-dessous créer un entête dans une page web qui
  contient le mot "TAKI ACADEMY", ce mot doit être initialement à l’extérieur du
  cadre, en survolant l’entête par la souris, ce mot doit faire une translation jusqu’à
  la droite de l’entête.

      • Etat initial

      • En survolant l’entête avec la souris : Etat final

Header {
       border : solid 1px black;
       width : 95% ;
       height : 150px ;
       background-color : blue ; }

h1 : hover {
       transform : translate (1800px);

} /* 1800px : Cette valeur peut changer selon la largeur de votre écran*/

h1 {
       font-size: 50px ;
       color : white ;
       position : relative ;
       left : -400px ;
        /* la valeur doit être négative pour sortir de l’écran */
       transition : transform 3s;
        /* on peut écrire aussi :
        Transition-duration : 3s ;
        Transition-property : transform */
       width : 200% ;
        /* la valeur doit être très grande pour faire apparaître le cadre de
        H1 sur le cadre de Header même s’il est à l’extérieur pour avoir
        l’action de HOVER sur H1 */
        height : 100% ;

}

<header>
   <H1> TAKI ACADEMY</H1>
  </header>

  Exercice 2 30 min 10 pts

      Pour chacune des propositions suivantes, mettre la lettre V si la proposition
est correcte ou la lettre F dans le cas contraire.

Quelle propriété permet de déterminer la marge intérieure d’un élément ?

F Margin                         V Padding
F Display                        F Border

Quelle déclaration CSS permet de centrer le texte d’un élément ?

F Align : center ;               F Text : center ;
F Font-align : center ;          V Text-align : center ;

Quelle déclaration CSS permet de souligner un texte ?

V Text-decoration : underline ;  F Text-shadow : underline ;
F Text : underline ;             F Text-underline : underline ;

Quelle déclaration CSS permet de barrer un texte ?

F Text-decoration : line ;       F Text-decoration : through-line ;
      Text-decoration : line-    F Text-decoration : through ;

V through ;

Combien faut-il donner de valeur(s) à la propriété box-shadow ?

F 1                              V 3
V 2                              V 4

Quelle déclaration CSS permet de mettre en majuscule la première lettre
de chaque mot ?

F Text-decoration : uppercase ;  V Text-transform : capitalize ;
F Text-transform : uppercase ;   F Text-align : capitalize ;

Quelle propriété CSS permet de modifier la famille de la police d’un
élément HTML ?

F Font-style                     V Font-family
F Text-style                     F Text-family

Quelle balise faut-il insérer dans le code HTML pour lier une feuille de style
CSS "style.css" à un document HTML ?

      <link rel="stylesheet"           <link rel="css"
V href="style.css">              F href="style.css">

      <link rel="stylesheet"           <link href="style.css"
F src="style.css">               V rel="stylesheet" >

Comment peut-on modifier la couleur du texte en CSS ?

V Color : olive ;                V Color : rgba (125, 254, 120, 1) ;
F Color : rgb (125, 256, 147) ;  F Color : #F4C7G1 ;

En HTML, quelle est la signification du mot href dans l’exemple ci-dessous ?
        <a href=" https://www.takiacademy.com"> suivez le lien </a>

F Un élément               F Une valeur
V Un attribut              F Une balise

En CSS, que représente #STI dans la règle suivante ?
#STI { overflow : scroll ; }

F Une valeur               V Un sélecteur
F Une propriété            F Un attribut

En CSS, quelle est la déclaration qui permet de faire pivoter un élément de
45 degrés ?

     Rotation : transform  F Rotate : transform (45deg) ;
F (45deg) ;                V Transform : rotate (45deg) ;

     Transform : rotation
F (45deg)
```

## [Magazines] Magazine translation css

```text
Systèmes & Technologies de

          l’Informatique

Bac Sciences de l’informatique

Série : HTML&CSS Transition et QCM
                  TakiAcademy

Exercice 1 30 min 10 pts

        En se basant sur l’image ci-dessous créer un entête dans une page web qui
  contient le mot "TAKI ACADEMY", ce mot doit être initialement à l’extérieur du
  cadre, en survolant l’entête par la souris, ce mot doit faire une translation jusqu’à
  la droite de l’entête.

      • Etat initial

      • En survolant l’entête avec la souris : Etat final

         Header {
                border : ……………………………………………………………;
                width : ……………………………………………………………..;
                height : ……………………………………………………………;
                background-color : ..……………………………………………;
                   }

        h1: ………………………………… {
                transform : …………………………………………………………………;
                   }

        h1 {
                font-size: …………………………………;
                color : …………………………………;
                position : …………………………………;
                left : …………………………………;
                transition : …………………………………………………………………;
                width : …………………………………;
                height : ………………………………… ;
                    }

<header>
   ……………………………………………………………………
  </header>

  Exercice 2 30 min 10 pts

      Pour chacune des propositions suivantes, mettre la lettre V si la proposition
est correcte ou la lettre F dans le cas contraire.

 Quelle propriété permet de déterminer la marge intérieure d’un élément ?

….. Margin                         ….. Padding
….. Display                        ….. Border

Quelle déclaration CSS permet de centrer le texte d’un élément ?

….. Align : center ;               ….. Text : center ;
….. Font-align : center ;          ….. Text-align : center ;

Quelle déclaration CSS permet de souligner un texte ?

….. Text-decoration : underline ;  ….. Text-shadow : underline ;
….. Text : underline ;             ….. Text-underline : underline ;

Quelle déclaration CSS permet de barrer un texte ?

….. Text-decoration : line ;       ….. Text-decoration : through-line ;
       Text-decoration : line-     ….. Text-decoration : through ;

….. through ;

Combien faut-il donner de valeur(s) à la propriété box-shadow ?

….. 1                              ….. 3
….. 2                              ….. 4

Quelle déclaration CSS permet de mettre en majuscule la première lettre
de chaque mot ?

….. Text-decoration : uppercase ;  ….. Text-transform : capitalize ;
….. Text-transform : uppercase ;   ….. Text-align : capitalize ;

Quelle propriété CSS permet de modifier la famille de la police d’un
élément HTML ?

….. Font-style                     ….. Font-family
….. Text-style                     ….. Text-family

Quelle balise faut-il insérer dans le code HTML pour lier une feuille de style
CSS "style.css" à un document HTML ?

       <link rel="stylesheet"             <link rel="css"
….. href="style.css">              ….. href="style.css">

       <link rel="stylesheet"             <link href="style.css"
….. src="style.css">               ….. rel="stylesheet" >

Comment peut-on modifier la couleur du texte en CSS ?

….. Color : olive ;                ….. Color : rgba (125, 254, 120, 1) ;
….. Color : rgb (125, 256, 147) ;  ….. Color : #F4C7G1 ;

En HTML, quelle est la signification du mot href dans l’exemple ci-dessous ?
        <a href=" https://www.takiacademy.com"> suivez le lien </a>

….. Un élément                     ….. Une valeur
….. Un attribut                    ….. Une balise

En CSS, que représente #STI dans la règle suivante ?
#STI { overflow : scroll ; }

….. Une valeur                     ….. Un sélecteur
….. Une propriété                  ….. Un attribut

En CSS, quelle est la déclaration qui permet de faire pivoter un élément de
45 degrés ?

       Rotation : transform        ….. Rotate : transform (45deg) ;
….. (45deg) ;                      ….. Transform : rotate (45deg) ;

       Transform : rotation
….. (45deg)
```

## [Magazines] Magazine- Cours Le langage JavaScript

```text
STI

 Bac Sciences de l’informatique

Résumé : Cours Le langage JavaScript
                   TakiAcademy

I. Introduction
     JavaScript (« JS » en abrégé) est un langage de programmation dynamique complet
     qui, appliqué à un document HTML, peut fournir une interactivité dynamique sur
     les sites Web.
     C’est un langage de script web côté client qui est adopté universellement par
     chaque navigateur Web pour son support.
     C'est le navigateur qui interprète les codes HTML, CSS et JavaScript. L'interprétation
     dépend naturellement du type de navigateur utilisé et de sa version.
     JavaScript est un langage orienté objet et événementiel. Le développeur peut créer
     des objets sur la page, avec des propriétés et des méthodes et leur associer des
     actions en fonction d'événements déclenchés par le visiteur (passage de souris, clic,
     saisie clavier, etc.)

II. Le formalisme de base de JavaScript                            Balises HTML
                                                                   Script en JavaScript
  <!DOCTYPE HTML>                                                  Balises HTML
   <html> <head>
   <meta charset ="utf-8" />
   <title>Premier code en javascript</title>
   <script>

      window.alert("Bienvenue à mon site web");
   </script>
   </head>
   <body>
   <h1><center>Coder en JavaScript</center></h1>
   </body></html>

// Commentaire sur une ligne
/*Commentaire sur plusieurs lignes*/

III. Les différents emplacements d’un code JavaScript
       ➢ En entête de page <head> … </head>
       ➢ Dans le corps de la page <body> … </body>
       ➢ Dans un événement d'un objet de la page
       ➢ Dans un fichier séparé qui a souvent l'extension « .js »

<!DOCTYPE HTML>
<html>
<head>
<meta charset ="utf-8" />
<title>emplacements code JavaScript</title>

<script>
  function fermer()
  {
     close();
  }

</script>
</head>
<body>
<script>

  document.write("Pour fermer cette fenêtre vous pouvez cliquer : ");
</script>
<a href ="" onclick="fermer()">ici</a>
</body>
</html>

    ❖ Fichier code.js
  function fermer()
  {

     close();
  }

    ❖ Fichier page.html
<!DOCTYPE HTML>
<html>
<head>
<meta charset ="utf-8" />
<title>emplacements code JavaScript</title>
<script src="code.js"></script>
</head>
<body>
<script>

  document.write("Pour fermer cette fenêtre vous pouvez cliquer : ");
</script>
<a href ="" onclick="fermer()">ici</a>
</body>
</html>

IV. Les actions élémentaires simples
       1) Les instructions d’affichage
                a) La méthode : document.write

   La méthode write() de l’objet document permet d’écrire des expressions HTML ou du
   code JavaScript dans un document. Elle est principalement utilisée pour les tests : si
   elle est utilisée après le chargement complet d'un document HTML, elle supprimera
   tout le HTML existant.

   Exemple :
   <script>

      let d=new Date() ;
      document.write("Nous somme le : "+d);
   </script>

                b) La méthode : alert()

   La méthode alert () affiche une boîte d'alerte avec un message spécifié et un bouton
   « OK ». Une boîte d'alerte est souvent utilisée si vous souhaitez vous assurer que les
   informations parviennent à l'utilisateur.

   Exemple :
   <script>

      let a=5 ;
      alert("La valeur de a est : "+a);
   </script>

                c) La propriété « innerHTML »

   innerHTML, est une propriété de tout élément HTML qui désigne le contenu qui se
   trouve entre la balise ouvrante et la balise fermante. On l'utilise pour lire et/ou insérer
   dynamiquement un contenu dans une page.

   Exemple :
   <!DOCTYPE html>
   <html>
   <head>
   <meta charset="utf-8" />
   <title>exemple</title>
   <script>

       function modifier()
       {

         a=document.getElementById("p1").innerHTML="Texte modifié";
       }
   </script>

</head>
<body>
<p id="p1">Texte du paragraphe avant modification</p>
<button type="button" onclick="modifier()">Modifier le texte</button>
</body>
</html>

    2) Les instructions d’entrée
            a) La méthode : prompt()

La méthode prompt() de l’objet window affiche une boîte de dialogue, éventuellement
avec un message, qui invite l'utilisateur à saisir un texte.
Syntaxe : objet = window.prompt("message", "défaut");

Exemple :
<script>

  let a=prompt("Donner votre nom : ","") ;
  let b= prompt("Donner votre prénom : ","") ;
  alert(" Bonjour : "+b+" "+a) ;
</script>

            b) Les champs du formulaire

Les entrées/sorties sont possibles à l’aides des objets graphiques du formulaire.

Exemple :
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8" />
<title>exemple</title>
<script>

   function somme()
   {

      a=Number(document.getElementById("n1").value);
      b=Number(document.getElementById("n2").value);
      s=a+b;
      document.getElementById("res").value=s ;
   }
</script>
</head>

  <body>
  <form>
  <p><label for="n1">Nombre 1 : </label><input type="text" id="n1" /></p>
  <p><label for="n2">Nombre 2 : </label><input type="text" id="n2" />< /p>
  <p><label for="res">Résultat : </label><input type="text" id="res" readonly /></p>
  <button type="button" onclick="somme()">Somme</button>
  </form>
  </body></html>

   Remarque :

  La méthode « getElementById » de l’objet « document » renvoie l'élément qui a
  l'attribut ID avec la valeur spécifiée. Cette méthode est l'une des méthodes les plus
  courantes du DOM HTML (Document Object Model) et elle est utilisée presque chaque
  fois que vous souhaitez manipuler ou obtenir des informations sur un élément de votre
  document. Syntaxe : document.getElementById(elementID)

               c) L’affectation

  L'opération d’affectation consiste à attribuer une valeur à une variable. Elle est
  représentée par le symbole « = » en Javascript.

V. Les constantes et les variables
      1) Les variables
               a) De façon implicite

  Décrire directement le nom de la variable suivi de la valeur attribuée.
  Exemple :
  <script>

     age = prompt ("Donnez votre âge : ","");
     moy = 15.85 ;
  </script>

               b) De façon explicite
  Le mot-clé « let » permet de définir une variable locale. Ces variables ont une portée
  de bloc, c’est-à-dire qu’elles ne sont accessibles qu’au sein du bloc de code dans lequel
  elles sont définies. Un bloc est délimité par des accolades {} (if, for, while, function, …).
  Exemple :
  <script>

     let age = prompt ("Donnez votre âge : ","");
     let moy = 15.85 ;
  </script>

   Remarque : une variable déclarée sans valeur aura la valeur undefined.

    2) Les constantes
Il est possible de créer des constantes en lecture seule en utilisant le mot-clé « const ».
Les constantes ont une portée de bloc.

Exemple :
<script>

  const pi=3.14;
  const h=24;
</script>

    3) Les types de données en JavaScript

En JavaScript, il existe 8 types de données :
    • Le type « String » : chaîne de caractères
    • Le type « Number » : les nombres entiers et les nombres à virgule flottante.
    • Le type « BigInt » : pour stocker des très grandes valeurs
    • Le type « boolean » : booléen
    • Le type « Null » : Nul / Vide
    • Le type « Undefined » : indéfini
    • Le type « Symbol » : symbole
    • Le type « Object » : objet (Date, Array, …)

 Remarque :

    • Il ne faut pas déclarer le type de données d’une variable.
    • La fonction « typeof nom_variable » permet de connaître le type de donnée

        d’une variable.

    4) La portée des variables en JavaScript

Exemple1 :
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8" />
<title>portée des variables </title>
</head>
<body>
<p>Votre âge est : <span id="p1"></span></p>
<p>Vous êtes : <span id="p2"></span></p>

<script>
  let age=18;
  if(age>=18)
  {
      let msg = "majeur" ;
  }
  document.getElementById('p1').innerHTML=age;
  document.getElementById('p2').innerHTML=msg;

</script>
</body></html>

                 Votre âge : 18

                 Vous êtes :

Exemple2 :
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8" />
<title>portée</title>
</head>
<body>
<p id="p1"></p>
<p id="p2"></p>
<p id="p3"></p>
<p id="p4"></p>
<p id="p5"></p>
<p id="p6"></p>
<script>

  let x=2;
  y=3;
  function tester()
  {

      x=22;
      let y=33;
     document.getElementById("p3").innerHTML="La valeur de x :"+x;
     document.getElementById("p4").innerHTML="La valeur de y :"+y;
  }

  document.getElementById("p1").innerHTML="La valeur de x avant :"+x;
  document.getElementById("p2").innerHTML="La valeur de y avant :"+y;
  tester();
  document.getElementById("p5").innerHTML="La valeur de x après :"+x;
  document.getElementById("p6").innerHTML="La valeur de y après :"+y;
</script>
</body>
</html>

    ➔Résultat affiché :
                      La valeur de x avant :2

                      La valeur de y avant :3
                      La valeur de x :22
                      La valeur de y :33

                      La valeur de x après :22
                      La valeur de y après :3

Les variables déclarées (de façon explicite ou implicite) au début du script, en
dehors et avant toutes fonctions, sont des variables globales ;
Dans une fonction :
• Une variable déclarée par le mot clé « let » est locale à cette fonction ;
• Une variable déclarée sans le mot clé « let », sa portée sera globale.

 Remarque : Les éléments du bloc seront locaux pour le code qui contient le bloc
(que ce soit une fonction ou le contexte global).

VI. Les opérateurs prédéfinis
       1) Les opérateurs de calcul

Signe                 Signification
  +    Addition
  -    Soustraction
  *    Multiplication
  /    Division
  %    Modulo (reste de la division)
  =    Affectation

2) Les opérateurs de comparaison

       Signe                 Signification
        = =   Egal
         <    Inférieur
        <=    Inférieur ou égale
         >    Supérieur
        >=    Supérieur ou égal
         !=   Différent

3) Les opérateurs associatifs

Sont des opérateurs qui réalisent un calcul dans lequel une variable intervient des deux

côtés du signe (dans notre exemple x =11 et y = 5)

Signe  Nom                            Signification  Exemple         Résultat

+=     Plus égal                      x = x+y                 x +=y  16

-=     Moins égal                     x = x-y                 x -=y  6

*=     Multiplié égal                 x = x*y                 x *=y  55

/=     Divisé égal                    x = x/y                 x /=y  2.2

4) Les opérateurs logiques

Signe         Nom                                 Exemple
 &&            ET                     (Condition1) && (Condition2)
  ||           OU                     (Condition1) || (Condition2)
              NON
  !                                             ! (Condition)

5) Les opérateurs d’incrémentation

Ces opérateurs vont augmenter ou diminuer la valeur d’une variable d’une unité. Dans

notre exemple x vaut initialement 3.

Signe         Signification                          Exemple         Résultat

x++, ++x Incrémentation                              Y=x++ ;         Y=3 et x=4

       (x++ est le même que x=x+1) Y=++x ;                           Y=4 et x=4

x--, --x Décrémentation                              Y=x-- ;         Y=3 et x=2

       (x-- est le même que x=x-1) Y=--x ;                           Y=2 et x=2

VII. Les méthodes prédéfinies
        1) Les méthodes prédéfinies sur l’objet « Number »

       Nom                                   Rôle                               Exemple
Number(ch)
isNaN(x)           Convertit une chaîne ch en un nombre. (Si la       Number("10") = 10
String(x)          conversion n’est pas possible, la fonction         Number("15.50") = 15.50
parseInt(ch [,b])  retourne NaN).                                     Number("15a") = NaN
                   Retourne true si la valeur de x n’est pas          isNaN("ahmed") = true
parseFloat(ch)     numérique, false si elle est numérique.            isNaN("25") = false
                   Retourne la conversion d’un nombre x en une        x = 123
                   chaîne de caractères.                              String(x) = "123"
                   Convertit une chaîne ch en un nombre entier        parseInt ("15.33") = 15
                   exprimé dans la base b. (Si la conversion n’est    parseInt("b1.5") = NaN
                   pas possible, la fonction retourne NaN).           parseInt("1100", 2) = 12
                   Convertit une chaîne ch en un nombre décimal.      ch= "10.33"
                   (Si la conversion n’est pas possible, la fonction  parseFloat (ch) = 10.33
                   retourne NaN).

2) Les méthodes prédéfinies sur l’objet « Math »

       Nom                                   Rôle                               Exemple
Math.abs(x)        Retourne la valeur absolue de x.
Math.sqrt(x)       Retourne la racine carrée de x (x≥0).              y = Math.abs(-5) ➔ y = 5
Math.round(x)      Retourne l’arrondi (entier) du réel x passé en
                   paramètre.                                         y = Math.sqrt(9) ➔ y = 3
Math.trunc(x)      Retourne la troncature entière d’un nombre en      y = Math.round(3.7)
                   retirant sa partie décimale.                       y = 4
Math.random()                                                         y = Math.trunc(5.8)
                   Retourne un réel aléatoire dans [0, 1[ (1 exclus)  y = 5
                                                                      y = Math.random()
                                                                      y = 0.235

3) Les méthodes prédéfinies sur l’objet « String »

            Nom                         Rôle                                      Exemple
              +                                                       ch="Java"+"script"
                   Permet de concaténer deux ou                       ch = "Javascript"
ch.length          plusieurs chaînes.                                 ch="javascript"
ch.charAt(i)       Est une propriété qui retourne la                  ch.length = 10
                   longueur d’une chaîne de caractères ch
                   ou 0 si elle est vide.                             ch="javascript"
                   Retourne le caractère d’une chaîne ch              ch.charAt(3) = "a"
                   dont le rang i est donné en paramètre.

ch.indexOf(ch1 [,p])      Retourne la position de la 1ère            ch="javascript"
                          occurrence de ch1 dans ch en               ch.indexOf("a",0) = 1
ch.lastIndexOf(ch1 [,p])  effectuant la recherche à partir de la
                          position p. (Retourne -1 si ch1 n’existe   ch="javascript"
ch.substring(d, f)        pas).                                      ch.lastIndexOf("a",0) = 3
ch.replace(ch1, ch2)      Retourne la position de la dernière
ch.toUpperCase()          occurrence de ch1dans ch à partir de la    ch="javascript"
ch.toLowerCase()          position p. (Retourne -1 si ch1 n’existe   ch.substring(4,10) = "script"
ch.trim()                 pas).                                      ch="Bonjour"
ch.charCodeAt(p)          Retourne une sous-chaîne de ch de la       ch=ch.replace("jour","soir")
String.fromCharCode       position d à la position f (non incluse).  ch ="Bonsoir"
(num1, …, numN)           Retourne une chaîne dans laquelle la       ch="Jour"
                          1ère occurrence de ch1 dans ch est         ch.toUpperCase() = "JOUR"
                          remplacée par ch2.                         ch="JOUR"
                          Convertit tous les caractères de ch en     ch.toLowerCase() = "jour"
                          majuscule.                                 ch=" Java Script "
                          Convertit tous les caractères de ch en     ch.trim() = "Java Script"
                          minuscule.                                 "Java".charCodeAt(1) = 97
                          Supprime tous les espaces existants au
                          début et à la fin de ch.                   String.fromCharCode(98, 97,
                          Retourne le code ASCII du caractère à la   99) = "bac"
                          position p.
                          Retourne une chaîne formée par la
                          concaténation des résultats de
                          conversion des codes passés en
                          paramètre.

4) Les méthodes prédéfinies sur l’objet « Array »

           Nom                                 Rôle    nombre                   Exemple
length                    Propriété qui représente le                let t = [1, 5, 8, 15]
                          d’éléments dans un tableau.                t.length = 4

5) Les méthodes prédéfinies sur l’objet « Date »

      Nom                                Rôle                                  Exemple
new Date()                                                       d = new Date() ➔ d = Thu Oct
                 Retourne un objet contenant la date et          31 2024 13:50:54 GMT+0100
new Date(ch)     l’heure courante.                               (UTC+01:00)
d.getDate()                                                      d = new Date("2024-10-20")
d.getMonth()     Retourne un objet Date à partir d’une           ➔ d = Sun Oct 20 2024
d.getFullYear()  chaîne de caractères ch représentant la         01:00:00 GMT+0100
d.toString()     date.                                           (UTC+01:00)
                                                                 d = new Date("2024-10-31")
                 Retourne le jour du mois (de 1 à 31) pour la    d.getDate() ➔ 31
                 date spécifiée.
                 Retourne le numéro du mois (de 0 à 11)          d = new Date("2024-10-31")
                 pour la date spécifiée (janvier est 0, février  d.getMonth() ➔ 9
                 est 1, …).
                                                                 d = new Date("2024-10-31")
                 Retourne la valeur de l’année sur 4 chiffres.   d.getFullYear() ➔ 2024
                                                                 d = new Date()
                 Retourne une chaîne de caractères               y = d.toString()
                 représentant la date d.                         y = 'Thu Oct 31 2024 13:59:15
                                                                 GMT+0100 (UTC+01:00)'

6) Les méthodes pour sélectionner des éléments HTML

document.getElementById()         Permet de sélectionner un élément unique en fonction
document.getElementsByName()      de son identifiant.
                                  Permet de sélectionner tous les éléments ayant le
                                  même nom.

7) Modification du contenu, des attributs ou des styles des éléments HTML

element.attribut = valeur         Change la valeur de l’attribut d’un élément HTML
element.style.propriété = valeur  Exemples d’attributs : value, checked, disabled,
element.methode()                 readonly, src, muted.
                                  Change le style d’un élément HTML
                                  Exemples de styles : color, background, border, font,
                                  width, height.
                                  Effectue une action sur un élément HTML.
                                  Exemples de méthodes : play(), pause()

VIII. Les structures de contrôle conditionnelles
        1) La structure simple

              La Forme réduite               La Forme complète
if (condition vraie)            if (condition vraie)
{                               {

   Traitement 1 ;                 Traitement 1 ;
}                               }
                                else
                                {

                                  Traitement 2 ;
                                }

Exemple1 :
<script>

  let N = Number(prompt ("Donnez un entier : ",""));
  let msg = "impair" ;
  if (N%2 == 0)
  {

      msg = "pair";
  }
  alert(N+" est "+msg) ;
</script>

Exemple2 :
<script>

  let N = Number(prompt ("Donnez un entier : ",""));
  if (N%2 == 0)
  {

      msg = "pair" ;
  }
  else
  {

      msg = "impair" ;
  }
  alert(N+" est "+msg) ;
</script>

   2) La structure généralisée
                                      Vocabulaire et syntaxe

                if (condition 1)

                  {Traitement 1 ;}

                else if (condition 2)

                  {Traitement 2 ;}

                     ……………………

                else if (condition n-1)

                  {Traitement n-1 ;}

                else

                  {Traitement n ;}

Exemple :
<script>

  let c=prompt("Tapez un caractère : ","");
  c=c.toUpperCase();
  if (c[0]>="A" && c[0]<="Z")

      msg="Une lettre";
  else if (c[0]>="0" && c[0]<="9")

      msg="Un chiffre";
  else

      msg="Un symbole";
  alert("Le caractère saisie correspond à "+msg) ;
</script>

   3) La structure à choix multiples
                                      Vocabulaire et syntaxe

                    switch (expression)
                    {

                       case v1: bloc 1;
                         break;

                       case v2:case v3:case v4: bloc 2;
                         break;

                       …………………….
                       default: bloc n;

                         break;
                    }

   Exemple :
   <script>

      let d=new Date().getDay() ; /*récupérer le numéro du jour de la semaine*/
      switch (d)
      {

         case 0: alert("Dimanche"); break;
         case 1: alert("Lundi"); break;
         case 2: alert("Mardi"); break;
         case 3: alert("Mercredi"); break;
         case 4: alert("Jeudi"); break;
         case 5: alert("Vendredi"); break;
         case 6: alert("Samedi"); break;
      }
   </script>

   Remarques :
       • L’instruction break permet de quitter la structure switch après l’exécution du
           bloc convenable ;
       • Lorsque le résultat de l’expression est différent de toutes les valeurs envisagées,
           c’est le bloc n relatif à default qui sera exécuté ;
       • La clause default : bloc n est facultative.

IX. Les structures de contrôle itératives
       1) La structure itérative complète (for)

   Permet de répéter l’exécution d’un bloc d’instructions un certain nombre de fois connu
   d’avance :

   for (initialisation ; condition ; progression)
    {

       instructions ;
    }

       ➢ Initialisation : les instructions d’initialisations nécessaires ;
       ➢ Condition : la condition de continuité (bouclage) ;
       ➢ Progression : définit le pas du compteur (pas forcément + ou – 1)

   Exemple : Afficher les nombres parfaits compris entre 2 et 1000. (Un nombre est dit
   parfait s’il est égal à la somme de ses diviseurs sauf lui-même).
   <script>
    for(let n=2 ; n<=1000 ; n++)
    {

      let s=1;

      for(let i=2 ; i<=n/2 ; i++)
        if(n%i==0)
            s+=i;
        if (s==n)
            document.write(n+"<br/>");

 }
</script>

   2) La structure do … while
Permet de répéter l’exécution des instructions tant que la condition est vérifiée.

do
 {

      instructions;
 } while (condition(s));

Exemple : lire un nombre compris entre 10 et 100.
<script>
do
 {

      n=Number(prompt("donner un nombre",""));
 } while (n<10 || n >100 || isNaN(n));
</script>

   3) La structure while
while (condition(s))
 {

  instructions ;
 }

Exemple :
<script>
i=1 ;
while(i<20)
 {

      i=i*2 ;
      document.write(i+"<br>");
 }
</script>

X. Les fonctions en JavaScript
  En JavaScript, il existe deux types de fonctions :
  ➢ Les fonctions prédéfinies, on les appelle « méthodes ». Elles sont associées à un
      objet particulier comme la méthode write() de l’objet document.
  ➢ Les fonctions déclarées par le programmeur selon les besoins de l’application.
  Pour déclarer une fonction, on utilise la syntaxe suivante :
  function nom_de_la_fonction(arguments)
  {
    Instructions ;
    [return nom_variable ;]
  }

  Activité : Ecrire un code « JavaScript » permettant d’afficher la somme de deux
  nombres saisis dans deux zones de textes en cliquant sur le bouton « Somme ».

  <!DOCTYPE html>
  <html><head>

     <meta charset='utf-8'>
     <title>Les fonctions</title>
     </head>
  <body>
     <script>
      function somme()
      {

        let n1=document.getElementById('n1').value;
        let n2=document.getElementById('n2').value;
        if(isNaN(n1)||isNaN(n2)||n1==""||n2=="")

          alert("vérifiez vos valeurs");
        else
        {

          let s=Number(n1)+Number(n2);
          alert("La somme est "+s);
        }
      }
     </script>

      <form>
         <p><label for="n1">Nombre 1 : </label><input type="text" id="n1"/></p>
         <p><label for="n2">Nombre 2 : </label><input type="text" id="n2"/></p>
         <input type="button" value="Somme" onclick="somme()"/>
         <input type="reset" value="Annuler"/>

      </form>
   </body>
   </html>

XI. Les évènements HTML :
       1) Présentation

   Les évènements sont des actions qui se produisent et auxquelles on va pouvoir
   répondre en exécutant un code. Par exemple, on va pouvoir afficher ou cacher du texte
   à la suite d’un clic d’un utilisateur sur un élément, on change la taille d’un texte lors du
   passage de la souris d’un utilisateur sur un élément, etc. La programmation des
   évènements se fait par l’association à chaque évènement une action.
   La syntaxe est la suivante :

   <nom_balise OnEvenement = "action">

2) Liste des évènements

onblur     Se déclenche au moment où l’élément perd le focus.

onclick    Se déclenche lors d’un clic sur l’élément.

onfocus    Se déclenche au moment où l’élément obtient le focus.

oninput    Se déclenche dès que la valeur d’un élément a changée.

onload     Se déclenche lorsque la page est complètement chargée.

onmouseover Se déclenche lorsque le pointeur de la souris survole l’élément.

Onmouseout Se déclenche lorsque le pointeur de la souris sort de l’élément.

onplay     Se déclenche lorsque la lecture d’un fichier audio/vidéo commence.

onpause    Se déclenche lorsqu’un élément audio/vidéo est mis en pause.

onsubmit   Se déclenche lorsqu’un formulaire est soumis.

onchange   Se déclenche lorsque la valeur d’un élément est modifiée.

onkeydown  Se déclenche lorsqu’une touche du clavier est pressée.

onkeyup    Se déclenche lorsqu’une touche du clavier est relâchée.

Exemple :
Soit la page web nommée « evenement.html » contenant le formulaire suivant qui est
composé de deux zones de saisie, et offrant les fonctionnalités suivantes :

➢ Au chargement de la page le message « Soyez le bienvenu » est affiché ;
➢ Au fur et à mesure que le texte est saisi dans la première zone, la deuxième zone

    indique le nombre de caractères tapés ;
➢ Lorsque le curseur quitte la première zone le texte saisi est mis en majuscule.

    <!DOCTYPE html>
    <html><head>
    <meta charset='utf-8'>
    <title>Les évènements</title>
    </head>
    <body onload="alert('Soyez le bienvenu');">
    <script>

            function majuscule()
            {

                    ch1=document.getElementById('nom').value.toUpperCase();
                    document.getElementById('nom').value=ch1;
            }
    function longueur()
            {
                    L=document.getElementById('nom').value.length;
                    document.getElementById("nbr").value=L;
            }
    </script>
    <form>
      <p><label for="nom">Votre Nom et Prénom : </label>
      <input type="text" id="nom" onchange="majuscule()" oninput="longueur()"></p>
      <p><label for="nbr">Nombre de caractères : </label>
      <input type="text" id="nbr" value="0"/></p>
    </form>
    </body></html>

XII. Les formulaires en JavaScript
        1) Le contrôle : zone de texte
            Récupérer la valeur d’une zone de texte :

    Exemple :

    <script>
            x = document.getElementById('id').value;
            alert("La valeur de x est : "+x) ;

    </script>

        Afficher une valeur dans une zone de texte :
Exemple :
<script>

        document.getElementById('id').value = "Bienvenu";
</script>

        Mettre en forme une zone de texte :
Exemple :
<script>

        x = document.getElementById('id') ;
        x.style.border="2px dashed red";
</script>

   2) Les boutons radio
Exemple :
Soit le fichier nommé « signe.html » qui comporte un code JavaScript permettant de
donner en entrée le signe du discriminant (delta) d’une équation de second degré puis
affiche le nombre de solutions possibles.

<!DOCTYPE html>
<html><head>
<meta charset='utf-8'>
<title>bouton radio</title></head>
<script>

        function solutions()
        {

                if (document.getElementById('v1').checked==true)
                   alert(document.getElementById('v1').value+" solution(s)");

                else if (document.getElementById('v2').checked==true)
                    alert(document.getElementById('v2').value+" solution(s)");

                else if (document.getElementById('v3').checked==true)
                   alert(document.getElementById('v3').value+" solution(s)");

                else
                   alert("veuillez choisir une option svp") ;

        }
</script>
<form>

  <fieldset><legend>Signe du discriminant</legend>
  <p><input type="radio" name="r1" id="v1" value="2"/>Strictement positif</p>
  <p><input type="radio" name="r1" id="v2" value="1"/>Nul</p>
  <p><input type="radio" name="r1" id="v3" value="0"/>Strictement négatif</p>
  <input type="button" value="Nombre de solutions" onclick="solutions()"/>
  <input type="reset" value="Annuler" />
  </fieldset>
</form></body></html>

Solution 2 :
<script>

        function solutions()
        {

           signe=document.getElementsByName('r1');
           if (signe[0].checked==true)

                alert(signe[0].value+" solution(s)");
           else if (signe[1].checked==true)

                alert(signe[1].value+" solution(s)");
           else if (signe[2].checked==true)

                alert(signe[2].value+" solution(s)");
           else

                alert("veuillez choisir une option svp") ;
        }
</script>

Remarques :

➢ Pour vérifier l’état d’une case d’option (cochée ou pas), on utilise la propriété
    « checked » qu’on peut affecter à une variable booléenne.

➢ Pour récupérer la valeur d’une case d’option on utilise la propriété « value » qu’on
    peut affecter à une variable.

   3) Les cases à cocher
Exemple :
Soit le fichier nommé « premier.html » qui comporte un script JavaScript permettant
de sélectionner les nombres premiers parmi la liste des nombres suivants : 11 ; 24 ;
37 ; 49 puis affiche si la réponse est correcte ou non.

<!DOCTYPE html>
<html><head>
<meta charset='utf-8'>
<title>bouton radio</title></head>
<script>
function reponse()
{

    if (document.getElementById('n1').checked==true &&
        document.getElementById('n2').checked==false &&
        document.getElementById('n3').checked==true &&
        document.getElementById('n4').checked==false)
        alert("Bonne réponse");

    else
        alert("Réponse incorrecte");

}
</script>
<form>

  <fieldset><legend>Les nombres premiers</legend>
  <p><input type="checkbox" name="choix" id="n1"/>11</p>
  <p><input type="checkbox" name="choix" id="n2"/>24</p>
  <p><input type="checkbox" name="choix" id="n3"/>37</p>
  <p><input type="checkbox" name="choix" id="n4"/>49</p>
  <input type="button" value="Votre réponse" onclick="reponse()"/>
  <input type="reset" value="Annuler" />
  </fieldset></form></body></html>

Solution 2 :
<script>

        function reponse()
        {

           rep=document.getElementsByName('choix');
           if (rep[0].checked==true && rep[1].checked==false &&
           rep[2].checked==true && rep[3].checked==false)

                alert("Bonne réponse");
           else

                alert("Réponse incorrecte");
}
</script>
Remarques :
➢ Pour vérifier l’état d’une case à cocher (cochée ou pas), on utilise la propriété

    « checked » qu’on peut affecter à une variable booléenne.
➢ Pour récupérer la valeur d’une case à cocher on utilise la propriété « value » qu’on

    peut affecter à une variable.

   4) La liste déroulante
Exemple :
Soit le fichier nommé « couleur.html » qui comporte un script JavaScript permettant
de modifier la couleur d’un texte en sélectionnant la couleur souhaitée à partir d’une
liste déroulante.

<!DOCTYPE html>
<html>
<head>
<meta charset='utf-8'>
<title>liste deroulante</title>
</head>

<script>
function colorer()
{

        s=document.getElementById("couleur").selectedIndex;
        if(s<=0)

           alert("Veuillez choisir votre couleur");
        else
        {

           c=document.getElementById("couleur").value;
           texte=document.getElementById("para");
           texte.style.color=c;
        }
}
</script>
<form>
<fieldset>
  <p id="para">Texte à colorer</p>
  <p><select name="couleur" id="couleur">
     <option value="">Choisir la couleur</option>
     <option value="red">Rouge</option>
     <option value="blue">Bleu</option>
     <option value="green">Vert</option>
  </select></p>
  <input type="button" value="Colorer le texte" onclick="colorer()"/>
</fieldset>
</form>
</body></html>

Remarques :
• La propriété « selectedIndex » : retourne l’indice de l’élément sélectionné dans

    une liste déroulante à sélection unique. (L’indice d’une liste déroulante commence
    par 0)
    Exemple : s = document.getElementById("nom_id").selectedIndex ;
• La propriété « value » : renvoie la valeur de l’élément sélectionné.
    Exemple : valeur = document.getElementById("nom_id").value ;
• La propriété « text » : renvoie le texte de l’élément sélectionné ;
    Exemple : texte = document.getElementById("nom_id").text ;
```

## [Magazines] PIZZA

```text
Informatique

Systèmes & Technologies de l'Informatique

Classe : 4ème Sciences de l'Informatique

                    JavaScript
            Les formulaires-Pizza

             TakiAcademy

Exercice  60 min 20 pts

Afin d’assurer la livraison de pizzas à domicile, une pizzeria se propose d’ajouter le service
de commande en ligne à sa clientèle.
1) Créer un fichier nommé « Commande.html » permettant à un client de passer sa

   commande de pizzas via le formulaire suivant :

• Les pizzas prennent les valeurs suivantes comme prix en dinars :
       ✓ Fruits de mer = 25
       ✓ Margherita= 15
       ✓ Napolitaine= 20
       ✓ Royale=30

• Le clic sur le bouton « Annuler » permet d'initialiser les champs du formulaire
• Le clic sur le bouton « Commander » fait appel à :

    o Une fonction JavaScript intitulée « Verif »
• Toutes les fonctions JavaScript doivent être enregistrées dans le fichier

   "controles.js".

2) Développer la fonction « Verif » permettant de s’assurer de la validité des champs du
   formulaire de la page « Commande.html » en respectant les contrôles suivants :

Crl  Champ                  Tableau des contrôles
                                                 Contrôle
1 Nom et Prénom
                 Chaîne non vide contenant seulement des lettres majuscules et
2 Téléphone      des espaces
3 Adresse        Chaîne composée de 8 chiffres
4 Type de pizza  Chaîne qui commence par une majuscule
5 Quantité       Sélection obligatoire d’un type de pizza
6 Mode payement  Un entier qui doit être compris entre 1 et 10
                 Choix obligatoire

Afficher à la fin de la page html la facture, contenant le message suivant :
« Foulen » vous avez commandé « nb » Pizza total= « total » dinars

NB :
   ✓ Total=quantité * prix
   ✓ On ajoute 3d frais de livraison (si la case à coché avec livraison est coché)
   ✓ Ce message s’affiche en rouge.

Exemple :
```

## [Magazines] Resumé PHP

```text
STI

4 Sciences de l’informatique

      Les sites web dynamiques
              Le langage PHP
                TakiAcademy

I. Introduction

  Un site web est composé de pages web. Ces pages peuvent être statiques ou dynamiques selon la
  façon dont leur contenu est créé et affiché à l’utilisateur.

      a) Site web statique
             ➢ Contenu identique pour tous les visiteurs
             ➢ Ne dépend pas d’une base de données
             ➢ Langages Utilisé :HTML, CSS et JavaScript

      b) Site web dynamique
             ➢ Contenu personnalisé
             ➢ Utilise une base de données
             ➢ Langages utilisés :
                            • HTML, CSS, JavaScript
                            • Langages côté serveur : PHP, Python, Java, Node.js
                            • Bases de données : MySQL, PostgreSQL, MongoDB

   4) Environnement de développement d’un site web dynamique

   XAMPP et WAMP sont des environnements de développement locaux qui permettent de créer et
   tester des sites web dynamiques sur ton ordinateur sans avoir besoin d’un serveur distant

             ➢ XAMPP : (Cross-platform (X), Apache, MySQL/MariaDB, PHP, Perl)
                           ❑ Plateformes : Windows, macOS, Linux
                           ❑ Composants inclus : Apache (serveur web local ), MySQL / MariaDB
                                (base de données), PHP (langage côté serveur), Perl(langage serveur
                                optionnel), phpMyAdmin (interface web pour gérer la base de données )

              ➢ WAMP : (Windows, Apache, MySQL, PHP)
                          ❑ Plateformes : uniquement Windows
                          ❑ Composants inclus : Apache (serveur web local ), MySQL / MariaDB
                                (base de données), PHP (langage côté serveur), phpMyAdmin (interface
                                web pour gérer la base de données )

II. Les bases d’un script PHP

        ✓ PHP signifie Hypertext Preprocessor
        ✓ C’est un langage de programmation côté serveur
        ✓ PHP 8 est la génération actuelle de PHP
        ✓ Tout code PHP doit être placé entre <?php ... ?>
        ✓ PHP peut être mélangé avec HTML ou dans un fichier séparer
        ✓ Si un fichier contient du PHP (même mélangé avec du HTML), le serveur ne pourra

            l’exécuter que si son extension est .php
        ✓ Le séparateur d'instructions est le ;
        ✓ PHP est un langage sensible à la casse
        ✓ Pour commenter le code, on utilise :

                      • Commentaire sur une ligne: //
                      • Commentaire sur plusieurs lignes: /* ... */
     1) Les constantes et les variables

              ❖ Les constantes :

        ✓ Une constante stocke une valeur qui ne change jamais durant l’exécution du script.
        ✓ Une constante est définie à l'aide de la fonction define.

                                       define("Couleur", "rouge" );

                                       define("PI", 3.14 );

              ❖ Les variables :

        ✓ Une variable sert à stocker une valeur qui peut changer pendant l’exécution du programme.
        ✓ Une variable commence toujours par le symbole $
        ✓ Le nom est sensible à la casse ($age ≠ $Age)
        ✓ On peut déclarer une variable sans lui donner de valeur en PHP mais son utilisation directe

            provoque un avertissement
        ✓ Le PHP a un typage faible (le type d’une variable dépond de sa valeur)

✓ On distingue plusieurs types de variables :

     Type             Description            Valeurs possibles                  Exemples
Entier (int)     Nombre sans          Positif, négatif, zéro                10, -3, 0
                 décimale
Réel (float)     Nombre avec          Décimal positif, négatif, zéro 3.14, -0.5, 0.0
                 décimale
Booléen (bool)   Valeur logique       true, false                           true, false
Chaîne (string)  Suite de caractères  Lettres, chiffres, symboles,          "Bonjour", "123", ""
                                      vide

2) Le transtypage (conversion de type)
  Le transtypage permet de changer le type d’une variable en un autre type
                                $variable = (type) $variable/valeur;

Les opérateurs de transtypage sont :           Description
          type

                 Convertit une variable en un nombre entier.

(int)            (int) "25" ➔ 25

                 (int) 12.9 ➔ 12

                 Convertit une variable en un nombre réel.

(float)          (float) 25 ➔ 25.0
                 (float) "25.7" ➔25.7

(string)         Convertit une variable en chaine.
                 (string) 25 ➔ "25"

                 (string) 3.14 ➔"3.14"

                 Convertit une variable en booléen.
                     ❑ Valeurs considérées comme false en PHP

(bool)

(array)              ❑ Toutes les valeurs sauf celles listées comme false sont
                          considérées comme true

                 Convertit une variable en tableau.

                 Pour tous les types entier, réel , chaîne de caractères et booléen le
                 fait de convertir une valeur en un tableau résulte en un tableau
                 contenant un seul élément dont l'index vaut zéro

3) Les opérateurs

Arithmétiques Comparaison             Logiques     Concaténation Affectation

       +                   ==         &&
       –                != ou <>
       *                                       ||                   .           =
       /                    >
% (reste de la              <                  !
   division)               <=
                           >=

4) Les tableaux

▪ Les tableaux sont appelés array
▪ Les tableaux peuvent stocker des valeurs de types différents.

T=                           Taki     2024         0.5                 false

     ▪ Lors de la déclaration d'un tableau, il est inutile de préciser sa dimension et le type de
          données qu'il va contenir.

     ▪ Le langage PHP propose également deux types distincts de tableaux :
❖ Tableaux indexés

▪ Un tableau indexé contient des indices numériques
▪ Ces indexes commencent par défaut de 0 et s'incrémentent de 1 à chaque fois.

T=                                 1  2            3                                  Indices

                   0

Pour créer un tableau indexé en PHP il existe plusieurs méthodes :

    $T=array("Taki",2023,0.5,false);                  $T=array();
                                                      $T[0]="Taki";
                                                      $T[1]=2023;
                                                      $T[2]=0.5;
                                                      $T[3]=false;

❖ Tableaux associatifs

▪ Un tableau associatif contient des clés, ces clés sont des chaînes de caractères qui permettent
    d'avoir une idée plus claire sur le contenu des cases.

T=

                      'Nom'           'Année'      'Ouvert'                     Clés

Pour créer ce tableau associatif en PHP
                   $T=array("Nom" => "Taki", "Année" => 2023, "Ouvert" => false);

Fonction                                  Description
 count()
          Retourne le nombre d’éléments d’un tableau
          count(array ): int

          $cars=array("Volvo","BMW","Toyota");
          count($cars)➔ 3

5) Fonctions Mathématiques

Fonction                                  Description
  abs()
  sqrt()  Valeur absolue

round()   abs( int | float ): int|float

 rand()   Retourne la racine carrée

          sqrt( int | float ): float

          La fonction renvoie NaN pour les nombres négatifs.

          Arrondit un nombre à virgule flottante

          round( float ): int

          Génère une valeur aléatoire
              ➢ rand(): int

          retourne un nombre aléatoire entre 0 et la plus grande valeur
          aléatoire possible (getrandmax() dépend du système,
          généralement 2³¹ − 1 (2147483647))

              ➢ rand(int $min, int $max): int
          Retourne une valeur aléatoire, comprise entre $min (inclut) et
          $max (inclut)

    6) Fonctions sur les chaines

✓ Une chaîne de caractères est une succession de caractères.
✓ Les chaînes de caractères doivent être placées entre guillemets simples (‘) ou doubles (")
✓ On peut accéder à un caractère grâce à son rang en utilisant les crochets [ ]

Fonction                                                  Description
  chr()        retourne un caractère à partir de son code ASCII
  ord()        chr( int ): string
 strlen()      retourne la valeur ASCII du premier caractère d’une chaîne
               ord( string ): int
substr()       renvoie la longueur d'une chaîne (0 si la chaine est vide).
               extrait une partie de chaîne

               Renvoie la position de la première occurrence d’une chaîne dans une autre chaîne

strpos()

strcmp() :     Renvoie le résultat de la comparaison de deux chaines
               strcmp(string1, string2): int

               Cette fonction renvoie :

                                        0 :si les deux chaînes sont égales
                                        <0 : si string1< string2
                                        >0 : si string1 > string2
               remplace certains caractères par d’autres caractères dans une chaîne

str_replace()

                     convertir une chaîne en minuscule
strtolower() :

              convertir une chaîne en majuscules.

strtoupper()

              Supprime les espaces en début et fin de chaîne

trim()

7) Les dates et heurs

Fonction                          Description

              Retourne la date et heure selon le format de notre choix.

              date("Y-m-d")➔"2026-01-15" (Date d’aujourd’hui)

date()                 Caractère       Signification          Exemple
                       Y          Année sur 4 chiffres        2026
                       m          Mois (01 à 12)              01
                       d          Jour du mois (01 à 31)      15
                       H          Heure 24h (00 à 23)         14
                       i          Minutes (00 à 59)           37
                       s          Secondes (00 à 59)          08

   time()     Retourne un timestamp Unix (nombre de secondes écoulées depuis le 1ᵉʳ
checkdate()   janvier 1970 à 00:00:00 (UTC) ).
strtotime()
              Vérifie la validité d'une date
              checkdate(month, day, year): bool
              month : Le mois doit être compris entre 1 et 12.

              Day :Le jour doit être un jour autorisé par le mois donné. Les années
              bissextiles sont prises en compte.
              Year :L'année est comprise entre 1 et 32767 inclus.

              convertir en chaine de caractères contenant une date en un format de
              temps «timestamp».

              strtotime(string $datetime): int|false

8) Autres fonction prédéfinis en php

Fonction                                     Description

echo()     Affiche un texte ou des variables

die()      afficher un message et arrête immédiatement l’exécution du script

isset()    vérifier si une variable est définie et si elle a une valeur
           isset($variable): bool

           appelle et exécute un code contenu dans un fichier externe

require()

9) Les structures conditionnelles

                       if(condition 1)
                       {Traitement1 ;}
                       elseif(condition 2)
                       {Traitement2 ;}
                       .
                       .
                       else{traitementN ; }

         10) Les structures itératives
    ➢ La boucle for

                         for (initialisation; condition ; expression)
                         {instructions ;}

RQ : Les instructions sont répétées tanque la condition est vrai .

         ➢ La boucle while
                             while (condition)
                             {
                             instructions ;
                             }

         ➢ La boucle do …while
                             do
                             {
                             instructions ;
                             } while (condition)

III. Transmission des données entre un formulaire et un script PHP
           1. Méthodes de transmission des données

         ▪ Dans un script PHP on peut récupérer des données envoyées via un formulaire.
         ▪ La transmission de données entre un formulaire et un script PHP peut se faire en utilisant

              deux méthodes : GET Ou POST
              Avec la méthode GET, les données à envoyer au script PHP sont écrites directement dans
              l’URL.

    Le principal inconvénient de la méthode GET est l’absence de protection des données
              Avec La méthode POST Les données envoyées ne sont pas visibles dans l’URL, ils sont
              envoyés avec la requête de la page

    La méthode POST est sécurisée car les données ne sont pas exposées dans la barre d’URL .

           2. Les variables superglobales

         ▪ Une variable superglobale est une variable PHP particulière créée par le langage et non par
             le développeur

         ▪ La plupart du temps, elle commence par le symbole $_
         ▪ En distingue deux variables superglobales $_GET et $_POST qui sont de type tableau

             (associatif) et dont le rôle c'est de stocker les données envoyées via un formulaire. Plus
             précisément, la superglobale $_GET va stocker les données envoyées via la méthode get et
             la variable $_POST va stocker les données envoyées via la méthode post.
         ▪ Au moment du clic sur le bouton envoyer, une variable super globale de type tableau dont
             les indices de type chaine sera créé nommée $_POST ou $_GET (ça dépond du type
             d'envoie)
         ▪ Pour récupérer les données saisies à travers les objets des formulaires :
             ➢ $variable=$_GET['Name'] OU $variable=$_POST['Name']
             Ça dépend de la valeur de l’attribut METHOD de la balise FORM (GET ou POST).

             Exemple :

                                                    Si on choisit la méthode d’envoie post lors de la création de ce
                                                    formulaire, le clique sur le bouton envoyer va générer le tableau
                                                    suivant :

                                                     $_POST['nb'] contient la valeur 'Ali Salah'

IV. L’extension mysqli en PHP

         L’extension mysqli en PHP est une interface améliorée pour interagir avec des bases de
         données MySQL.

             Etape 1. Connexion au SGBD
             ❑ Syntaxe Pour établir une connexion au serveur de base de données :

                      $cnx = mysqli_connect($host, $user, $password, $database);
             ❑ Paramètres

                       • $host est l’adresse IP du serveur MySQL/MariaDB
                       • $user est le nom d’utilisateur, • $password est le mot de passe de l’utilisateur
                       • $database est le nom de la base de données à utiliser
             ❑ Résultat : Retourne l'objet connexion ou false sinon
             Étape 2. Requête SQL
             ❑ Syntaxe pour soumettre une requête SQL au SGBD :
                        $res = mysqli_query($cnx, $sql);
             ❑ Paramètres
                       • $cnx est l'objet connexion MySQL
                       • $sql est la requête SQL
             ❑ Résultat : Le résultat dépend du type de la requête :
                        • SELECT : Retourne un objet ressource (mysqli_result) ou false sinon.
                        • UPDATE, INSERT, DELETE : Retourne true ou false.

    Étape 3. Exploitation du résultat
    ❑ Pour exploiter le résultat d'une requête de sélection ($res est l'objet ressource )

                    ➢ mysqli_fetch_array($res);
   Récupère une ligne de résultat sous forme de tableau associatif et indexé et false s’il n’y a
plus de lignes

                    ➢ $mysqli_fetch_row($res);
   Récupère une ligne de résultat sous forme de tableau indexé et false s’il n’y a plus de
lignes

                    ➢ mysqli_num_rows($res)
  Retourne le nombre de lignes dans le résultat d'une requête SELECT

 Pour exploiter le résultat d'une requête : INSERT, UPDATE ou DELETE
                    ➢ mysqli_affected_rows($cnx)

Retourne le nombre de lignes affectées par la dernière requête INSERT, UPDATE ou
DELETE

    Étape 4. Gestion des erreurs

                    ➢ mysqli_error($cnx)
         Retourne le message d'erreur de la dernière requête SQL.

    Étape 5. Fermeture de connexion

                    ➢ mysqli_close(cnx)
         Ferme la connexion à la base de données.
```

## [Magazines] Serie1JS2025

```text
STI

 4 Sciences de l’informatique

Applications pratiques en JavaScript
                 TakiAcademy

      ❖ Télécharger les fichiers HTML et CSS nécessaires pour cet exercice depuis le lien suivant :
                                                     http://bit.ly/46hs0Gy

      ❖ Ajouter les fonctions JavaScript nécessaires.

Exercice 1

  Dans le formulaire Puissance :
      ➢ Le clic sur l’image fait appel à une fonction JavaScript qui permet d’échanger les deux
           valeurs saisies dans A et B.
      ➢ Le clic sur le bouton Calculer fait appel à une fonction JavaScript qui calcule et affiche A à
           la puissance B .

  Exercice 2

  Dans le formulaire Palindrome, le clic sur le bouton Tester fait appel à une fonction JavaScript qui
  permet de vérifier si la chaîne saisie est un palindrome. Le résultat sera affiché dans l’élément <p>

Exercice 3

Dans le formulaire Password, le clic sur le bouton Générer fait appel à une fonction JavaScript qui
permet de générer aléatoirement un mot de passe. Le résultat sera affiché dans l’élément <p>.

      Le mot de passe est généré comme suit :
    ▪ Le code ASCII de la première lettre du nom,
    ▪ Un entier aléatoire à deux chiffres,
    ▪ La première lettre du prénom en majuscule,
    ▪ La longueur du prénom.

Exercice 4

Dans le formulaire Poids idéale Le clique sur le bouton « Calculer » fait appel à :
     ➢ Une fonction qui affiche l’âge de l’utilisateur

➢ Une fonction qui calcule et affiche l’indice IMC(IMC = Poids / Taille²) et le le statut de
 masse corporelle selon le tableau suivant :

Résultat d’IMC  Interprétation de l’IMC

IMC<18.5        État de maigreur

18.5<=IMC<25    Corpulence normale

25<=IMC         Obésité

Exercice 5

Ajouter une fonction qui permet de changer l’image éteinte (bulb_off.png) par une image allumée
(bulb_on.png) lorsqu’elle est survolée, et de modifier l’état de l’ampoule en On (avec une couleur
d’arrière-plan verte)
```
