# Format de l'épreuve de Mathématiques — section Sciences de l'informatique

> Constaté sur les sujets officiels 2009–2026 (`references/maths/index_bac_maths.md`).

## L'épreuve
- **Durée : 3 h. Coefficient : 3.** Total : 20 points.
- Sessions principale (juin) et de contrôle.
- Le sujet fait 3 à 4 pages ; depuis 2020 la dernière page est une **annexe à rendre avec la copie** (figure 1 : plan complexe ; figure 2 : repère avec la courbe ou des points).

## Structure type (2019–2026)
| Exercice | Chapitre | Points | Contenu habituel |
|---|---|---|---|
| 1 | Nombres complexes | 4 à 5 | $(a+ib)^2$, équation du 2nd degré, points sur l'annexe, nature d'un triangle ou cercle |
| 2 | Arithmétique | 4 à 5 | $ax + by = c$, PGCD d'une solution, congruences, problème concret |
| 3 | Matrices **ou** suites **ou** statistiques | 4 à 5 | inverse et système, ou récurrence et limite, ou régression |
| 4 | Fonction ln ou exp | 6 à 7 | $g$ auxiliaire, $f$, limites, variations, T.V.I., tracé sur l'annexe |
Total = 20. Le dernier exercice (fonction) est toujours le plus long.
Variantes : 5 exercices (2009, 2022 contrôle), un QCM ou vrai / faux justifié de 4 points (2010, 2013–2016).

## Rédaction attendue
- Numérotation `1) a) b)` comme le sujet. Notations tunisiennes : $\mathbb{R}$, $]0, +\infty[$, $(O, \vec{u}, \vec{v})$, $\mathrm{PGCD}$, $a \equiv b\,[n]$, $I_3$, $\det A$, $A^{-1}$.
- « Vérifier » : calcul direct. « Montrer » : raisonnement complet. « En déduire » : utiliser la question précédente.
- Limites : écrire la limite puis **l'interprétation graphique** (asymptote d'équation…, branche parabolique de direction…).
- T.V.I. : continuité + stricte monotonie + changement de signe, puis encadrement par calcul de $f(a)$ et $f(b)$.
- Arithmétique : solution particulière, soustraction, théorème de Gauss (justifier $\mathrm{PGCD} = 1$), réciproque, ensemble des solutions $\{(x_0 + bk, y_0 + ak),\ k \in \mathbb{Z}\}$.
- Matrices : $\det A \neq 0 \Rightarrow A$ inversible ; $A \times B = k I_3 \Rightarrow A^{-1} = \dfrac{1}{k} B$.
- Graphiques sur l'annexe : courbe soignée, asymptotes et tangentes tracées, points remarquables placés.

## Barème (comment le correcteur note)
- Barème au quart de point. Le sujet ne donne que le total de chaque exercice : pour un sujet inédit, indiquer le barème de chaque question (0,25 à 1 point).
- Résultat juste sans justification : une partie des points seulement. Méthode juste avec une erreur de calcul : points de méthode. Erreur reportée : on ne pénalise pas deux fois.
- Interprétation graphique oubliée : perte de 0,25 à chaque fois.

## Méthodes du programme seulement (raccourcis interdits)

Une réponse juste obtenue par une méthode qui n'est pas au programme de 4ème SI n'est pas une réponse de bac : dans les corrigés générés, on ne l'utilise jamais ; quand on corrige ma copie, la partie concernée ne reçoit pas ses points (ou des points partiels si le résultat est juste et la méthode du programme est évidente derrière), et on montre la méthode attendue. Sources : `programme/maths_programme.md`, résumés `references/maths/taki/` (limites usuelles, méthodes de calcul), corrigés officiels. ⚠️ = à confirmer avec le professeur.

| Interdit / hors programme | À écrire |
|---|---|
| Règle de L'Hôpital, développements limités, équivalents ($\sim$), « croissances comparées » non listées | factoriser par le terme dominant, quantité conjuguée, **limites usuelles du cours** ($\dfrac{\ln x}{x}$, $x\ln x$, $\dfrac{\ln(1+x)}{x}$, $\dfrac{e^x}{x}$, $xe^x$, $\dfrac{\sin x}{x}$…), ou reconnaître un **nombre dérivé** ($\displaystyle\lim_{x\to a}\dfrac{f(x)-f(a)}{x-a} = f'(a)$) |
| Résultat de la calculatrice sans calcul (limite, dérivée, solution, intégrale) | calcul détaillé ; la calculatrice sert seulement aux valeurs numériques et aux encadrements |
| « On voit sur la courbe que… » quand on demande de montrer | dérivée, signe, tableau de variation (la lecture graphique seulement si l'énoncé dit « graphiquement ») |
| T.V.I. sans hypothèses | citer « $f$ continue et strictement monotone sur $[a,b]$ » et $f(a)\times f(b) < 0$ |
| « Évident », « par récurrence immédiate » | initialisation, hérédité, conclusion |
| Formes trigonométrique / exponentielle, arguments ⚠️, similitudes, rotations | forme algébrique, module, conjugué, quotient $\dfrac{z_C - z_A}{z_B - z_A}$ calculé algébriquement — sauf si l'énoncé introduit l'argument |
| Inverse d'une matrice par la comatrice ⚠️ ou la calculatrice | la méthode guidée par le sujet : calculer $A \times B$, obtenir $kI_3$, en déduire $A^{-1} = \dfrac{1}{k}B$ |
| Équations différentielles, intégration par parties ⚠️, lois continues | méthode du chapitre au programme (primitives usuelles, $u'u^n$, $\dfrac{u'}{u}$, $u'e^u$) |
| Statistiques : valeurs sans formule | formule (point moyen, $\mathrm{cov}$, $r$, $a = \dfrac{\mathrm{cov}(x,y)}{V(x)}$) puis valeur ; valeurs directes à la calculatrice seulement si l'énoncé dit « à l'aide de la calculatrice » |
| Arithmétique : « on teste tous les cas » sans organisation | tableau des restes modulo $n$, Bézout / Gauss **nommés**, $a \equiv b\,[n]$ |
