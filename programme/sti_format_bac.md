# Format de l'épreuve — STI (bac SI)

Vérifié sur les sujets bacweb 2022–2026 (voir `references/sti/index_bac_sti.md`).

## En-tête

« Épreuve : STI — Section : Sciences de l'informatique — Session principale 20XX — Durée : 3h — Coefficient de l'épreuve : 1.5 ». « Le sujet comporte 14 pages numérotées de 1/14 à 14/14. Les pages de 1 à 10 sont à remettre. »

**Le candidat répond sur le sujet** : cases à cocher (X), colonnes V/F, tableaux à compléter, lignes en pointillés pour le SQL. Un sujet généré prévoit donc ces zones de réponse.

## Structure actuelle (2025–2026, sur 20)

**Partie A — Gestion de la base de données (12 à 13 points)**

| Exercice | Points | Type de questions |
|---|---|---|
| 1. Interprétation de la base | 1,5 à 3,25 | Représentation textuelle ; tableau Vrai/Faux de règles de gestion ; phrases à compléter (intégrité référentielle, contrainte de domaine, clé primaire composée…) |
| 2. Interprétation des requêtes | 1,5 à 2,5 | Associer requête ↔ rôle (liste a…j) ; donner le résultat d'une requête sur un extrait de table ; rôle de `ALTER TABLE` |
| 3. Manipulation des données | 5,5 à 6,5 | 6 à 9 requêtes SQL « On affichera les champs … » ; une `UPDATE`, une avec `GROUP BY`/`HAVING`, une avec sous-requête |
| 4. Extension de la base | 1,5 à 2,5 | Nouvelle(s) table(s) selon des règles R1…R6 ; repérer la règle non respectée |

**Partie B — Programmation web (7 à 8 points)**

| Exercice | Points | Type de questions |
|---|---|---|
| HTML | 1,5 à 3 | Rôle ↔ numéro de ligne ; QCM sur attributs ; compléter du code |
| CSS | 1 à 2 | Écrire les règles à partir d'une liste de propriétés |
| JavaScript | 2 à 2,5 | V/F ou choix entre 3–4 versions d'une fonction ; rôle d'une fonction |
| PHP | 1,5 à 2 | QCM sur un script de traitement de formulaire (lignes numérotées) |

## Annexes en fin de sujet (pages non rendues)

1. Contexte (5–8 lignes), représentation graphique de la base, rôle de chaque table.
2. Tableau « Champ | Description | Type et propriété(s) » (ex. « Chaîne de 5 caractères », « Entier strictement positif », « Réel strictement positif », « Date », « unique »).
3. Fig.1 aperçu de la page web, Fig.2 code HTML numéroté, Fig.3 code CSS, Fig.4 JS, Fig.5 PHP.

## Barème

- QCM : 0,25 par bonne réponse ; plusieurs croix = réponse fausse. V/F : 0,25 par case.
- Requête SQL : 0,5 à 1 selon la difficulté ; on retire 0,25 par clause manquante ou fausse (jointure, condition, `GROUP BY`…). Une requête différente mais correcte (même résultat) reçoit tous les points.
- Représentation textuelle : points par table correcte (clé primaire soulignée, clés étrangères `#`).

## Format 2022–2024 (pour la variété)

Exercices numérotés : QCM HTML/JS (2–2,5) ; exercice formulaire + PHP (3–6,5) ; requêtes SQL (7) ; anomalies de conception (4) ; en 2024 un grand exercice de 13 points mêlant base et web.

## Seulement ce que les annexes officielles listent (raccourcis interdits)

Les sujets donnent des **annexes HTML5, CSS3, JavaScript et SQL** (texte dans `references/sti/taki/Annexe HTML, CSS, JS, SQL (Taki).md`). Un corrigé généré n'utilise que leurs éléments et ceux vus en cours ; dans ma copie, un élément hors annexe qui ne marche pas sous MySQL standard ou qui contourne la notion évaluée perd les points de la clause. ⚠️ = à confirmer.

**SQL autorisé** : types `INT DECIMAL CHAR VARCHAR TEXT DATE TIME` ; opérateurs `= <> > < >= <= IN BETWEEN LIKE IS [NOT] NULL AND OR NOT` ; fonctions de date `DAY() MONTH() YEAR() NOW()` ; agrégats `AVG COUNT MAX MIN SUM` ; `SELECT [DISTINCT] … FROM t1, t2 WHERE … GROUP BY … HAVING … ORDER BY … ASC|DESC` ; `INSERT`, `UPDATE`, `DELETE` ; `CREATE / ALTER (ADD, DROP, MODIFY, CHANGE, ADD CONSTRAINT, DROP CONSTRAINT) / DROP TABLE` ; contraintes `NOT NULL DEFAULT CHECK PRIMARY KEY UNIQUE FOREIGN KEY REFERENCES ON UPDATE/DELETE CASCADE` ; sous-requêtes.

| Interdit / hors annexe | À écrire |
|---|---|
| `CURDATE()`, `DATEDIFF()` ⚠️, `DATE_ADD` | `NOW()`, `YEAR()`, `MONTH()`, `DAY()` ; écart de dates seulement si l'énoncé donne la fonction |
| `LIMIT 1`, `TOP` pour « le plus élevé » | sous-requête : `WHERE prix = (SELECT MAX(prix) FROM …)` |
| `LEFT JOIN`, `EXCEPT` / `MINUS` | `NOT IN (SELECT …)` |
| `INNER JOIN … ON` ⚠️ (juste, mais pas la forme de l'annexe) | jointure dans le `WHERE` : `FROM A, B WHERE A.cle = B.cle` |
| `CONCAT`, `IF`, `CASE`, `IFNULL`, vues, procédures stockées | ce que les fonctions de l'annexe permettent |

**JavaScript autorisé** : `alert`, `document.write`, `prompt`, `innerHTML`, `isNaN`, `Number`, `parseInt`, `parseFloat`, `String`, `Math.abs/sqrt/round/trunc/random`, `length`, `charAt`, `indexOf`, `lastIndexOf`, `substr`, `replace`, `toLowerCase`, `toUpperCase`, `trim`, `String.fromCharCode`, `charCodeAt`, objet `Date` (`getDate`, `getMonth`, `getFullYear`, `set…`) ; DOM vu dans les sujets : `document.getElementById`, `getElementsByName`, `.value`, `.checked`, `.selectedIndex`, `.src`, `.style.…`, `.disabled`. Interdit : `querySelector`, `addEventListener`, jQuery, `split`, `includes`, méthodes de tableaux (`map`, `filter`…) → événements dans les attributs HTML (`onclick="…"`), boucles et `indexOf`/`substr`.

**CSS autorisé** : sélecteurs `* élément #id .classe élément.classe a:link :visited :hover :active`, groupes avec `,` ; propriétés de texte, listes, fond, boîtes, bordures, tableaux, `filter` de l'annexe. Interdit : `flex`, `grid`, animations, variables CSS.

**PHP** (pas d'annexe ; fonctions vues dans les sujets 2022–2026) : `$_POST`, `$_GET`, `isset`, `echo`, `die`, `date`, `mysqli_connect`, `mysqli_query`, `mysqli_num_rows`, `mysqli_fetch_row`, `mysqli_fetch_array`, `mysqli_affected_rows`, `mysqli_error`, `mysqli_close`. Interdit : PDO, `mysqli` orienté objet (`$con->query`), frameworks.
