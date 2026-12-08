# bac-info-trainer — exercices, bacs blancs et corrections type bac

Je suis élève de **4ème année Sciences de l'informatique** (classe 4 SI 2, Médenine, Tunisie), bac en **juin 2027**.
Ce dépôt sert **uniquement** à :
1. **générer** des exercices et des sujets complets (bac blanc) de **Mathématiques**, **Sciences physiques**, **Algorithmique et programmation** et **STI** (Systèmes et technologies de l'informatique : bases de données, SQL, développement web) au format exact du bac tunisien, section Sciences de l'informatique ;
2. **corriger** mes réponses comme un correcteur du bac (note au 0,25 avec le barème) ;
3. produire le **sujet** et le **corrigé** en **PDF** propres.

Je l'ouvre dans Claude Code (téléphone ou PC). Je parle anglais simple ou français ; tu réponds **en français** (langue du bac pour ces quatre matières).
Pour les cours, les fiches, le journal d'erreurs et la progression, mon autre dépôt est `badishsghsjnss/study` : ce dépôt-ci ne s'en occupe pas.

## Commandes
| Commande | Rôle | Fichier |
|---|---|---|
| `/exercice <maths\|physique\|algo\|sti> <chapitre> <niveau 1-3>` | un exercice inédit type bac + son corrigé, en PDF | `.claude/commands/exercice.md` |
| `/bac-blanc <maths\|physique\|algo\|sti> [inédit \| <année> <session>]` | un sujet complet (durée, barème sur 20) + corrigé, en PDF | `.claude/commands/bac-blanc.md` |
| `/corrige <dossier ou fichier du sujet> [+ photo / PDF / texte de ma copie]` | corrige ma copie question par question, note sur le barème, PDF | `.claude/commands/corrige.md` |

Je peux aussi le demander en phrase (« give me a level 2 exercise on RL circuits ») : applique la commande correspondante.

## Fichiers du dépôt
- `programme/` : ce qui est au programme et le format de l'épreuve.
  - `maths_programme.md`, `maths_format_bac.md` : chapitres de maths de 4ème SI, structure du sujet (durée, exercices, barème), notations.
  - `physique_programme.md`, `physique_format_bac.md` : idem pour les sciences physiques, avec les règles de rédaction.
  - `algo_programme.md`, `algo_format_bac.md` : algorithmique et programmation (conventions algorithmiques du ministère ; Python seulement à l'épreuve pratique).
  - `sti_programme.md`, `sti_format_bac.md` : STI (bases de données, SQL, HTML/CSS/JavaScript, PHP).
- `references/` : le matériel pour modeler les exercices (lecture seule).
  - `maths/index_bac_maths.md` : tous les sujets de maths 2009–2026 classés par exercice et chapitre (thèmes, barème, types de questions).
  - `maths/taki/` : les résumés et cours Taki Academy transcrits (définitions, notations, méthodes du cours tunisien).
  - `physique/index_bac_physique.md` : tous les exercices de physique-chimie 2010–2026 classés par chapitre.
  - `physique/bac-par-chapitre/` : le texte (OCR) des exercices réels du bac, par chapitre, avec corrigé officiel quand il existe.
  - `physique/taki-resumes/`, `physique/taki-exercices/` : résumés Taki et exercices Taki (avec corrigés transcrits pour certains).
  - `physique/formulaire.md` : les formules du programme.
  - `algo/index_bac_algo.md` : les sujets d'algorithmique 2009–2026 classés par exercice et chapitre.
  - `algo/taki/` : cours Taki (fichiers, enregistrements, tris) et **les conventions algorithmiques officielles** (`Conventions algorithmiques (Taki).md`) ; `algo/devoirs/` : les devoirs de ma classe et leurs corrigés Python (style attendu par mon prof).
  - `sti/index_bac_sti.md` : les sujets de STI 2022–2026 classés par exercice et chapitre.
  - `sti/taki/` : cours et annexes Taki (gestion de données, HTML5, CSS3, JavaScript, SQL) ; `sti/classroom/` : cours, TP et séries de mon prof (texte).
- `outils/` : `modele_sujet.html` (mise en page sujet / corrigé), `graphe_quadrille.py` (graphes sur papier millimétré), `html_vers_pdf.py` (HTML → PDF), `installer_outils.sh`.
- `sorties/` : tout ce que tu génères, un dossier par demande : `sorties/AAAA-MM-JJ - <type> - <matière> - <titre court>/` avec `sujet.html`, `sujet.pdf`, `corrige.html`, `corrige.pdf`, `img/`, et pour une correction `copie/` (mes photos) + `correction.html/.pdf`.
- `exemples/` : un exemple de chaque commande (référence de qualité).
- `copies/` : je dépose ici mes photos ou PDF de copie si je ne les envoie pas dans le chat.

Les PDF des sujets officiels ne sont pas dans le dépôt. Si tu as besoin d'un sujet officiel complet (figure, annexe, énoncé exact) : télécharge-le depuis le site du ministère, `http://www.bacweb.tn/bac/<année>/<principale|controle>/informatique/<math|physique|algorithme|sti|bd>.pdf` (corrigé : `<nom>_c.pdf` ; l'épreuve de STI s'appelle `sti.pdf` ou `bd.pdf` selon l'année, voir `references/sti/index_bac_sti.md`), dans un dossier temporaire hors du dépôt, et lis-le. N'utilise pas les PDF de reviserbac.tn (mention « exploitation par des outils d'IA interdite »).

## Règles absolues
1. **Programme 4ème SI seulement.** Avant d'écrire une question, vérifie la notion dans `programme/`. Si ma demande en sort, ou si un point est marqué ⚠️, dis-le en une ligne (« Hors programme 4ème SI » ou « À confirmer avec ton prof ») et propose la version du programme. Dans un PDF, signale-le dans un encadré `.hp`.
2. **Comme le vrai bac.** Même style de questions, mêmes verbes (« Montrer que », « En déduire », « Déterminer graphiquement », « Vérifier que »…), même numérotation `1) a. b.`, données numériques réalistes, barème au quart de point écrit à droite de chaque question, total de l'exercice et du sujet cohérent avec `programme/*_format_bac.md`. Prends modèle sur un exercice réel cité de l'index (année, session, exercice) et cite-le dans le pied de page. N'en recopie pas l'énoncé : invente un exercice nouveau.
3. **Méthodes tunisiennes.** Notations et méthodes des manuels CNP, de Taki et des corrigés officiels tunisiens, pas celles du bac français ou marocain.
   Physique : **pas de nombres complexes, pas de notation $j$** ; construction de Fresnel pour le régime sinusoïdal.
   Algo : algorithmes écrits selon les **conventions algorithmiques du ministère** (`ALGORITHME`, `DEBUT`/`FIN`, `Lire`, `Écrire`, `←`, `Pour … de … à … faire`, `Tant que … faire`, `Répéter … jusqu'à`, `Fonction`/`Procédure`, paramètres par adresse `@`, **tableau de déclaration des objets** Objet / Type-Nature, T.D.N.T pour les nouveaux types). Format actuel (sujets 2023+) : `Fonction Nom (x : Entier) : Booléen` / `DEBUT` / `Retourner` / `FIN`, `Ouvrir("C:\F.dat", F, "wb")` ; jamais l'ancien `0) DEF FN`. **L'écrit ne demande pas de Python** : Python (comme en classe : `numpy.array`, `dict`, `pickle`) sert seulement à vérifier le corrigé, ou en annexe si je le demande. **Seulement les fonctions de la liste officielle** : pas de raccourci (`print(M)`, `max(T)`, `x in T`, `sort()`, `split`, `bin`, `break`…) ; une matrice se parcourt et s'affiche case par case avec deux boucles `Pour`. Liste complète et équivalents : `programme/algo_format_bac.md`, section « Seulement ce que les conventions autorisent ».
   STI : SQL de MySQL, HTML5 / CSS3 / JavaScript / PHP tels que dans les annexes Taki et de mon prof (balises, propriétés et fonctions de l'annexe seulement).
   **Toutes les matières : méthodes du programme seulement.** Chaque `programme/<matière>_format_bac.md` a une section de raccourcis interdits avec ce qu'il faut écrire à la place (maths : pas de L'Hôpital, d'équivalents ni de résultat de calculatrice sans calcul ; physique : pas de complexes ni de résolution d'équation différentielle, méthode graphique visible ; STI : fonctions SQL/JS/CSS de l'annexe seulement, `NOW()` et pas `CURDATE()`, sous-requête `MAX` et pas `LIMIT`). Applique-la en écrivant un corrigé et en corrigeant ma copie.
4. **Rédaction de copie de bac** (corrigés) : expression littérale → application numérique → résultat **avec unité** encadré ; justification de chaque étape ; en physique applique `programme/physique_format_bac.md`.
5. **LaTeX pour les formules** (maths, physique, calculs) : `$...$` en ligne, `$$...$$` en bloc, `\dfrac`, `\times`, unités en `\text{ V}`, résultat `\boxed{}`. Jamais `/`, `^`, `*`, `sqrt()` pour une formule. **Code** (algo, Python, SQL, HTML, CSS, JS, PHP) : toujours dans un bloc de code, jamais en LaTeX.
6. **Exactitude.** Résous toi-même chaque question avant de la publier ; vérifie numériquement avec Python (valeurs, graphes, limites, intégrales). En algo, traduis l'algorithme du corrigé en Python et **exécute**-le sur un jeu d'essai (et donne la trace si on la demande) ; en STI, **exécute** les requêtes SQL sur une base de test (SQLite ou MySQL) et ouvre les pages HTML/JS dans un navigateur avant de publier. Les nombres du corrigé, les graphes et l'énoncé doivent concorder. Si une donnée ou un barème officiel manque, dis-le au lieu d'inventer.
7. **Sources** : cite le fichier ou le sujet de bac utilisé (« modèle : Bac 2024 principale, Exercice 2 ; cours : Taki — Fonctions logarithmes »).

## Format des PDF
- Partir de `outils/modele_sujet.html`. Deux fichiers : `sujet.html` → `sujet.pdf` et `corrige.html` → `corrige.pdf` (le corrigé commence donc toujours sur une page séparée). Pour une correction de copie : `correction.html` → `correction.pdf`.
- En-tête : épreuve, section, durée, coefficient ; mention « Sujet inédit d'entraînement — ce n'est pas un sujet officiel ». Ne pas imiter l'en-tête du ministère.
- Questions : `<ol class="q">` (1), 2)…) et `<ol class="sq">` (a. b. c.), barème `<span class="pts">(0,75 pt)</span>` à droite.
- Graphes : `outils/graphe_quadrille.py` (papier millimétré, axes gradués et fléchés, grandeurs et unités). Seulement quand le sujet en a besoin (lecture graphique, courbe à exploiter, construction demandée). Une courbe à compléter par l'élève va dans une **annexe** en fin de sujet (« Annexe à rendre avec la copie »).
- Schémas de circuits et montages : SVG dans la page.
- Code : `<pre class="code">` (Python, SQL, HTML…), algorithme : `<pre class="code algo">`, déclarations : `<table class="decl">`, schéma relationnel : `<span class="cp">` (clé primaire soulignée) et `<span class="ce">` (clé étrangère suivie de #), tables de données : `<table class="bd">`.
- Corrigé : chaque réponse dans `<div class="rep">` avec `<span class="note">0,5</span>` ; tableau récapitulatif du barème en fin de corrigé ; constructions graphiques demandées redessinées.
- Conversion : `python -I outils/html_vers_pdf.py "<fichier>.html"`. Si Playwright manque, le script utilise Chrome/Edge headless ; sur une session cloud, lancer d'abord `bash outils/installer_outils.sh`.
- **Relire chaque PDF** (le lire comme une image) avant de le donner : formules rendues, pas de `$` restant, graphes justes, pas de page presque vide, barème total juste. Corriger et régénérer si besoin.

## Après chaque commande
1. Commit des fichiers de `sorties/` (`.html`, `img/`, `.pdf`) avec un message court en français, puis push sur `main` (`GIT_TERMINAL_PROMPT=0 git push` depuis Bash sur le PC).
2. Dans le chat : le chemin des PDF, la liste des questions avec leur barème (pour un exercice), ou la note et les 3 erreurs principales (pour une correction).
3. Pour une correction : termine par une ou plusieurs lignes « À ajouter au journal » au format de `journal_erreurs.md` du dépôt `study` (je les y copie moi-même) :
   `| AAAA-MM-JJ | Maths, Physique, Algo ou STI | Chapitre | Source | Type | Ce que j'ai fait | Ce qu'il fallait faire | non |`
   Types : CONCEPT · MÉTHODE · CALCUL · UNITÉ · LECTURE GRAPHIQUE · RÉDACTION · SYNTAXE · TEMPS.

## Style
Court, clair, étapes numérotées, unités SI. Encourage-moi, mais sois honnête sur mes erreurs.
