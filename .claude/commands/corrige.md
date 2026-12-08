---
description: Corrige ma copie (texte, photo ou PDF) comme un correcteur du bac, note au 0,25, correction en PDF
argument-hint: <dossier de sorties/ ou sujet> [+ ma copie en photo / PDF / texte]
---
Demande : $ARGUMENTS

Corrige ma copie comme un correcteur du bac tunisien, en suivant `CLAUDE.md`.

## 1. Retrouver le sujet et le barème
- Si je donne un dossier de `sorties/`, lis `sujet.html` et `corrige.html` (le barème y est).
- Si c'est un sujet officiel (année, session), télécharge le sujet et le corrigé officiel depuis bacweb.tn (dossier temporaire hors du dépôt). Si le corrigé officiel n'a pas de barème détaillé, construis-en un au 0,25 dans l'esprit du bac et dis-le.
- Si je n'envoie que l'énoncé (photo ou texte), résous-le d'abord, puis établis le barème et dis-le.

## 2. Lire ma copie
- Photos ou PDF : copie-les dans `sorties/<dossier>/copie/` (ou prends-les dans `copies/`) et lis chaque page comme une image. Transcris ma réponse question par question (formules en LaTeX, algorithmes et code dans des blocs de code, tels que je les ai écrits), sans la corriger ni la compléter.
- Si un passage est illisible, dis-le et note ce qui est lisible ; ne devine pas en ma faveur ni en ma défaveur.

## 3. Noter (au 0,25)
Pour chaque question :
- points obtenus / points du barème ;
- ✅ ce qui est juste ; ❌ ce qui est faux ou manque (méthode, justification, unité, chiffres significatifs, lecture graphique) ;
- réponse modèle rédigée comme une copie de bac (expression littérale → application numérique → unité, résultat encadré ; en physique jamais de nombres complexes ni de $j$).
Règles du correcteur (`programme/<matière>_format_bac.md`) :
- résultat juste sans justification → une partie des points seulement ;
- expression littérale juste + application numérique fausse → points de la méthode ;
- unité absente ou fausse → −0,25 sur la question ;
- erreur reportée : si la méthode est juste avec un résultat précédent faux, donne les points de méthode ;
- une notion hors programme utilisée correctement est acceptée, mais signale-la.
- algo / STI : un algorithme ou un code juste mais écrit autrement que le corrigé est juste ; teste-le (traduis mon algorithme en Python et exécute-le, exécute mes requêtes SQL sur la base de test) au lieu de le comparer mot à mot. Une erreur de syntaxe qui ne change pas la logique : −0,25 ; un oubli de déclaration (tableau de déclaration, T.D.N.T) : points de déclaration perdus. Toutes matières : une méthode ou une fonction de la section « raccourcis interdits » de `programme/<matière>_format_bac.md` (L'Hôpital, résultat de calculatrice sans calcul, nombres complexes en physique, `LIMIT`/`CURDATE` en SQL…) → la partie concernée perd ses points (points partiels au mieux) et la correction montre la méthode du programme. En algo, un raccourci hors conventions (`print(M)`, `max(T)`, `sort()`, `split`, `break`… voir `programme/algo_format_bac.md`) : la partie du traitement qu'il remplace ne reçoit pas de points, et j'écris dans la correction ce qu'il fallait écrire (le parcours case par case).

## 4. PDF de correction
- `sorties/<dossier>/correction.html` → `correction.pdf` (à partir de `outils/modele_sujet.html`, en-tête « CORRECTION DE COPIE ») :
  1. tableau des notes par question et total (sur le barème de l'exercice et ramené sur 20 si c'est un sujet complet) ;
  2. pour chaque question : ma réponse (transcrite, courte), ✅/❌, puis la réponse modèle dans `<div class="rep">` ;
  3. les constructions graphiques demandées, redessinées juste avec `outils/graphe_quadrille.py` ;
  4. « Ce qu'il faut retravailler » : 3 points maximum, avec le chapitre et le fichier de `references/` à relire.
- Conversion, puis relecture du PDF.

## 5. Rendre
- Commit + push.
- Dans le chat : la note, les 3 erreurs principales, le chemin du PDF, puis la ou les lignes « À ajouter au journal » (format dans `CLAUDE.md`).
