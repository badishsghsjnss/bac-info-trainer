# Fonctions logarithmes — résumé Taki
> Source : 09 - Fonctions logarithmes - Résumé du cours Fonction logarithme.pdf (Taki Academy)

*Page de garde : « Magazines — Mathématiques — Bac Info — Résumé du cours : Fonctions logarithmes — TakiAcademy ». La page 3 est la couverture arrière (liste des locaux Taki Academy), sans contenu de cours.*

## Définition et conséquence

- On appelle fonction logarithme népérien, et on note $\ln$, la primitive de la fonction $x \mapsto \dfrac{1}{x}$ sur l'intervalle $]0, +\infty[$, qui s'annule en 1.
- La fonction $\ln$ est définie et dérivable sur $\mathbb{R}_+^*$ et
$$\forall x > 0, \quad (\ln)'(x) = \dfrac{1}{x}$$
- $\ln 1 = 0$ ♦ $\ln e = 1$ $\quad (e \approx 2{,}72)$
- Soit $a$ et $b$ deux réels strictement positifs.
  - ♦ $\ln a < 0 \iff 0 < a < 1$
  - ♦ $\ln a = 0 \iff a = 1$
  - ♦ $\ln a > 0 \iff a > 1$
  - ♦ $\ln a = \ln b \iff a = b$
  - ♦ $\ln a > \ln b \iff a > b$

*Graphique (à droite de l'encadré) : repère orthonormé, $x$ de $-3$ à $4$, $y$ de $-3$ à $4$, sur quadrillage. Courbe rose $y = e^x$ (passe par $(0, 1)$, tend vers 0 en $-\infty$) ; droite en pointillés $y = x$ ; courbe bleue $y = \ln$ (passe par $(1, 0)$, asymptote verticale $x = 0$ avec $\ln x \to -\infty$, croissante). Le point $(e, 1)$ est marqué sur la courbe de $\ln$ avec des pointillés vers les axes ; les deux courbes sont symétriques par rapport à $y = x$.*

## Propriétés algébriques

Soit $a$ et $b$ deux réels strictement positifs.

- $\ln(a \cdot b) = \ln a + \ln b$
- $\ln\left(\dfrac{a}{b}\right) = \ln a - \ln b$
- $\ln\left(\dfrac{1}{b}\right) = -\ln b$
- $\ln(a^n) = n \cdot \ln a \quad ; n \in \mathbb{N}^\star$
- $\ln(\sqrt{a}) = \dfrac{1}{2} \ln a$

## Limites usuelles

| | | |
|---|---|---|
| $\displaystyle\lim_{x \to +\infty} \ln x = +\infty$ | $\displaystyle\lim_{x \to +\infty} \dfrac{\ln x}{\sqrt{x}} = 0$ | $\displaystyle\lim_{x \to 0^+} \sqrt{x} \ln x = 0$ |
| $\displaystyle\lim_{x \to +\infty} \dfrac{\ln x}{x} = 0$ | $\displaystyle\lim_{x \to 0^+} \ln x = -\infty$ | $\displaystyle\lim_{x \to 1} \dfrac{\ln x}{x - 1} = 1$ |
| $\displaystyle\lim_{x \to +\infty} \dfrac{\ln x}{x^n} = 0 \quad ; (n \in \mathbb{N}^*)$ | $\displaystyle\lim_{x \to 0^+} x \ln x = 0$ | $\displaystyle\lim_{x \to 0} \dfrac{\ln(x + 1)}{x} = 1$ |
| | $\displaystyle\lim_{x \to 0^+} x^n \ln x = 0$ | |

## Fonction : $x \mapsto \ln(u(x))$

- Soit $u$ une fonction dérivable sur un intervalle $I$ et telle que $u(x) > 0 \quad \forall x \in I$, alors la fonction $f : x \mapsto \ln(u(x))$ est dérivable sur $I$ et
$$f'(x) = \dfrac{u'(x)}{u(x)} \quad \forall x \in I.$$
- Soit $u$ une fonction dérivable sur un intervalle $I$ et telle que $u(x) \neq 0 \quad \forall x \in I$, alors la fonction $f : x \mapsto \dfrac{u'(x)}{u(x)}$ admet pour primitive sur $I$ la fonction $f : x \mapsto \ln|u(x)| + k$ (coquille ? la primitive est notée $f$ comme la fonction) ; $(k \in \mathbb{R})$.
