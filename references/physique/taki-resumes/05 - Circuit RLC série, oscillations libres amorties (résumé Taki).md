# Circuit RLC série : oscillations libres amorties — résumé Taki
> Source : 05 - Circuit RLC série, oscillations libres amorties - Les Oscillations Electriques Libres.pdf (Taki Academy)
> Source : 05 - Circuit RLC série, oscillations libres amorties - Les oscillations électriques libres amorties.pdf (Taki Academy)

*Ce chapitre a deux résumés sur Taki. La partie 1 transcrit « Les Oscillations Electriques Libres » (page de garde : « Physique — Classe : 4ème Informatique — Chapitre : Les Oscillations Electriques libres », fiche manuscrite qui couvre les oscillations amorties et non amorties ; Taki met le même fichier dans le chapitre 6). La partie 2 transcrit « Les oscillations électriques libres amorties ».*

# Partie 1 — Les Oscillations Électriques Libres

## Plan du chapitre

*Arbre : RLC → **libres** (sans générateur) et **forcées** (avec générateur) ; libres → **amorties** ($R_T \neq 0$) et **non amorties** ($R_T = 0$).*

## I – RLC libres amorties

**Schéma :** *générateur $E$, commutateur K à deux positions 1 et 2 ; résistor $R$ et condensateur $C$ en série dans la branche centrale ; bobine $(L, r = 0)$ dans la branche de droite.*

\* On met le commutateur K sur la position 1 pour charger le condensateur, puis on le décharge dans un circuit LC en basculant K sur la position 2.

**Qst 1 : Déterminer l'équation différentielle en fonction de ($u_C$, $q$, $i$)**

**En fonction de $q$ :**
Loi des mailles :
$$u_R + u_C + u_L = 0$$
$$Ri + \dfrac{q}{C} + L\,\dfrac{di}{dt} + ri = 0$$
$$(R + r)\,i + \dfrac{q}{C} + L\,\dfrac{dq}{dt} = 0$$
(coquille ? on attend $L\,\dfrac{di}{dt}$ à cette ligne)
$$i = \dfrac{dq}{dt}$$
$$(R + r)\,\dfrac{dq}{dt} + \dfrac{q}{C} + L\,\dfrac{d^2q}{dt^2} = 0$$
$$\boxed{\dfrac{d^2q}{dt^2} + \dfrac{(R + r)}{L}\,\dfrac{dq}{dt} + \dfrac{q}{LC} = 0}$$

**En fonction de $u_C$ :**
$$u_C + u_L + u_R = 0 \Rightarrow u_C + L\,\dfrac{di}{dt} + ri + Ri = 0$$
or $i = C\,\dfrac{du_C}{dt}$
$$u_C + LC\,\dfrac{d^2u_C}{dt^2} + (R + r)\,C\,\dfrac{du_C}{dt} = 0$$
$$\boxed{\dfrac{d^2u_C}{dt^2} + \dfrac{(R + r)}{L}\,\dfrac{du_C}{dt} + \dfrac{1}{LC}\,u_C = 0}$$

**En fonction de $i$ :**
$$u_C + u_R + u_L = 0 \Rightarrow \dfrac{q}{C} + Ri + L\,\dfrac{di}{dt} + ri = 0$$
On dérive ($\dfrac{d}{dt}$) :
$$\dfrac{1}{C}\,\underbrace{\dfrac{dq}{dt}}_{i} + (R + r)\,\dfrac{di}{dt} + L\,\dfrac{d^2 i}{dt^2} = 0$$
$$\boxed{\dfrac{d^2 i}{dt^2} + \dfrac{(R + r)}{L}\,\dfrac{di}{dt} + \dfrac{1}{LC}\,i = 0}$$

**Qst 2 : Tracer l'allure de $u_C(t)$**

*Graphique : $u_C$ en fonction de $t$ : oscillations dont l'amplitude diminue au cours du temps ; la durée entre deux maximums successifs est notée $T$ = pseudo-période.*

**Qst 3 : Déterminer la nature de ce régime en le justifiant :**

L'amplitude maximale de la courbe de $u_C$ diminue au cours du temps ; le régime est alors appelé **régime pseudopériodique** de pseudopériode $T$.
Les oscillations sont dites **amorties**.

\* Dans ce circuit on a un échange mutuel d'énergie entre le condensateur et la bobine.

*Graphique : $u_C$ en fonction de $t$ (oscillations amorties) ; les phases où $|u_C|$ diminue sont marquées « décharge », les phases où $|u_C|$ augmente sont marquées « charge ».*

- lorsque $u_C$ tend vers 0 ⇒ c'est la décharge
- lorsque $u_C$ s'éloigne de 0 ⇒ c'est la charge.

**Qst 4 : Comparer les résistances $R_1$, $R_2$, $R_3$ et $R_4$ et nommer le régime à chaque fois :**

*Quatre graphiques $u$ (V) en fonction de $t$ (ms), de 0 à 100 ms, $u$ de −6 à 6 V, $u(0) = 6$ V :*
- *$R_2$ : nombreuses oscillations amorties (minimum vers −4 V à 15 ms, max 2,5 V vers 30 ms…) — **Régime pseudopériodique** ;*
- *$R_3 > R_2$ : moins d'oscillations (minimum vers −2 V à 15 ms, petite oscillation vers 30 ms) — **Régime pseudopériodique** ;*
- *$R_4 > R_3$ : une seule faible oscillation (minimum vers −1 V à 25 ms) — **Régime pseudopériodique** ;*
- *$R_5 > R_4$ : $u$ décroît de 6 V vers 0 sans osciller (≈ 0 dès 30 ms) — **Régime apériodique**.*

Lorsqu'on augmente la résistance, le nombre des oscillations diminue.

$$R_4 > R_3 > R_2 > R_1$$

*(Les étiquettes des graphiques ($R_2$, $R_3 > R_2$, $R_4 > R_3$, $R_5 > R_4$) ne correspondent pas à la question ($R_1$ à $R_4$) ni à la conclusion — coquille ?)*

**Qst 5 : Déterminer l'expression et la nature de l'énergie totale du circuit :**

$$E_{em} = E_C + E_L = E_e + E_m$$
- $E_e$ : énergie électrique dans le condensateur
- $E_m$ : énergie magnétique dans la bobine

$$\Rightarrow E_{em} = \dfrac{1}{2}\,C\,u_C^2 + \dfrac{1}{2}\,L\,i^2$$

⇒ L'énergie totale est une énergie **électromagnétique**.

**Qst 6 : Montrer que cette énergie diminue au cours du temps**

\* Si $\dfrac{dE}{dt} < 0$ alors $E$ diminue.

$$\dfrac{dE}{dt} = \dfrac{d}{dt}\,\dfrac{1}{2}\,C\,u_C^2 + \dfrac{d}{dt}\,\dfrac{1}{2}\,L\,i^2 = \dfrac{1}{2}\,C\,\dfrac{d}{dt}u_C^2 + \dfrac{1}{2}\,L\,\dfrac{d\,i^2}{dt}$$

> $$\dfrac{d\,f^n}{dt} = n\,f^{n-1}\,\dfrac{df}{dt} \qquad \dfrac{d\,f^2}{dt} = 2\,f\,\dfrac{df}{dt}$$

$$= \dfrac{1}{2}\,C\,2\,u_C\,\dfrac{du_C}{dt} + \dfrac{1}{2}\,L\,2\,i\,\dfrac{di}{dt}$$
*(le groupe $C\,\dfrac{du_C}{dt}$ est entouré : il vaut $i$)*
$$= i\,u_C + L\,i\,\dfrac{di}{dt} = i\left[u_C + L\,\dfrac{di}{dt}\right]$$

or, d'après la loi des mailles :
$$u_C + L\,\dfrac{di}{dt} + Ri = 0 \Rightarrow u_C + L\,\dfrac{di}{dt} = -Ri$$

donc
$$\dfrac{dE}{dt} = i\,(-Ri) = -Ri^2 < 0$$

On dit que :
- l'énergie diminue
- l'énergie est dissipée
- le système n'est pas conservatif.

**Qst 7 : Interpréter la cause de cette diminution :**
\* L'énergie est dissipée par effet Joule sous forme de chaleur dans le résistor.

**Qst 8 : Donner l'allure de $E_C(t)$, $E_L(t)$ et $E_{em}(t)$**

*Graphique : en fonction de $t$, $E_e$ (rouge) et $E_m$ (noir) oscillent en opposition entre 0 et des maximums qui diminuent ; $E_{em}$ (vert) est une courbe décroissante qui passe par les sommets de $E_e$ et de $E_m$.*

\* À $t = 0$ ; le condensateur est complètement chargé, donc $u_C = U_{C\max}$
$$\Rightarrow E_C = E_{C\max} = \dfrac{1}{2}\,C\,U_{Cm}^2.$$

**Qst 9 : Calculer la variation, puis la perte d'énergie entre $t_1$ et $t_2$ :**

- La variation :
$$\boxed{\Delta E = E(t_2) - E(t_1) < 0}$$
Dans ce cas la perte est négative (coquille ? c'est la variation $\Delta E$ qui est négative) car l'énergie diminue.

- La variation (coquille ? il s'agit de la perte) :
$$\boxed{W = |\Delta E| = |E(t_2) - E(t_1)|}$$

> **Remarque :**
> - Si $i = 0 \Rightarrow E_L = \dfrac{1}{2}\,L\,i^2 = 0$
>   ⇒ l'énergie est dite **purement électrique** : $E = E_C = \dfrac{1}{2}\,C\,u_C^2$
> - Si $u_C = 0 \Rightarrow E_C = \dfrac{1}{2}\,C\,u_C^2 = 0$
>   ⇒ l'énergie est dite **purement magnétique** : $E = E_b = \dfrac{1}{2}\,L\,i^2$

**Qst 10 : Montrer que l'énergie est purement électrique à $t_1$ :**

*Graphique : $u_C$ en fonction de $t$ (oscillations amorties) ; $t_1$ est l'instant d'un maximum de $u_C$.*

À $t = t_1$ ; $u_C = U_{Cm1}$
$$\Rightarrow i = C\,\dfrac{du_C}{dt} = C \cdot \text{pente}_{/t_1} = 0 \Rightarrow E_L = \dfrac{1}{2}\,L\,i^2 = 0$$
donc
$$E = E_C = \dfrac{1}{2}\,C\,u_C^2$$
⇒ l'énergie à $t = t_1$ est purement électrique.

> **Remarque :**
> *Graphique : une fonction $f(t)$ en forme de bosse ; point $A$ sur la partie croissante, $C$ au sommet, $B$ sur la partie décroissante.*
> - $\dfrac{df}{dt}$ : c'est la pente de la tangente à la courbe à $t_1$ :
> - $\dfrac{df}{dt}\Big|_A > 0 \iff f$ est croissante
> - $\dfrac{df}{dt}\Big|_B < 0 \iff f$ est décroissante.
> - $\dfrac{df}{dt}\Big|_C = 0 \iff f$ est constante (max ou min)

**Qst 10 (bis) : Déterminer le sens réel du courant à $t_2$.**
*(La fiche numérote aussi cette question « Qst 10 ».)*

- Si $i > 0$ : alors $i_{\text{réel}}$ a le même sens que $i_{\text{choisi}}$
- Si $i < 0$ : alors $i_{\text{réel}}$ a le sens contraire de $i_{\text{choisi}}$

**Exemple :**
*Graphique : $u_C$ en fonction de $t$ (au-dessus de l'axe) ; $t_2$ est sur une partie croissante. Schéma : condensateur (armatures A en haut, B en bas), tension $u_{AB}$ ; $i_{\text{choisi}}$ dirigé vers A ; $i_{\text{réel}}$ dessiné sous B.*

À $t = t_2$ ; la courbe est croissante donc :
$$i = C\,\dfrac{du_C}{dt} = C \cdot \text{pente} > 0$$

**Qst 11 : Déterminer le signe de charge de chaque armature du condensateur :**

*Graphique : $u_C$ en fonction de $t$ ; $t_2$ sur une partie où $u_C > 0$. Schéma : condensateur, armature A (signes +) en haut, armature B (signes −) en bas.*

$$u_C = u_{AB} = V_A - V_B$$
($V_A$ : le potentiel en A ; $V_B$ : le potentiel en B)

- À $t = t_2$ ; $u_C > 0$
$$\Rightarrow V_A - V_B > 0 \Rightarrow V_A > V_B \Rightarrow \begin{cases} q_A > 0 \\ q_B < 0 \end{cases}$$

## II – RLC libres non amorties

**Interprétation :**
Dans ce cas on va éliminer le résistor et on va décharger le condensateur à travers une bobine idéale ; on l'appelle **circuit LC**.

*Schéma : générateur $E$, commutateur à deux positions 1 et 2, condensateur $C$ dans la branche centrale et bobine $(L, r = 0)$ dans la branche de droite.*

\* L'amplitude de la courbe de $u_C$ ne diminue plus et devient :

*Graphique : $u_C$ en fonction de $t$ : sinusoïde d'amplitude constante ; la durée d'une oscillation est notée $T_0$.*

**Qst 12 : Déterminer l'équation différentielle relative à $u_C$ :**

D'après la loi des mailles :
$$u_L + u_C = 0 \Rightarrow L\,\dfrac{di}{dt} + u_C = 0$$
or $i = C\,\dfrac{du_C}{dt}$
$$\Rightarrow LC\,\dfrac{d^2u_C}{dt^2} + u_C = 0 \Rightarrow \boxed{\dfrac{d^2u_C}{dt^2} + \dfrac{u_C}{LC} = 0}$$

avec $\omega_0^2 = \dfrac{1}{LC}$ ; $\omega_0$ : c'est la **pulsation propre**.

**Qst 13 : Déterminer l'expression de la période $T_0$, puis celle de la fréquence $N_0$ :**

- $$T_0 = \dfrac{2\pi}{\omega_0} = \dfrac{2\pi}{\dfrac{1}{\sqrt{LC}}} = 2\pi\sqrt{LC}$$
  ← c'est la **période propre**.
- $$N_0 = \dfrac{1}{T_0} = \dfrac{1}{2\pi\sqrt{LC}}$$
- $$\omega_0 = 2\pi\,N_0.$$

**Qst 14 : Déterminer l'expression de $u_C(t)$ :**

- $u_C(t)$ est une fonction sinusoïdale, donc :
$$u_C(t) = U_{Cm}\,\sin\left(\omega_0 t + \varphi_{u_C}\right)$$

- **L'amplitude maximale $U_{Cm}$** :
  *Graphique : $u_C$ sinusoïdale ; $U_{Cm}$ est la valeur à $t = 0$ (un maximum) ; $T_0$ marque une période.*
- **La pulsation propre $\omega_0$ :**
$$\omega_0 = \dfrac{2\pi}{T_0} \quad \text{ou} \quad \omega_0 = \dfrac{1}{\sqrt{LC}}$$
- **La phase initiale $\varphi_{u_C}$ :**
  À $t = 0$, $u_C(0) = U_{Cm}\,\sin\left(\varphi_{u_C}\right)$ (expression de $u_C$) $= U_{Cm}$ (lu sur la courbe)
$$\Rightarrow \sin\left(\varphi_{u_C}\right) = \dfrac{U_{Cm}}{U_{Cm}} = 1 \Rightarrow \varphi_{u_C} = \dfrac{\pi}{2} \text{ rad}$$

On rappelle que :

| $\theta$ | $0$ | $\dfrac{\pi}{6}$ | $\dfrac{\pi}{4}$ | $\dfrac{\pi}{3}$ | $\dfrac{\pi}{2}$ |
|---|---|---|---|---|---|
| $\sin\theta$ | $0$ | $\dfrac{1}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{\sqrt{3}}{2}$ | $1$ |
| $\cos\theta$ | $1$ | $\dfrac{\sqrt{3}}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{1}{2}$ | $0$ |

**Qst 15 : Montrer que $u_C(t) = U_{Cm}\,\sin\left(\omega_0 t + \varphi_{u_C}\right)$ est solution de l'équation différentielle précédente :**

$$\boxed{\dfrac{d^2u_C}{dt^2} + \dfrac{u_C}{LC} = 0}$$

- $$\dfrac{du_C(t)}{dt} = \dfrac{d}{dt}\,U_{Cm}\,\sin\left(\omega_0 t + \varphi_{u_C}\right) = U_{Cm}\,\omega_0\,\cos\left(\omega_0 t + \varphi_{u_C}\right)$$
- $$\dfrac{d}{dt}\,U_{Cm}\,\omega_0\,\cos\left(\omega_0 t + \varphi_{u_C}\right) = -U_{Cm}\,\omega_0^2\,\sin\left(\omega_0 t + \varphi_{u_C}\right)$$

donc
$$\boxed{\dfrac{d^2u_C}{dt^2} = -U_{Cm}\,\omega_0^2\,\sin\left(\omega_0 t + \varphi_{u_C}\right)}$$

On la remplace dans l'équation différentielle :
$$-U_{Cm}\,\omega_0^2\,\sin\left(\omega_0 t + \varphi_{u_C}\right) + \dfrac{U_C}{LC}\,\sin\left(\omega_0 t + \varphi_{u_C}\right) = 0$$
(coquille ? on attend $\dfrac{U_{Cm}}{LC}$)
$$U_{Cm}\,\sin\left(\omega_0 t + \varphi_{u_C}\right)\left[-\omega_0^2 + \dfrac{1}{LC}\right] = 0$$
$$u_C(t)\left[-\omega_0^2 + \dfrac{1}{LC}\right] = 0 \quad \left(u_C(t) \neq 0\right)$$
$$\Rightarrow -\omega_0^2 + \dfrac{1}{LC} = 0 \Rightarrow \omega_0^2 = \dfrac{1}{LC} \Rightarrow \omega_0 = \dfrac{1}{LC}$$
(coquille ? on attend $\omega_0 = \dfrac{1}{\sqrt{LC}}$)

donc cette solution vérifie l'équation différentielle.

**Qst 14 (bis) : Montrer que l'énergie se conserve :**
*(La fiche numérote cette question « Qst 14 » une deuxième fois.)*

\* Si $\dfrac{dE}{dt} = 0$ alors $E$ se conserve.

$$\dfrac{dE}{dt} = \dfrac{d}{dt}\,\dfrac{1}{2}\,C\,u_C^2 + \dfrac{d}{dt}\,\dfrac{1}{2}\,L\,i^2 = \dfrac{1}{2}\,C\,\dfrac{d}{dt}u_C^2 + \dfrac{1}{2}\,L\,\dfrac{d\,i^2}{dt}$$

> $$\dfrac{d\,f^n}{dt} = n\,f^{n-1}\,\dfrac{df}{dt} \qquad \dfrac{d\,f^2}{dt} = 2\,f\,\dfrac{df}{dt}$$

$$= \dfrac{1}{2}\,C\,2\,u_C\,\dfrac{du_C}{dt} + \dfrac{1}{2}\,L\,2\,i\,\dfrac{di}{dt}$$
*(le groupe $C\,\dfrac{du_C}{dt}$ est entouré : il vaut $i$)*
$$= i\,u_C + L\,i\,\dfrac{di}{dt} = i\left[u_C + L\,\dfrac{di}{dt}\right]$$

or, d'après la loi des mailles : $u_C + L\,\dfrac{di}{dt} = 0$
$$\Rightarrow \dfrac{dE}{dt} = 0$$

donc l'énergie se conserve (reste constante ; n'est pas dissipée).

**Qst 15 (bis) : Déterminer les expressions de $E_C(t)$ et $E_L(t)$ :**
*(La fiche numérote cette question « Qst 15 » une deuxième fois.)*

$$E_C = \dfrac{1}{2}\,C\,u_C^2 = \dfrac{1}{2}\,C\,U_{Cm}^2\,\sin^2\left(\omega_0 t + \varphi_{u_C}\right)$$

> $$\boxed{\sin^2 x = \dfrac{1 - \cos(2x)}{2}}$$

$$= \dfrac{1}{2}\,C\,U_{Cm}^2\left(\dfrac{1 - \cos\left(2\omega_0 t + 2\varphi_{u_C}\right)}{2}\right) = \dfrac{1}{4}\,C\,U_{Cm}^2\left(1 - \cos\left(2\omega_0 t + 2\varphi_{u_C}\right)\right)$$
$$= \dfrac{1}{4}\,C\,U_{Cm}^2\left(1 + \sin\left(2\omega_0 t + 2\varphi_{u_C} - \dfrac{\pi}{2}\right)\right)$$

- $$E_L = \dfrac{1}{2}\,L\,i^2 = \dfrac{1}{2}\,L\left(C\,\dfrac{du_C}{dt}\right)^2 = \dfrac{1}{2}\,L\left(C\,U_{Cm}\,\omega_0\,\cos\left(\omega_0 t + \varphi_{u_C}\right)\right)^2$$
$$= \dfrac{1}{2}\,L\,C^2\,U_{Cm}^2\,\omega_0^2\,\cos^2\left(\omega_0 t + \varphi_{u_C}\right)$$
*(sur la fiche, $L$, une puissance de $C$ et $\omega_0^2$ sont barrés : $L\,C\,\omega_0^2 = 1$)*

> $$\boxed{\cos^2(x) = \dfrac{1 + \cos(2x)}{2}}$$

$$= \dfrac{1}{2}\,C\,U_{Cm}^2\,\dfrac{1 + \cos\left(2\omega_0 t + 2\varphi_{u_C}\right)}{2} = \dfrac{1}{4}\,C\,U_{Cm}^2\left(1 + \sin\left(2\omega_0 t + 2\varphi_{u_C} + \dfrac{\pi}{2}\right)\right)$$

**Qst 16 : Tracer les courbes de $E_C(t)$ et $E_L(t)$ :**

*Graphique : en fonction de $t$, $E_C$ (rouge) et $E_m$ (noir) oscillent en opposition entre 0 et la même valeur maximale ; $E_{em}$ (vert) est une droite horizontale qui touche leurs maximums.*

\* $E_m(t)$ et $E_C(t)$ sont des courbes périodiques :
$$\omega_{\text{ene}} = 2\,\omega_0 \Rightarrow \dfrac{2\pi}{T_{\text{ene}}} = 2\,\dfrac{2\pi}{T_0}$$
$$\boxed{T_{\text{ene}} = \dfrac{T_0}{2}}$$

**Qst 17 : Tracer les courbes de $E_C$ et $E_L$ en fonction de $u_C$, puis en fonction de $i$ :**

*Graphique 1 (abscisse $q$, $u_C$) : $E_{em}$ est une droite horizontale ; $E_C$ (rouge) est une parabole tournée vers le haut, nulle en 0 ; $E_L$ (noir) est une parabole tournée vers le bas, maximale ($= E_{em}$) en 0.*
*Graphique 2 (abscisse $i$) : $E_{em}$ horizontale ; $E_L$ (noir) parabole tournée vers le haut, nulle en 0 ; $E_C$ (rouge) parabole tournée vers le bas, maximale en 0.*

\* $E_L$ et $E_C$ sont des branches paraboliques.

**Qst 17 (bis) : Tracer les courbes de $E_C$ et $E_L$ en fonction de $u_C^2$, puis en fonction de $i^2$**

*Graphique 1 (abscisse $q^2$, $u_C^2$) : $E_{em}$ horizontale ; $E_C$ (rouge) droite croissante partant de 0 ; $E_L$ (noir) droite décroissante partant de $E_{em}$.*
*Graphique 2 (abscisse $i^2$) : $E_{em}$ horizontale ; $E_L$ (noir) droite croissante partant de 0 ; $E_C$ (rouge) droite décroissante partant de $E_{em}$.*

*La page 29 est la couverture arrière (Magazines, adresses des locaux), sans contenu de cours.*

# Partie 2 — Les oscillations électriques libres amorties

*Page de garde : « Magazines — Physique — 4ème année scientifique — Les oscillations électriques libres amorties — TakiAcademy ». Document imprimé, 6 pages.*

## Production des oscillations libres amorties

*Schéma : générateur $E$ (bornes + et −) en série avec $R_1$ ; interrupteur K à trois positions 1, 0, 2 ; condensateur $C$ (tension $u_C$, courant $i$) ; dans la branche de droite, résistance variable $R$ (tension $u_R$) et bobine $(L, r)$ (tension $u_B$).*

- ✓ **L'interrupteur K sur la position 1**
  Le condensateur se charge : la tension à ses bornes $u_C = E$ ; $Q_0 = C \cdot E$
- ✓ **L'interrupteur K sur la position** (coquille ? le numéro manque ; d'après le schéma, c'est la position 2)
  Le condensateur se décharge dans le dipôle **RL**. Le circuit constitue un circuit **RLC** série.

Cette décharge s'appelle décharge oscillante car elle s'effectue dans une bobine avec une valeur de résistance faible ; on obtient le graphe suivant :

*Graphique : $u_C$ (V) en fonction de $t$ (ms) sur quadrillage : oscillations dont l'amplitude diminue ; $T$, mesurée entre deux minimums successifs, est la pseudo-période.*

La tension $u_C$ effectue des oscillations libres amorties.
- ❖ **Oscillations libres :** absence d'un excitateur (générateur).
- ❖ **Oscillations amorties :** diminution de l'amplitude au cours du temps.

## Influence de la variation de la résistance $R_T$

- Pour de **faibles valeurs** de la résistance $R_T = R + r$, l'amplitude des oscillations décroît progressivement : **c'est le régime pseudopériodique**.
- Pour des **valeurs élevées** de la résistance $R_T$, les oscillations disparaissent, la tension $u_C$ tend lentement vers zéro : **c'est le régime apériodique**.

*Figure « Influence de la résistance sur la décharge d'un condensateur dans un dipôle RLC » : $u_C$ (V) en fonction de $t$ (ms), même $u_C(0)$ pour les trois courbes.*
- *$R_1$ (bleu) : faible résistance (régime pseudopériodique) — plusieurs oscillations amorties ;*
- *$R_2$ (vert) : résistance intermédiaire (régime apériodique) — retour à 0 sans oscillation ;*
- *$R_3$ (rouge) : grande résistance (régime apériodique) — retour à 0 plus lent.*

> **Conclusion :** Lorsque la résistance augmente, les oscillations diminuent et peuvent disparaître.

$$R_1 < R_2 < R_3$$

## Équation différentielle

*Schéma : K en position 2 ; condensateur $C$ (tension $u_C$, courant $i$), bobine $(r, L)$ (tension $u_b$) et résistor $R$ (tension $u_R$) en série.*

D'après **la loi des mailles** (**K** est en **position 2**) :
$$u_B + u_R + u_C = 0$$
$$L\,\dfrac{di}{dt} + ri + Ri + u_C = 0$$
$$L\,\dfrac{di}{dt} + (r + R)\,i + \dfrac{q}{C} = 0 \quad \text{avec} \quad i = \dfrac{dq}{dt} \quad \text{et} \quad \dfrac{di}{dt} = \dfrac{d^2q}{dt^2}$$

Donc :
$$\boxed{\dfrac{d^2q}{dt^2} + \dfrac{(r + R)}{L}\,\dfrac{dq}{dt} + \dfrac{q}{LC} = 0} \quad \text{ou} \quad \boxed{L\,\dfrac{d^2q}{dt^2} + (r + R)\,\dfrac{dq}{dt} + \dfrac{q}{C} = 0}$$

C'est l'équation différentielle qui régit les variations de la charge $q(t)$ du condensateur en régime libre amorti.

> **Remarque :**
> On peut établir l'équation différentielle régissant les variations de la tension $u_C$ aux bornes du condensateur en remplaçant par $q = C \cdot u_C$ ⇒ $LC\,\dfrac{d^2(u_C)}{dt^2} + (r + R)\,C\,\dfrac{d(u_C)}{dt} + u_C = 0$
> $$\boxed{\dfrac{d^2u_C}{dt^2} + \left(\dfrac{R + r}{L}\right)\dfrac{du_C}{dt} + \dfrac{1}{LC}\,u_C = 0}$$

## Non conservation de l'énergie totale d'un circuit RLC série

L'énergie totale est donnée par :
$$E = E_C + E_L \qquad E = \dfrac{1}{2}\,C\,u_C^2 + \dfrac{1}{2}\,L\,i^2$$

> - $E_C$ : énergie électrique emmagasinée dans le condensateur
> - $E_L$ : énergie magnétique emmagasinée dans la bobine

Pour étudier la variation de l'énergie totale $E$, on calcule sa dérivée ; si on trouve une dérivée négative, cela veut dire que la fonction $E$ est décroissante, ce qui implique que l'énergie totale diminue au cours du temps :

$$\dfrac{dE}{dt} = \dfrac{dE}{dt}\left(\dfrac{1}{2}\,C\,u_C^2 + \dfrac{1}{2}\,L\,i^2\right) = \dfrac{1}{2}\,C\,\dfrac{d(u_C^2)}{dt} + \dfrac{1}{2}\,L\,\dfrac{d(i^2)}{dt}$$

D'où $\dfrac{d(u_C^2)}{dt} = 2\,u_C\,\dfrac{du_C}{dt}$ et $\dfrac{d(i^2)}{dt} = 2\,i\,\dfrac{di}{dt}$

> La dérivée d'une fonction carrée est donnée par :
> $$\left(f^2(t)\right)' = \dfrac{d(f^2)}{dt} = 2 \cdot f(t) \cdot f'(t)$$

donc :
$$\dfrac{dE}{dt} = \dfrac{1}{2}\,C \cdot 2 \cdot u_C\,\dfrac{du_C}{dt} + \dfrac{1}{2}\,L \cdot 2 \cdot i\,\dfrac{di}{dt}$$
$$\dfrac{dE}{dt} = u_C \cdot C\,\dfrac{du_C}{dt} + L \cdot i\,\dfrac{di}{dt}$$

Donc :
$$\dfrac{dE}{dt} = u_C \cdot i + L \cdot i\,\dfrac{di}{dt} \qquad \dfrac{dE}{dt} = i\left(u_C + L\,\dfrac{di}{dt}\right)$$

> Or, d'après la loi des mailles :
> $$u_C + L\,\dfrac{di}{dt} = -(R + r)\,i$$

Donc finalement :
$$\boxed{\dfrac{dE}{dt} = -(R + r)\,i^2}$$

*Graphique : Énergie (J) en fonction de $t$ (ms) : $E_C$ (bleu, trait plein, maximal à $t = 0$) et $E_L$ (vert, pointillés, nul à $t = 0$) oscillent en opposition ; leurs maximums diminuent au cours du temps.*

### Conclusion
- ✓ $\dfrac{dE}{dt} < 0$ donc $E$ est décroissante.
- ✓ L'énergie totale $E$ est **dissipée par effet Joule** sous forme de chaleur **dans la résistance totale** du circuit RLC.

## Calcul de l'énergie perdue pendant une durée $\Delta t = t_2 - t_1$ :

Prenons deux dates $t_1$ et $t_2$ où $u_C$ est maximale.
$u_C$ est maximale : $\dfrac{du_C}{dt} = 0$ or $i = C\,\dfrac{du_C}{dt}$ donc $i = 0$ d'où $E_L = 0$.
$E_L$ est nulle d'où $E_e$ est maximale.
- À $t = t_1$, $E_1 = E_e(t = t_1) = \dfrac{1}{2}\,C \cdot u_{c1}^2$
- À $t = t_2$, $E_2 = E_e(t = t_2) = \dfrac{1}{2}\,C \cdot u_{c2}^2$

Donc l'énergie dissipée par effet Joule dans les résistors $(R + r)$ est égale à :
$$\boxed{E_{\text{dissipée}} = E_1 - E_2 = \dfrac{1}{2}\,C\left(u_{c1}^2 - u_{c2}^2\right)}$$

*La page 6 est la couverture arrière (Magazines, « Nos Locaux »), sans contenu de cours.*
