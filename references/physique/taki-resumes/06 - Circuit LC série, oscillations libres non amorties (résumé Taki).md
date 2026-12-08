# Circuit LC série : oscillations libres non amorties — résumé Taki
> Source : 06 - Circuit LC série, oscillations libres non amorties - Les oscillations électriques libres non amorties.pdf (Taki Academy)

*Document imprimé de 5 pages (« Magazines — Physique — 4ème année scientifique »). La page 1 est la page de garde, la page 5 la couverture arrière. L'autre résumé de ce chapitre sur Taki (« Les Oscillations Electriques Libres ») est le même fichier que celui du chapitre 5 : sa partie « II – RLC libres non amorties » est transcrite dans « 05 - Circuit RLC série, oscillations libres amorties (résumé Taki).md ».*

## Production des oscillations libres non amorties

- ✓ On considère un circuit **LC** constitué d'un condensateur de capacité $C$, portant initialement une charge $q_0$, et d'une bobine purement inductive d'inductance $L$ (la résistance interne de la bobine étant négligeable).
- ✓ Dans ce circuit idéal, l'énergie s'échange périodiquement entre le condensateur et la bobine sans dissipation, donnant naissance à des oscillations électriques libres non amorties.

*Figure 1 : Le circuit LC — un condensateur $C$ et une bobine $L$ reliés en boucle.*

## Équation différentielle

*Schéma : condensateur $C$ (tension $u_C$) et bobine $L$ (tension $u_L$) en boucle.*

D'après la loi des mailles :
$$U_C + U_L = 0 \Rightarrow \dfrac{q}{C} + L\,\dfrac{di}{dt} = 0 \quad \text{or} \quad i = \dfrac{dq}{dt} \Rightarrow \dfrac{di}{dt} = \dfrac{d^2q}{dt^2}$$

Il vient alors que : $\dfrac{d^2q}{dt^2} + \dfrac{q}{LC} = 0$

$$\boxed{\dfrac{d^2q}{dt^2} + \dfrac{q}{LC} = 0}$$

C'est l'équation différentielle régissant l'évolution de la charge $q(t)$ du condensateur.

## Expressions des grandeurs oscillantes

### ① Expression de $q(t)$ :

L'équation différentielle admet comme solution :
$$\boxed{q(t) = Q_{max}\,\sin\left(\omega_0 t + \varphi_q\right)}$$

- ✓ $Q_{max}$ : amplitude maximale de la charge $q(t)$ (en C).
- ✓ $\omega_0 = \dfrac{2\pi}{T_0}$ : pulsation propre de l'oscillateur (en $\text{rad}\cdot\text{s}^{-1}$).
- ✓ $\varphi_q$ : phase initiale de la charge $q(t)$ à $t = 0$ (en rad)
- ✓ $\omega_0 t + \varphi_q$ : phase instantanée de la charge $q(t)$ (en rad)

En remplaçant l'expression de la charge $q(t)$ dans l'équation différentielle :
$$-Q_{max}\,\omega_0^2\,\sin\left(\omega_0 t + \varphi_q\right) + \dfrac{Q_{max}}{LC}\,\sin\left(\omega_0 t + \varphi_q\right) = 0$$
il vient : $-\omega_0^2 + \dfrac{1}{LC} = 0 \Rightarrow \omega_0 = \dfrac{1}{\sqrt{LC}}$.

- ✓ La charge $q(t)$ oscille périodiquement au cours du temps.
- ✓ Sa pulsation propre $\omega_0 = \dfrac{1}{\sqrt{LC}}$
- ✓ Sa période propre $T_0 = 2\pi\sqrt{LC}$
- ✓ Sa fréquence propre $N_0 = \dfrac{1}{2\pi\sqrt{LC}}$

### ② Expression de $U_C(t)$ et $U_L(t)$ :

$$\boxed{U_C(t) = \dfrac{q(t)}{C} = \dfrac{Q_{max}}{C}\,\sin\left(\omega_0 t + \varphi_q\right)}$$
$$\boxed{U_L(t) = L\,\dfrac{d^2q}{dt^2} = L\,\omega_0^2\,Q_{max}\,\sin\left(\omega_0 t + \varphi_q + \pi\right)}$$

Avec
$$\begin{cases} U_{C\,max} = \dfrac{Q_{max}}{C} \\ U_{L\,max} = L\,\omega_0^2\,Q_{max} \end{cases}$$

*Graphique : $U_C$ (violet) et $U_L$ (rouge) en fonction de $t$ : deux sinusoïdes de même amplitude $U_{C\,max}$, en opposition de phase ; $T_0$ mesurée entre deux minimums de $U_C$.*

> **Remarques**
> - $U_{L\,max} = U_{C\,max}$
> - Les deux tensions sont en opposition de phase (déphasage de $\pi$).

### ③ Expression de $i(t)$ :

$$i(t) = \dfrac{dq}{dt} = \omega_0\,Q_{max}\,\cos\left(\omega_0 t + \varphi_q\right) = \omega_0\,Q_{max}\,\sin\left(\omega_0 t + \varphi_q + \dfrac{\pi}{2}\right)$$

On pose : $i_{max} = \omega_0\,Q_{max}$ et $\varphi_i = \varphi_q + \dfrac{\pi}{2}$.

L'expression de l'intensité du courant peut alors s'écrire sous la forme :
$$i(t) = i_{max}\,\sin\left(\omega_0 t + \varphi_i\right).$$

- $i_{max}$ : amplitude maximale de l'intensité $i(t)$ (en A).
- $\varphi_i$ : phase initiale de l'intensité à $t = 0$ (en rad).

La charge $q(t)$ du condensateur et l'intensité $i(t)$ du courant sont des grandeurs sinusoïdales de même fréquence propre $N_0$. Les paramètres $Q_{max}$, $I_{max}$, $\varphi_q$ et $\varphi_i$ sont déterminés à partir de l'état initial du circuit.

À $t = 0$ :
- $q(0) = Q_{max}\,\sin\left(\varphi_q\right) = q_0$
- $i(0) = \omega_0\,Q_{max}\,\cos\left(\varphi_q\right) = i_0$

$$Q_{max} = \sqrt{q_0^2 + \left(\dfrac{i_0}{\omega_0}\right)^2} \;;\; i_{max} = \sqrt{i_0^2 + \omega_0^2\,q_0^2}$$
$$\varphi_q = \arctan\left(\dfrac{\omega_0\,q_0}{i_0}\right) \;;\; \varphi_i = \varphi_q + \dfrac{\pi}{2}$$

*Graphique : $q(t)$ (violet, amplitude $Q_{max}$, maximal à $t = 0$) et $i(t)$ (rouge, amplitude $I_{max}$, nul à $t = 0$ puis négatif) en fonction de $t$ ; $T_0$ indiquée entre deux minimums de $q$.*

La relation $\varphi_i = \varphi_q + \dfrac{\pi}{2}$ indique que l'intensité du courant $i(t)$ et la charge du condensateur $q(t)$ sont en quadrature de phase, l'intensité étant en avance de phase de $\dfrac{\pi}{2}$ sur la charge.

D'après le graphe, on observe que lorsque :
$$q(t) = \pm Q_{max} \Rightarrow i(t) = 0$$

Cela signifie que, aux instants où le condensateur est entièrement chargé, le courant est nul. À ce moment précis, l'énergie du circuit est totalement stockée dans le condensateur sous forme d'énergie électrique $E_e$, tandis que la bobine ne contient aucune énergie magnétique, donc $E_m = 0$.

## Conservation de l'énergie de l'oscillateur

- **L'énergie électrique stockée dans le condensateur :**
$$E_e(t) = \dfrac{q^2(t)}{2C} = \dfrac{Q_{max}^2}{2C}\,\sin^2\left(\omega_0 t + \varphi_q\right) = \dfrac{Q_{max}^2}{4C}\left[1 - \cos\left(2\omega_0 t + 2\varphi_q\right)\right]$$

- **L'énergie magnétique stockée dans la bobine :**
$$E_m(t) = \dfrac{1}{2}\,L\,i^2(t) = \dfrac{1}{2}\,L\,\omega_0^2\,Q_{max}^2\,\cos^2\left(\omega_0 t + \varphi_q\right) = \dfrac{Q_{max}^2}{4C}\left[1 + \cos\left(2\omega_0 t + 2\varphi_q\right)\right]$$

*Graphique : $E_m$ (rouge) et $E_e$ (violet) en fonction de $t$ oscillent en opposition entre 0 et $\dfrac{Q_{max}^2}{2C}$, en se croisant à $\dfrac{Q_{max}^2}{4C}$ ; la droite horizontale en pointillés $E = E_e + E_m$ est à $\dfrac{Q_{max}^2}{2C}$.*

L'énergie électrique $E_e$ emmagasinée dans le condensateur et l'énergie magnétique $E_m$ stockée dans la bobine varient périodiquement au cours du temps. Ces énergies sont des fonctions sinusoïdales de pulsation $2\omega_0$ et de période $T = \dfrac{T_0}{2}$.

- **L'énergie électromagnétique** est la somme de l'énergie électrique $E_e$ et de l'énergie magnétique $E_m$ :
$$\boxed{E = E_e + E_m = \dfrac{1}{2}\,L\,i_{max}^2 = \dfrac{1}{2}\,\dfrac{Q_{max}^2}{C} = \dfrac{1}{2}\,C\,U_{C\,max}^2}$$

Dans un circuit **LC**, l'énergie électromagnétique totale $E$ de l'oscillateur demeure constante au cours du temps.

$$E = E_e + E_m \Rightarrow \dfrac{dE}{dt} = \dfrac{dE_e}{dt} + \dfrac{dE_m}{dt} = \dfrac{1}{2C}\,\dfrac{d\,q^2}{dt} + \dfrac{1}{2}\,L\,\dfrac{d\,i^2}{dt}$$
$$\Rightarrow \dfrac{dE}{dt} = \dfrac{q}{C}\,\dfrac{dq}{dt} + L\,i\,\dfrac{di}{dt} = i\left(\dfrac{q}{LC} + \dfrac{d^2q}{dt^2}\right) = 0$$
(coquille ? en factorisant par $i$ on obtient $i\left(\dfrac{q}{C} + L\,\dfrac{d^2q}{dt^2}\right)$, qui est aussi nul)

Car, d'après la loi des mailles : $\dfrac{q}{LC} + \dfrac{d^2q}{dt^2} = 0$

> ◆ **Les oscillations libres non amorties résultent des transformations mutuelles et intégrales des énergies électrostatique et magnétique : l'énergie totale du système est transférée continuellement de manière intégrale du condensateur à la bobine et inversement.**
