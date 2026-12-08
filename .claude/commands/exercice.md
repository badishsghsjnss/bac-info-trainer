---
description: Exercice inédit type bac (maths, physique, algo ou STI ; un chapitre, niveau 1-3) + corrigé, en PDF
argument-hint: <maths|physique|algo|sti> <chapitre> <niveau 1-3>
---
Demande : $ARGUMENTS

Génère UN exercice inédit au format du bac tunisien, section Sciences de l'informatique, en suivant `CLAUDE.md`.

## 1. Cadrer
- Matière, chapitre, niveau. S'il manque quelque chose, choisis : niveau 2 ; chapitre le plus fréquent de l'index parmi ceux que j'ai cités.
- Niveau 1 = questions directes du cours, une seule notion (≈ 3 points, 20 min).
  Niveau 2 = exercice standard du bac (≈ 4–5 points en maths, 5–6 points en physique, 4–6 points en algo et en STI, 35–45 min).
  Niveau 3 = exercice long ou combinant deux chapitres comme les derniers exercices du bac (≈ 6–7 points, 50–60 min).
- Vérifie que le chapitre est au programme (`programme/<matière>_programme.md`). Sinon : « Hors programme 4ème SI » ou « À confirmer avec ton prof », et propose le chapitre du programme le plus proche.

## 2. Choisir un modèle réel
- Ouvre l'index (`references/<matière>/index_bac_<matière>.md`) et choisis 1 ou 2 exercices réels du chapitre, récents de préférence.
- Physique : lis leur texte dans `references/physique/bac-par-chapitre/` (et le corrigé officiel s'il y est).
- Maths, algo, STI : l'index décrit chaque exercice. Pour l'énoncé exact, télécharge le sujet officiel depuis bacweb.tn (voir `CLAUDE.md`) dans un dossier temporaire et lis-le.
- Lis le résumé Taki du chapitre (`references/*/taki*/`) pour les notations et les méthodes attendues.

## 3. Écrire l'exercice
- Nouveau contexte et nouvelles valeurs, même structure que le modèle : questions progressives `1) a. b.`, « En déduire » qui s'appuient sur les questions précédentes, une lecture graphique ou une construction si le chapitre le demande au bac.
- Barème au 0,25 à droite de chaque question ; la somme = le total annoncé dans le titre.
- Données numériques choisies pour tomber sur des résultats propres. **Résous tout toi-même et vérifie avec Python** avant d'écrire le corrigé. Puis relis le corrigé contre la section « raccourcis interdits » de `programme/<matière>_format_bac.md` : seulement les méthodes du programme.
- Graphes : `outils/graphe_quadrille.py` ; vérifie que la courbe passe exactement par les valeurs du corrigé.
- **Algo** : énoncé « problème » comme au bac (contexte, structure des données — tableau, enregistrement, fichier texte ou binaire —, travail demandé : trace ou rôle d'un algorithme donné, puis algorithmes des modules « en faisant appel à … », tableaux de déclaration, ouverture des fichiers), au format de `programme/algo_format_bac.md`. Le corrigé donne les algorithmes aux conventions du ministère avec leurs tableaux de déclaration, pas de Python. Avant de publier, relis chaque algorithme contre la liste des fonctions autorisées de `programme/algo_format_bac.md` : aucun raccourci (affichage et saisie de tableau/matrice case par case, max/somme/recherche/tri écrits avec des boucles). Vérifie-les en les traduisant en Python et en les **exécutant** sur un jeu d'essai (le script de vérification reste dans le dossier, `verification.py`).
- **STI** : schéma relationnel ou extrait de tables avec données, requêtes SQL (LDD et LMD), page HTML/CSS/JS ou script PHP à compléter ou à écrire, comme dans l'index et `programme/sti_format_bac.md` (contexte, représentation graphique et tableau de description des champs en dernière page ; zones de réponse sur le sujet : cases V/F, colonne « Réponse », lignes `<div class="ligne">`). Le corrigé donne le code complet, **testé** (requêtes sur SQLite/MySQL, pages ouvertes dans un navigateur).

## 4. Produire les PDF
- Dossier : `sorties/AAAA-MM-JJ - exercice - <matière> - <chapitre court> niv<N>/`.
- `sujet.html` (à partir de `outils/modele_sujet.html` ; en-tête « EXERCICE D'ENTRAÎNEMENT », matière, chapitre, niveau, durée conseillée) et `corrige.html` (réponses rédigées comme une copie de bac, points par question, tableau du barème, pièges fréquents en 2–3 lignes).
- `python -I outils/html_vers_pdf.py "<dossier>/sujet.html"` puis idem pour `corrige.html`.
- Lis les deux PDF (images) et corrige les défauts avant de continuer.

## 5. Rendre
- Commit + push (`CLAUDE.md`, « Après chaque commande »).
- Dans le chat : chemin des deux PDF, liste des questions avec leur barème, durée conseillée, et « Envoie-moi ta copie (photo ou texte) avec /corrige quand tu as fini. » Ne donne pas les réponses dans le chat.
