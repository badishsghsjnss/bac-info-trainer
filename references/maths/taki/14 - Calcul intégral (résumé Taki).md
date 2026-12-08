# Calcul intégral — résumé Taki
> Source : 14 - Calcul intégral - Résumé du cours Intégrales.pdf (Taki Academy)

*Page de garde : « Magazines — Mathématiques — Bac Info — Résumé du cours : Intégrales — TakiAcademy ». La page 4 est la couverture arrière (liste des locaux), sans contenu de cours.*

## Définition et propriétés

### Définition

Soit $f$ une fonction continue sur un intervalle $I$, $a$ et $b$ deux réels de $I$ et $F$ une primitive de $f$ sur $I$.
On appelle intégrale de $f$ entre $a$ et $b$ le réel, noté $\displaystyle\int_a^b f(x)\,\mathrm{d}x$, défini par $\displaystyle\int_a^b f(x)\,\mathrm{d}x = F(b) - F(a)$.

On note $\displaystyle\int_a^b f(x)\,\mathrm{d}x = \left[F(x)\right]_a^b = F(b) - F(a)$.

### Propriétés

Soit $f$ une fonction continue sur un intervalle $I$, $a$, $b$ et $c$ des réels de $I$. Alors

$$\int_a^a f(x)\,\mathrm{d}x = 0 \;;\; \int_a^b f(x)\,\mathrm{d}x = -\int_b^a f(x)\,\mathrm{d}x \;;\; \int_a^c f(x)\,\mathrm{d}x + \int_c^b f(x)\,\mathrm{d}x = \int_a^b f(x)\,\mathrm{d}x.$$

### Théorème

Soit $f$ et $g$ deux fonctions continues sur un intervalle $I$, $a$ et $b$ deux réels de $I$. Pour tous réels $\alpha$ et $\beta$,

$$\int_a^b \left(\alpha f(x) + \beta g(x)\right)\mathrm{d}x = \alpha \int_a^b f(x)\,\mathrm{d}x + \beta \int_a^b g(x)\,\mathrm{d}x.$$

### Théorème

Soit $a$ et $b$ deux réels tels que $a < b$ et $f$ une fonction continue sur l'intervalle $[a, b]$. Si $f$ est positive sur $[a, b]$, alors $\displaystyle\int_a^b f(x)\,\mathrm{d}x \geq 0$.

### Théorème

Soit $a$ et $b$ deux réels tels que $a < b$ et $f$ une fonction continue sur l'intervalle $[a, b]$. Si $\forall x \in [a, b], f(x) \leq 0$, alors $\displaystyle\int_a^b f(x)\,\mathrm{d}x \leq 0$.

### Corollaire

Soit $a$ et $b$ deux réels tels que $a < b$ et $f$, $g$ et $h$ trois fonctions continues sur l'intervalle $[a, b]$. Si $\forall x \in [a, b], g(x) \leq f(x) \leq h(x)$, alors

$$\int_a^b g(x)\,\mathrm{d}x \leq \int_a^b f(x)\,\mathrm{d}x \leq \int_a^b h(x)\,\mathrm{d}x.$$

## Intégration par parties

### Théorème

Soit $u$ et $v$ deux fonctions dérivables sur $[a, b]$ et telles que leurs dérivées $u'$ et $v'$ sont continues sur $[a, b]$. Alors :

$$\int_a^b u(t)v'(t)\,\mathrm{d}t = \left[u(t)v(t)\right]_a^b - \int_a^b u'(t)v(t)\,\mathrm{d}t$$

## Calculs d'aires

### Théorème

Le plan est muni d'un repère orthogonal. Soit $f$ une fonction continue et positive sur $[a, b]$. L'aire (en u.a) de la partie du plan limitée par l'axe des abscisses, la courbe de $f$, les droites d'équations $x = a$ et $x = b$ est le réel $\displaystyle\int_a^b f(x)\,\mathrm{d}x$.

*Figure : repère $(O, \vec{i}, \vec{j})$, courbe $C_f$ au-dessus de l'axe des abscisses ; la zone entre $C_f$, l'axe des abscisses et les droites verticales en pointillés $x = a$ et $x = b$ est hachurée.*

### Théorème

Le plan est muni d'un repère orthogonal. Soit $f$ une fonction continue sur $[a, b]$. L'aire (en u.a) de la partie du plan limitée par l'axe des abscisses, la courbe de $f$, les droites d'équations $x = a$ et $x = b$ est le réel $\displaystyle\int_a^b |f(x)|\,\mathrm{d}x$.

*Figure : courbe $\mathcal{C}_f$ (bleu foncé) sous l'axe des abscisses entre $a$ et $b$, et sa symétrique $\mathcal{C}_{(-f)}$ (violet) au-dessus ; les deux zones (entre chaque courbe et l'axe, de $x = a$ à $x = b$) sont colorées et ont la même aire.*

### Théorème

Le plan est muni d'un repère orthogonal. Soit $f$ et $g$ deux fonctions continues sur $[a, b]$. L'aire (en u.a) de la partie du plan limitée par la courbe de $f$, la courbe de $g$ et les droites d'équations $x = a$ et $x = b$ est le réel $\displaystyle\int_a^b |f(x) - g(x)|\,\mathrm{d}x$.

*Figure : repère gradué ($x$ de $-2$ à $2$, $y$ de $-1$ à $5$) ; parabole rouge $\mathcal{C}_f$ (minimum en 0) et parabole bleue $\mathcal{C}_g$ tournée vers le bas (maximum vers 5 près de $x = 1$) ; elles se coupent vers $x \approx -1$ et $x \approx 2$ ; la région comprise entre les deux courbes est colorée.*

## Valeur moyenne et inégalité de la moyenne

### Définition

Soit $f$ une fonction continue sur $[a, b]$ $(a < b)$. On appelle valeur moyenne de $f$ sur $[a, b]$ le réel, noté $\bar{f}$, défini par

$$\bar{f} = \dfrac{1}{b - a} \int_a^b f(x)\,\mathrm{d}x.$$

### Interprétation géométrique de la valeur moyenne

Le plan est muni d'un repère orthogonal. Soit $f$ une fonction continue et positive sur $[a, b]$. L'aire (en u.a) de la partie du plan limitée par la courbe de $f$, les droites d'équations $x = a$, $x = b$ et $y = 0$ est égale à celle du rectangle de côtés $(b - a)$ et $\bar{f}$.

*Figure : courbe $C_f$ (rose) au-dessus de l'axe ; la zone sous $C_f$ entre $a$ et $b$ est hachurée ; un rectangle de base $[a, b]$ et de hauteur $\bar{f}$ (droite horizontale en pointillés $y = \bar{f}$) a la même aire.*

### Théorème (Inégalité de la moyenne)

Soit $f$ une fonction continue sur $[a, b]$ $(a < b)$. Soit $m$ et $M$ deux réels. Si pour tout $x$ de $[a, b]$, $m \leq f(x) \leq M$, alors $m \leq \bar{f} \leq M$.

### Corollaire

Soit $f$ une fonction continue sur $[a, b]$ $(a < b)$. Il existe $c \in [a, b]$ tel que $\bar{f} = f(c)$.
