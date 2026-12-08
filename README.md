# bac-info-trainer

Entraînement au **bac tunisien, section Sciences de l'informatique**, en **Mathématiques**, **Sciences physiques**, **Algorithmique et programmation** et **STI** (bases de données, SQL, HTML/CSS/JavaScript/PHP) :
Claude **génère** des exercices et des bacs blancs au format exact du bac, puis **corrige** ma copie comme un correcteur (note au 0,25 avec le barème).
Le sujet et le corrigé sortent en **PDF** (graphes sur papier millimétré, corrigé sur des pages séparées).
En algo, les réponses sont des algorithmes aux **conventions du Ministère** (comme à l'écrit du bac, sans Python) ; Claude les vérifie en les exécutant. En STI, les requêtes SQL du corrigé sont testées sur une base.

C'est un dépôt **Claude Code** : on l'ouvre dans une session Claude Code (téléphone sur claude.ai/code ou PC), et on tape une commande.
Les règles (programme 4ème SI, méthodes tunisiennes, rédaction de copie, LaTeX) sont dans [`CLAUDE.md`](CLAUDE.md).

## Les trois commandes

| Commande | Exemple | Résultat |
|---|---|---|
| `/exercice <maths\|physique\|algo\|sti> <chapitre> <niveau 1-3>` | `/exercice physique dipôle RL 2` · `/exercice algo fichiers 2` · `/exercice sti requêtes SQL 2` | `sujet.pdf` + `corrige.pdf` |
| `/bac-blanc <maths\|physique\|algo\|sti> [inédit \| <année> <session>]` | `/bac-blanc maths inédit` · `/bac-blanc physique 2024 principale` · `/bac-blanc sti inédit` | sujet complet sur 20 (3 h) + corrigé |
| `/corrige <dossier du sujet> + ma copie` | `/corrige "sorties/2026-12-10 - exercice - physique - dipole RL niv2"` + photos | `correction.pdf` : note par question, réponse modèle, à retravailler |

On peut aussi écrire normalement (« give me a level 3 exercise on complex numbers ») : Claude choisit la commande.
Niveaux : **1** = questions directes du cours (≈ 20 min) · **2** = exercice standard du bac (≈ 40 min) · **3** = exercice long ou deux chapitres (≈ 1 h).

## Utilisation
1. Ouvrir une session Claude Code sur ce dépôt.
2. Première fois sur une session cloud : `bash outils/installer_outils.sh` (matplotlib + Chromium pour les PDF). Sur le PC, le script utilise Edge ou Chrome s'il n'y a pas Playwright.
3. Taper la commande. Les fichiers arrivent dans `sorties/AAAA-MM-JJ - <type> - <matière> - <titre>/`, sont commités et poussés : on ouvre le PDF sur GitHub depuis le téléphone.
4. Faire l'exercice sur papier, prendre la copie en photo, puis `/corrige` avec les photos (ou les déposer dans `copies/`).
5. Copier les lignes « À ajouter au journal » dans `journal_erreurs.md` du dépôt `study`.

## Exemples (dans `exemples/`)

| Exemple | Fichiers |
|---|---|
| Exercice de maths — fonction logarithme, niveau 2 (5 points) | [sujet](exemples/2026-12-08%20-%20exercice%20-%20maths%20-%20logarithme%20niv2/sujet.pdf) · [corrigé](exemples/2026-12-08%20-%20exercice%20-%20maths%20-%20logarithme%20niv2/corrige.pdf) |
| Exercice de physique — bobine et dipôle RL, niveau 2 (5,5 points) | [sujet](exemples/2026-12-08%20-%20exercice%20-%20physique%20-%20dipole%20RL%20niv2/sujet.pdf) · [corrigé](exemples/2026-12-08%20-%20exercice%20-%20physique%20-%20dipole%20RL%20niv2/corrige.pdf) |
| Bac blanc de maths inédit n° 1 (20 points, 3 h, avec annexe) | [sujet](exemples/2026-12-08%20-%20bac%20blanc%20-%20maths%20-%20inedit%201/sujet.pdf) · [corrigé](exemples/2026-12-08%20-%20bac%20blanc%20-%20maths%20-%20inedit%201/corrige.pdf) |
| Exercice d'algo — récursivité, fichier texte → fichier d'enregistrements, niveau 2 (6 points) | [sujet](exemples/2026-12-08%20-%20exercice%20-%20algo%20-%20recursivite%20fichiers%20niv2/sujet.pdf) · [corrigé](exemples/2026-12-08%20-%20exercice%20-%20algo%20-%20recursivite%20fichiers%20niv2/corrige.pdf) |
| Exercice de STI — base de données et requêtes SQL, niveau 2 (6 points) | [sujet](exemples/2026-12-08%20-%20exercice%20-%20sti%20-%20requetes%20SQL%20niv2/sujet.pdf) · [corrigé](exemples/2026-12-08%20-%20exercice%20-%20sti%20-%20requetes%20SQL%20niv2/corrige.pdf) |
| Correction d'une copie (fictive) de l'exercice RL : 3,5 / 5,5 | [copie](exemples/2026-12-08%20-%20exercice%20-%20physique%20-%20dipole%20RL%20niv2/copie/copie_exemple.md) · [correction](exemples/2026-12-08%20-%20exercice%20-%20physique%20-%20dipole%20RL%20niv2/correction.pdf) |

Les figures des exemples sont produites par `exemples/figures_exemples.py`. Les dossiers algo et STI contiennent aussi le script qui a vérifié le corrigé (`verification.py`, `verification_sql.py`).

## Contenu du dépôt

```
CLAUDE.md                    règles pour Claude (programme, rédaction, format PDF)
.claude/commands/            /exercice, /bac-blanc, /corrige
programme/                   programme 4ème SI et format de l'épreuve (maths, physique, algo, STI)
references/
  maths/index_bac_maths.md        sujets de maths 2009–2026 classés par exercice et chapitre
  maths/taki/                     résumés et cours Taki transcrits
  physique/index_bac_physique.md  exercices de physique-chimie 2010–2026 par chapitre
  physique/bac-par-chapitre/      texte des exercices réels du bac (+ corrigés officiels)
  physique/taki-resumes/, taki-exercices/, formulaire.md
  algo/index_bac_algo.md          sujets d'algo 2009–2026 par exercice et chapitre
  algo/taki/, algo/devoirs/       conventions algorithmiques officielles, cours Taki, devoirs de la classe
  sti/index_bac_sti.md            sujets de STI 2022–2026 (partie base de données + partie web)
  sti/taki/, sti/classroom/       cours et annexes Taki, cours et TP du prof
outils/                      modele_sujet.html, graphe_quadrille.py, html_vers_pdf.py
exemples/                    un exemple de chaque commande
sorties/                     ce que Claude génère
copies/                      mes photos de copies
```

## Sources
- Sujets et corrigés officiels : site du ministère, `http://www.bacweb.tn/bac/<année>/<principale|controle>/informatique/<math|physique|algorithme|sti|bd>.pdf`. Les PDF ne sont pas dans le dépôt, seulement les index et les textes d'exercices.
- Résumés et exercices Taki Academy, devoirs et cours de la classe, et textes des exercices de bac : copiés du dépôt `study` (usage personnel).
- Les sujets générés sont des **sujets d'entraînement inédits**, pas des sujets officiels.
