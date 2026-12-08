# Programme — STI (Systèmes et technologies de l'informatique), 4ème Sciences de l'informatique

Construit à partir des sujets officiels 2022–2026 (voir `references/sti/index_bac_sti.md`), des cours Taki (`references/sti/taki/`) et du Classroom de la classe (`references/sti/classroom/`). ⚠️ = à confirmer.

Un exercice généré ne sort pas de cette liste.

## Partie A — Gestion de bases de données

1. **Notions de base** : base de données, SGBD (MySQL), table, champ, enregistrement, clé primaire (simple ou composée), clé étrangère, types (`INT`, `DECIMAL`/`FLOAT`, `VARCHAR(n)`, `CHAR(n)`, `DATE`, `AUTO_INCREMENT`), contraintes (`NOT NULL`, `UNIQUE`, `DEFAULT`, `CHECK`), intégrité de domaine, d'entité, référentielle.
2. **Représentation d'une base** : représentation graphique (tables reliées, cardinalités `1` et `∞`) et textuelle `Table (cle, champ, …, cleEtrangere#)` avec la clé primaire soulignée. Règles de gestion (R1, R2…) ↔ structure : lire une règle dans la structure, vérifier si une règle est respectée.
3. **Anomalies et extension** : redondance, incohérence, association plusieurs-à-plusieurs → table d'association à clé composée ; ajout de table pour éliminer une redondance (ex. champ `pays` → table `Pays`).
4. **SQL — définition (LDD)** : `CREATE TABLE` avec contraintes, `ALTER TABLE … ADD`, `… MODIFY`, `… DROP`, `… ADD CONSTRAINT … CHECK`, `DROP TABLE`.
5. **SQL — manipulation (LMD)** : `INSERT INTO … VALUES`, `UPDATE … SET … WHERE`, `DELETE FROM … WHERE`.
6. **SQL — interrogation** : `SELECT [DISTINCT] … FROM … WHERE`, opérateurs (`=`, `<>`, `BETWEEN`, `IN`, `LIKE` avec `%` et `_`, `IS NULL`), jointures (dans le `WHERE` comme dans les sujets, ou `INNER JOIN`), `ORDER BY … ASC|DESC`, fonctions d'agrégat `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`, `GROUP BY`, `HAVING`, sous-requêtes (`IN`, `NOT IN`, comparaison à `(SELECT MAX …)`), fonctions de date de l'annexe officielle : `DAY`, `MONTH`, `YEAR`, `NOW` (pas `CURDATE` ; `DATEDIFF` ⚠️ absent de l'annexe).

## Partie B — Programmation web

1. **HTML5** : structure (`<!DOCTYPE html>`, `<head>`, `<meta charset>`, `<meta name="description">`, `<title>`, `<link rel="stylesheet">`, `<script src>`), balises de texte, liens (`href`, `target`), images (`src`, `alt`), listes, tableaux, `<div>`, `<span>`, éléments sémantiques, formulaires (`<form action method="get|post" onsubmit="return verif()">`, `<fieldset>`, `<legend>`, `<label for>`, `<input>` de types text, password, number, email, date, radio, checkbox, range, submit, reset ; `<select>`/`<option>`, `<textarea>`, attributs `name`, `id`, `value`, `required`, `min`, `max`, `placeholder`).
2. **CSS3** : sélecteurs (balise, `#id`, `.classe`, groupés, descendants), propriétés de texte (`color`, `font-size`, `font-weight`, `font-style`, `text-align`), boîte (`width`, `height`, `margin`, `padding`, `border`, `border-radius`, `background-color`), `display` (`block`, `inline`, `inline-block`, `none`). CSS interne, externe, en ligne.
3. **JavaScript** : variables (`let`, `const`, `var`), fonctions, événements (`onclick`, `onload`, `onchange`, `oninput`, `onsubmit`), DOM (`document.getElementById`, `.value`, `.checked`, `.selectedIndex`, `.innerHTML`, `.src`, `.style`), conversions (`parseInt`, `parseFloat`, `Number`, `String`), `alert`, `isNaN`, boucles et tests, contrôle de saisie avant envoi (`return false`).
4. **PHP + MySQL** : récupération `$_POST[...]` / `$_GET[...]`, `isset`, `echo`, tableaux, `date("Y-m-d")`, connexion `mysqli_connect(hôte, utilisateur, mdp, base)` + `die(...)`, `mysqli_query`, `mysqli_num_rows`, `mysqli_fetch_row`, `mysqli_fetch_array` / `mysqli_fetch_assoc`, `mysqli_affected_rows`, `mysqli_error`, `mysqli_close`. Extension `mysqli` procédurale uniquement ⚠️ (pas de PDO dans les sujets).

## Hors programme (ne pas générer)

Frameworks (Bootstrap, React…), PHP orienté objet, PDO, sessions et cookies ⚠️, SQL avancé (vues, triggers, procédures stockées), `LEFT JOIN` ⚠️.
