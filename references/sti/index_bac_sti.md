# Index des sujets du bac — STI (Systèmes et technologies de l'informatique, section SI)

Source : sujets officiels de bacweb.tn, lus par OCR. Le nouvel examen STI (bases de données + programmation web) existe depuis 2022. Avant 2022, l'épreuve était « Bases de données » (non indexée ici, hors programme actuel).

**Nom du fichier sur bacweb** (`http://www.bacweb.tn/bac/<année>/<principale|controle>/informatique/<fichier>.pdf`) :

| Année | Principale | Contrôle | Corrigé |
|---|---|---|---|
| 2022 | `sti.pdf` | `sti.pdf` | `sti_c.pdf` (P et C) |
| 2023 | `sti.pdf` | `sti.pdf` | — |
| 2024 | `sti.pdf` | `sti.pdf` | — |
| 2025 | `bd.pdf` | `bd.pdf` | — |
| 2026 | `bd.pdf` | `sti.pdf` et `bd.pdf` (identiques) | — |

## Format de l'épreuve

- **Durée : 3 h. Coefficient : 1,5** (« Coefficient de l'épreuve : 1.5 » sur 2024 C, 2026 P, 2026 C).
- Sujet de 10 à 15 pages, **réponses écrites sur le sujet** (les pages 1 à 10 ou 11 sont à rendre). Les dernières pages donnent l'énoncé : contexte, représentation graphique de la base, tableau de description des champs (type et propriétés), captures d'écran et codes HTML/CSS/JS/PHP numérotés par ligne.
- Depuis 2025 : **Partie A — Gestion de la base de données (12 à 13 points)** puis **Partie B — Programmation web (7 à 8 points)**.
  - A.1 Interprétation de la base : représentation textuelle (clé primaire soulignée, clé étrangère suivie de `#`), règles de gestion vraies/fausses, vocabulaire (intégrité référentielle, contrainte de domaine, clé primaire composée…).
  - A.2 Interprétation de requêtes : associer chaque requête (`INSERT`, `UPDATE`, `DELETE … LIKE`, `ALTER TABLE … ADD CHECK`, `MODIFY … DEFAULT`, `SELECT` avec jointure) à son rôle, ou donner le résultat d'une requête sur un extrait de table.
  - A.3 Manipulation des données (6 à 6,5 pts) : 6 à 9 requêtes SQL à écrire — sélection simple, `BETWEEN`/`LIKE`, jointure 2 à 3 tables, `DISTINCT`, `ORDER BY … DESC`, `UPDATE … SET prix = prix * 0.85`, `COUNT`/`SUM` + `GROUP BY` + `HAVING`, `NOT IN` (sous-requête), `MAX` en sous-requête, calcul sur dates (`YEAR`, `MONTH`, `DAY`, `NOW` ; l'annexe SQL ne donne pas `DATEDIFF`).
  - A.4 Extension de la base (1,5 à 2,5 pts) : nouvelle table pour une association n–n ou pour éliminer une redondance, à partir de règles de gestion R1…R6 ; repérer la règle violée par une représentation textuelle erronée.
  - B.1 HTML : associer un rôle au numéro de ligne (`<meta charset>`, `<link>`, `onload`, `<select>`, `<fieldset>`, `<span>`, `submit`), QCM sur les attributs (`method`, `<hr>`, `<input type="range">`, `alt`) ou compléter du code.
  - B.2 CSS : écrire les règles demandées à partir d'une liste de propriétés (`color`, `font-size`, `font-weight`, `text-align`, `border: 3px dashed red`, `display: inline-block`, `padding`, sélecteurs `#id`, `.classe`, balise).
  - B.3 JavaScript : V/F ou choix de la bonne fonction (`getElementById(...).value`, `.checked`, `.src`, `.innerHTML`, `parseInt`, `Number`, boucle `for`, `alert`, `return false`), rôle d'une fonction.
  - B.4 PHP : QCM sur un script de traitement de formulaire (`$_POST`, `mysqli_connect` + `die`, `mysqli_query`, `mysqli_fetch_row`/`mysqli_fetch_array`, `mysqli_num_rows`, `mysqli_affected_rows`, `mysqli_error`, `date("Y-m-d")`).
- 2022–2024 : même contenu en exercices numérotés : QCM HTML/JS de 2 à 2,5 pts, un exercice formulaire / PHP, un exercice SQL, un exercice d'anomalies de conception ; en 2024 un grand exercice de 13 pts (base + web).

## Sujets par session

| Session | Fichier | Structure (points) | Contexte de la base |
|---|---|---|---|
| 2022 P | sti | Ex1 QCM HTML/formulaires (2,5) · Ex2 table `Eleve` : formulaire + PHP + SQL (6,5) · Ex3 requêtes SQL excursions (7) · Ex4 anomalies de conception, zoo Zone/Cage (4) | Excursions ; zoo |
| 2022 C | sti | Ex1 QCM HTML/JS (2,5) · Ex2 formulaire d'authentification + PHP (6,5) · Ex3 requêtes SQL (7) · Ex4 anomalies, règles R1/R2 (4) | Transport de marchandises |
| 2023 P | sti | Ex1 QCM (2) · Ex2 grille de mots croisés web (3) · Ex3 page `ajoutCours.html` + CSS (4) · Ex4 base EduNum-FOAD (3) · Ex5 base BioLab-Medoc (8) | Plateforme de cours ; plantes médicinales |
| 2023 C | sti | Ex1 QCM (2) · Ex2 jeu de mots « scrabble » web (3) · Ex3 base ebooks, règles de gestion (7,5) · Ex4 base SeismicSTAT (7,5) | Ebooks ; séismes |
| 2024 P | sti | Ex1 QCM HTML (2) · Ex2 représentation graphique + extension (5) · Ex3 problème : base + programmation web (13) | — |
| 2024 C | sti | Ex1 QCM HTML (2) · Ex2 représentation textuelle + extension (5) · Ex3 problème : web + base (13) | Poubelles intelligentes |
| 2025 P | bd | A (12) : interprétation 3 · requêtes 1,5 · SQL 6 · extension 1,5 — B (8) : HTML 2,5 · CSS 1,5 · JS 2 · PHP 2 | « Gestion_Exposition » : manifestations, halles, stands, locations, évaluations |
| 2025 C | bd | A (12) : interprétation 3,25 · requêtes 1,75 · structure + données 5,5 · extension 1,5 — B (8) : HTML 3 · CSS 1 · JS 2 · PHP 2 | « Gestion_Incendies » : interventions, villes, gouvernorats |
| 2026 P | bd | A (12,5) : interprétation 1,5 · requêtes 2 (`ALTER TABLE`) · SQL 6,5 · extension 2,5 — B (7,5) : HTML 1,5 · CSS 2 · JS 2,5 · PHP 1,5 | « Gestion_Satellites » : missions, navettes, opérateurs |
| 2026 C | sti = bd | A (13) : interprétation 2,5 · requêtes 2,5 · SQL 6,5 · extension 1,5 — B (7) : HTML 1,5 · CSS 1,5 · JS 2 · PHP 2 | « Gestion_Inventions » : inventions, laboratoires, chercheurs |

## Ce qu'un sujet généré doit reproduire

- Une base de 5 à 7 tables avec contexte réaliste tunisien, sa représentation graphique (tables, `1`/`∞` sur les liens) et un tableau « Champ | Description | Type et propriété(s) ».
- La Partie A puis la Partie B, avec les mêmes types de questions et barèmes au quart de point.
- Les codes HTML/CSS/JS/PHP donnés avec numéros de ligne ; les questions renvoient aux lignes.
- SQL de type MySQL ; PHP avec l'extension `mysqli` procédurale (pas de PDO).
