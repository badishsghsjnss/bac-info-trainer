---
description: Sujet complet de bac blanc (maths, physique, algo ou STI) sur 20, avec durée, barème et corrigé, en PDF
argument-hint: <maths|physique|algo|sti> [inédit | <année> <principale|controle>] [chapitres à éviter ou à inclure]
---
Demande : $ARGUMENTS

Produis un sujet complet de bac blanc, section Sciences de l'informatique, en suivant `CLAUDE.md`.

## 1. Structure officielle
Lis `programme/<matière>_format_bac.md` : durée, coefficient, nombre d'exercices, points par exercice, partie chimie / physique, document scientifique, problème d'algo, annexe. Reprends exactement cette structure (total 20 points).

## 2. Deux variantes
- **`<année> <session>`** (sujet réel) : télécharge le sujet officiel depuis bacweb.tn (voir `CLAUDE.md`) dans un dossier temporaire hors du dépôt, et donne-moi le lien et la durée. Ne le recopie pas dans le dépôt. Ensuite, attends ma copie et corrige avec `/corrige`. Si je demande le corrigé, rédige-le toi-même au format copie de bac, en t'appuyant sur le corrigé officiel (`*_c.pdf`) s'il existe.
- **`inédit`** (par défaut) : un sujet nouveau.
  - Choix des chapitres : couvre les chapitres les plus fréquents de l'index, sans répéter deux fois le même chapitre, en tenant compte des chapitres que j'ai demandés ou exclus. Si je ne dis rien, utilise tout le programme de l'année.
  - Chaque exercice est modelé sur un exercice réel (cité dans le pied de page du corrigé), avec un nouveau contexte et de nouvelles valeurs.
  - Difficulté réaliste : questions de cours au début de chaque exercice, une ou deux questions discriminantes à la fin.
  - Résous tout et vérifie avec Python avant d'écrire le corrigé ; le corrigé n'utilise que les méthodes du programme (section « raccourcis interdits » du fichier de format).

## 3. PDF
- Dossier `sorties/AAAA-MM-JJ - bac blanc - <matière> - <titre court>/`.
- Algo et STI : le corrigé contient le code complet, exécuté et testé avant publication (voir `/exercice`).
- `sujet.html` : en-tête (épreuve, section, durée, coefficient, mention « sujet inédit d'entraînement »), exercices avec barème, et, si besoin, une page **Annexe à rendre avec la copie** (courbes sur papier millimétré, tableau à compléter, construction).
- `corrige.html` : corrigé complet rédigé comme une copie de bac, points par question, tableau récapitulatif du barème (total = 20), annexe complétée.
- Conversion avec `outils/html_vers_pdf.py`, puis relecture des PDF (images) : formules, graphes, total des points, pas de page vide.

## 4. Rendre
- Commit + push.
- Dans le chat : chemins des PDF, durée, tableau « exercice → chapitre → points », et la consigne : « Fais-le en temps réel ( durée ), puis envoie-moi ta copie avec /corrige. »
