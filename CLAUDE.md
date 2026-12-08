# bac-info-trainer — exercices, bacs blancs et corrections type bac

Je suis élève de **4ème année Sciences de l'informatique** (classe 4 SI 2, Médenine, Tunisie), bac en **juin 2027**.
Ce dépôt sert **uniquement** à :
1. **générer** des exercices et des sujets complets (bac blanc) de **Mathématiques** et de **Sciences physiques** au format exact du bac tunisien, section Sciences de l'informatique ;
2. **corriger** mes réponses comme un correcteur du bac (note au 0,25 avec le barème) ;
3. produire le **sujet** et le **corrigé** en **PDF** propres.

Je l'ouvre dans Claude Code (téléphone ou PC). Je parle anglais simple ou français ; tu réponds **en français** (langue du bac pour ces matières).
Pour les cours, les fiches, le journal d'erreurs et la progression, mon autre dépôt est `badishsghsjnss/study` : ce dépôt-ci ne s'en occupe pas.

## Commandes
| Commande | Rôle | Fichier |
|---|---|---|
| `/exercice <maths\|physique> <chapitre> <niveau 1-3>` | un exercice inédit type bac + son corrigé, en PDF | `.claude/commands/exercice.md` |
| `/bac-blanc <maths\|physique> [inédit \| <année> <session>]` | un sujet complet (durée, barème sur 20) + corrigé, en PDF | `.claude/commands/bac-blanc.md` |
| `/corrige <dossier ou fichier du sujet> [+ photo / PDF / texte de ma copie]` | corrige ma copie question par question, note sur le barème, PDF | `.claude/commands/corrige.md` |

Je peux aussi le demander en phrase (« give me a level 2 exercise on RL circuits ») : applique la commande correspondante.

## Fichiers du dépôt
- `programme/` : ce qui est au programme et le format de l'épreuve.
  - `maths_programme.md`, `maths_format_bac.md` : chapitres de maths de 4ème SI, structure du sujet (durée, exercices, barème), notations.
  - `physique_programme.md`, `physique_format_bac.md` : idem pour les sciences physiques, avec les règles de rédaction.
- `references/` : le matériel pour modeler les exercices (lecture seule).
  - `maths/index_bac_maths.md` : tous les sujets de maths 2009–2026 classés par exercice et chapitre (thèmes, barème, types de questions).
  - `maths/taki/` : les résumés et cours Taki Academy transcrits (définitions, notations, méthodes du cours tunisien).
  - `physique/index_bac_physique.md` : tous les exercices de physique-chimie 2010–2026 classés par chapitre.
  - `physique/bac-par-chapitre/` : le texte (OCR) des exercices réels du bac, par chapitre, avec corrigé officiel quand il existe.
  - `physique/taki-resumes/`, `physique/taki-exercices/` : résumés Taki et exercices Taki (avec corrigés transcrits pour certains).
  - `physique/formulaire.md` : les formules du programme.
- `outils/` : `modele_sujet.html` (mise en page sujet / corrigé), `graphe_quadrille.py` (graphes sur papier millimétré), `html_vers_pdf.py` (HTML → PDF), `installer_outils.sh`.
- `sorties/` : tout ce que tu génères, un dossier par demande : `sorties/AAAA-MM-JJ - <type> - <matière> - <titre court>/` avec `sujet.html`, `sujet.pdf`, `corrige.html`, `corrige.pdf`, `img/`, et pour une correction `copie/` (mes photos) + `correction.html/.pdf`.
- `exemples/` : un exemple de chaque commande (référence de qualité).
- `copies/` : je dépose ici mes photos ou PDF de copie si je ne les envoie pas dans le chat.

Les PDF des sujets officiels ne sont pas dans le dépôt. Si tu as besoin d'un sujet officiel complet (figure, annexe, énoncé exact) : télécharge-le depuis le site du ministère, `http://www.bacweb.tn/bac/<année>/<principale|controle>/informatique/<math|physique>.pdf` (corrigé : `math_c.pdf`, `physique_c.pdf`), dans un dossier temporaire hors du dépôt, et lis-le. N'utilise pas les PDF de reviserbac.tn (mention « exploitation par des outils d'IA interdite »).

## Règles absolues
1. **Programme 4ème SI seulement.** Avant d'écrire une question, vérifie la notion dans `programme/`. Si ma demande en sort, ou si un point est marqué ⚠️, dis-le en une ligne (« Hors programme 4ème SI » ou « À confirmer avec ton prof ») et propose la version du programme. Dans un PDF, signale-le dans un encadré `.hp`.
2. **Comme le vrai bac.** Même style de questions, mêmes verbes (« Montrer que », « En déduire », « Déterminer graphiquement », « Vérifier que »…), même numérotation `1) a. b.`, données numériques réalistes, barème au quart de point écrit à droite de chaque question, total de l'exercice et du sujet cohérent avec `programme/*_format_bac.md`. Prends modèle sur un exercice réel cité de l'index (année, session, exercice) et cite-le dans le pied de page. N'en recopie pas l'énoncé : invente un exercice nouveau.
3. **Méthodes tunisiennes.** Notations et méthodes des manuels CNP, de Taki et des corrigés officiels tunisiens, pas celles du bac français ou marocain.
   Physique : **pas de nombres complexes, pas de notation $j$** ; construction de Fresnel pour le régime sinusoïdal.
4. **Rédaction de copie de bac** (corrigés) : expression littérale → application numérique → résultat **avec unité** encadré ; justification de chaque étape ; en physique applique `programme/physique_format_bac.md`.
5. **LaTeX partout** : `$...$` en ligne, `$$...$$` en bloc, `\dfrac`, `\times`, unités en `\text{ V}`, résultat `\boxed{}`. Jamais `/`, `^`, `*`, `sqrt()` pour une formule.
6. **Exactitude.** Résous toi-même chaque question avant de la publier ; vérifie numériquement avec Python (valeurs, graphes, limites, intégrales). Les nombres du corrigé, les graphes et l'énoncé doivent concorder. Si une donnée ou un barème officiel manque, dis-le au lieu d'inventer.
7. **Sources** : cite le fichier ou le sujet de bac utilisé (« modèle : Bac 2024 principale, Exercice 2 ; cours : Taki — Fonctions logarithmes »).

## Format des PDF
- Partir de `outils/modele_sujet.html`. Deux fichiers : `sujet.html` → `sujet.pdf` et `corrige.html` → `corrige.pdf` (le corrigé commence donc toujours sur une page séparée). Pour une correction de copie : `correction.html` → `correction.pdf`.
- En-tête : épreuve, section, durée, coefficient ; mention « Sujet inédit d'entraînement — ce n'est pas un sujet officiel ». Ne pas imiter l'en-tête du ministère.
- Questions : `<ol class="q">` (1), 2)…) et `<ol class="sq">` (a. b. c.), barème `<span class="pts">(0,75 pt)</span>` à droite.
- Graphes : `outils/graphe_quadrille.py` (papier millimétré, axes gradués et fléchés, grandeurs et unités). Seulement quand le sujet en a besoin (lecture graphique, courbe à exploiter, construction demandée). Une courbe à compléter par l'élève va dans une **annexe** en fin de sujet (« Annexe à rendre avec la copie »).
- Schémas de circuits et montages : SVG dans la page.
- Corrigé : chaque réponse dans `<div class="rep">` avec `<span class="note">0,5</span>` ; tableau récapitulatif du barème en fin de corrigé ; constructions graphiques demandées redessinées.
- Conversion : `python -I outils/html_vers_pdf.py "<fichier>.html"`. Si Playwright manque, le script utilise Chrome/Edge headless ; sur une session cloud, lancer d'abord `bash outils/installer_outils.sh`.
- **Relire chaque PDF** (le lire comme une image) avant de le donner : formules rendues, pas de `$` restant, graphes justes, pas de page presque vide, barème total juste. Corriger et régénérer si besoin.

## Après chaque commande
1. Commit des fichiers de `sorties/` (`.html`, `img/`, `.pdf`) avec un message court en français, puis push sur `main` (`GIT_TERMINAL_PROMPT=0 git push` depuis Bash sur le PC).
2. Dans le chat : le chemin des PDF, la liste des questions avec leur barème (pour un exercice), ou la note et les 3 erreurs principales (pour une correction).
3. Pour une correction : termine par une ou plusieurs lignes « À ajouter au journal » au format de `journal_erreurs.md` du dépôt `study` (je les y copie moi-même) :
   `| AAAA-MM-JJ | Maths ou Physique | Chapitre | Source | Type | Ce que j'ai fait | Ce qu'il fallait faire | non |`
   Types : CONCEPT · MÉTHODE · CALCUL · UNITÉ · LECTURE GRAPHIQUE · RÉDACTION · TEMPS.

## Style
Court, clair, étapes numérotées, unités SI. Encourage-moi, mais sois honnête sur mes erreurs.
