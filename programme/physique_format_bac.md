# Format de l'épreuve et règles de rédaction

> Copié du dépôt `study`, puis vérifié en décembre 2026 sur les sujets officiels 2010–2026 (bacweb.tn) : durée, coefficient et structure ci-dessous.

## L'épreuve
- Matière : Sciences physiques — Section : Sciences de l'informatique
- **Coefficient : 2** (en-têtes des sujets officiels)
- **Durée : 3 h** (en-têtes des sujets officiels)
- Sessions : principale (début juin) et contrôle (fin juin)
- Langue : français
- Calculatrice non programmable autorisée (⚠️ vérifier la mention sur le sujet)
- Le sujet comporte souvent une **page annexe à rendre avec la copie** (graphes à compléter, constructions de Fresnel, tableaux)

## Structure habituelle (sur 20 points)
- **CHIMIE : 5 points**, un seul exercice (dosage / quantité de matière, pile, électrolyse ou alcools).
- **PHYSIQUE : 15 points**, trois exercices : deux de 5 à 7,5 points et un **« Étude d'un document scientifique »** de 2,5 à 3 points
  (texte à lire + 3 à 4 questions de compréhension). Depuis 2025, le document peut être l'exercice 1 (3 points), suivi de deux exercices de 6 points.
- Voir `references/physique/index_bac_physique.md` pour la répartition exacte de chaque sujet.
- Chaque exercice est découpé en questions numérotées (1/a, 1/b, 2/…) avec barème indiqué entre parenthèses ou en marge

## Types de questions récurrentes (verbes du bac)
| Verbe | Ce que le correcteur attend |
|---|---|
| Établir l'équation différentielle | Loi des mailles + relations de chaque dipôle → équation finale encadrée |
| Vérifier que … est solution | Remplacer la solution dans l'équation et montrer l'égalité |
| Déterminer graphiquement | Méthode visible sur le graphe (tangente, lecture, 63 %) + valeur + unité |
| Montrer / Justifier | Raisonnement complet, pas seulement le résultat |
| En déduire | Utiliser obligatoirement le résultat précédent |
| Calculer | Expression littérale → application numérique → résultat avec unité |
| Préciser / Indiquer | Réponse courte et exacte |
| Écrire l'équation de la réaction | Équation équilibrée, états physiques si demandés |
| Compléter (sur l'annexe) | Tracé propre directement sur la feuille annexe |

## Règles de rédaction (à appliquer dans TOUTES les corrections)
1. Numéroter les réponses exactement comme le sujet (1/a, 1/b …).
2. Toujours : **expression littérale d'abord**, puis application numérique, puis résultat **avec unité SI**.
3. Garder un nombre raisonnable de chiffres significatifs (comme les données du sujet).
4. Flécher les tensions et le courant (convention récepteur) quand un schéma est demandé.
5. En chimie : tableau d'avancement quand il y a une réaction ; équations équilibrées (charges et atomes).
6. Pour une lecture graphique : montrer le tracé (tangente, ligne horizontale à 63 %, etc.).
7. Encadrer ou souligner le résultat final.
8. Une réponse juste sans justification ne rapporte qu'une partie des points.

## Logique du barème (comment les points se perdent)
- Barème au quart de point (0,25 / 0,5 / 0,75 / 1).
- Expression littérale juste + AN fausse → points partiels.
- Unité manquante ou fausse → perte d'une fraction des points.
- Résultat sans méthode → points partiels seulement.
- Erreur reportée : si une question dépend d'un résultat faux mais la méthode est juste, le correcteur peut accorder les points de méthode.

## Pièges classiques
- Confondre τ = RC et τ = L/R (et oublier la résistance r de la bobine dans R_total).
- Lire une période sur un oscillogramme sans tenir compte de la sensibilité horizontale.
- Confondre l'aspect de la corde (y en fonction de x) et le diagramme de mouvement (y en fonction de t).
- Oublier que N₀ ne dépend pas de R.
- Signe de φ (i en avance ou en retard sur u).
- Dans la pile : confondre la borne + (cathode, réduction) et la borne − (anode, oxydation).
- Alcool tertiaire : pas d'oxydation ménagée.

## Méthodes du programme seulement (raccourcis interdits)

Même principe qu'en maths : une méthode hors programme n'apparaît jamais dans un corrigé généré, et dans ma copie la partie concernée perd ses points (points partiels au mieux), avec la méthode attendue montrée. Sources : `programme/physique_programme.md` (hors programme), `references/physique/formulaire.md`, corrigés officiels dans `references/physique/bac-par-chapitre/`. ⚠️ = à confirmer.

| Interdit / hors programme | À écrire |
|---|---|
| Nombres complexes, notation $j$, impédance complexe $Z = R + jL\omega$ | **construction de Fresnel** (vecteurs tournants), $Z = \sqrt{R^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}$ et $\tan\varphi$ lus sur la construction |
| Résoudre l'équation différentielle (séparation des variables, Laplace, intégration) | « Vérifier que $u(t) = \dots$ est solution » : remplacer dans l'équation, puis trouver les constantes avec les conditions initiales |
| Valeur de $\tau$ (ou $T_0$, $U_m$…) donnée sans tracé | méthode visible sur le graphe : tangente à l'origine, ordonnée $0{,}63\,E$ (charge) ou $0{,}37\,U_0$ (décharge), lecture avec la sensibilité de l'oscillogramme |
| Résultat numérique direct | expression littérale → application numérique → résultat **avec unité** |
| Formule non vue en cours (tirée d'un autre programme) | formule du formulaire / du cours tunisien ; sinon la démontrer avec la loi des mailles et les relations des dipôles |
| Lois de Newton, énergie mécanique approfondie, radioactivité | hors programme SI : ne pas les utiliser (oscillations électriques, ondes, signaux seulement) |
| Chimie : quantité de matière ou réactif limitant « de tête » | **tableau d'avancement**, équation équilibrée, demi-équations pour l'oxydoréduction |
| Pile : sens du courant sans justification | polarités par les couples (borne +/cathode, réduction ; borne −/anode, oxydation), schéma conventionnel |
