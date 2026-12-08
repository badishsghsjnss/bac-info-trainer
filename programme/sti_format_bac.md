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
