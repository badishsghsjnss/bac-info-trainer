# Développement web (HTML5, CSS3, JavaScript) — résumé Taki
> Source : 2 - Développement web - Le langage HTML5.pdf (Taki Academy)
> Source : 2 - Développement web - Le langage CSS3.pdf (Taki Academy)
> Source : 2 - Développement web - Le langage JavaScript.pdf (Taki Academy)

*Trois résumés illustrés (infographies) de la section « Résumé du cours » du chapitre Développement web. Le quatrième résumé de cette section, « Cours javascript », est transcrit dans « 2 - Développement web, cours JavaScript (résumé Taki).md ». Les illustrations décoratives (personnage, ordinateur, icônes) ne sont pas décrites.*

# Partie 1 — Le langage HTML5

*Page de garde : « Magazines — STI — 4 Sciences de l'informatique — Le langage HTML5 — TakiAcademy ».*

## Page 1 — Le langage HTML5 : notions essentielles (4e Sciences de l'Informatique)

**Objectifs du chapitre**
- ✔ Comprendre le rôle du HTML.
- ✔ Connaître la structure d'une page HTML.
- ✔ Utiliser correctement les balises et les attributs.
- ✔ Différencier les éléments de bloc et les éléments en ligne.
- ✔ Comprendre le flux normal des éléments.

**1 — Qu'est-ce que le HTML ?**
Le HTML (HyperText Markup Language) est le langage de balisage utilisé pour structurer le contenu des pages web.

**2 — À quoi sert le HTML ?**
- Structurer le contenu : titres, paragraphes, listes, tableaux, etc.
- Insérer des éléments multimédias : images, vidéos, audio.
- Créer des liens hypertextes.
- Ajouter des formulaires pour recueillir des données utilisateur.
- Définir la sémantique du contenu.

**Contenu du chapitre**
1. Introduction au HTML5.
2. Structure minimale d'un document HTML.
3. Balises et attributs.
4. Éléments de bloc et éléments en ligne.
5. Le flux normal des éléments.
6. Les principales balises HTML5 (résumé).
7. Autres balises importantes.
8. Formulaires et attributs associés.

> **À retenir :** Le HTML est la base de toutes les pages web. Il permet d'organiser le contenu de manière logique et compréhensible pour le navigateur et pour les utilisateurs.

## Page 2 — Notions essentielles

**1 — Structure minimale d'un document HTML**
```html
<!DOCTYPE html>
<html lang="fr">
<head>
   <meta charset="UTF-8">
   <title>Titre de la page</title>
</head>
<body>
   <!-- Contenu de la page -->
</body>
</html>
```

**2 — Rôle des éléments**

| Élément | Rôle |
|---|---|
| `<!DOCTYPE html>` | Déclare que le document est un document HTML5. |
| `<html lang="fr">` | Élément racine : contient tout le contenu de la page. L'attribut lang précise la langue du document. |
| `<head>` | Contient des informations sur la page (non visibles dans la page). |
| `<meta charset="UTF-8">` | Définit l'encodage des caractères (UTF-8). |
| `<title>` | Définit le titre de la page affiché dans l'onglet du navigateur. |
| `<body>` | Contient le contenu visible de la page (textes, images, liens, etc.). |

**3 — Ordre d'imbrication des éléments**
*Schéma en boîtes emboîtées : `<!DOCTYPE html>` au-dessus ; dans `<html lang="fr">` … `</html>` se trouvent `<head>` (contenant `<meta charset="UTF-8">` et `<title>Titre de la page</title>`) puis `<body>` (contenant `<!-- Contenu de la page -->`).*

> **À retenir :**
> - Le `<head>` contient des informations qui ne sont pas affichées dans la page.
> - Le `<body>` contient tout ce qui est visible par l'utilisateur dans le navigateur.

## Page 3 — Balises et attributs

**1 — Qu'est-ce qu'une balise ?**
Une balise est une instruction écrite entre chevrons (< et >) qui permet de structurer le contenu d'une page HTML.
*Schéma : `<p>Contenu</p>` — `<p>` = balise ouvrante, `Contenu` = contenu, `</p>` = balise fermante.*

**2 — Balises orphelines**
Certaines balises n'ont pas de balise fermante. On les appelle des balises orphelines.
- `<br>` : insère un saut de ligne.
- `<hr>` : insère une ligne horizontale de séparation.
- `<img>` : insère une image. Elle possède des attributs.

**3 — Qu'est-ce qu'un attribut ?**
Un **attribut** fournit des informations supplémentaires à une balise. Il est placé dans la balise ouvrante et s'écrit sous la forme : `nom="valeur"`.

**4 — Exemple décomposé**
Voici un lien HTML vers YouTube qui s'ouvre dans un nouvel onglet.
```html
<a href="https://www.youtube.fr" target="_blank">YouTube</a>
```
*Légendes : `<a` = balise ouvrante ; `href=…` = attribut href ; `target="_blank"` = attribut target ; `YouTube` = texte cliquable ; `</a>` = balise fermante.*

**5 — Attributs globaux et fréquents**

| Attribut | Rôle | Exemple |
|---|---|---|
| lang | Indique la langue du contenu. | `lang="fr"` |
| style | Applique un style CSS en ligne. | `style="color: blue;"` |
| title | Affiche une information au survol. | `title="Aide"` |
| id | Identifie un élément de manière unique. | `id="titre"` |
| class | Associe un élément à une ou plusieurs classes CSS. | `class="important"` |

> **À retenir :**
> - Les balises HTML permettent de structurer le contenu d'une page web.
> - Certaines balises n'ont pas de fermeture : ce sont des balises orphelines.
> - Les attributs donnent des informations supplémentaires aux balises.

> **À retenir :**
> - Les balises structurent le contenu.
> - Certaines balises sont orphelines.
> - Les attributs apportent des informations supplémentaires.

## Page 4 — Éléments de bloc et éléments en ligne

**1 — Définition**
Chaque élément HTML possède par défaut un comportement d'affichage : bloc ou en ligne.

**2 — Comparaison : éléments de bloc vs éléments en ligne**

| Aspect | Éléments de bloc | Éléments en ligne |
|---|---|---|
| Affichage | Occupent toute la largeur disponible. | Occupent seulement l'espace nécessaire à leur contenu. |
| Retour à la ligne | Provoquent un retour à la ligne avant et après l'élément. | Ne provoquent pas de retour à la ligne, restent dans la même ligne. |
| Contenu autorisé | Peuvent contenir des éléments de bloc et des éléments en ligne. | Ne peuvent contenir que des éléments en ligne (pas de bloc). |
| Exemples courants | `<div>`, `<p>`, `<h1>`, `<section>`, `<ul>` | `<span>`, `<a>`, `<strong>`, `<img>`, `<em>` |

*Schéma : BLOC = empilé verticalement (rectangles l'un sous l'autre) ; LIGNE = aligné horizontalement (rectangles côte à côte).*

**3 — Exemple : éléments de bloc**
*`<h1>`, `<p>`, `<p>` s'affichent l'un sous l'autre : « Titre principal », « Ceci est le premier paragraphe. », « Ceci est le deuxième paragraphe. »*

**4 — Exemple : éléments en ligne**
```html
Ceci est du <strong>texte fort</strong>,
un peu d'<em>emphase</em> et
un <a href="https://www.example.com">lien</a>.
```
*Rendu : « Ceci est du **texte fort**, un peu d'*emphase* et un lien. » sur une seule ligne.*

> **Remarque :** Ces comportements sont ceux par défaut. Le CSS permet de les modifier si nécessaire.

> **À retenir :** Un élément HTML peut être de type bloc ou en ligne par défaut, mais le CSS peut changer son affichage avec la propriété `display`.

## Page 5 — Le flux normal

**1 — Qu'est-ce que le flux normal ?**
Le flux normal est le comportement par défaut des éléments HTML lorsqu'aucune mise en page particulière (CSS) n'est appliquée.

**2 — Comment se comportent les éléments ?**
- Les éléments de type bloc occupent toute la largeur disponible et s'empilent verticalement les uns sous les autres.
- Les éléments de type ligne s'alignent horizontalement les uns à la suite des autres et passent à la ligne uniquement si l'espace disponible est insuffisant.

**3 — Exemple de code HTML**
```html
<!DOCTYPE html>
<html lang="fr">
  <head>
    <meta charset="UTF-8">
    <title>Exemple flux normal</title>
  </head>
  <body>
    <h1>Titre principal </h1>
    <p>Voici un paragraphe contenant du
      <strong>texte en gras</strong>
      et du <em>texte en italique</em>.</p>
    <p>Ceci est un autre paragraphe.
      Il contient <strong>un mot important</strong>
      et <em>un mot en italique</em>..</p>
  </body>
</html>
```

**4 — Résultat dans le navigateur**
*« Titre principal » en grand ; « Voici un paragraphe contenant du **texte en gras** et du *texte en italique*. » ; « Ceci est un autre paragraphe. Il contient **un mot important** et *un mot en italique*. »*

**5 — Interprétation**
- Le titre `<h1>` est un élément de type bloc : il occupe toute la largeur et commence sur une nouvelle ligne.
- Les paragraphes `<p>` sont aussi des éléments de type bloc : ils s'empilent verticalement.
- Les éléments `<strong>` et `<em>` sont de type ligne : ils ne provoquent pas de retour à la ligne et se placent dans le texte courant.

> **À retenir :** Dans le flux normal :
> - Les éléments de type bloc s'empilent verticalement.
> - Les éléments de type ligne s'alignent horizontalement dans leur conteneur.
> - Ce comportement par défaut facilite la lecture et la structure de la page.

## Page 6 — Éléments de structuration de texte et média

**1 — `<h1>` à `<h6>` : niveaux de titre**
- **Rôle :** définir les titres et sous-titres d'un document.
- **Exemple :**
```html
<h1>Titre principal</h1>
<h2>Sous-titre</h2>
```
*Rendu : « Titre principal », « Sous-titre », « Titre niveau 3 » … « Titre niveau 6 » en tailles décroissantes.*
- **Remarque :** `<h1>` est le plus important, `<h6>` le moins important.

**2 — `<p>` : paragraphe**
- **Rôle :** définir un paragraphe de texte.
- **Exemple :**
```html
<p>Le HTML permet de structurer le contenu d'une page web.</p>
```
- **Remarque :** les navigateurs ajoutent automatiquement un espace avant et après.

**3 — Autres balises utiles**

| Balise | Rôle |
|---|---|
| `<br>` | Saut de ligne simple. |
| `<hr>` | Ligne de séparation thématique. |
| `<cite>` | Titre d'une œuvre ou d'une source. |
| `<mark>` | Texte surligné. |
| `<address>` | Coordonnées de l'auteur ou du propriétaire. |
| `<output>` | Résultat d'un calcul ou d'une action. |

**4 — `<details>` et `<summary>` : contenu dépliant**
- **Rôle :** `<details>` crée une zone que l'utilisateur peut ouvrir ou fermer. `<summary>` définit son titre visible.
- **Exemple :**
```html
<details open>
  <summary>En savoir plus</summary>
  <p>HTML structure le contenu
     d'une page web.</p>
</details>
```
*Rendu : « ▶ En savoir plus », puis « HTML structure le contenu d'une page web. »*

**5 — `<img>` : image**
- **Rôle :** insérer une image dans la page.
- **Exemple :**
```html
<img src="images/logo.png"
     alt="Logo du site">
```
- **Remarque :** l'attribut `alt` décrit l'image pour l'accessibilité.

**6 — `<figure>` et `<figcaption>` : figure légendée**
- **Rôle :** `<figure>` regroupe un contenu autonome, comme une image, un schéma ou un exemple de code. `<figcaption>` définit la légende qui décrit ce contenu.
- **Exemple :**
```html
<figure>
  <img src="montagne.jpg"
       alt="Paysage de montagne">
  <figcaption>Un paysage
     de montagne.</figcaption>
</figure>
```

**7 — Balises média : `<audio>`, `<video>` et `<source>`**
- **Rôle :** intégrer des contenus audio et vidéo.
- **Attributs clés :** `controls` (affiche les commandes), `src` (fichier média), `type` (format MIME), `media` (pour `<source>`).
```html
<audio controls>
  <source src="son.mp3" type="audio/mp3">
  Votre navigateur ne supporte pas l'audio.
</audio>

<video controls width="320">
  <source src="video.mp4" type="video/mp4">
  Votre navigateur ne supporte pas la vidéo.
</video>
```
*Rendu : un lecteur audio (0:00 / 1:20) et un lecteur vidéo avec leurs commandes.*

## Page 7 — Les liens hypertextes et l'attribut target

**1 — La balise `<a>` : lien hypertexte**
La balise `<a>` (anchor) permet de créer un lien hypertexte vers une autre page, un fichier, une adresse e-mail ou une autre ressource sur Internet.

Syntaxe générale :
```html
<a href="URL">Texte du lien</a>
```
Exemple de code :
```html
<a href="https://www.example.com">
  Visiter le site
</a>
```
Lorsque l'utilisateur clique sur le lien, le navigateur se rend à l'adresse indiquée dans l'attribut `href`.

**2 — L'attribut `target`**
L'attribut `target` permet d'indiquer dans quelle fenêtre ou quel onglet le lien doit s'ouvrir.

| Valeur | Sens | Explication | Exemple |
|---|---|---|---|
| `_self` | Même page ou même cadre | Le lien remplace le contenu actuel. | `<a href="page.html" target="_self">Lien</a>` |
| `_blank` | Nouvel onglet | La page liée s'ouvre dans un nouvel onglet. | `<a href="page.html" target="_blank">Lien</a>` |
| `_parent` | Cadre parent direct | Le lien remonte d'un seul niveau. | `<a href="page.html" target="_parent">Lien</a>` |
| `_top` | Fenêtre entière | Le lien quitte toutes les iframe et occupe toute la fenêtre. | `<a href="page.html" target="_top">Lien</a>` |
| `nomCadre` | Cadre portant ce nom | Le lien s'ouvre dans l'iframe dont l'attribut name correspond. | `<a href="page.html" target="contenu">Lien</a>` |

*Schémas : pour chaque valeur, une fenêtre avant/après. `_parent` : une page parent contenant iframe (niveau 1) qui contient iframe (niveau 2) ; le lien cliqué dans le niveau 2 s'affiche dans le niveau 1. `_top` : la page s'affiche dans toute la fenêtre. `nomCadre` : deux iframe name="menu" et name="contenu" ; le lien s'affiche dans l'iframe « contenu ».*

Exemple complet :
```html
<a href="cours.html" target="_blank">Consulter le cours</a>
```

> **À retenir :** Sans `target`, le navigateur utilise `_self`.

## Page 8 — Listes, tableaux et structure sémantique

**1 — Listes**
Les listes permettent de présenter des éléments les uns en dessous des autres.
- `<ul>` : liste non ordonnée (à puces).
- `<ol>` : liste ordonnée (numérotée).
- `<li>` : élément de liste.

Attributs de `<ol>` :
- **reversed** : inverse l'ordre des numéros.
- **type** : définit le style de numérotation (1, A, a, I, i).
- **start** : définit le numéro de départ.

*(Sur le PDF la liste des styles est imprimée « 1, A, a, 1, i » — coquille ? on attend I majuscule.)*

Exemples :
```html
<!-- Liste non ordonnée -->
<ul>
  <li>HTML</li>
  <li>CSS</li>
  <li>JavaScript</li>
</ul>

<!-- Liste ordonnée -->
<ol type="A" start="3">
  <li>Troisième</li>
  <li>Quatrième</li>
  <li>Cinquième</li>
</ol>
```

**2 — Tableaux : balises et structure**
Les tableaux organisent les données en lignes et colonnes. Voici les balises principales et leur rôle.

| Balise | Rôle |
|---|---|
| `<table>` | Conteneur du tableau. |
| `<caption>` | Titre ou légende du tableau. |
| `<thead>` | Regroupe les lignes de l'en-tête. |
| `<tbody>` | Regroupe les lignes contenant les données. |
| `<tfoot>` | Regroupe les lignes du pied : totaux ou synthèse. |
| `<tr>` | Définit une ligne. |
| `<th>` | Définit une cellule d'en-tête. |
| `<td>` | Définit une cellule de données. |

**3 — Exemple complet : structure d'un tableau**

Code HTML :
```html
<table border="1">
  <caption>Notes du 1er trimestre</caption>
  <thead>
    <tr>
      <th>Élève</th>   <th>Maths</th>   <th>Info</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Ahmed</td>   <td>15</td>   <td>17</td>
    </tr>
    <tr>
      <td>Mariem</td>   <td>13</td>   <td>16</td>
    </tr>
  </tbody>
  <tfoot>
    <tr>
      <td>Moyenne</td>   <td>14</td>   <td>16,5</td>
    </tr>
  </tfoot>
</table>
```

Résultat dans le navigateur :

| Élève | Maths | Info |
|---|---|---|
| Ahmed | 15 | 17 |
| Mariem | 13 | 16 |
| **Moyenne** | **14** | **16,5** |

*(Titre au-dessus du tableau : « Notes du 1er trimestre ».)*

Légende des balises utilisées :
- `<caption>` : titre du tableau.
- `<thead>` : contient une ligne `<tr>`.
- `<tr>` : définit une ligne.
- `<tbody>` : contient les lignes `<tr>` du corps du tableau.
- `<td>` : cellule de données.
- `<tfoot>` : contient une ligne `<tr>` du pied du tableau.

Exemples d'éléments d'une ligne :
- `<tr>` → `<th>Élève</th>` `<th>Maths</th>` `<th>Info</th>`
- `<tr>` → `<td>Ahmed</td>` `<td>15</td>` `<td>17</td>`

**4 — Conteneurs génériques**
Utiles pour regrouper du contenu et appliquer du style ou du comportement.
- `<div>` : conteneur de type bloc (sur toute la largeur).
- `<span>` : conteneur en ligne (ne saute pas de ligne).

Exemples :
```html
<div class="info">
  <h3>Titre de section</h3>
  <p> Paragraphe contenu dans
    un div.</p>
</div>

<p>Le prix est <span class="prix">100€</span>
hors frais.</p>
```
*Rendu : « Titre de section » / « Paragraphe contenu dans une div. » ; « Le prix est 100€ hors frais. » sur une ligne.*

**Remarque :** `<div>` est une balise de type bloc, tandis que `<span>` est de type en ligne.

**5 — Balises sémantiques : structure d'une page**
*Schéma d'une page : `<header>` (En-tête) en haut ; `<nav>` (Navigation) ; `<main>` (Contenu principal) contenant une `<section>` (Section : un thème) avec trois `<article>` (Article 1, 2, 3) et, à côté, un `<aside>` (Contenu secondaire) ; `<footer>` (Pied de page) en bas. Bulle : « Une section peut contenir plusieurs articles ! »*

| Balise | Rôle |
|---|---|
| `<header>` | En-tête d'une page ou d'une section. |
| `<nav>` | Zone contenant les principaux liens de navigation. |
| `<main>` | Contenu principal et unique de la page. |
| `<section>` | Regroupe un contenu thématique. |
| `<article>` | Contenu autonome dans une section (plusieurs articles possibles). |
| `<aside>` | Contenu complémentaire lié au contenu principal (barre latérale, notes, etc.). |
| `<footer>` | Pied d'une page ou d'une section. |

**6 — Intégrer une autre page : `<iframe>`**
La balise `<iframe>` permet d'afficher une autre page HTML dans la page courante (inline frame).
- `src` : URL de la page à intégrer.
- `name` : nom de la fenêtre (cible).
```html
<iframe src="page2.html" name="cadre"></iframe>
```
*Rendu : un cadre affichant « Contenu de page2.html ».*

## Page 9 — Formulaires et attributs courants

**1 — Le formulaire : `<form>`**
- **action** : URL qui reçoit les données du formulaire.
- **method** : GET (visible dans l'URL) ou POST (sécurisé).
- **target** : où afficher la réponse (ex. _self, _blank).

```html
<form action="traiter.php" method="post" target="_self">
  <label for="nom"> Nom :</label>
  <input type="text" id="nom" name="nom" required>
  <input type="submit" value="Envoyer">
</form>
```

**2 — Les éléments de saisie : `<label>` et `<input>`**

| Type | Utilité | Exemple de code | Aperçu |
|---|---|---|---|
| button | Bouton sans action par défaut | `<input type="button" value="OK">` | bouton « OK » |
| reset | Réinitialiser le formulaire | `<input type="reset" value="Effacer">` | bouton « Effacer » |
| submit | Envoyer le formulaire | `<input type="submit" value="Envoyer">` | bouton « Envoyer » |
| text | Saisie d'une ligne de texte | `<input type="text" name="texte">` | zone de texte |
| email | Adresse e-mail | `<input type="email" name="email">` | nom@example.com |
| tel | Numéro de téléphone | `<input type="tel" name="tel">` | 06 12 34 56 78 |
| password | Mot de passe | `<input type="password" name="mdp">` | ••••••• |
| number | Nombre | `<input type="number" name="age" min="0">` | 18 (avec flèches) |
| range | Valeur sur une plage | `<input type="range" name="volume" min="0" max="100">` | curseur |
| date | Date | `<input type="date" name="date">` | 31/05/2025 |
| time | Heure | `<input type="time" name="heure">` | 14:30 |
| checkbox | Case à cocher | `<input type="checkbox" name="sport" value="foot">` | ☑ Football |
| radio | Bouton radio (choix unique) | `<input type="radio" name="sexe" value="F">` | ○ F |

**3 — Zone de texte : `<textarea>`**
Permet de saisir plusieurs lignes de texte.
```html
<label for="com">Commentaire :</label>
<textarea id="com" name="commentaire"
  rows="4" cols="40"></textaraa>
```
(coquille ? `</textarea>`)
*Aperçu : une grande zone avec « Écrivez votre message ici... ».*

**4 — Listes**

**A — Liste déroulante : `<select>` et `<option>`**
L'utilisateur choisit obligatoirement une valeur proposée dans la liste.
```html
<label for="ville">Ville :</label>
<select name="ville" id="ville">
  <option value="Tunis">Tunis</option>
  <option value="Sfax">Sfax</option>
  <option value="Sousse">Sousse</option>
  <option value="Bizerte">Bizerte</option>
  <option value="Kairouan">Kairouan</option>
</select>
```
*Aperçu : une liste déroulante affichant « Tunis ».*

**B — Liste de suggestions : `<input list>` et `<datalist>`**
L'utilisateur peut saisir librement une valeur ou choisir une suggestion.
```html
<label for="ville2">Ville :</label>
<input list="villes" id="ville2" name="ville2">
<datalist id="villes" >
  <option value="Tunis" >
  <option value="Sfax" >
  <option value="Sousse" >
  <option value="Bizerte" >
  <option value="Kairouan" >
</datalist>
```
*Aperçu : on tape « Tu » et les suggestions Tunis, Sfax, Sousse, Bizerte, Kairouan apparaissent.*

**Différence :**
- `<select>` : choix limité aux options proposées.
- `<datalist>` : saisie libre accompagnée de suggestions.

**5 — Groupes de champs : `<fieldset>` et `<legend>`**
Permet de regrouper des éléments du formulaire.
```html
<fieldset>
  <legend>Informations personnelles</legend>
  <label for="nom">Nom :</label>
  <input type="text" id="nom" name="nom"><br>
  <label for="email">E-mail :</label>
  <input type="email" id="email" name="email">
</fieldist>
```
(coquille ? sur le PDF, `<fieldest>` à l'ouverture et `</fieldist>` à la fermeture ; on attend `<fieldset>` … `</fieldset>`. Le titre de l'encadré écrit aussi « `<fieldest>` ».)
*Aperçu : un cadre titré « Informations personnelles » contenant les champs Nom et E-mail.*

**6 — Attributs globaux et fréquents**

| Attribut | Utilité | Exemple |
|---|---|---|
| hidden | Masque l'élément. | `hidden` |
| placeholder | Texte d'aide dans le champ. | `placeholder="Votre nom"` |
| value | Valeur par défaut du champ. | `value="Paris"` |
| name | Nom envoyé avec les données. | `name="email"` |
| required | Champ obligatoire. | `required` |
| checked | Cocher par défaut (checkbox/radio). | `checked` |
| selected | Option sélectionnée par défaut. | `selected` |

> **À retenir :** Les formulaires permettent de collecter des données saisies par l'utilisateur. Les bons attributs et les types de champs adaptés améliorent l'expérience, la validation des données et la compréhension du formulaire.

*La page 11 est la couverture arrière (Magazines, « Nos Locaux »), sans contenu de cours.*

# Partie 2 — Le langage CSS3

*Document illustré de 18 pages (page de garde, 16 pages de cours numérotées 1 à 16, couverture arrière).*

## Page 1 — CSS3 : rôle et intégration dans une page HTML (4e Sciences de l'informatique)

**1 — Qu'est-ce que le CSS3 ?**
CSS (Cascading Style Sheets) est un langage qui permet de mettre en forme et styliser une page web.
*Schéma : HTML `</>` + CSS `{ }` = Page stylisée. Bulle : « HTML structure le contenu, CSS lui donne son apparence ! »*

**2 — Les 3 façons d'écrire le CSS**
1. Dans une balise HTML avec l'attribut style
```html
<p style="color: red;">Texte rouge</p>
```
2. Dans la page avec la balise `<style>`
```html
<style>
  p { color: blue; }
</style>
```
3. Dans un fichier externe .css
```css
/* fichier style.css */
p { color: green; font-size: 22px; }
```

**3 — Lier un fichier CSS externe avec `<link>`**

Dans le fichier HTML (ex. : index.html) :
```html
<!DOCTYPE html>
<html lang="fr">
  <head>
    <meta charset="UTF-8">
    <title>Ma page</title>
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
    <p>Bienvenue sur ma page !</p>
  </body>
</html>
```
Dans le fichier CSS (ex. : style.css) :
```css
/* style.css */
p {
  color: green;
  font-size: 22px;
  font-weight: bold;
}
```

> **Remarque :** Le fichier CSS externe est la méthode la plus utilisée.

> **À retenir :**
> - HTML structure le contenu d'une page web.
> - CSS met en forme et stylise ce contenu pour le rendre beau et agréable à lire.

## Page 2 — Syntaxe de base et sélecteurs fondamentaux

**1 — Anatomie d'une règle CSS**
Une règle CSS est composée de trois parties :
```css
sélecteur { propriété: valeur; }
```
Exemple :
```css
p {  color: blue; }
```
Le **sélecteur** cible un ou plusieurs éléments. La **propriété** précise ce qu'on modifie. La **valeur** donne le réglage souhaité.

**2 — Sélecteurs fondamentaux**

| Sélecteur | Rôle | Exemple |
|---|---|---|
| `*` | Sélectionne tous les éléments de la page. | `* { margin: 0; }` |
| `balise` | Sélectionne tous les éléments d'une balise donnée. | `p { color: blue; }` |
| `#id` | Sélectionne l'élément dont l'attribut id a une valeur donnée. | `#entete { background: #f0f0f0; }` |
| `.class` | Sélectionne tous les éléments ayant la classe donnée. | `.important { color: red; }` |
| `[attribut]` | Sélectionne les éléments qui possèdent l'attribut indiqué. | `a[target] { text-decoration: underline; }` |

**3 — Exemple illustré**

HTML (extrait) :
```html
<h1 id="titre">Bienvenue</h1>
<p class="important">
  Ceci est un paragraphe.
</p>
<a href="#" target="_blank">
  Visiter le site
</a>
```
CSS :
```css
#titre {
  color: darkblue;
}
.importent {
  font-weight: bold;
}
a[target] {
  color: green;
  text-decoration: underline;
}
```
(coquille ? `.importent` au lieu de `.important`)
*Résultat dans le navigateur : « Bienvenue » en bleu foncé, « Ceci est un paragraphe. », « Visiter le site » en vert souligné.*

> **Remarque :**
> - Les règles CSS s'appliquent du haut vers le bas.
> - La dernière règle applicable à un élément prend le dessus (même spécificité).

> **À retenir :**
> - Une règle CSS = sélecteur + propriété + valeur.
> - Les sélecteurs permettent de cibler précisément les éléments.
> - Commencez simple : balise, .class, #id.

## Page 3 — Sélecteurs avancés et pseudo-classes

**1 — Sélecteurs avancés**
Les sélecteurs avancés permettent de cibler des éléments de façon plus précise.

| Sélecteur | Rôle | Exemple |
|---|---|---|
| `élément[attribut="valeur"]` | Sélectionne les éléments qui possèdent un attribut ayant une valeur donnée. | `input[type="text"] { border: 1px solid #0d6efd; }` |
| `élément.class` | Sélectionne les éléments qui possèdent une classe donnée. | `.important { color: red; font-weight: bold; }` |
| `élément:pseudo-classe` | Sélectionne les éléments selon leur état ou position. | `p:hover { margin-top: 0; }` |
| `sélecteur1, sélecteur2` | Permet d'appliquer les mêmes règles à plusieurs sélecteurs. | `h1, h2, h3 { color: #0d6efd; }` |

**2 — Pseudo-classes des liens**
Les pseudo-classes permettent de modifier l'apparence d'un lien selon son état.

| Pseudo-classe | État | Exemple |
|---|---|---|
| `a:link` | Lien non visité. Appliqué par défaut. | `a:link { color: blue; }` |
| `a:visited` | Lien déjà visité par l'utilisateur. | `a:visited { color: purple; }` |
| `a:hover` | Lien survolé avec la souris. | `a:hover { color: green; text-decoration: underline; }` |
| `a:active` | Lien cliqué (pendant l'appui). | `a:active { color: red; }` |

**3 — Activité rapide**
Relie chaque situation au sélecteur CSS le plus adapté.
1. Styliser tous les inputs de type email. — A. `p.alerte`
2. Styliser les paragraphes ayant la classe « alerte ». — B. `h1, h2`
3. Changer la couleur d'un lien au survol. — C. `a:hover`
4. Appliquer la même police à h1 et h2. — D. `input[type="email"]`

*(Le PDF ne donne pas les réponses.)*

> **Remarque :** L'ordre des pseudo-classes des liens est très important : `a:link` → `a:visited` → `a:hover` → `a:active`.

> **À retenir :**
> - Les sélecteurs avancés ciblent plus précisément.
> - Les pseudo-classes réagissent à l'état de l'élément.
> - Bien choisir le bon sélecteur rend le CSS plus efficace et plus facile à maintenir.

## Page 4 — Police et super-propriété font

**1 — Les propriétés de police**
Ces propriétés permettent de définir l'apparence du texte.

| Propriété | Rôle | Valeurs possibles (exemples) | Exemple de code | Résultat visuel |
|---|---|---|---|---|
| font-family | Définit le type de police à utiliser. | Nom de police ou liste, ex. : Arial, "Times New Roman", Georgia, sans-serif | `p { font-family: Arial, sans-serif; }` | Texte en Arial |
| font-weight | Définit l'épaisseur du texte. | normal, bold, bolder, lighter ou nombres : 100 à 900 | `p { font-weight: bold; }` | **Texte en gras** |
| font-style | Définit le style du texte. | normal, italic, oblique | `p { font-style: italic; }` | *Texte en italique* |
| font-size | Définit la taille du texte. | Taille + unité : px, em, rem, % … ex. : 16px, 1.2em, 90% | `p { font-size: 18px; }` | Texte plus grand |

**2 — La super-propriété font**
La propriété font permet de regrouper plusieurs propriétés de police en une seule déclaration.

Syntaxe générale :
```css
font: <style> <weight> <size> / <line-height> <family>;
```

Ordre des valeurs (obligatoire) :

| style | weight | size | line-height | family |
|---|---|---|---|---|
| (optionnel) | (optionnel) | (obligatoire) | (optionnel) | (obligatoire) |
| normal, italic, oblique | normal, bold, 100 à 900 | ex. : 16px, 1.2em, 90% | ex. : 1.5, 120%, normal | ex. : Arial, sans-serif, "Times New Roman" |

**3 — Exemple pratique**
```css
h1 {
  font: italic 700 2rem / 1.2 "Segoe UI", Arial, sans-serif;
  color: #1e3a8a;
}

p {
  font: normal 400 1rem / 1.6 Georgia, serif;
  color: #374151;
}
```
*Aperçu : « Ceci est un titre niveau 1 » en italique gras bleu foncé ; « Ceci est un paragraphe de texte. Il utilise une autre police avec une taille agréable pour la lecture et un bon interlignage. »*

> **Remarque :** Toujours prévoir plusieurs polices dans font-family en cas d'absence de la première sur l'ordinateur de l'utilisateur.

> **À retenir :**
> - Les propriétés de police contrôlent l'apparence du texte.
> - La super-propriété font simplifie et rend le code plus propre.
> - Taille et famille sont obligatoires, style et poids sont optionnels.

## Page 5 — Alignement, ombre, casse et couleur du texte

**1 — L'alignement du texte : text-align**
La propriété text-align permet d'aligner le texte à l'intérieur d'un bloc.
- left (gauche) : `text-align: left;`
- center (centré) : `text-align: center;`
- right (droite) : `text-align: right;`
- justify (justifié) : `text-align: justify;`

**2 — L'ombre portée du texte : text-shadow**
La propriété text-shadow ajoute une ombre derrière le texte pour le mettre en valeur.
Syntaxe : `text-shadow: décalageX décalageY flou couleur;`
*Avant : « Texte en relief » → Après : « Texte en relief » avec ombre.*
Exemple :
```css
text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.4);
/*        décalageX décalageY flou couleur */
```

**3 — La transformation de la casse : text-transform**
Permet de modifier la casse (majuscules, minuscules, capitalisation).
- uppercase → TEXTE EXEMPLE : `text-transform: uppercase;`
- lowercase → texte exemple : `text-transform: lowercase;`
- capitalize → Texte Exemple : `text-transform: capitalize;`

Par défaut : le texte apparaît tel qu'il est écrit dans le HTML.

**4 — La couleur du texte : color**
La propriété color permet de définir la couleur du texte.
Exemples de couleurs : red, blue, green, purple, orange, black, gray, hotpink, teal.
Exemple :
```css
color: #2a7ae2;  /* bleu */
```
*Rendu : « Ceci est un texte bleu. »*

**Exemple d'application** (code HTML + CSS) :
```html
<!DOCTYPE html>
<html lang="fr">
  <head>
    <meta charset="UTF-8">
    <title>Exemple CSS3</title>
    <style>
      h1 { text-align: center; color: #2a7ae2;
           text-shadow: 2px 2px 4px rgba(0,0,0,0,3);
           text-transform: uppercase; }
      p { text-align: justify; color: #333;
          line-height: 1.6; }
    </style>
  </head>
  <body>
    <h1>Bienvenue sur CSS3</h1>
    <p>Le CSS3 permet de mettre en forme le texte facilement.
       Vous pouvez aligner, colorer, transformer la casse
       et ajouter des effets comme une ombre portée.</p>
  </body>
</html>
```
(coquille ? `rgba(0,0,0,0,3)` : on attend `rgba(0,0,0,0.3)`)
*Aperçu : « BIENVENUE SUR CSS3 » centré en bleu avec ombre, puis le paragraphe justifié.*

> **Remarque :** Combinez ces propriétés pour créer des titres et des textes plus lisibles et attractifs.

> **À retenir :**
> - `text-align` : aligne le texte dans son bloc.
> - `text-shadow` : ajoute une ombre au texte.
> - `text-transform` : modifie la casse du texte.
> - `color` : change la couleur du texte.

## Page 6 — Propriétés d'arrière-plan

**1 — Les principales propriétés d'arrière-plan**
- **background-color** : définit la couleur d'arrière-plan. `background-color: #e3f2fd;`
- **background-image** : définit une image d'arrière-plan. `background-image: url("plage.jpg");`
- **background-repeat** : détermine si (et comment) l'image se répète. `background-repeat: no-repeat;`
- **background-size** : définit la taille de l'image d'arrière-plan. `background-size: cover;`

**2 — Comparer les valeurs de background-size**

| Valeur | Effet | Code |
|---|---|---|
| cover | L'image couvre tout l'élément. Elle peut être rognée. | `background-size: cover;` |
| contain | L'image est entièrement visible dans l'élément (sans rognage). | `background-size: contain;` |
| Une taille en pixels | L'image est affichée avec la taille indiquée. | `background-size: 300px 200px;` |
| Une taille en % | L'image prend la taille définie en pourcentage de l'élément. | `background-size: 60% 40%;` |

**3 — La propriété raccourcie : background**
La propriété background permet de définir plusieurs valeurs d'arrière-plan en une seule ligne.

Syntaxe (ordre recommandé) :
```css
background: <color> <image> <repeat> <attachment> <position> / <size>;
```
Exemple :
```css
background: #f5f5f5 url("plage.jpg") no-repeat fixed center / cover;
```
*Légendes : `#f5f5f5` = couleur de fond ; `url("plage.jpg")` = image d'arrière-plan ; `no-repeat` = répétition de l'image ; `fixed` = attachement (fixed) ; `center` = position de l'image ; `cover` = taille de l'image.*

Le séparateur « / » est obligatoire avant la valeur de background-size.

> **Remarque :** Si background-image n'est pas défini, seule background-color s'appliquera.
> Les valeurs par défaut sont : `background-repeat: repeat;` `background-size: auto;`

> **À retenir :**
> - background-color définit la couleur de fond.
> - background-image ajoute une image.
> - background-repeat contrôle la répétition de l'image.
> - background-size contrôle la taille de l'image.
> - La propriété background regroupe tout en une ligne !

## Page 7 — Bordures et listes

**1 — Personnaliser les bordures**
Les bordures permettent de délimiter un élément.

| Propriété | Rôle | Exemple | Rendu |
|---|---|---|---|
| border-color | Définit la couleur de la bordure. | `p { border-color: red; }` | Bordure colorée |
| border-style | Définit le style de la bordure. | `p { border-style: dashed; }` | Bordure en pointillés |
| border-width | Définit l'épaisseur de la bordure. | `p { border-width: 4px; }` | Bordure épaisse (4px) |
| border-radius | Arrondit les coins de la bordure. | `p { border-radius: 15px; }` | Coins arrondis |

Exemple combiné :
```css
div {
  border-color: #3498db;
  border-style: solid;
  border-width: 2px;
  border-radius: 10px;
} padding: 10px;
```
(coquille ? `padding: 10px;` est écrit après l'accolade fermante)
*Rendu : bordure bleue, pleine, 2px, avec coins arrondis.*

**2 — La propriété raccourcie : border**
La propriété border permet de regrouper la largeur, le style et la couleur d'une bordure en une seule ligne.

Syntaxe :
```css
border: largeur style couleur;
```
Exemples :
```css
p {
  border: 2px solid #e67e22;
}

div {
  border: 3px dashed green;
  border-radius: 8px;
}
```
*Rendus : « 2px solid #e67e22 » ; « 3px dashed green (coins arrondis 8px) ».*

La propriété border-radius peut toujours être utilisée en complément pour arrondir les coins.

**3 — Mettre en forme les listes**
- **list-style-type** : définit le type de marqueur ou de numérotation. *Exemples : circle (par défaut) : ○ Élément 1, 2, 3 ; square : ■ Élément 1, 2, 3 ; upper-roman : I. II. III.*
- **list-style-position** : définit la position du marqueur par rapport au contenu. *outside (par défaut) : marqueur à l'extérieur ; inside : marqueur à l'intérieur du contenu.*
- **list-style-image** : utilise une image comme marqueur de liste.
```css
ul {
  list-style-image: url('puce.png');
}
```

*(Sur le PDF, « circle » est indiqué comme valeur par défaut de list-style-type — coquille ? la valeur par défaut d'une liste `<ul>` est disc.)*

**La propriété raccourcie : list-style**
Permet de regrouper plusieurs propriétés liées aux listes.
Syntaxe :
```css
list-style: type position image;
```
Exemple :
```css
ul {
  list-style: square inside
  url('puce.png');
}
```

> **Remarque :** Les valeurs possibles pour list-style-type sont nombreuses : disc, circle, square, decimal, lower-roman, upper-roman, etc.

> **À retenir :**
> - Les bordures : couleur, style, épaisseur et coins arrondis.
> - La propriété border pour tout définir en une ligne.
> - Les listes : type de marqueur, position et image personnalisée.
> - La propriété list-style pour simplifier la mise en forme.

## Page 8 — Tableaux et filtres d'images

**1 — Les propriétés pour les tableaux**

**① table-layout : contrôle la largeur des colonnes**
Définit comment le navigateur calcule la largeur des colonnes d'un tableau.
- `table-layout: auto;` : largeur calculée automatiquement à partir du contenu.
- `table-layout: fixed;` : largeur des colonnes fixée selon la largeur du tableau.

*Les deux exemples montrent le même tableau :*

| Nom | Âge | Ville |
|---|---|---|
| Alice | 23 | Paris |
| Bilal | 28 | Lyon |
| Chloé | 31 | Marseille |

**② border-collapse : fusionne les bordures**
Permet de fusionner les bordures du tableau en une seule.
*`border-collapse: separate;` : chaque cellule a sa propre bordure (doubles traits) ; `border-collapse: collapse;` : un seul trait entre les cellules.*

Exemple de code :
```css
table {
  width: 100%;
  border-collapse: collapse;
}
th, td {
  border: 1px solid #333;
  padding: 8px;
  text-align: center;
}
th {
  background-color: #e9f0ff;
  font-weight: bold;
}
```

**2 — Les filtres d'images**
La propriété filter permet d'appliquer des effets visuels sur une image.
1. Image normale
2. `filter: blur(5px);` (image floue)
3. `filter: grayscale(1);` (image en noir et blanc)
4. `filter: invert(1);` (couleurs inversées)

Exemples de code :
```css
img.normal { }
img.flou { filter: blur(5px); }
img.gris { filter: grayscale(1); }
img.inverti { filter: invert(1); }
```

**3 — Exemple : combinaison tableau + image filtrée**
*Une image avec filtre `filter: grayscale(1);` et le tableau « Liste des élèves » :*

| Nom | Prénom | Classe | Note moyenne |
|---|---|---|---|
| Benali | Karim | 4e SI | 15.3 |
| Durand | Léa | 4e SI | 16.8 |
| Martin | Hugo | 4e SI | 14.6 |

HTML + CSS utilisés :
```css
img { filter: grayscale(1); width: 200px; }
table {
  width: 100%;
  border-collapse: collapse; }
th, td {
  border: 1px solid #333;
  padding: 8px;
  text-align: center; }
```

> **Remarque :** Les filtres peuvent être combinés. Exemple : `filter: grayscale(1) blur(2px);`

> **À retenir :**
> - table-layout : auto ou fixed pour gérer les colonnes.
> - border-collapse : collapse pour un tableau propre.
> - filter permet d'améliorer l'apparence des images.

## Page 9 — Le modèle de boîte : dimensions, padding et margin

**1 — Dimensions : width et height**
La largeur (width) et la hauteur (height) définissent la zone du contenu (sans padding ni border ni margin).
```css
width: 300px;
height: 150px;
```
*Schéma : un rectangle « Contenu » avec ses cotes width et height.*

**2 — Padding : l'espace interne**
Le padding crée un espace entre le contenu et la bordure de l'élément.
*Schéma : Bordure → Padding (espace interne) → Contenu.*
Syntaxes courantes :
- `padding: 20px;` (même valeur partout)
- `padding: 10px 20px;` (haut/bas 10px, gauche/droite 20px)
- `padding: 10px 15px 20px 5px;` (haut, droite, bas, gauche)

**3 — Margin : l'espace externe**
Le margin crée un espace entre l'élément (sa bordure) et les autres éléments.
Syntaxes courantes :
- `margin: 30px;` (même valeur partout)
- `margin: 10px 20px;` (haut/bas 10px, gauche/droite 20px)
- `margin: 10px 15px 20px 5px;` (haut, droite, bas, gauche)

ⓘ **Astuce :** les marges verticales des éléments peuvent se « fusionner » (marge collapsing).

**Le margin : auto;**
Utilisé pour centrer un élément horizontalement dans son conteneur lorsque sa largeur est définie.
```css
div {
  width: 600px;
  margin: 0 auto;
}
```

**4 — Vue globale : le modèle de boîte CSS**
Chaque élément HTML est une boîte composée de plusieurs couches.
*Schéma emboîté : MARGIN (espace externe) ⊃ BORDER (bordure) ⊃ PADDING (espace interne) ⊃ CONTENU.*
- **Margin** : espace autour de la bordure (transparent)
- **Border** : bordure visible autour du padding et du contenu
- **Padding** : espace entre la bordure et le contenu
- **Contenu** : texte, image, etc.

> **Remarque :** Pour calculer l'espace total occupé par un élément :
> **Largeur totale** = width + padding gauche/droite + bordures gauche/droite + marges gauche/droite.
> **Hauteur totale** = height + padding haut/bas + bordures haut/bas + marges haut/bas.

> **À retenir :**
> - width et height définissent la taille du contenu.
> - padding ajoute de l'espace à l'intérieur.
> - margin ajoute de l'espace à l'extérieur.
> - Le modèle de boîte permet de maîtriser l'espacement et la mise en page.

## Page 10 — Boîtes : box-shadow, overflow et opacity

**1 — box-shadow : ajouter une ombre à une boîte**
La propriété box-shadow ajoute une ou plusieurs ombres autour d'un élément.

Syntaxe :
```css
box-shadow: offset-x offset-y flou couleur;
```
- offset-x : décalage horizontal (obligatoire)
- offset-y : décalage vertical (obligatoire)
- flou : rayon de flou (optionnel)
- couleur : couleur de l'ombre (optionnelle)

ⓘ Seuls offset-x et offset-y sont obligatoires, toutes les autres valeurs sont optionnelles.

Exemple illustré :

| Aucune ombre | Ombre douce | Ombre étalée | Ombre colorée |
|---|---|---|---|
| (pas de box-shadow) | `box-shadow: 5px 5px 10px rgba(0,0,0,0.2);` | `box-shadow: 5px 5px 20px 5px rgba(0,0,0,0.2);` | `box-shadow: 5px 5px 15px rgba(0,0,255,0.3);` |

Code :
```css
.carte {
  width: 220px;
  padding: 20px;
  background: #fff;
  border-radius: 10px;
  box-shadow: 8px 8px 20px rgba(0,0,0,0.15);
}
```
*Prévisualisation : « Carte avec ombre — Cette boîte possède une ombre douce qui lui donne du relief. »*

**2 — overflow : contrôler le débordement du contenu**
La propriété overflow définit que faire si le contenu dépasse les dimensions de son conteneur.

| Valeur | Effet |
|---|---|
| `overflow: visible` | Le contenu déborde en dehors de la boîte. |
| `overflow: hidden` | Le contenu qui déborde est masqué (coupé). |
| `overflow: scroll` | Des barres de défilement sont toujours affichées. |
| `overflow: auto` | Des barres de défilement apparaissent si nécessaire. |

Code :
```css
.conteneur {
  width: 250px;
  height: 100px;
  border: 2px solid #ff9800;
  padding: 10px;
  overflow: auto;
}
```
*Prévisualisation (overflow: auto) : « Ceci est un contenu très long qui dépasse la dimension de la boîte. Des barres de défilement apparaîtront uniquement si le contenu dépasse de la hauteur ou de la largeur de la boîte. »*

**3 — opacity : définir l'opacité d'un élément**
La propriété opacity définit le niveau de transparence d'un élément (de 0 à 1).
- `opacity: 0` : complètement transparent
- `opacity: 0.5` : semi-transparent
- `opacity: 1` : complètement opaque

Code :
```css
.image {
  width: 200px;
  height: 120px;
  background: url('paysage.jpg')
              center/cover;
  opacity: 0.5; /* 0 à 1 */
}
```

> **À retenir :**
> - box-shadow ajoute une ombre pour donner du relief.
> - overflow permet de gérer le débordement du contenu.
> - opacity règle la transparence de l'élément (de 0 à 1).

## Page 11 — Transformations CSS3

**1 — Les transformations de base**
Les transformations CSS permettent de modifier la position, la rotation, la taille ou l'inclinaison d'un élément.

| Fonction | Rôle | Exemple |
|---|---|---|
| translate(x, y) | Déplace un élément horizontalement (x) et verticalement (y). | `transform: translate(40px, 20px);` |
| rotate(angle) | Fait pivoter un élément autour de son centre. | `transform: rotate(30deg);` |
| scale(x, y) | Redimensionne un élément. Si y est omis, x est utilisé pour les deux axes. | `transform: scale(1.5);` |
| skew(x-angle, y-angle) | Incline un élément selon les axes horizontal (x) et vertical (y). | `transform: skewX(20deg);` |

*Pour chaque fonction, un carré vert « Avant » et sa version transformée « Après ».*

**2 — Combiner plusieurs transformations**
Plusieurs fonctions peuvent être utilisées dans une seule propriété transform. Elles s'appliquent de gauche à droite.
Exemple :
```css
transform: translate(40px, 10px) rotate(20deg) scale(1.2);
```
*Avant : un carré bleu ; après : le carré déplacé, tourné et agrandi.*

**3 — Exemple pratique**
Appliquons une transformation à une carte.

HTML :
```html
<div class="carte">
  Carte inversée
</div>
```
CSS :
```css
.carte {
  width: 200px;
  padding: 20px;
  background: #4a90e2;
  color: white;
  text-align: center;
  border-radius: 10px;
  transform: translateY(10px)
    rotate(-5deg) scale(1.05);
  box-shadow: 0 8px 20px
      rgba(0,0,0,0.15);
}
```
*Résultat dans le navigateur : une carte bleue « Carte inversée » légèrement inclinée.*

> **Remarque :** La propriété transform modifie uniquement le rendu visuel de l'élément. Elle ne change pas sa position dans le flux normal du document (contrairement à `position: relative` ; par exemple).

> **À retenir :**
> - Les transformations CSS modifient l'apparence sans affecter le flux normal.
> - Fonctions de base : translate(), rotate(), scale(), skew().
> - On peut combiner plusieurs transformations.
> - Très utile pour créer des effets modernes et dynamiques.

## Page 12 — Affichage des éléments : display et float

**1 — display : block, inline et inline-block**
La propriété display détermine comment un élément se comporte dans le flux normal du document.

| display : block | display : inline | display : inline-block |
|---|---|---|
| Occupe toute la largeur disponible. Un saut de ligne avant et après. | Ne prend que la largeur de son contenu. Pas de saut de ligne. | Se comporte en ligne, mais on peut définir largeur, hauteur, marges, etc. |

*Exemples visuels : block = barres empilées sur toute la largeur ; inline = petits blocs côte à côte ; inline-block = blocs côte à côte avec une taille définie.*

**2 — Comprendre float**
float permet de décaler un élément à gauche ou à droite, et le contenu qui suit vient se placer autour de lui.
- **float: left** — l'élément flotte à gauche. Les éléments suivants viennent se placer à sa droite et en dessous.
- **float: right** — l'élément flotte à droite. Les éléments suivants viennent se placer à sa gauche et en dessous.

**3 — Exemple de code**
Deux cartes flottantes : l'une à gauche, l'autre à droite, avec le texte qui s'écoule entre elles.

HTML (index.html) :
```html
<div class="container">
  <div class="carte gauche">Carte gauche</div>
  <div class="contenu">
    Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    Vivamus luctus, nibh eget feugiat tincidunt, ipsum
    tortor venenatis massa, vitae cursus augue velit a augue.
  </div>
  <div class="carte droite">Carte droite</div>
</div>
```
CSS (style.css) :
```css
.container {
  border: 2px solid #dfe6fb;
  padding: 16px;
  background: #f0faff;
  border-radius: 8px;
}
.carte {
  width: 120px;
  height: 90px;
  line-height: 90px;
  color: #fff;
  text-align: center;
  font-weight: bold;
  border-radius: 6px;
  margin: 0 12px 12px 0;
}
.carte.gauche {
  background: #4caf50;
  float: left;
}
.carte.droite {
  background: #2196f3;
  float: right;
  margin: 0 0 12px 12px;
}
.contenu {
  line-height: 1.6;
}
```
*Aperçu : « Carte gauche » (verte) à gauche, le texte Lorem ipsum qui l'entoure, « Carte droite » (bleue) à droite.*

> **Remarque :** float modifie l'agencement en retirant l'élément flottant du flux normal et en faisant en sorte que le contenu environnant se place autour de lui, sur le côté puis en dessous.

> **À retenir :**
> - display: block, inline, inline-block contrôlent l'affichage dans le flux normal.
> - float: left décale à gauche et le contenu s'enroule à droite.
> - float: right décale à droite et le contenu s'enroule à gauche.
> - float n'efface pas le contenu : il l'enroule.

## Page 13 — Positionnement et flux normal

**1 — Les principales valeurs de position**

| Valeur | Rôle principal | Reste dans le flux normal ? |
|---|---|---|
| static (par défaut) | Positionnement normal de l'élément. | ✅ Oui |
| relative | Déplace l'élément par rapport à sa position d'origine. | ✅ Oui |
| absolute | Positionnée par rapport à son ancêtre positionné le plus proche (autre que static). | ❌ Non |
| fixed | Positionnée par rapport à la fenêtre (viewport). | ❌ Non |

**2 — Visualiser le flux normal**
1. **En position static (flux normal)** : B suit le flux normal. Il occupe sa place entre A et C. *(Boîtes A, B, C empilées, flèche « Ordre du flux ».)*
2. **En position relative** : B est décalé par rapport à sa position d'origine (top, left, …). Mais sa place d'origine est conservée dans le flux. *(Une case vide reste entre A et C ; B est dessiné décalé à droite.)*
3. **En position absolute ou fixed** : B est retiré du flux normal. Les autres éléments (A et C) se comportent comme si B n'existait pas à cet endroit.

**3 — Exemple pratique**

HTML :
```html
<div class="boite relative">
  <div class="enfant rel">Relatif</div>
</div>

<div class="boite absolute">
  <div class="enfant abs">Absolu</div>
</div>
```
CSS :
```css
.boite {
  background: #eef2ff; border: 2px solid #4f46e5;
  padding: 20px; margin-bottom: 20px; position: relative;
  height: 120px;
}
.enfant {
  background: #f59e0b; color: white; padding: 8px 14px;
  border-radius:6px; font-weight: bold;
}
.rel { position: relative; top: 20px; left: 30px; }
.abs { position: absolute; top: 20px; right: 20px; }
```
*Aperçu navigateur : « Boîte avec position: relative » contient « Relatif » décalé ; « Boîte avec position: absolute » contient « Absolu » placé en haut à droite.*
La boîte du bas se comporte comme si l'élément absolu n'était pas là.

> **Remarque :** Les positions absolute et fixed retirent l'élément du flux normal : les autres éléments ne lui réservent plus d'espace. La position relative conserve sa place d'origine dans le flux.

> **À retenir :**
> - static : comportement par défaut, suit le flux.
> - relative : déplace sans quitter le flux.
> - absolute et fixed : retirées du flux, positionnées par rapport à un référentiel.

## Page 14 — Transitions CSS3 : rendre les changements fluides et élégants

**1 — Qu'est-ce qu'une transition ?**
Une transition CSS permet d'animer en douceur un changement de valeur d'une propriété CSS sur une durée donnée.
*Schéma : Avant (état initial, carré bleu) → Transition (en cours) → Après (état final, carré vert), sur une durée définie.*
La transition ne se produit pas instantanément : le changement se fait **progressivement**.

**2 — Les propriétés d'une transition**

| Propriété | Rôle | Exemple |
|---|---|---|
| transition-property | Indique quelle(s) propriété(s) animer. | `transition-property: background-color;` |
| transition-duration | Définit la durée de la transition. | `transition-duration: 0.5s;` |
| transition-delay | Définit un délai avant le démarrage. | `transition-delay: 0.2s;` |
| transition (raccourci) | Combine propriété, durée, délai et fonction d'accélération. | `transition: background-color 0.5s 0.2s ease;` |

ⓘ **Valeurs courantes** pour la durée : 0.1s, 0.3s, 0.5s, 1s, … **Unités :** s (secondes) ou ms (millisecondes)

**3 — Exemple au survol**
Bouton dont la couleur de fond change en douceur au survol.
```css
/* Style du bouton */
.btn {
  background-color: #3498db;
  color: white;
  padding: 12px 20px;
  border: none;
  border-radius 6px;
  cursor: pointer;
  transition: background-color 0.5s ease;
}
/* Au survol */
.btn:hover {
  background-color: #e67e22;
}
```
(coquille ? `border-radius 6px;` sans les deux-points)
*Avant (état normal) : bouton bleu « Mon bouton » → Après (au survol) : bouton orange.*
Lorsque la souris passe sur le bouton (:hover), la couleur de fond passe de bleu à orange en 0.5 seconde, de manière fluide.

> **Remarque :** Une transition se fait en général d'un état initial vers un état final. Elle est souvent déclenchée par une pseudo-classe comme :hover, :active, etc.

> **À retenir :**
> - Les transitions permettent d'animer en douceur les changements de style.
> - Utilise la propriété transition ou ses sous-propriétés.
> - Améliore l'expérience utilisateur et rend les interfaces plus agréables.

## Page 15 — Animations CSS3 : donner du mouvement à vos éléments

**1 — Pourquoi utiliser une animation ?**
Les animations CSS permettent d'attirer l'attention, d'améliorer l'expérience utilisateur et de rendre une page web plus vivante et interactive.
En CSS, une **animation** fait évoluer progressivement les **styles** d'un élément dans le temps.

**2 — Les propriétés principales**

| Propriété | Rôle | Exemple |
|---|---|---|
| animation-name | Nom de l'animation à utiliser | `animation-name: deplacer;` |
| animation-duration | Durée de l'animation | `animation-duration: 2s;` |
| animation-delay | Délai avant le début de l'animation | `animation-delay: 0.5s;` |
| animation-iteration-count | Nombre de répétitions | `animation-iteration-count: 3;` ou `infinite;` |
| animation-direction | Sens de l'animation | `animation-direction: alternate;` |
| animation (raccourci) | Regroupe toutes les propriétés | `animation: deplacer 2s 0.5s infinite alternate;` |

**3 — Exemple simple**
```css
.balle {
   width: 40px;
   height: 40px;
   border-radius: 50%;
   background-color: #3498db;
   animation: deplacer 2s ease-in-out infinite alternate;
}
@keyframes deplacer {
   from { transform: translateX(0); }
   to   { transform: translateX(220px); }
}
```
*Aperçu de l'animation : 0 % (début) → 50 % → 100 % → 50 % → 0 % (retour).*
La balle se déplace de la position initiale vers la droite, puis revient. L'animation se répète indéfiniment.

> **Remarque :** Une animation peut se répéter plusieurs fois ou indéfiniment selon la valeur de animation-iteration-count. *(3 répétitions / Infini)*

> **À retenir :**
> - Les animations CSS rendent une page plus dynamique et agréable à utiliser.
> - Elles sont créées avec @keyframes et contrôlées avec des propriétés comme duration, delay, iteration-count.
> - Le raccourci animation permet d'écrire tout en une seule ligne.
> - À utiliser avec mesure pour ne pas distraire l'utilisateur.

## Page 16 — Utiliser @keyframes étape par étape

**1 — Étape 1 : définir l'animation**
On commence par créer l'animation avec @keyframes. On indique les étapes (ici : 0%, 50% et 100%) et les propriétés CSS à appliquer à chaque étape.
```css
@keyframes deplacement {
   0% {                         /* Position et style au début de l'animation */
      left: 0;
      background-color: #3498db;
   }
   50% {                        /* Position et style au milieu de l'animation */
      left: 200px;
      background-color: #f39c12;
   }
   100% {                       /* Position et style à la fin de l'animation */
      left: 0;
      background-color: #3498db;
   }
}
```
Les pourcentages représentent les étapes du temps de l'animation.

**2 — Étape 2 : appliquer l'animation à un élément**
Une fois l'animation définie, on l'applique à l'élément en utilisant la propriété animation et ses paramètres.
```css
.boite {
   position: relative;
   width: 60px;
   height: 60px;
   border-radius: 8px;

   animation-name: deplacement;          /* Nom de l'animation définie avec @keyframes */
   animation-duration: 2s;               /* Durée d'un cycle */
   animation-iteration-count: infinite;  /* Nombre de répétitions */
   animation-direction: alternate;       /* Sens de lecture (aller-retour) */
}
```
- L'animation se lit de 0% à 100% selon la direction choisie.
- Avec alternate, elle revient ensuite de 100% à 0%.
- Avec infinite, elle se répète indéfiniment.

**3 — Étape 3 : exemple illustré du résultat**
Voici le résultat de l'animation sur un élément (une boîte) définie et appliquée comme ci-dessus.
*0 % Début : left: 0, bleu → 50 % Milieu : left: 200px, orange → 100 % Fin : left: 0, bleu. Durée d'un cycle : 2 secondes. L'animation va et vient indéfiniment (alternate + infinite).*

HTML :
```html
<div class="boite"></div>
```
CSS :
```css
/* Définition de l'animation */
@keyframes deplacement {
   0% { left: 0; background-color: #3498db; }
   50% { left: 200px; background-color: #f39c12; }
   100% { left: 0; background-color: #3498db; }
}
/* Application de l'animation à l'élément */
.boite {
   position: relative;
   width: 60px; height: 60px; border-radius: 8px;
   animation-name: deplacement;
   animation-duration: 2s;
   animation-iteration-count: infinite;
   animation-direction: alternate;
}
```

> **Remarque :** Les pourcentages (0%, 50%, 100%, …) représentent les instants clés de l'animation. Vous pouvez en ajouter d'autres (ex. : 25%, 75%) pour affiner le mouvement.

> **À retenir :**
> 1. **Définir l'animation** avec @keyframes en indiquant les étapes (0% → 100%).
> 2. **Appliquer l'animation** à l'élément cible avec la propriété animation et ses paramètres.
> 3. **Personnaliser** la durée, la répétition et la direction pour obtenir le comportement souhaité.

*La dernière page du PDF est la couverture arrière (Magazines), sans contenu de cours.*

# Partie 3 — Le langage JavaScript (résumé illustré)

*Document illustré de 15 pages (page de garde, 13 pages de cours numérotées 1 à 13, couverture arrière).*

## Page 1 — Résumé Langage JavaScript

**Objectifs**
- ✔ Comprendre le rôle de JavaScript.
- ✔ Intégrer un script dans une page HTML.
- ✔ Déclarer des variables et des constantes.
- ✔ Manipuler les principaux types de données.
- ✔ Utiliser les structures conditionnelles et itératives.
- ✔ Définir et appeler une fonction.

**1 — Qu'est-ce que JavaScript ?**
JavaScript est un langage de programmation qui permet de rendre les pages Web interactives.

**2 — Les trois langages du Web**
HTML (= structure) + CSS (= présentation) + JavaScript (= interactivité).

**Contenu du résumé**
1. Intégration de JavaScript
2. Où écrire un script JS ?
3. Variables et constantes
4. Entrées et sorties
5. Types de données
6. Structures de contrôle
7. Fonctions et événements HTML

> **À retenir :** Les instructions doivent être séparées par un point-virgule (ou un retour à la ligne).

## Page 2 — Où écrire un script ?

Les programmes écrits en **JavaScript** sont appelés **scripts**. Un script peut être placé directement dans la page HTML ou dans un fichier externe.

**1 — Script interne dans une page HTML**
Le code JavaScript est écrit entre les balises `<script>` et `</script>`. Il est exécuté par le navigateur lors du chargement de la page.
```html
<!DOCTYPE html>
<html lang="fr">
<head>
   <meta charset="UTF-8">
   <title>Script interne</title>
</head>
<body>
   <h1>Ma première page</h1>
   <script>
     alert("Bonjour depuis JavaScript !");
   </script>
</body>
</html>
```
*Résultat dans le navigateur : titre « Ma première page » et une boîte « Bonjour depuis JavaScript ! » avec un bouton OK.*

**2 — Script dans un fichier externe**
Le code JavaScript est enregistré dans un fichier portant l'extension `.js`. La page HTML appelle ce fichier avec l'attribut `src` de la balise `<script>`.
*Structure du dossier : `mon-site/` contient `index.html` et `script.js`.*

index.html :
```html
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <title>Script externe</title>
</head>
<body>
  <h1>Ma page Web</h1>
  <script src="script.js"></script>
 </body>
</html>
```
script.js :
```javascript
alert("Bonjour depuis un
      fichier externe !");
```
*Résultat : une boîte « Bonjour depuis un fichier externe ! » avec un bouton OK.*

**3 — Comparaison**

| Méthode | Emplacement du code | Utilisation |
|---|---|---|
| Script interne | dans le fichier HTML | pratique pour un petit script. |
| Script externe | dans un fichier .js | réutilisable et mieux organisé. |

> **Remarque :** La balise `<script>` peut être placée dans `<head>` ou dans `<body>`. Placée avant `</body>`, elle laisse d'abord le contenu HTML se charger.

> ⚠ **Attention :** La balise fermante `</script>` est obligatoire, même lorsque le script est externe.

> **À retenir :**
> - **Script interne** : le code est placé entre `<script>` et `</script>`.
> - **Script externe** : l'attribut `src` indique le chemin du fichier .js.

## Page 3 — Variables et constantes

**1 — Différence entre variable et constante**

| VARIABLE | CONSTANTE |
|---|---|
| Une variable est une zone mémoire nommée dont la valeur peut changer pendant l'exécution du programme. | Une constante est une zone mémoire nommée dont la valeur ne peut pas être modifiée après son initialisation. |
| `let age = 17;` — Nouvelle valeur : `age = 18;` | `const PI = 3.14;` — Exemple interdit : `PI = 3.1416;  // Erreur` |
| Valeur modifiable (change pendant l'exécution : 17 → 18) | Valeur non réaffectable (verrouillée après initialisation) |

**2 — Règles de nommage**
- ✔ Commencer par une lettre, _ ou $.
- ✔ Utiliser des lettres, des chiffres, _ et $.
- ✔ Les espaces sont interdits.
- ✔ JavaScript distingue les majuscules des minuscules.

| Identifiants valides | Identifiants invalides |
|---|---|
| `age`, `_note`, `$prix`, `nom2` | `2nom`, `ma note` |

**3 — Déclarer une variable avec let**
```javascript
let nomVariable = valeur;
```
Exemples :
```javascript
let message = "Bonjour";
let age;
age = 18;
```
Une variable peut recevoir une nouvelle valeur. *(message → « Bonjour » ; age → 18)*

**4 — Déclarer une constante avec const**
```javascript
const PI = 3.14;
```
Une constante doit être initialisée lors de sa déclaration et ne peut pas être réaffectée.
Exemple d'erreur :
```javascript
const x = 20;
x = 30;  // Erreur
```

**5 — Portée de bloc**

| Déclaration | Portée |
|---|---|
| Déclaration dans `{ }` | Accessible uniquement dans le bloc |
| Déclaration dans une fonction | Accessible uniquement dans la fonction |
| Hors bloc et fonction | Accessible dans tout le fichier |

> ❗ **Attention :** Une variable doit toujours être déclarée avec `let` ou `const`.

> **Remarque :** `var` est une ancienne manière de déclarer une variable. On privilégie `let` et `const`.

> **À retenir :**
> - `let` : valeur modifiable.
> - `const` : valeur non réaffectable.
> - Les noms sont sensibles à la casse.

## Page 4 — Entrées et sorties

ⓘ Les actions élémentaires permettent de saisir une donnée et d'afficher un résultat.

**1 — Action d'entrée : prompt()**
`prompt()` ouvre une boîte de dialogue et retourne la valeur saisie sous forme de chaîne de caractères.
```javascript
let nom = prompt("Donner votre nom :");
```
*Boîte « Donner votre nom : », saisie « Sami », boutons OK / Annuler → nom → "Sami".*

**2 — Action de sortie : alert()**
`alert()` affiche un message dans une boîte de dialogue avec un bouton OK.
```javascript
alert("Bienvenue " + nom);
```
*Boîte « Bienvenue Sami » avec OK.*

**3 — Action de sortie : document.write()**
`document.write()` affiche du texte dans le document à la position de l'appel du script.
```javascript
document.write("Nom de l'élève : " + nom);
```
*Page affichant « Nom de l'élève : Sami ».*

**4 — Exemple complet**
```javascript
let nom = prompt("Donner votre nom :");
alert("Bienvenue " + nom);
document.write("Nom de l'élève : " + nom);
```
*Schéma : Saisie → Variable nom → Affichage.*

> ❗ **Attention :**
> - `alert()` : affiche le message dans une boîte de dialogue. L'utilisateur doit cliquer sur OK pour continuer.
> - `document.write()` : écrit le message directement dans la page HTML, à la position où l'instruction est exécutée.
> - Après le chargement de la page, `document.write()` peut remplacer tout le contenu du document.

> **À retenir :**
> - `prompt()` : saisir une donnée.
> - `alert()` : afficher une boîte de dialogue.
> - `document.write()` : écrire dans le document.

## Page 5 — Le type Number

**1 — Définition et exemples**
Le type Number représente les nombres entiers et les nombres réels.
- `let age = 18;` → 18 : entier
- `let moyenne = 15.75;` → 15.75 : réel

JavaScript utilise le même type Number pour les entiers et les réels.

**2 — Opérateurs arithmétiques**

| Opérateur | Rôle | Exemple | Résultat |
|---|---|---|---|
| + | Addition | 8 + 2 | 10 |
| - | Soustraction | 8 - 2 | 6 |
| * | Multiplication | 8 * 2 | 16 |
| / | Division | 8 / 2 | 4 |
| % | Reste de la division | 8 % 3 | 2 |

**3 — Méthodes de l'objet Math**

| Méthode | Rôle | Exemple | Résultat |
|---|---|---|---|
| `Math.abs(x)` | Valeur absolue | `Math.abs(-8)` | 8 |
| `Math.sqrt(x)` | Racine carrée | `Math.sqrt(81)` | 9 |
| `Math.round(x)` | Entier le plus proche | `Math.round(4.6)` | 5 |
| `Math.trunc(x)` | Supprime la partie décimale | `Math.trunc(4.9)` | 4 |
| `Math.random()` | Réel aléatoire dans [0,1[ | `Math.random()` | Exemple : 0.42 |

**Comment trouver l'entier le plus proche ?**
Pour un nombre positif, on observe sa partie décimale :
- si elle est inférieure à 0.5, on choisit l'entier inférieur ;
- si elle est supérieure ou égale à 0.5, on choisit l'entier supérieur.

`Math.round(4.3)` → 4 ; `Math.round(4.5)` → 5 ; `Math.round(4.8)` → 5 *(sur une droite graduée de 4 à 5).*

Le résultat de `Math.random()` change à chaque exécution.

**4 — Choisir un entier aléatoire dans [a, b]**

① Avec `Math.trunc()` :
Formule :
```javascript
Math.trunc(Math.random() * (b - a + 1)) + a
```
Exemple pour simuler un dé (a = 1 et b = 6) :
```javascript
Math.trunc(Math.random() * 6) + 1
```
Résultats possibles : 1, 2, 3, 4, 5, 6.

② Avec `Math.round()` :
Formule :
```javascript
Math.round(Math.random() * (b - a)) + a
```
Exemple pour simuler un dé (a = 1 et b = 6) :
```javascript
Math.round(Math.random() * 5) + 1
```
Résultats possibles : 1, 2, 3, 4, 5, 6.

*Schéma : a = borne minimale, b = borne maximale ; intervalle [a, b] (entiers possibles 1, 2, 3, …, 6) → entier choisi.*

> ⚠ **Attention :** Les deux formules donnent un entier entre a et b. Avec `Math.round()`, les valeurs a et b ont moins de chances d'être obtenues. Pour un tirage uniforme, on préfère `Math.trunc()`.

**Exemple :**
```javascript
let n = Math.trunc(Math.random() * 10) + 1;
alert(n);
```
*Boîte « Entier obtenu : 7 ». Le résultat peut changer à chaque exécution.*

> **À retenir :**
> - Number représente les nombres entiers et réels.
> - Math fournit des méthodes de calcul.
> - `Math.random()` renvoie un réel dans [0, 1[.
> - `Math.trunc()` permet d'obtenir un tirage entier uniforme dans [a, b].

## Page 6 — Le type String

**1 — Définition et indexation**
Une chaîne de caractères est une suite de caractères délimitée par des guillemets doubles ou des apostrophes.
```javascript
let langage = "JavaScript";
let ville = 'Tunis';
```
Le premier caractère possède l'indice 0.

| Caractères | J | a | v | a | S | c | r | i | p | t |
|---|---|---|---|---|---|---|---|---|---|---|
| Indices | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |

- `langage[0]` → "J"
- `langage[4]` → "S"

**Remarque :** une chaîne est immuable : les méthodes renvoient une nouvelle chaîne sans modifier la chaîne d'origine.

**2 — Concaténation et propriété length**

A.
```javascript
let prenom = "Sami";
let message = "Bonjour " + prenom;
```
*Affichage : « Bonjour Sami ».*
**Remarque :** l'opérateur + assemble plusieurs chaînes.

B. `langage.length` → 10
**Remarque :** length compte tous les caractères, y compris les espaces. length est une propriété : elle s'écrit sans parenthèses.

**3 — Rechercher, extraire et convertir**

| Méthode | Exemple | Résultat | Remarque |
|---|---|---|---|
| `String.fromCharCode()` — crée une chaîne à partir d'un ou de plusieurs codes de caractères. | `String.fromCharCode(65)` | "A" | Le code 65 correspond au caractère A. |
| | `String.fromCharCode(72, 84, 77, 76)` | "HTML" | Plusieurs codes permettent de construire un mot. |
| `indexOf()` | `langage.indexOf("a")` | 1 | Renvoie l'indice de la première occurrence ; -1 si le texte est absent. |
| `lastIndexOf()` | `langage.lastIndexOf("a")` | 3 | Renvoie l'indice de la première occurrence ; -1 si le texte est absent. (coquille ? « dernière occurrence ») |
| `substring(d,f)` | `langage.substring(4, 10)` | "Script" | Le caractère d'indice 4 est inclus ; celui d'indice 10 est exclu. |

*(Tableau des indices de « JavaScript » : « Script » occupe les indices 4 à 9.)*

**4 — Transformer une chaîne**

| Méthode | Exemple | Résultat | Remarque |
|---|---|---|---|
| `replace(a,b)` | `langage.replace("Java", "Type")` | "TypeScript" | Remplace la première occurrence trouvée. |
| `toLowerCase()` | `langage.toLowerCase()` | "javascript" | Toutes les lettres deviennent minuscules. |
| `toUpperCase()` | `langage.toUpperCase()` | "JAVASCRIPT" | Toutes les lettres deviennent majuscules. |
| `trim()` | `"   JavaScript   ".trim()` | "JavaScript" | Supprime uniquement les espaces placés au début et à la fin. |

**Conseil pratique**
Pour savoir si un caractère apparaît plusieurs fois dans une chaîne, on compare l'indice de sa première occurrence à celui de sa dernière occurrence. Si les deux indices sont différents, le caractère est présent au moins deux fois.
```javascript
langage = "JavaScript"
langage.indexOf("a")        // → 1
langage.lastIndexOf("a")    // → 3
// 1 != 3  →  « "a" apparaît plusieurs fois »
```

> **À retenir :**
> - String représente une chaîne de caractères.
> - Le premier caractère possède l'indice 0.
> - length est une propriété ; les autres éléments présentés sont des méthodes.
> - Les méthodes renvoient une nouvelle chaîne sans modifier la chaîne d'origine.

## Page 7 — Les types Boolean et Array

**1 — Le type Boolean**
Le type Boolean représente une valeur logique. Il ne peut prendre que deux valeurs : true ou false.
- `let admis = true;` → true ✔
- `let absent = false;` → false ✘

**Remarque :** true et false s'écrivent sans guillemets. "true" est une chaîne de caractères, et non une valeur booléenne.

**2 — Comparaisons et résultats booléens**
Une comparaison produit toujours le résultat true ou false.

| Opérateur | Signification | Exemple | Résultat |
|---|---|---|---|
| == | égal à | 5 == 5 | true |
| != | différent de | 5 != 5 | false |
| > | supérieur à | 8 > 3 | true |
| < | inférieur à | 8 < 3 | false |
| >= | supérieur ou égal à | 18 >= 18 | true |
| <= | inférieur ou égal à | 12 <= 10 | false |

```javascript
let age = 17;
let majeur = age >= 18;
```
Résultat : majeur → false
**Remarque :** la variable majeur mémorise le résultat de la comparaison.

**3 — Opérateurs logiques**

| Opérateur | Rôle | Description |
|---|---|---|
| && | ET | true seulement si les deux conditions sont vraies |
| \|\| | OU | true si au moins une condition est vraie |
| ! | NON | inverse la valeur booléenne |

| Exemples | Résultat |
|---|---|
| true && false | false |
| true \|\| false | true |
| !true | false |

*Schéma logique : A && B = deux interrupteurs en série ; A || B = deux interrupteurs en parallèle ; !A = inversion. Interrupteur fermé = true, interrupteur ouvert = false.*

**4 — Le type Array**
Un tableau regroupe plusieurs valeurs dans une même variable. Chaque valeur est repérée par un indice.
```javascript
let notes = new Array(15, 18, 12);
let villes = ["Tunis", "Sfax", "Sousse"];
```
*Exemple : tableau notes — valeurs 15, 18, 12 aux indices 0, 1, 2. Le premier indice est 0.*
**Remarque :** les deux instructions créent un tableau. La notation avec les crochets [ ] est la plus courte.

**5 — Accéder, modifier et compter**
- A. Accéder à un élément : `notes[1]` → 18. *Remarque : l'indice 1 désigne le deuxième élément.*
- B. Modifier un élément : `notes[0] = 16;` Résultat : [16, 18, 12]. *Remarque : la valeur 15 est remplacée par 16.*
- C. Connaître le nombre d'éléments : `notes.length` → 3. *Remarque : length renvoie le nombre d'éléments du tableau.*

**Exemple pratique**
```javascript
let notes = [15, 18, 12];
let somme = notes[0] + notes[1] + notes[2];
let moyenne = somme / notes.length;
alert(moyenne);
```
*Tableau [15, 18, 12] → calcul (15 + 18 + 12) / 3 = 45 / 3 = 15 → résultat « Moyenne : 15 ».*

> ⚠ **Attention :**
> - Le premier élément d'un tableau possède l'indice 0.
> - Un indice inexistant renvoie undefined. `notes[5]` → undefined

> **À retenir :**
> - Boolean représente true ou false.
> - Une comparaison produit une valeur booléenne.
> - Array regroupe plusieurs valeurs indexées.
> - length donne le nombre d'éléments du tableau.

## Page 8 — L'objet Date

**1 — Qu'est-ce qu'un objet Date ?**
Un objet Date permet de représenter une date et une heure. Il mémorise notamment l'année, le mois, le jour et l'heure.

Exemple A :
```javascript
let maintenant = new Date();
```
Résultat : date et heure actuelles (ex. 31/05/2025 16:45:22).
**Remarque :** le résultat dépend du moment où l'instruction est exécutée.

Exemple B :
```javascript
let date1 = new Date(2025, 11, 31, 14, 30);
```
Résultat : 31 décembre 2025 à 14:30 *(calendrier de décembre 2025 avec le 31 entouré, horloge à 14:30).*
**Remarque :** dans le constructeur Date, les mois sont numérotés de 0 à 11 : 11 représente décembre.

**2 — Créer une date**
Plusieurs syntaxes permettent de créer un objet Date.

| Syntaxe | Résultat | Remarque |
|---|---|---|
| `new Date()` | date et heure actuelles | La valeur change à chaque exécution. |
| `new Date("2025-12-31")` | 31 décembre 2025 | La chaîne utilise ici le format année-mois-jour. |
| `new Date(2025, 11, 31)` | 31 décembre 2025 | Avec des nombres, janvier vaut 0 et décembre vaut 11. |

*Schéma du constructeur Date(année, mois, jour, heure, minutes) : `new Date(2025, 11, 31, 14, 30)` → 2025 = année, 11 = mois, 31 = jour, 14 = heure, 30 = minutes.*

**3 — Principales méthodes de Date**

| | getFullYear() | getMonth() | getDate() | toString() |
|---|---|---|---|---|
| Rôle | Retourne l'année sur quatre chiffres. | Retourne le numéro du mois, de 0 à 11. | Retourne le jour du mois, de 1 à 31. | Convertit l'objet Date en une chaîne lisible. |
| Exemple | `date1.getFullYear()` | `date1.getMonth()` | `date1.getDate()` | `date1.toString()` |
| Résultat | 2025 | 11 | 31 | Wed Dec 31 2025 14:30:00 |
| Remarque | Le résultat correspond à l'année de date1. | Pour obtenir le numéro usuel du mois, on ajoute 1 : 11 + 1 = 12. | getDate() donne le jour du mois et non le jour de la semaine. | Le texte exact peut varier selon le navigateur et le fuseau horaire. |

**4 — Afficher une date au format JJ/MM/AAAA**
```javascript
let date1 = new Date(2025, 11, 31);
let jour  = date1.getDate();
let mois  = date1.getMonth() + 1;
let annee = date1.getFullYear();
document.write(jour + "/" + mois + "/" + annee);
```
Résultat (navigateur) : 31/12/2025
**Remarque :** on ajoute 1 au résultat de getMonth() pour passer de 11 à 12.
*Schéma : objet Date date1 → extraction jour / mois / année → assemblage jour + "/" + mois + "/" + annee → affichage dans le navigateur.*

> ⚠ **Attention :**
> - Les mois sont numérotés de 0 à 11.
> - getDate() retourne le jour du mois.
> - Le résultat de new Date() dépend de la date et de l'heure du système.

> **Conseil pratique :** pour éviter la confusion, utilisez des noms explicites : jour, mois, annee.

> **À retenir :**
> - new Date() crée un objet représentant une date et une heure.
> - getFullYear(), getMonth() et getDate() extraient les différentes parties de la date.
> - toString() transforme la date en chaîne de caractères.
> - Pour afficher le mois usuel, on utilise getMonth() + 1.

## Page 9 — Fonctions prédéfinies

**1 — Tester avec isNaN()**
Rôle : `isNaN(x)` vérifie si x ne peut pas être interprété comme un nombre.
Résultats possibles :
- false : x est un nombre ou peut être converti en nombre.
- true : x ne représente pas un nombre.

| Exécution | Résultat | Interprétation |
|---|---|---|
| `isNaN("123")` | false | "123" peut devenir le nombre 123. |
| `isNaN("10.5")` | false | "10.5" représente un nombre décimal. |
| `isNaN("Bonjour")` | true | le texte ne représente pas un nombre. |
| `isNaN("12a")` | true | la chaîne entière n'est pas numérique. |

Remarque : true signifie ici : ce n'est pas un nombre.

**2 — Convertir avec Number()**
Rôle : `Number(x)` convertit toute la valeur x en un nombre.
Résultats possibles : un nombre valide, ou NaN si la conversion échoue.

| Exemple | Résultat |
|---|---|
| `Number("10")` | 10 |
| `Number("10.33")` | 10.33 |
| `Number("10,33")` | NaN |
| `Number("10E3")` | 10000 |
| `Number("Bonjour")` | NaN |

Remarque : pour un nombre décimal, JavaScript utilise le point. Number() exige que toute la chaîne soit convertible.

**3 — Extraire un réel avec parseFloat()**
Rôle : `parseFloat(x)` lit un nombre décimal placé au début d'une chaîne.
Résultats possibles : un nombre réel, ou NaN si la chaîne ne commence pas par un nombre.

| Exemple | Résultat |
|---|---|
| `parseFloat("100.50")` | 100.5 |
| `parseFloat("10.5px")` | 10.5 |
| `parseFloat("2025année")` | 2025 |
| `parseFloat("année2025")` | NaN |

Remarque : la lecture s'arrête au premier caractère qui ne fait pas partie du nombre. Les zéros inutiles ne sont pas affichés : 100.50 devient 100.5.

**4 — Extraire un entier avec parseInt()**
Rôle : `parseInt(x)` lit un nombre entier placé au début d'une chaîne. Un deuxième argument peut indiquer la base.
Résultats possibles : un entier, ou NaN si la lecture ne peut pas commencer.

| Exemple | Résultat |
|---|---|
| `parseInt("100.5")` | 100 |
| `parseInt("2025année")` | 2025 |
| `parseInt("FF", 16)` | 255 |
| `parseInt("111", 2)` | 7 |
| `parseInt("année2025")` | NaN |

*Mini-schéma : binaire 111 → décimal 7 ; hexadécimal FF → décimal 255.*
Remarque :
- La partie décimale est ignorée.
- Dans `parseInt("FF", 16)`, 16 indique la base hexadécimale.

**5 — Convertir avec String()**
Rôle : `String(x)` convertit une valeur en chaîne de caractères.
Résultat possible : une chaîne placée entre guillemets dans la représentation pédagogique.

| Exemple | Résultat |
|---|---|
| `String(2025)` | "2025" |
| `String(15.5)` | "15.5" |
| `String(true)` | "true" |
| `String(false)` | "false" |

Remarque : la valeur obtenue est du texte, même si elle contient uniquement des chiffres.

**Comparaison pratique** — Entrée : "2025année"

| Appel | Résultat |
|---|---|
| `Number("2025année")` | NaN |
| `parseFloat("2025année")` | 2025 |
| `parseInt("2025année")` | 2025 |

Conclusion : Number() analyse toute la chaîne ; parseFloat() et parseInt() lisent le nombre situé au début.

> ⚠ **Attention :**
> - NaN signifie Not a Number : la conversion n'a pas produit un nombre valide.
> - Utilisez le point, et non la virgule, pour écrire un nombre décimal.
> - parseFloat() et parseInt() doivent trouver un nombre au début de la chaîne.
> - parseInt() supprime la partie décimale ; il n'arrondit pas.

> **À retenir :**
> - isNaN() teste si une valeur n'est pas numérique.
> - Number() convertit la valeur entière.
> - parseFloat() extrait un réel et parseInt() extrait un entier.
> - String() transforme une valeur en chaîne.

## Page 10 — Structures conditionnelles

**1 — Principe d'une condition**
Une structure conditionnelle exécute des instructions selon qu'une condition est vraie ou fausse. La condition produit toujours une valeur booléenne : true ou false.
*Organigramme : losange « Condition ? » → true : exécuter ; false : continuer.*
Exemple bref :
```javascript
let age = 17;
age >= 18   // → false
```

**2 — Forme réduite : if**
Rôle : elle exécute un bloc uniquement lorsque la condition est vraie. Si la condition est fausse, le bloc est ignoré.
Syntaxe :
```javascript
if (condition) {
   instructions;
}
```
Exemple :
```javascript
let age = 20;
if (age >= 18) {
    alert("Majeur");
}
```
Résultat : boîte « Majeur » avec OK.
*Organigramme : Condition ? → true : exécuter ; false : continuer.*
Remarque : avec age = 15, la condition est false : aucune boîte de dialogue ne s'affiche.

**3 — Forme généralisée : if…else if…else**
Rôle : elle permet de choisir un seul bloc parmi plusieurs possibilités.
Syntaxe :
```javascript
if (condition1) {
    instructions1;
} else if (condition2) {
    instructions2;
} else {
    instructions3;
}
```
Exemple :
```javascript
let note = 14;
if (note >= 16) {
    alert("Très bien");
} else if (note >= 10) {
    alert("Admis");
} else {
    alert("Ajourné");
}
```
Résultat affiché : « Admis ».
Explication visuelle : 14 >= 16 → false ; 14 >= 10 → true ; donc le deuxième bloc est exécuté.
Remarque : les conditions sont testées dans l'ordre. Dès qu'une condition est vraie, son bloc est exécuté et les autres blocs sont ignorés.
Consigne : placer d'abord la condition la plus restrictive : note >= 16 avant note >= 10.

**4 — Structure switch**
Rôle : switch compare la même expression à plusieurs valeurs précises.
Syntaxe :
```javascript
switch (expression) {
    case valeur1:
        instructions1;
        break;
    case valeur2:
        instructions2;
        break;
    default:
        instructionsParDefaut;
}
```
Exemple :
```javascript
let jour = 2;
switch (jour) {
    case 1:
        alert("Lundi");
        break;
    case 2:
        alert("Mardi");
        break;
    default:
        alert("Jour invalide");
}
```
Résultat affiché : « Mardi ».
Explication : jour vaut 2 → case 2 → alert("Mardi") → break.
Remarques :
- break arrête le switch après le cas choisi.
- default est exécuté lorsqu'aucun cas ne correspond.
- Les valeurs case sont suivies de deux-points.

**5 — Quelle structure choisir ?**

| Situation | Structure conseillée |
|---|---|
| Une action sous une condition | if réduit |
| Plusieurs conditions ou intervalles | if…else if…else |
| Une expression comparée à des valeurs précises | switch |

**Consignes**
- Écrire la condition entre parenthèses.
- Regrouper les instructions entre accolades { }.
- Indenter le code pour montrer les blocs.
- Utiliser == ou un autre opérateur de comparaison dans la condition, et non = qui réalise une affectation.

> ⚠ **Attention :**
> - Dans switch, l'oubli de break peut entraîner l'exécution du case suivant.
> - Dans la forme généralisée, l'ordre des conditions modifie le résultat.

> **À retenir :**
> - if réduit : exécute éventuellement un bloc.
> - if…else if…else : choisit un bloc parmi plusieurs.
> - switch : choisit un cas selon une valeur.
> - Une condition vaut toujours true ou false.

## Page 11 — Structures itératives

**1 — Principe d'une boucle**
Une structure itérative, appelée aussi boucle, répète un bloc d'instructions. La répétition continue tant qu'une condition est vraie.
*Cycle : initialiser → tester la condition → exécuter les instructions → modifier le compteur → tester à nouveau.*
- **Itération** : une exécution du bloc.
- **Compteur** : variable qui contrôle les répétitions.

Exemple bref : i = 1 → exécuter → i = 2 → exécuter → i = 3 → arrêter.

**2 — La boucle for**
Rôle : for convient lorsque le nombre de répétitions est connu ou déterminé par un compteur.
Syntaxe :
```javascript
for (initialisation; condition; modification) {
    instructions;
}
```
Explication des trois parties :
1. **initialisation** : exécutée une seule fois
2. **condition** : testée avant chaque itération
3. **modification** : exécutée après chaque itération

Exemple :
```javascript
for (let i = 1; i <= 5; i++) {
    document.write(i + " ");
}
```
Résultat navigateur : 1 2 3 4 5

Tableau de trace :

| i | i <= 5 | valeur affichée |
|---|---|---|
| 1 | true | 1 |
| 2 | true | 2 |
| 3 | true | 3 |
| 4 | true | 4 |
| 5 | true | 5 |
| 6 | false | arrêt |

i++ augmente i de 1 après chaque tour. Lorsque i vaut 6, la condition devient false.

**3 — La boucle while**
Rôle : while répète le bloc tant que la condition est vraie. La condition est testée avant le bloc.
Syntaxe :
```javascript
while (condition) {
    instructions;
}
```
Exemple :
```javascript
let i = 1;
while (i <= 3) {
    document.write(i + " ");
    i++;
}
```
Résultat : 1 2 3
Trace visuelle : i = 1 → true → affiche 1 ; i = 2 → true → affiche 2 ; i = 3 → true → affiche 3 ; i = 4 → false → arrêt.
Remarque : si la condition est fausse dès le début, le bloc n'est jamais exécuté.
Mini-exemple :
```javascript
let i = 5;
while (i <= 3) { ... }
```
Résultat : aucune exécution.

**4 — La boucle do…while**
Rôle : do…while exécute d'abord le bloc, puis teste la condition. Le bloc est donc exécuté au moins une fois.
Syntaxe :
```javascript
do {
    instructions;
} while (condition);
```
Exemple :
```javascript
let i = 1;
do {
    document.write(i + " ");
    i++;
} while (i <= 3);
```
Résultat : 1 2 3
Mini-exemple démonstratif :
```javascript
let i = 5;
do {
    document.write(i);
} while (i <= 3);
```
Résultat : 5
Remarque : même si 5 <= 3 est false, la valeur 5 est affichée une fois, car le test vient après le bloc.
Attention locale : le point-virgule après `while (condition);` est obligatoire.

**5 — Comparer les boucles**

| Boucle | Test de la condition | Nombre minimal d'exécutions | Utilisation |
|---|---|---|---|
| for | avant | 0 | compteur ou nombre de tours connu |
| while | avant | 0 | répétition dépendant d'une condition |
| do…while | après | 1 | bloc à exécuter au moins une fois |

**Consignes**
- Initialiser correctement le compteur.
- Écrire une condition qui peut devenir false.
- Modifier le compteur dans la boucle.
- Utiliser les accolades et indenter les instructions.
- Vérifier la valeur finale du compteur avec une table de trace.

> ⚠ **Attention :** si la variable de contrôle n'est jamais modifiée, la condition peut rester toujours vraie : le programme entre alors dans une boucle infinie.
> ```javascript
> let i = 1;
> while (i <= 3) {
>     document.write(1);
>     // i n'est pas modifié
> }
> ```

> **À retenir :**
> - for : répétitions organisées autour d'un compteur.
> - while : zéro ou plusieurs exécutions.
> - do…while : une ou plusieurs exécutions.
> - Toute boucle doit finir par rendre sa condition false.

## Page 12 — Le DOM

**1 — Qu'est-ce que le DOM ?**
Le DOM (**Document Object Model**) est une représentation de la page HTML sous la forme d'une structure d'objets.
- Le navigateur transforme les balises HTML en éléments du DOM.
- Chaque élément peut être retrouvé grâce à JavaScript.
- L'objet `document` représente la page HTML.

*Arbre : document → html → head et body ; body → h1 et input. Le DOM organise les éléments HTML comme un arbre.*

**2 — Sélectionner avec getElementById()**
`document.getElementById()` sélectionne un seul élément grâce à son identifiant `id`.
Exemple HTML :
```html
<h1 id="titre">Bonjour</h1>
```
Exemple JavaScript :
```javascript
let titre = document.getElementById("titre");
```
Résultat : `titre` contient l'élément `<h1>`.
❗ **Important :** un identifiant `id` doit être unique dans la page.

**3 — Sélectionner avec getElementsByName()**
`document.getElementsByName()` sélectionne tous les éléments qui possèdent la même valeur de l'attribut `name`.
Exemple HTML :
```html
<input type="radio" name="genre">
<input type="radio" name="genre">
```
Exemple JavaScript :
```javascript
let choix = document.getElementsByName("genre");
```
Résultat : `choix` contient une liste de deux éléments.
❗ **Important :** plusieurs éléments peuvent partager le même attribut `name`.

**4 — Quelle méthode choisir ?**

| Besoin | Méthode | Résultat |
|---|---|---|
| Rechercher un élément par son `id` | `getElementById()` | un seul élément |
| Rechercher les éléments ayant le même `name` | `getElementsByName()` | une liste d'éléments |

> **À retenir :**
> - Le DOM représente la structure de la page HTML.
> - JavaScript utilise l'objet `document` pour accéder aux éléments.
> - `getElementById()` retourne un seul élément identifié par un `id` unique.
> - `getElementsByName()` retourne une liste d'éléments ayant le même `name`.

## Page 13 — Modifier le contenu, les attributs et le style des éléments HTML

**1 — Avant de modifier : sélectionner l'élément**
Pour modifier un élément HTML, on commence par le sélectionner.
```html
<p id="message">Bonjour</p>
```
```javascript
let message = document.getElementById("message");
```
*Schéma : Élément HTML → Sélection avec document.getElementById() → Modification.*

**2 — Modifier le contenu avec innerHTML**
La propriété innerHTML permet de lire ou de remplacer le contenu situé entre les balises d'un élément HTML.
Syntaxe :
```javascript
element.innerHTML = nouveau_contenu;
```
Exemple :
```javascript
message.innerHTML = "Bienvenue !";
```
Avant : `<p>Bonjour</p>` → Après : `<p>Bienvenue !</p>`
Autre exemple (avec du HTML) :
```javascript
message.innerHTML = "<strong>Bienvenue !</strong>";
```
💡 innerHTML peut contenir du texte et des balises HTML.

**3 — Modifier un attribut**
Pour changer un attribut, on écrit son nom après l'élément.
Syntaxe :
```javascript
element.attribut = valeur;
```
Exemple principal :
```javascript
let image = document.getElementById("photo");
image.src = "nouvelle-photo.jpg";
```
Autres exemples :
```javascript
champ.value = "Ali";
caseACocher.checked = true;
bouton.disabled = true;
```
💡 Attributs étudiés : value, checked, disabled, readOnly, src, muted.

**4 — Modifier le style**
La propriété style permet de modifier l'apparence d'un élément HTML.
Syntaxe :
```javascript
element.style.propriété = valeur;
```
Exemples :
```javascript
message.style.color = "red";
message.style.backgroundColor = "yellow";
message.style.fontSize = "24px";
```
💡 Styles étudiés : color, backgroundColor, border, fontSize, width, height.

**5 — Exemple complet**
Cet exemple modifie le contenu et le style d'un élément.
```javascript
let titre = document.getElementById("titre");
titre.innerHTML = "Bienvenue";
titre.style.color = "blue";
```
Explications :
1. On sélectionne le titre.
2. On change son contenu.
3. On change sa couleur.

> **À retenir :**
> - Il faut sélectionner l'élément avant de le modifier.
> - innerHTML modifie le contenu d'un élément.
> - element.attribut modifie la valeur d'un attribut.
> - element.style.propriété modifie le style.

*La dernière page du PDF est la couverture arrière (Magazines), sans contenu de cours. Le sommaire de la page 1 annonce aussi « Fonctions et événements HTML » : cette partie n'est pas dans les 13 pages du PDF.*
