# Index des sujets du bac — Algorithmique et programmation (section SI)

Source : sujets officiels de bacweb.tn (`http://www.bacweb.tn/bac/<année>/<principale|controle>/informatique/algorithme.pdf`, corrigé `algorithme_c.pdf`), lus par OCR. 33 sujets : 2009 à 2021 et 2023 à 2026. Le sujet 2020 principale et les sujets 2022 ne sont pas sur bacweb. Les corrigés officiels n'existent que jusqu'en 2018.

Les titres d'exercices sont résumés (pas recopiés). Les points viennent des en-têtes des sujets.

## Format de l'épreuve écrite

- **Durée : 3 h.** Coefficient : 2,25 jusqu'en 2019, **2 depuis 2023** (« Coefficient de l'épreuve : 2 » sur 2023 P, 2024 P, 2025 P/C, 2026 C).
- 4 à 5 pages, 3 à 5 exercices notés sur 20. Depuis 2023 le dernier exercice est un « problème » de 7,5 à 10 points (fichiers + enregistrements le plus souvent).
- Le candidat écrit des **algorithmes** selon les *Conventions algorithmiques* du Ministère (2022) : `Fonction … DEBUT … Retourner … FIN`, `Procédure`, `@` pour le passage par adresse, `Ouvrir("C:\X.dat", F, "rb")`, tableau de déclaration des objets (TDO) et des nouveaux types (TDNT). **Aucun code Python n'est demandé à l'écrit** : Python est réservé à l'épreuve pratique (hors bacweb).
- Formulations récurrentes : « Écrire un algorithme d'une fonction / procédure … », « En faisant appel à … », « Le candidat n'est pas appelé à dresser le tableau de déclaration pour définir les types … », « Le candidat est appelé à déclarer les nouveaux types nécessaires … ».
- Exercice 1 depuis 2023 : un algorithme donné (souvent récursif) à analyser : type du résultat, trace pour des valeurs, rôle, correction d'une erreur, QCM ou V/F. Parfois réponses sur la page 1 rendue avec la copie.
- Ancien format (2009–2021) : `0) DEF FN … 1) … 2) Fin …`, « Analyser le problème en le décomposant en modules », analyses + algorithmes. **Ne plus utiliser** : le format actuel est celui de 2023+.

## Fréquence des chapitres

Un sujet compte une fois par tag même si plusieurs exercices le portent.

| Tag | Chapitre | Sujets 2009–2026 (sur 33) | Sujets 2023–2026 (sur 8) |
|---|---|---|---|
| `TR` | Analyse d'un algorithme donné (trace, rôle, QCM, V/F) | 29 | 8 |
| `AR` | Arithmétique, conversions de bases, binaire | 24 | 6 |
| `FI` | Fichiers (texte / données) | 21 | 6 |
| `MA` | Matrices | 21 | 7 |
| `EN` | Enregistrements | 20 | 8 |
| `REC` | Récursivité | 19 | 8 |
| `CH` | Chaînes, cryptage | 18 | 4 |
| `AP` | Valeurs approchées (epsilon, balayage, point fixe) | 15 | 4 |
| `SU` | Suites | 14 | 4 |
| `TRI` | Tris | 8 | 1 |
| `IN` | Calcul d'aire (rectangles, trapèzes) | 7 | 1 |

## Compétences qui reviennent (2023–2026)

1. Trace d'une fonction récursive et son rôle (8/8 sujets).
2. Fichier texte lu ligne par ligne → traitement → fichier d'enregistrements `.dat` (« Écrire les instructions d'ouverture … », puis la procédure complète).
3. Parcours de matrice : max/min par colonne, segmentation, voisinage d'une case, réplication.
4. Arithmétique sur les chiffres : conversion de base (2 à 16), miroir binaire, PGCD, premiers, somme de chiffres.
5. Suite définie par récurrence → fonction (souvent récursive) → limite d'un rapport à epsilon près.
6. Valeur approchée : `Répéter … Jusqu'à Abs(x2 − x1) ≤ epsilon`, méthodes des rectangles.

## Sujets par session

| Session | Exercices (points) — tags |
|---|---|
| 2009 C | Trace d'une fonction récursive sur un vecteur (4) — `TR REC` ; Pièce métallique : optimisation par balayage (4) — `AP` ; Problème : valeur approchée d'une intégrale par deux méthodes (12) — `IN` |
| 2009 P | Procédure TRI donnée (insertion) : trace (4) — `TR TRI` ; Fonction récursive puissance (4) — `REC` ; Problème : matrice binaire, chemins → fichier texte chemins.txt (12) — `MA FI AR` |
| 2010 C | Fonction f sur tableau (trié ?) : trace et rôle (3) — `TR` ; Divisibilité par 25 (3) — `AR` ; Valeur approchée par une formule (4) — `AP` ; Problème (10) — `?` |
| 2010 P | Enregistrement TEmploye : déclarations (2,5) — `EN` ; Suite récurrente d'ordre k : appartenance (4) — `SU` ; Conversion binaire → hexadécimal (3,5) — `AR` ; Problème (10) — `?` |
| 2011 C | Comparaison d'algorithmes (3) — `TR` ; Suite U et approximation (3,5) — `SU AP` ; Lignes symétriques d'une matrice (3,5) — `MA` ; Deuxième partie (problème) (10) — `?` |
| 2011 P | Fonction inconnue : conversion en base b (4) — `TR AR` ; Suite récursive d'ordre 2 (3) — `REC SU` ; Divisibilité par 8 d'un grand entier (chaîne) (3) — `AR CH` ; Problème (10) — `?` |
| 2012 C | Enregistrement Temps (3,25) — `EN` ; Racine approchée par une formule (3) — `AP` ; Tri par sélection : algorithme donné (3) — `TRI TR` ; Matrice triangle de Pascal symétrique (4,5) — `MA` ; Exercice 5 (6,25) — `MA` |
| 2012 P | Types énuméré et enregistrement (3,5) — `EN` ; Procédure inconnue sur matrice (Pascal) (3,5) — `TR MA` ; Valeur approchée de cos(x) (4) — `AP` ; Problème : écriture Braille (9) — `CH MA` |
| 2013 C | Fonction récursive inconnue (PGCD) (2,5) — `TR REC` ; Décomposition en puissances de 2 (4) — `AR` ; Approximation d'une somme de combinaisons (3,5) — `AP` ; Problème : fichier texte F_Code.txt + matrice (10) — `FI MA` |
| 2013 P | Fonction inconnue sur chaîne (2,5) — `TR CH` ; Croissance d'une population de virus (suite) (2,75) — `SU` ; Aire sous −3·sin(x) (rivière) (2,25) — `IN` ; Problème : IPv4 (texte) → IPv6 (enregistrements .dat) (12,5) — `FI EN CH AR` |
| 2014 C | Tableau de déclaration : valide/invalide (2) — `TR` ; Chaîne palindrome (3,5) — `CH` ; Aire entre deux courbes (lac) (3,5) — `IN` ; Problème : filtre médian sur image (matrice) (11) — `MA TRI` |
| 2014 P | Algorithmes et déclarations donnés (2,25) — `TR` ; Suite de Syracuse (2,75) — `SU` ; PGCD dans une matrice (4) — `MA AR` ; Problème : formules chimiques (11) — `CH FI` |
| 2015 C | Vrai/Faux (récursivité…) (3) — `TR REC` ; Approximation de π par une matrice (4) — `AP MA` ; Suite de Baum-Sweet (binaire) (3,5) — `AR` ; Problème : ordonnancement de processus (9,5) — `EN FI TRI` |
| 2015 P | Vrai/Faux sur les fichiers (5,25) — `FI TR` ; Fonction récursive terme(n) (3) — `REC` ; Stade : maximisation (balayage) (3) — `AP` ; Problème : force d'un mot de passe (8,75) — `CH FI` |
| 2016 C | Fonction Symetrie sur un fichier (3) — `FI TR` ; Suite de Perrin et nombres premiers (4,75) — `SU AR` ; Nombres primaires (3,5) — `AR` ; Tableau de dates : tri (3,5) — `EN TRI` ; Matrice symétrique → fichier texte (5,25) — `MA FI` |
| 2016 P | Enregistrement Date : déclarations (3,25) — `EN` ; Matrice carrée (3,75) — `MA` ; Validité d'un RIB (4,5) — `AR CH` ; Codage de Fibonacci (8,5) — `SU AR FI` |
| 2017 C | Enregistrement Personne (3) — `EN` ; Exponentiation rapide récursive (3) — `REC` ; Constante de Brun (4) — `AP AR` ; Problème : stéganographie (image RVB) (10) — `CH AR FI` |
| 2017 P | Fonction Rectangle (aire) (2,25) — `TR IN` ; Réel de [0,1[ en binaire (2,75) — `AR` ; Test de primalité par factorielles (5) — `AR` ; Problème : moteur de recherche dans des fichiers texte (10) — `FI CH` |
| 2018 C | Vrai/Faux : récursivité (3) — `TR REC` ; Point fixe cos(x) = x (4,5) — `AP` ; Tri par insertion dichotomique (4) — `TRI` ; Fichier d'enregistrements : mesures d'un circuit RL (4) — `FI EN` ; Nombres distincts en base B (4,5) — `AR` |
| 2018 P | Vrai/Faux (3) — `TR` ; Fibonacci (formules paires/impaires) (3) — `REC SU` ; Fonction inconnue : primalité récursive (4) — `TR REC AR` ; Problème : multiplication d'Ibn Al Banna (10) — `CH MA` |
| 2019 C | QCM (2) — `TR` ; Recherche dichotomique récursive (Quoi) (3) — `TR REC` ; Tours de Hanoï (4) — `REC` ; Problème : cryptage par OU exclusif (11) — `CH AR FI` |
| 2019 P | Fonction récursive Quoi (réels) (2) — `TR REC` ; Aire sous 1/x : recherche de e (2,75) — `IN` ; Fractions irréductibles (Fraction.dat) (5,25) — `FI EN AR` ; Problème : chiffrement par mot-clé (matrice) (10) — `MA CH` |
| 2020 C | Fonction inconnue sur un fichier (3) — `FI TR` ; Aire sous f(x) = −2x⁴ + 2 (3) — `IN` ; Suite : ordre de récurrence, module Suite (4) — `SU` ; Produit de matrices (3,5) — `MA` ; Nettoyage d'un fichier texte (6,5) — `FI CH` |
| 2021 C | Procédure Traitement : trace (4,5) — `TR` ; Rendez-vous (enregistrements) : tri (3) — `EN TRI` ; Nombres triangulaires (5,5) — `AR` ; Deux méthodes de calcul de termes (bits) (7) — `SU AR` |
| 2021 P | Enregistrement e et tableau (2,5) — `EN` ; Points cols d'une matrice (4,75) — `MA` ; Octal → binaire (4,75) — `AR CH` ; Quadruplets de premiers jumeaux (série) (4,5) — `AP AR` ; Cryptage d'un fichier texte (3,5) — `FI CH` |
| 2023 C | Fonction Calcul : trace (3,75) — `TR REC` ; Enregistrement Personne (3,5) — `EN` ; Tri par sélection (Trier) (3,5) — `TRI` ; Zoom d'image par réplication (matrices) (3,5) — `MA` ; PGCD par facteurs premiers (5,75) — `AR` |
| 2023 P | Structures Date et Joueur (4,5) — `EN` ; Fonction récursive Inconnue (somme des chiffres) (2,5) — `TR REC` ; Emballage : même volume (balayage, epsilon) (2,25) — `AP` ; Location de voitures : suite arithmétique (5) — `SU` ; MiniMax d'une matrice (5,75) — `MA` |
| 2024 C | Fonction Inconnue sur chaînes (récursive) (3) — `TR REC CH` ; Valeur approchée de ln(2) (3) — `AP` ; Coefficient binomial (6) — `REC AR` ; Image cachée dans une image (pixels RVB) (8) — `MA EN FI` |
| 2024 P | Fonction Inconnue : primalité récursive (3) — `TR REC AR` ; Transmission série asynchrone (bits) (5) — `CH AR` ; Entier n-rond, racine n-ième approchée (4,5) — `AP AR` ; Invités au nom triangulaire (7,5) — `FI EN CH` |
| 2025 C | Fonction Inconnue : conversion en base B (3) — `TR REC AR` ; Nombres de Keith (3,5) — `SU AR` ; Matrice multiplicative (PGCD premier) (3,5) — `MA AR` ; Aire : rectangles gauche/droite/milieu → Calcul.dat (10) — `IN FI EN` |
| 2025 P | Fonction Quoi : recherche dichotomique (QCM) (3) — `TR` ; Suite de Padovan : récursive, nombre plastique (4,75) — `REC SU AP` ; Segmentation des lignes d'une matrice (4,75) — `MA` ; Pistolet de FURY : Depart.txt → Amplitude.dat (7,5) — `FI EN AR CH` |
| 2026 C | Fonction Inconnue1 récursive sur chaîne (4) — `TR REC CH` ; Zones couvertes isolées (matrice 0/1) (6) — `MA` ; Appréciations, mots de passe cryptés (fichiers) (10) — `FI EN CH` |
| 2026 P | Fonction Inconnue récursive (entiers) (3,25) — `TR REC` ; Compagnies : fichier d'enregistrements Fa (2,75) — `FI EN` ; Nombre fort (bases 2 à 16) (5) — `AR` ; Triangle de Pascal : Fibonacci et suite de Stern (9) — `MA SU` |

Tags : `TR` analyse d'algorithme · `REC` récursivité · `EN` enregistrements · `FI` fichiers · `TRI` tris · `MA` matrices · `AR` arithmétique / bases · `CH` chaînes / cryptage · `SU` suites · `AP` valeurs approchées · `IN` aires. `?` = problème non lu (OCR incomplet).
