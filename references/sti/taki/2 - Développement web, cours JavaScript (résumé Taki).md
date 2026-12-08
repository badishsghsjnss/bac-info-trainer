# Développement web : cours JavaScript — résumé Taki
> Source : 2 - Développement web - Cours javascript.pdf (Taki Academy)

*Page de garde : « STI — Bac Sciences de l'informatique — Résumé : Cours Le langage JavaScript — TakiAcademy ». Document imprimé de 26 pages (la page 26 est la couverture arrière). Les trois autres résumés « Développement web » (HTML5, CSS3, JavaScript) sont transcrits dans « 2 - Développement web (résumé Taki).md ».*

## I. Introduction

JavaScript (« JS » en abrégé) est un langage de programmation dynamique complet qui, appliqué à un document HTML, peut fournir une interactivité dynamique sur les sites Web.
C'est un langage de script web côté client qui est adopté universellement par chaque navigateur Web pour son support.
C'est le navigateur qui interprète les codes HTML, CSS et JavaScript. L'interprétation dépend naturellement du type de navigateur utilisé et de sa version.
JavaScript est un langage orienté objet et événementiel. Le développeur peut créer des objets sur la page, avec des propriétés et des méthodes, et leur associer des actions en fonction d'événements déclenchés par le visiteur (passage de souris, clic, saisie clavier, etc.)

## II. Le formalisme de base de JavaScript

*(Sur le PDF, des accolades indiquent : les lignes du début et de la fin sont des « Balises HTML », le contenu de `<script>` est le « Script en JavaScript ».)*

```html
<!DOCTYPE HTML>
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
```

```javascript
// Commentaire sur une ligne
/*Commentaire sur plusieurs lignes*/
```

## III. Les différents emplacements d'un code JavaScript
- ➢ En entête de page `<head> … </head>`
- ➢ Dans le corps de la page `<body> … </body>`
- ➢ Dans un événement d'un objet de la page
- ➢ Dans un fichier séparé qui a souvent l'extension « .js »

```html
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
```

❖ Fichier code.js
```javascript
function fermer()
{
   close();
}
```

❖ Fichier page.html
```html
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
```

## IV. Les actions élémentaires simples

### 1) Les instructions d'affichage

#### a) La méthode : document.write

La méthode write() de l'objet document permet d'écrire des expressions HTML ou du code JavaScript dans un document. Elle est principalement utilisée pour les tests : si elle est utilisée après le chargement complet d'un document HTML, elle supprimera tout le HTML existant.

```html
<script>
   let d=new Date() ;
   document.write("Nous somme le : "+d);
</script>
```

#### b) La méthode : alert()

La méthode alert() affiche une boîte d'alerte avec un message spécifié et un bouton « OK ». Une boîte d'alerte est souvent utilisée si vous souhaitez vous assurer que les informations parviennent à l'utilisateur.

```html
<script>
   let a=5 ;
   alert("La valeur de a est : "+a);
</script>
```

#### c) La propriété « innerHTML »

innerHTML est une propriété de tout élément HTML qui désigne le contenu qui se trouve entre la balise ouvrante et la balise fermante. On l'utilise pour lire et/ou insérer dynamiquement un contenu dans une page.

```html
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
```

### 2) Les instructions d'entrée

#### a) La méthode : prompt()

La méthode prompt() de l'objet window affiche une boîte de dialogue, éventuellement avec un message, qui invite l'utilisateur à saisir un texte.
Syntaxe : `objet = window.prompt("message", "défaut");`

```html
<script>
  let a=prompt("Donner votre nom : ","") ;
  let b= prompt("Donner votre prénom : ","") ;
  alert(" Bonjour : "+b+" "+a) ;
</script>
```

#### b) Les champs du formulaire

Les entrées/sorties sont possibles à l'aide des objets graphiques du formulaire.

```html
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
```
(coquille ? `< /p>` avec un espace)

> **Remarque :**
> La méthode « getElementById » de l'objet « document » renvoie l'élément qui a l'attribut ID avec la valeur spécifiée. Cette méthode est l'une des méthodes les plus courantes du DOM HTML (Document Object Model) et elle est utilisée presque chaque fois que vous souhaitez manipuler ou obtenir des informations sur un élément de votre document. Syntaxe : `document.getElementById(elementID)`

#### c) L'affectation

L'opération d'affectation consiste à attribuer une valeur à une variable. Elle est représentée par le symbole « = » en JavaScript.

## V. Les constantes et les variables

### 1) Les variables

#### a) De façon implicite
Décrire directement le nom de la variable suivi de la valeur attribuée.
```html
<script>
   age = prompt ("Donnez votre âge : ","");
   moy = 15.85 ;
</script>
```

#### b) De façon explicite
Le mot-clé « let » permet de définir une variable locale. Ces variables ont une portée de bloc, c'est-à-dire qu'elles ne sont accessibles qu'au sein du bloc de code dans lequel elles sont définies. Un bloc est délimité par des accolades {} (if, for, while, function, …).
```html
<script>
   let age = prompt ("Donnez votre âge : ","");
   let moy = 15.85 ;
</script>
```

> **Remarque :** une variable déclarée sans valeur aura la valeur undefined.

### 2) Les constantes
Il est possible de créer des constantes en lecture seule en utilisant le mot-clé « const ». Les constantes ont une portée de bloc.
```html
<script>
  const pi=3.14;
  const h=24;
</script>
```

### 3) Les types de données en JavaScript

En JavaScript, il existe 8 types de données :
- Le type « String » : chaîne de caractères
- Le type « Number » : les nombres entiers et les nombres à virgule flottante.
- Le type « BigInt » : pour stocker de très grandes valeurs
- Le type « boolean » : booléen
- Le type « Null » : nul / vide
- Le type « Undefined » : indéfini
- Le type « Symbol » : symbole
- Le type « Object » : objet (Date, Array, …)

> **Remarque :**
> - Il ne faut pas déclarer le type de données d'une variable.
> - La fonction « typeof nom_variable » permet de connaître le type de donnée d'une variable.

### 4) La portée des variables en JavaScript

**Exemple1 :**
```html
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
```
Affichage : « Votre âge : 18 » ; « Vous êtes : » (vide, car `msg` n'existe pas en dehors du bloc `if`).

**Exemple2 :**
```html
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
```

➔ Résultat affiché :
```text
La valeur de x avant :2
La valeur de y avant :3
La valeur de x :22
La valeur de y :33
La valeur de x après :22
La valeur de y après :3
```

Les variables déclarées (de façon explicite ou implicite) au début du script, en dehors et avant toutes fonctions, sont des variables globales.
Dans une fonction :
- Une variable déclarée par le mot clé « let » est locale à cette fonction ;
- Une variable déclarée sans le mot clé « let », sa portée sera globale.

> **Remarque :** les éléments du bloc seront locaux pour le code qui contient le bloc (que ce soit une fonction ou le contexte global).

## VI. Les opérateurs prédéfinis

### 1) Les opérateurs de calcul

| Signe | Signification |
|---|---|
| + | Addition |
| - | Soustraction |
| * | Multiplication |
| / | Division |
| % | Modulo (reste de la division) |
| = | Affectation |

### 2) Les opérateurs de comparaison

| Signe | Signification |
|---|---|
| = = | Egal |
| < | Inférieur |
| <= | Inférieur ou égal |
| > | Supérieur |
| >= | Supérieur ou égal |
| != | Différent |

### 3) Les opérateurs associatifs

Ce sont des opérateurs qui réalisent un calcul dans lequel une variable intervient des deux côtés du signe (dans notre exemple x = 11 et y = 5).

| Signe | Nom | Signification | Exemple | Résultat |
|---|---|---|---|---|
| += | Plus égal | x = x+y | x += y | 16 |
| -= | Moins égal | x = x-y | x -= y | 6 |
| *= | Multiplié égal | x = x*y | x *= y | 55 |
| /= | Divisé égal | x = x/y | x /= y | 2.2 |

### 4) Les opérateurs logiques

| Signe | Nom | Exemple |
|---|---|---|
| && | ET | (Condition1) && (Condition2) |
| \|\| | OU | (Condition1) \|\| (Condition2) |
| ! | NON | ! (Condition) |

### 5) Les opérateurs d'incrémentation

Ces opérateurs vont augmenter ou diminuer la valeur d'une variable d'une unité. Dans notre exemple, x vaut initialement 3.

| Signe | Signification | Exemple | Résultat |
|---|---|---|---|
| x++, ++x | Incrémentation (x++ est le même que x=x+1) | Y=x++ ; | Y=3 et x=4 |
| | | Y=++x ; | Y=4 et x=4 |
| x--, --x | Décrémentation (x-- est le même que x=x-1) | Y=x-- ; | Y=3 et x=2 |
| | | Y=--x ; | Y=2 et x=2 |

## VII. Les méthodes prédéfinies

### 1) Les méthodes prédéfinies sur l'objet « Number »

| Nom | Rôle | Exemple |
|---|---|---|
| **Number(ch)** | Convertit une chaîne ch en un nombre. (Si la conversion n'est pas possible, la fonction retourne **NaN**). | Number("10") = 10 ; Number("15.50") = 15.50 ; Number("15a") = NaN |
| **isNaN(x)** | Retourne **true** si la valeur de x n'est pas numérique, **false** si elle est numérique. | isNaN("ahmed") = true ; isNaN("25") = false |
| **String(x)** | Retourne la conversion d'un nombre x en une chaîne de caractères. | x = 123 ; String(x) = "123" |
| **parseInt(ch [,b])** | Convertit une chaîne ch en un nombre entier exprimé dans la base b. (Si la conversion n'est pas possible, la fonction retourne **NaN**). | parseInt("15.33") = 15 ; parseInt("b1.5") = NaN ; parseInt("1100", 2) = 12 |
| **parseFloat(ch)** | Convertit une chaîne ch en un nombre décimal. (Si la conversion n'est pas possible, la fonction retourne **NaN**). | ch = "10.33" ; parseFloat(ch) = 10.33 |

### 2) Les méthodes prédéfinies sur l'objet « Math »

| Nom | Rôle | Exemple |
|---|---|---|
| **Math.abs(x)** | Retourne la valeur absolue de x. | y = Math.abs(-5) ➔ y = 5 |
| **Math.sqrt(x)** | Retourne la racine carrée de x (x≥0). | y = Math.sqrt(9) ➔ y = 3 |
| **Math.round(x)** | Retourne l'arrondi (entier) du réel x passé en paramètre. | y = Math.round(3.7) ; y = 4 |
| **Math.trunc(x)** | Retourne la troncature entière d'un nombre en retirant sa partie décimale. | y = Math.trunc(5.8) ; y = 5 |
| **Math.random()** | Retourne un réel aléatoire dans [0, 1[ (1 exclus) | y = Math.random() ; y = 0.235 |

### 3) Les méthodes prédéfinies sur l'objet « String »

| Nom | Rôle | Exemple |
|---|---|---|
| **+** | Permet de concaténer deux ou plusieurs chaînes. | ch="Java"+"script" ; ch = "Javascript" |
| **ch.length** | Est une propriété qui retourne la longueur d'une chaîne de caractères ch ou 0 si elle est vide. | ch="javascript" ; ch.length = 10 |
| **ch.charAt(i)** | Retourne le caractère d'une chaîne ch dont le rang i est donné en paramètre. | ch="javascript" ; ch.charAt(3) = "a" |
| **ch.indexOf(ch1 [,p])** | Retourne la position de la 1ère occurrence de ch1 dans ch en effectuant la recherche à partir de la position p. (Retourne -1 si ch1 n'existe pas). | ch="javascript" ; ch.indexOf("a",0) = 1 |
| **ch.lastIndexOf(ch1 [,p])** | Retourne la position de la dernière occurrence de ch1 dans ch à partir de la position p. (Retourne -1 si ch1 n'existe pas). | ch="javascript" ; ch.lastIndexOf("a",0) = 3 (coquille ? avec p = 0 la recherche part de la position 0 vers le début et donne -1 ; `ch.lastIndexOf("a")` donne 3) |
| **ch.substring(d, f)** | Retourne une sous-chaîne de ch de la position d à la position f (non incluse). | ch="javascript" ; ch.substring(4,10) = "script" |
| **ch.replace(ch1, ch2)** | Retourne une chaîne dans laquelle la 1ère occurrence de ch1 dans ch est remplacée par ch2. | ch="Bonjour" ; ch=ch.replace("jour","soir") ; ch = "Bonsoir" |
| **ch.toUpperCase()** | Convertit tous les caractères de ch en majuscule. | ch="Jour" ; ch.toUpperCase() = "JOUR" |
| **ch.toLowerCase()** | Convertit tous les caractères de ch en minuscule. | ch="JOUR" ; ch.toLowerCase() = "jour" |
| **ch.trim()** | Supprime tous les espaces existants au début et à la fin de ch. | ch="   Java Script   " ; ch.trim() = "Java Script" |
| **ch.charCodeAt(p)** | Retourne le code ASCII du caractère à la position p. | "Java".charCodeAt(1) = 97 |
| **String.fromCharCode(num1, …, numN)** | Retourne une chaîne formée par la concaténation des résultats de conversion des codes passés en paramètre. | String.fromCharCode(98, 97, 99) = "bac" |

### 4) Les méthodes prédéfinies sur l'objet « Array »

| Nom | Rôle | Exemple |
|---|---|---|
| **length** | Propriété qui représente le nombre d'éléments dans un tableau. | let t = [1, 5, 8, 15] ; t.length = 4 |

### 5) Les méthodes prédéfinies sur l'objet « Date »

| Nom | Rôle | Exemple |
|---|---|---|
| **new Date()** | Retourne un objet contenant la date et l'heure courante. | d = new Date() ➔ d = Thu Oct 31 2024 13:50:54 GMT+0100 (UTC+01:00) |
| **new Date(ch)** | Retourne un objet Date à partir d'une chaîne de caractères ch représentant la date. | d = new Date("2024-10-20") ➔ d = Sun Oct 20 2024 01:00:00 GMT+0100 (UTC+01:00) |
| **d.getDate()** | Retourne le jour du mois (de 1 à 31) pour la date spécifiée. | d = new Date("2024-10-31") ; d.getDate() ➔ 31 |
| **d.getMonth()** | Retourne le numéro du mois (de 0 à 11) pour la date spécifiée (janvier est 0, février est 1, …). | d = new Date("2024-10-31") ; d.getMonth() ➔ 9 |
| **d.getFullYear()** | Retourne la valeur de l'année sur 4 chiffres. | d = new Date("2024-10-31") ; d.getFullYear() ➔ 2024 |
| **d.toString()** | Retourne une chaîne de caractères représentant la date d. | d = new Date() ; y = d.toString() ; y = 'Thu Oct 31 2024 13:59:15 GMT+0100 (UTC+01:00)' |

### 6) Les méthodes pour sélectionner des éléments HTML

| Méthode | Rôle |
|---|---|
| **document.getElementById()** | Permet de sélectionner un élément unique en fonction de son identifiant. |
| **document.getElementsByName()** | Permet de sélectionner tous les éléments ayant le même nom. |

### 7) Modification du contenu, des attributs ou des styles des éléments HTML

| Syntaxe | Rôle |
|---|---|
| **element.attribut = valeur** | Change la valeur de l'attribut d'un élément HTML. Exemples d'attributs : value, checked, disabled, readonly, src, muted. |
| **element.style.propriété = valeur** | Change le style d'un élément HTML. Exemples de styles : color, background, border, font, width, height. |
| **element.methode()** | Effectue une action sur un élément HTML. Exemples de méthodes : play(), pause() |

## VIII. Les structures de contrôle conditionnelles

### 1) La structure simple

| La forme réduite | La forme complète |
|---|---|
| `if (condition vraie) { Traitement 1 ; }` | `if (condition vraie) { Traitement 1 ; } else { Traitement 2 ; }` |

**Exemple1 :**
```html
<script>
  let N = Number(prompt ("Donnez un entier : ",""));
  let msg = "impair" ;
  if (N%2 == 0)
  {
      msg = "pair";
  }
  alert(N+" est "+msg) ;
</script>
```

**Exemple2 :**
```html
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
```

### 2) La structure généralisée

Vocabulaire et syntaxe :
```javascript
if (condition 1)
  {Traitement 1 ;}
else if (condition 2)
  {Traitement 2 ;}
  ……………………
else if (condition n-1)
  {Traitement n-1 ;}
else
  {Traitement n ;}
```

**Exemple :**
```html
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
```

### 3) La structure à choix multiples

Vocabulaire et syntaxe :
```javascript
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
```

**Exemple :**
```html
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
```

> **Remarques :**
> - L'instruction break permet de quitter la structure switch après l'exécution du bloc convenable ;
> - Lorsque le résultat de l'expression est différent de toutes les valeurs envisagées, c'est le bloc n relatif à default qui sera exécuté ;
> - La clause default : bloc n est facultative.

## IX. Les structures de contrôle itératives

### 1) La structure itérative complète (for)

Permet de répéter l'exécution d'un bloc d'instructions un certain nombre de fois connu d'avance :
```javascript
for (initialisation ; condition ; progression)
{
   instructions ;
}
```
- ➢ Initialisation : les instructions d'initialisation nécessaires ;
- ➢ Condition : la condition de continuité (bouclage) ;
- ➢ Progression : définit le pas du compteur (pas forcément + ou – 1)

**Exemple :** afficher les nombres parfaits compris entre 2 et 1000. (Un nombre est dit parfait s'il est égal à la somme de ses diviseurs sauf lui-même).
```html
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
```

### 2) La structure do … while

Permet de répéter l'exécution des instructions tant que la condition est vérifiée.
```javascript
do
{
     instructions;
} while (condition(s));
```

**Exemple :** lire un nombre compris entre 10 et 100.
```html
<script>
do
{
     n=Number(prompt("donner un nombre",""));
} while (n<10 || n >100 || isNaN(n));
</script>
```

### 3) La structure while
```javascript
while (condition(s))
{
 instructions ;
}
```

**Exemple :**
```html
<script>
i=1 ;
while(i<20)
{
     i=i*2 ;
     document.write(i+"<br>");
}
</script>
```

## X. Les fonctions en JavaScript

En JavaScript, il existe deux types de fonctions :
- ➢ Les fonctions prédéfinies, on les appelle « méthodes ». Elles sont associées à un objet particulier comme la méthode write() de l'objet document.
- ➢ Les fonctions déclarées par le programmeur selon les besoins de l'application.

Pour déclarer une fonction, on utilise la syntaxe suivante :
```javascript
function nom_de_la_fonction(arguments)
{
  Instructions ;
  [return nom_variable ;]
}
```

**Activité :** Écrire un code « JavaScript » permettant d'afficher la somme de deux nombres saisis dans deux zones de texte en cliquant sur le bouton « Somme ».
```html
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
```

## XI. Les évènements HTML

### 1) Présentation

Les évènements sont des actions qui se produisent et auxquelles on va pouvoir répondre en exécutant un code. Par exemple, on va pouvoir afficher ou cacher du texte à la suite d'un clic d'un utilisateur sur un élément, changer la taille d'un texte lors du passage de la souris d'un utilisateur sur un élément, etc. La programmation des évènements se fait en associant à chaque évènement une action.
La syntaxe est la suivante :
```html
<nom_balise OnEvenement = "action">
```

### 2) Liste des évènements

| Évènement | Déclenchement |
|---|---|
| onblur | Se déclenche au moment où l'élément perd le focus. |
| onclick | Se déclenche lors d'un clic sur l'élément. |
| onfocus | Se déclenche au moment où l'élément obtient le focus. |
| oninput | Se déclenche dès que la valeur d'un élément a changé. |
| onload | Se déclenche lorsque la page est complètement chargée. |
| onmouseover | Se déclenche lorsque le pointeur de la souris survole l'élément. |
| onmouseout | Se déclenche lorsque le pointeur de la souris sort de l'élément. |
| onplay | Se déclenche lorsque la lecture d'un fichier audio/vidéo commence. |
| onpause | Se déclenche lorsqu'un élément audio/vidéo est mis en pause. |
| onsubmit | Se déclenche lorsqu'un formulaire est soumis. |
| onchange | Se déclenche lorsque la valeur d'un élément est modifiée. |
| onkeydown | Se déclenche lorsqu'une touche du clavier est pressée. |
| onkeyup | Se déclenche lorsqu'une touche du clavier est relâchée. |

**Exemple :** soit la page web nommée « evenement.html » contenant le formulaire suivant, composé de deux zones de saisie, et offrant les fonctionnalités suivantes :
- ➢ Au chargement de la page, le message « Soyez le bienvenu » est affiché ;
- ➢ Au fur et à mesure que le texte est saisi dans la première zone, la deuxième zone indique le nombre de caractères tapés ;
- ➢ Lorsque le curseur quitte la première zone, le texte saisi est mis en majuscule.

```html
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
```

## XII. Les formulaires en JavaScript

### 1) Le contrôle : zone de texte

Récupérer la valeur d'une zone de texte :
```html
<script>
        x = document.getElementById('id').value;
        alert("La valeur de x est : "+x) ;
</script>
```

Afficher une valeur dans une zone de texte :
```html
<script>
        document.getElementById('id').value = "Bienvenu";
</script>
```

Mettre en forme une zone de texte :
```html
<script>
        x = document.getElementById('id') ;
        x.style.border="2px dashed red";
</script>
```

### 2) Les boutons radio

**Exemple :** soit le fichier nommé « signe.html » qui comporte un code JavaScript permettant de donner en entrée le signe du discriminant (delta) d'une équation du second degré, puis affiche le nombre de solutions possibles.

```html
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
```

**Solution 2 :**
```html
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
```

> **Remarques :**
> - ➢ Pour vérifier l'état d'une case d'option (cochée ou pas), on utilise la propriété « checked » qu'on peut affecter à une variable booléenne.
> - ➢ Pour récupérer la valeur d'une case d'option, on utilise la propriété « value » qu'on peut affecter à une variable.

### 3) Les cases à cocher

**Exemple :** soit le fichier nommé « premier.html » qui comporte un script JavaScript permettant de sélectionner les nombres premiers parmi la liste des nombres suivants : 11 ; 24 ; 37 ; 49, puis affiche si la réponse est correcte ou non.

```html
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
```

**Solution 2 :**
```html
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
```

> **Remarques :**
> - ➢ Pour vérifier l'état d'une case à cocher (cochée ou pas), on utilise la propriété « checked » qu'on peut affecter à une variable booléenne.
> - ➢ Pour récupérer la valeur d'une case à cocher, on utilise la propriété « value » qu'on peut affecter à une variable.

### 4) La liste déroulante

**Exemple :** soit le fichier nommé « couleur.html » qui comporte un script JavaScript permettant de modifier la couleur d'un texte en sélectionnant la couleur souhaitée à partir d'une liste déroulante.

```html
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
```

> **Remarques :**
> - La propriété « selectedIndex » : retourne l'indice de l'élément sélectionné dans une liste déroulante à sélection unique. (L'indice d'une liste déroulante commence par 0)
>   Exemple : `s = document.getElementById("nom_id").selectedIndex ;`
> - La propriété « value » : renvoie la valeur de l'élément sélectionné.
>   Exemple : `valeur = document.getElementById("nom_id").value ;`
> - La propriété « text » : renvoie le texte de l'élément sélectionné ;
>   Exemple : `texte = document.getElementById("nom_id").text ;`

*La page 26 est la couverture arrière (Magazines), sans contenu de cours.*
