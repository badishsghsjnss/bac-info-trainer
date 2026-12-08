# Statistiques — résumé Taki
> Source : 11 - Statistiques - Résumé du cours statistiques.pdf (Taki Academy)

*2 pages (numérotées 24 et 25 dans le document d'origine), titre « Statistiques ».*

## Définition : Distributions marginales

Soit $(X, Y)$ une série statistique double sur un échantillon de taille $n$ et soit $(x_i, y_i)_{1 \leq i \leq n}$ les valeurs numériques prises respectivement par les variables $X$ et $Y$.

- ✓ La distribution marginale de la variable $X$ est la distribution des valeurs $(x_i)_{1 \leq i \leq n}$ prises par la variable $X$.
- ✓ La distribution marginale de la variable $Y$ est la distribution des valeurs $(y_i)_{1 \leq i \leq n}$ prises par la variable $Y$.

## Définition

Soit $X$ une série statistique sur un échantillon de taille $n$.
Si $\overline{X}$, $V(X)$ et $\sigma_X$ désignent respectivement la moyenne, la variance et l'écart type de la série, alors :

$$\overline{X} = \dfrac{1}{n} \sum_{i=1}^{n} n_i x_i, \qquad V(X) = \dfrac{1}{n} \sum_{i=1}^{n} n_i \left(x_i - \overline{X}\right)^2, \qquad \sigma_X = \sqrt{V(X)}$$

où les valeurs $x_1, x_2, \ldots, x_n$ désignent les valeurs distinctes prises par la variable $X$ si elle est discrète, ou les centres des classes si la variable $X$ est continue. L'entier $n_i$ désigne l'effectif de la valeur $x_i$.

## Définition

Soit $(X, Y)$ une série statistique double sur un échantillon de taille $n$.
On appelle covariance de $(X, Y)$ le réel, noté $\operatorname{cov}(X, Y)$, défini par :

$$\operatorname{cov}(X, Y) = \dfrac{1}{n} \sum_{i=1}^{n} x_i y_i - \overline{X}\,\overline{Y}$$

où $(x_i, y_i)$ est la valeur observée pour l'individu $i$ si $X$ et $Y$ sont discrets, ou le centre de la classe s'il l'une des variables est continue.

## Définition

Soit $(X, Y)$ une série statistique double de taille $n$.
Soit $n_{ij}$ le nombre de fois qu'apparaît le couple $(x_i, y_j)$, alors :

$$\operatorname{cov}(X, Y) = \dfrac{1}{n} \sum_{j=1}^{q} \sum_{i=1}^{p} n_{ij}\, x_i y_j - \overline{X}\,\overline{Y}$$

## Définition : Nuage de points

Soit $(X, Y)$ une série statistique double de valeurs $(x_i, y_i)_{1 \leq i \leq n}$.
L'ensemble des points $M_i$ de coordonnées $(x_i, y_i)$ dans un repère orthogonal est appelé nuage de points représentant la série statistique.
Le point moyen du nuage est le point dont les coordonnées sont les moyennes $\overline{x}$ et $\overline{Y}$.

## Principe de la méthode de Mayer

Soit un nuage de points représentant une série statistique double $(X, Y)$ et $G$ son point moyen.
On scinde le nuage de points $(X, Y)$ en deux parties contenant à peu près le même nombre de points.
On considère alors les points moyens $G_1$ et $G_2$ des deux nuages obtenus.
La droite $(G_1 G_2)$ définit un ajustement affine du nuage de points représentant la série statistique double $(X, Y)$.
La droite $(G_1 G_2)$ est appelée droite de Mayer et passe par le point moyen $G$ du nuage global.

## Théorème

Soit $(X, Y)$ une série statistique double sur un échantillon de taille $n$ et telle que $\sigma_X \neq 0$.
Soit $(x_i, y_i)_{1 \leq i \leq n}$ les valeurs observées de la série. Alors la somme $\displaystyle\sum_{i=1}^{n} \left(a x_i + b - y_i\right)^2$ est minimale pour le couple $(a_0, b_0)$ tel que :

$$a_0 = \dfrac{\operatorname{cov}(X, Y)}{\sigma_X^2} \quad \text{et} \quad b_0 = \overline{Y} - \dfrac{\operatorname{cov}(X, Y)}{\sigma_X^2}\,\overline{X}.$$

## Définition

Soit $(X, Y)$ une série statistique double. On appelle **coefficient de corrélation** linéaire le réel noté $r_{XY}$ défini par

$$r_{XY} = \dfrac{\operatorname{cov}(X, Y)}{\sigma_X \sigma_Y}$$

## Propriétés

Soit $(X, Y)$ une série statistique double. Alors $-1 \leq r_{XY} \leq 1$.
Le coefficient de corrélation linéaire est invariant par le changement d'unité ou d'origine.

## Interprétation du coefficient de corrélation linéaire

Les statisticiens conviennent que lorsque $|r_{XY}| > 0{,}75$, l'ajustement affine est justifié et les prédictions faites au moyen de cet ajustement sont raisonnables.

*(Dans le PDF, la valeur imprimée est raturée à la main et remplacée par « 0,75 » écrit à la main ; la valeur d'origine est [illisible].)*

## Théorème et Définition

Lors d'un ajustement affine de $Y$ en $X$ par **la méthode des moindres carrés**,
la droite $\mathscr{D}$ obtenue passe par le point moyen du nuage et a pour équation :

$$\mathscr{D} : y = ax + b \quad \text{où} \quad a = \dfrac{\operatorname{cov}(X, Y)}{V(X)} \quad \text{et} \quad b = \overline{Y} - a\overline{X}$$

Cette droite s'appelle **la droite de régression de $Y$ en $X$**.

La droite $\mathscr{D}'$ **de régression de $X$ en $Y$**, obtenue par la méthode des moindres carrés lors d'un ajustement affine, passe par le point moyen du nuage et a pour équation :

$$\mathscr{D}' : y = a'y + b' \quad \text{où} \quad a' = \dfrac{\operatorname{cov}(X, Y)}{V(Y)} \quad \text{et} \quad b' = \overline{X} - a\overline{Y}$$

(coquille ? l'équation de $\mathscr{D}'$ devrait être $x = a'y + b'$, et $b' = \overline{X} - a'\overline{Y}$)

Cette droite s'appelle la droite de régression de $X$ en $Y$.

## Remarque

On suppose ici que les points du nuage ne sont pas tous alignés sur une même droite verticale, ni sur une droite horizontale. On a donc $\sigma(X) \neq 0$ et $\sigma(Y) \neq 0$.

- ✓ Les deux droites de régression $\mathscr{D}$ et $\mathscr{D}'$ passent par le point moyen $G(\overline{X}, \overline{Y})$.
- ✓ Les deux coefficients $a$ et $a'$ sont de même signe.
- ✓ Le coefficient de corrélation linéaire $r$ vérifie $r^2 = aa'$.

## Corollaire

Les droites des moindres carrés de $Y$ en $X$ et de $X$ en $Y$ passent par le point moyen $G$ du nuage associé à la série $(X, Y)$.
