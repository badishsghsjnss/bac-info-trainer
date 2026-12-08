# Taki Academy — Oscillations libres (RLC, LC, entretien) — corrigés transcrits

> Transcription des corrigés manuscrits Taki Academy (usage personnel). Formules réécrites en LaTeX.
> Les passages illisibles sont notés **[illisible]**. Les figures sont décrites ; voir le PDF Taki pour le dessin exact.

---

## RLC libre — Exercice 1 (ex1-corrigé) — Régime pseudo-périodique, capacité, énergie

### Énoncé
Circuit série : condensateur $C$, bobine $L = 2\text{ H}$ (résistance nulle), résistor $R$, interrupteur K. Le condensateur est initialement chargé sous une tension $U_0 = 8\text{ V}$. À $t = 0$ on ferme K ; la fréquence propre de l'oscillateur est $N_0 = 40\text{ Hz}$. *Figure 2 : oscillogramme $u_C(t)$ pseudo-périodique, amplitude décroissante (sensibilités 4 V/div, 10 ms/div).*
1. Comment appelle-t-on le régime de la figure 2 ainsi que la nature des oscillations ?
2. Comparer la fréquence $N$ des oscillations à $N_0$ puis en déduire que $C = 7{,}81\ \mu\text{F}$ (prendre $\pi^2 = 10$).
3. a. Établir l'équation différentielle en $u_C$. b. Montrer que l'énergie totale ne se conserve pas et justifier sa variation.
4. Vrai ou faux (justifier) : (1) En augmentant $R$ on observera toujours des oscillations amorties. (2) La fréquence des oscillations libres du dipôle RLC dépend de la charge initiale du condensateur. (3) L'énergie dissipée par effet Joule entre le début et la fin des oscillations dépend de $R$.
5. Déterminer la perte d'énergie de l'oscillateur pendant les deux premières oscillations.

### Corrigé (Taki)
**1)** Ce régime est dit **pseudo-périodique**. Oscillations **libres** : pas de générateur dans le circuit ; **amorties** : l'amplitude des oscillations diminue au cours du temps.

**2)** $2T = 5 \times 10\text{ ms} \Rightarrow T = 25\text{ ms}$ ; $N = \dfrac{1}{T} = \dfrac{1}{25 \times 10^{-3}} = 40\text{ Hz}$ : $N = N_0 = 40\text{ Hz}$.
$N_0 = \dfrac{1}{2\pi\sqrt{LC}} \Rightarrow N_0^2 = \dfrac{1}{4\pi^2 LC} \Rightarrow C = \dfrac{1}{4\pi^2 L N_0^2}$
AN : $C = \dfrac{1}{40 \times 2 \times 40^2} = 7{,}81 \times 10^{-6}\text{ F} \Rightarrow \boxed{C = 7{,}81\ \mu\text{F}}$

**3) a.** Loi des mailles : $u_C + u_L + u_R = 0 \Rightarrow u_C + L\dfrac{di}{dt} + R\,i = 0$ avec $i = \dfrac{dq}{dt} = C\dfrac{du_C}{dt}$ :
$u_C + LC\dfrac{d^2u_C}{dt^2} + RC\dfrac{du_C}{dt} = 0$
$$\boxed{\frac{d^2u_C}{dt^2} + \frac{R}{L}\,\frac{du_C}{dt} + \frac{1}{LC}\,u_C = 0}$$

**3) b.** $E_{em} = E_e + E_m = \dfrac{1}{2}C u_C^2 + \dfrac{1}{2}L i^2$
$\dfrac{dE_{em}}{dt} = \dfrac{1}{2}C\left(2\dfrac{du_C}{dt}u_C\right) + \dfrac{1}{2}L\left(2\dfrac{di}{dt}i\right) = i\,u_C + L\dfrac{di}{dt}i = i\left(u_C + L\dfrac{di}{dt}\right)$
D'après l'équation différentielle, $u_C + L\dfrac{di}{dt} = -R\,i$ :
$$\frac{dE_{em}}{dt} = -R\,i^2 < 0$$
$E_{em}$ diminue au cours du temps à cause du résistor qui dissipe l'énergie par effet Joule.

**4)** ① **Fausse** : si $R$ est très grande, il n'y a pas d'oscillations (régime apériodique).
② **Fausse** : $N = N_0 = \dfrac{1}{2\pi\sqrt{LC}}$ ne dépend pas de la charge initiale du condensateur.
③ **Fausse** : l'énergie dissipée à la fin des oscillations n'est autre que l'énergie initialement emmagasinée par le condensateur (elle ne dépend pas de $R$).

**5)** $E_{em} = \dfrac{1}{2}C u_C^2 + \dfrac{1}{2}L i^2$.
À $t = 0$ : $u_C = U_{Cm_1} = 8\text{ V}$ et $i = 0$ : $E_{em_1} = \dfrac{1}{2}C U_{Cm_1}^2$.
À $t = 2T$ : $u_C = U_{Cm_2} = 2\text{ V}$ et $i = 0$ : $E_{em_2} = \dfrac{1}{2}C U_{Cm_2}^2$.
Perte d'énergie : $E_{em_1} - E_{em_2} = \dfrac{1}{2}C\left[U_{Cm_1}^2 - U_{Cm_2}^2\right] = \dfrac{1}{2} \times 7{,}81 \times 10^{-6}\left[8^2 - 2^2\right]$
$$\boxed{\Delta E = 2{,}343 \times 10^{-4}\text{ J}}$$

---

## RLC libre — Exercice 2 (ex2-corrigé) — Pseudo-période et capacité

### Énoncé
Montage : générateur $E = 6\text{ V}$, commutateur (position 1 : charge à travers $R$ ; position 2 : décharge dans la bobine), condensateur $C$ initialement déchargé, bobine purement inductive $L = 40\text{ mH}$, résistor $R = 20\ \Omega$. Le condensateur est chargé (position 1), puis à $t = 0$ on bascule en position 2 ; on enregistre $u_C(t)$ (figure 2 : oscillations d'amplitude décroissante, $t$ de 0 à 0,009 s).
1. De quel régime d'oscillations s'agit-il ? 2. Pourquoi ces oscillations sont-elles dites libres amorties ?
3. Déterminer graphiquement la pseudo-période $T$. 4. En admettant $T = T_0$, montrer que $C = 1\ \mu\text{F}$.
5. Établir l'équation différentielle relative à $u_C$. 6. Montrer que l'énergie de l'oscillateur diminue au cours du temps.

### Corrigé (Taki)
**1)** C'est un régime **pseudo-périodique**.
**2)** **Libres** : sans excitateur (sans intervention du générateur). **Amorties** : l'amplitude diminue au cours du temps.
**3)** Sur le graphe : $4{,}75\,T = 0{,}006\text{ s} \Rightarrow T = \dfrac{0{,}006}{4{,}75} \Rightarrow \boxed{T = 1{,}26 \times 10^{-3}\text{ s}}$
**4)** $T = T_0 = 2\pi\sqrt{LC} \Rightarrow T^2 = 4\pi^2 LC \Rightarrow C = \dfrac{T^2}{4\pi^2 L}$
AN : $C = \dfrac{(1{,}26 \times 10^{-3})^2}{4\pi^2 \times 40 \times 10^{-3}} = 1 \times 10^{-6}\text{ F} \Rightarrow \boxed{C = 1\ \mu\text{F}}$
**5)** Loi des mailles : $u_R + u_C + u_L = 0 \Rightarrow R\,i + u_C + L\dfrac{di}{dt} = 0$ avec $i = C\dfrac{du_C}{dt}$ :
$$\boxed{LC\,\frac{d^2u_C}{dt^2} + RC\,\frac{du_C}{dt} + u_C = 0}$$
**6)** $E_{em} = E_e + E_m = \dfrac{1}{2}C u_C^2 + \dfrac{1}{2}L i^2$ ; $\dfrac{dE_{em}}{dt} = C u_C\dfrac{du_C}{dt} + L\,i\dfrac{di}{dt} = i\,u_C + L\dfrac{di}{dt}i = i\left(u_C + L\dfrac{di}{dt}\right)$ avec $u_C + L\dfrac{di}{dt} = -R\,i$ :
$\dfrac{dE_{em}}{dt} = -R\,i^2 < 0 \Rightarrow E$ diminue au cours du temps.

---

## Magazine Taki « Les oscillations électriques libres » (RLC amorties et LC non amorties)

**Plan du chapitre :** RLC → **libres** (sans générateur) : amorties ($R_T \neq 0$) ou non amorties ($R_T = 0$) ; **forcées** (avec générateur).

### I- RLC libres amorties
*Schéma :* générateur $E$, commutateur K (positions 1 et 2), résistor $R$, condensateur $C$, bobine $(L, r)$. On met K en position 1 pour charger le condensateur, puis on le décharge dans un circuit LC en basculant K sur la position 2.

**Qst 1 : Déterminer l'équation différentielle en fonction de ($u_C$, $q$, $i$).**
*En fonction de $q$* — loi des mailles : $u_R + u_C + u_L = 0 \Rightarrow R\,i + \dfrac{q}{C} + L\dfrac{di}{dt} + r\,i = 0$ avec $i = \dfrac{dq}{dt}$ :
$(R + r)\dfrac{dq}{dt} + \dfrac{q}{C} + L\dfrac{d^2q}{dt^2} = 0 \Rightarrow \boxed{\dfrac{d^2q}{dt^2} + \dfrac{R + r}{L}\dfrac{dq}{dt} + \dfrac{q}{LC} = 0}$
*En fonction de $u_C$* : $u_C + L\dfrac{di}{dt} + r\,i + R\,i = 0$ avec $i = C\dfrac{du_C}{dt}$ :
$u_C + LC\dfrac{d^2u_C}{dt^2} + (R + r)C\dfrac{du_C}{dt} = 0 \Rightarrow \boxed{\dfrac{d^2u_C}{dt^2} + \dfrac{R + r}{L}\dfrac{du_C}{dt} + \dfrac{1}{LC}u_C = 0}$
*En fonction de $i$* : $\dfrac{q}{C} + R\,i + L\dfrac{di}{dt} + r\,i = 0$ ; on dérive ($\dfrac{dq}{dt} = i$) : $\dfrac{1}{C}i + (R + r)\dfrac{di}{dt} + L\dfrac{d^2i}{dt^2} = 0$
$$\boxed{\frac{d^2i}{dt^2} + \frac{R + r}{L}\frac{di}{dt} + \frac{1}{LC}\,i = 0}$$

**Qst 2 : Tracer l'allure de $u_C(t)$.** Oscillations sinusoïdales d'amplitude décroissante ; $T$ = pseudo-période (durée entre deux maxima successifs).

**Qst 3 : Déterminer la nature de ce régime en le justifiant.** L'amplitude maximale de la courbe de $u_C$ diminue au cours du temps : le régime est appelé **régime pseudo-périodique** de pseudo-période $T$ ; les oscillations sont dites **amorties**.
Dans ce circuit, il y a un échange mutuel d'énergie entre le condensateur et la bobine : lorsque $u_C$ tend vers 0, c'est la **décharge** ; lorsque $|u_C|$ s'éloigne de 0, c'est la **charge** (du condensateur).

**Qst 4 : Comparer les résistances $R_1$, $R_2$, $R_3$ et $R_4$ et nommer le régime à chaque fois.** *(4 courbes : $R_2$, $R_3 > R_2$, $R_4 > R_3$ : régime pseudo-périodique avec de moins en moins d'oscillations ; $R_5 > R_4$ : régime apériodique, pas d'oscillation.)*
Lorsqu'on augmente la résistance, le nombre des oscillations diminue : $R_4 > R_3 > R_2 > R_1$.

**Qst 5 : Déterminer l'expression et la nature de l'énergie totale du circuit.**
$E_{em} = E_C + E_L = E_e + E_m$ (énergie électrique dans le condensateur + énergie magnétique dans la bobine) :
$$\boxed{E_{em} = \frac{1}{2}C u_C^2 + \frac{1}{2}L i^2}$$
L'énergie totale est une énergie **électromagnétique**.

**Qst 6 : Montrer que cette énergie diminue au cours du temps.** Si $\dfrac{dE}{dt} < 0$ alors $E$ diminue.
$\dfrac{dE}{dt} = \dfrac{d}{dt}\left(\dfrac{1}{2}C u_C^2\right) + \dfrac{d}{dt}\left(\dfrac{1}{2}L i^2\right)$ ; rappel : $\dfrac{d f^n}{dt} = n f^{n-1}\dfrac{df}{dt}$, donc $\dfrac{d f^2}{dt} = 2f\dfrac{df}{dt}$.
$\dfrac{dE}{dt} = \dfrac{1}{2}C\,2u_C\dfrac{du_C}{dt} + \dfrac{1}{2}L\,2i\dfrac{di}{dt} = i\,u_C + L\,i\dfrac{di}{dt} = i\left[u_C + L\dfrac{di}{dt}\right]$ (car $C\dfrac{du_C}{dt} = i$).
Or d'après la loi des mailles : $u_C + L\dfrac{di}{dt} + R\,i = 0 \Rightarrow u_C + L\dfrac{di}{dt} = -R\,i$
$$\frac{dE}{dt} = i(-R\,i) = -R\,i^2 < 0$$
On dit que : l'énergie diminue ; l'énergie est dissipée ; le système n'est pas conservatif.

**Qst 7 : Interpréter la cause de cette diminution.** L'énergie est dissipée par effet Joule, sous forme de chaleur, dans le résistor.

**Qst 8 : Donner l'allure de $E_C(t)$, $E_L(t)$ et $E_{em}(t)$.** $E_e$ et $E_m$ oscillent en opposition (quand l'une est maximale l'autre est nulle) ; $E_{em}$ (enveloppe) décroît. À $t = 0$, le condensateur est complètement chargé : $u_C = U_{C\,max} \Rightarrow E_C = E_{C\,max} = \dfrac{1}{2}C U_{Cm}^2$.

**Qst 9 : Calculer la variation puis la perte d'énergie entre $t_1$ et $t_2$.**
Variation : $\boxed{\Delta E = E(t_2) - E(t_1) < 0}$ (dans ce cas elle est négative car l'énergie diminue).
Perte : $\boxed{W = |\Delta E| = |E(t_2) - E(t_1)|}$
*Remarques :* si $i = 0 \Rightarrow E_L = \dfrac{1}{2}L i^2 = 0$ : l'énergie est dite **purement électrique** : $E = E_C = \dfrac{1}{2}C u_C^2$. Si $u_C = 0 \Rightarrow E_C = 0$ : l'énergie est dite **purement magnétique** : $E = E_L = \dfrac{1}{2}L i^2$.

**Qst 10 : Montrer que l'énergie est purement électrique à $t_1$** (*$t_1$ = sommet de la courbe $u_C(t)$*).
À $t = t_1$ : $u_C = U_{Cm_1} \Rightarrow i = C\dfrac{du_C}{dt} = C \times \text{pente}_{/t_1} = 0 \Rightarrow E_L = \dfrac{1}{2}L i^2 = 0$, donc $E = E_C = \dfrac{1}{2}C u_C^2$ : l'énergie à $t = t_1$ est purement électrique.
*Remarque :* $\dfrac{df}{dt}$ est la pente de la tangente à la courbe : $\dfrac{df}{dt} > 0 \Leftrightarrow f$ croissante ; $\dfrac{df}{dt} < 0 \Leftrightarrow f$ décroissante ; $\dfrac{df}{dt} = 0 \Leftrightarrow f$ extremum (max ou min).

**Qst 10 (bis) : Déterminer le sens réel du courant à $t_2$.** Si $i > 0$ : $i$ réel a le même sens que $i$ choisi ; si $i < 0$ : $i$ réel a le sens contraire.
*Exemple :* à $t = t_2$ la courbe $u_C$ est croissante donc $i = C\dfrac{du_C}{dt} = C \times \text{pente} > 0$ : le courant réel circule dans le sens choisi.

**Qst 11 : Déterminer le signe de la charge de chaque armature du condensateur.**
$u_C = u_{AB} = V_A - V_B$ ($V_A$, $V_B$ : potentiels en A et B). À $t = t_2$, $u_C > 0 \Rightarrow V_A > V_B \Rightarrow q_A > 0$ et $q_B < 0$.

### II- LC libres non amorties
**Interprétation :** dans ce cas on élimine le résistor et on décharge le condensateur à travers une bobine idéale ($r = 0$) : c'est le **circuit LC**. L'amplitude de la courbe de $u_C$ ne diminue plus : $u_C(t)$ est sinusoïdale de période $T_0$.

**Qst 12 : Déterminer l'équation différentielle relative à $u_C$.** Loi des mailles : $u_L + u_C = 0 \Rightarrow L\dfrac{di}{dt} + u_C = 0$ ; or $i = C\dfrac{du_C}{dt} \Rightarrow LC\dfrac{d^2u_C}{dt^2} + u_C = 0$
$$\boxed{\frac{d^2u_C}{dt^2} + \frac{u_C}{LC} = 0} \quad \text{avec } \omega_0^2 = \frac{1}{LC}, \ \omega_0 \text{ : la pulsation propre}$$

**Qst 13 : Déterminer l'expression de la période $T_0$ puis de la fréquence $N_0$.**
$T_0 = \dfrac{2\pi}{\omega_0} = \dfrac{2\pi}{1/\sqrt{LC}} = \boxed{2\pi\sqrt{LC}}$ (période propre) ; $N_0 = \dfrac{1}{T_0} = \boxed{\dfrac{1}{2\pi\sqrt{LC}}}$ ; $\omega_0 = 2\pi N_0$.

**Qst 14 : Déterminer l'expression de $u_C(t)$.** $u_C(t)$ est une fonction sinusoïdale : $\boxed{u_C(t) = U_{Cm}\sin(\omega_0 t + \phi_{u_C})}$
- l'amplitude maximale $U_{Cm}$ (lue sur la courbe) ;
- la pulsation propre $\omega_0 = \dfrac{2\pi}{T_0}$ ou $\omega_0 = \dfrac{1}{\sqrt{LC}}$ ;
- la phase initiale $\phi_{u_C}$ : à $t = 0$, $u_C(0) = U_{Cm}\sin(\phi_{u_C})$ (expression) $= U_{Cm}$ (courbe) $\Rightarrow \sin(\phi_{u_C}) = \dfrac{U_{Cm}}{U_{Cm}} = 1 \Rightarrow \boxed{\phi_{u_C} = \dfrac{\pi}{2}\text{ rad}}$

*Rappel :*

| $\theta$ | 0 | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ |
|---|---|---|---|---|---|
| $\sin\theta$ | 0 | $\frac{1}{2}$ | $\frac{\sqrt2}{2}$ | $\frac{\sqrt3}{2}$ | 1 |
| $\cos\theta$ | 1 | $\frac{\sqrt3}{2}$ | $\frac{\sqrt2}{2}$ | $\frac{1}{2}$ | 0 |

**Qst 15 : Montrer que $u_C(t) = U_{Cm}\sin(\omega_0 t + \phi_{u_C})$ est solution de $\dfrac{d^2u_C}{dt^2} + \dfrac{u_C}{LC} = 0$.**
$\dfrac{du_C}{dt} = U_{Cm}\,\omega_0\cos(\omega_0 t + \phi_{u_C})$ ; $\dfrac{d^2u_C}{dt^2} = -U_{Cm}\,\omega_0^2\sin(\omega_0 t + \phi_{u_C})$.
On remplace : $-U_{Cm}\omega_0^2\sin(\omega_0 t + \phi) + \dfrac{U_{Cm}}{LC}\sin(\omega_0 t + \phi) = 0 \Rightarrow u_C(t)\left[-\omega_0^2 + \dfrac{1}{LC}\right] = 0$ avec $u_C(t) \neq 0$
$\Rightarrow \omega_0^2 = \dfrac{1}{LC} \Rightarrow \omega_0 = \dfrac{1}{\sqrt{LC}}$ : cette solution vérifie l'équation différentielle.

**Qst 16 : Montrer que l'énergie se conserve.** Si $\dfrac{dE}{dt} = 0$ alors $E$ se conserve.
$\dfrac{dE}{dt} = \dfrac{1}{2}C\,2u_C\dfrac{du_C}{dt} + \dfrac{1}{2}L\,2i\dfrac{di}{dt} = i\,u_C + L\,i\dfrac{di}{dt} = i\left[u_C + L\dfrac{di}{dt}\right]$ ; or $u_C + L\dfrac{di}{dt} = 0$ (loi des mailles)
$\Rightarrow \dfrac{dE}{dt} = 0$ : l'énergie se conserve (reste constante, n'est pas dissipée).

**Qst 17 : Déterminer les expressions de $E_C(t)$ et $E_L(t)$.**
$E_C = \dfrac{1}{2}C u_C^2 = \dfrac{1}{2}C U_{Cm}^2\sin^2(\omega_0 t + \phi_{u_C})$ ; avec $\sin^2 x = \dfrac{1 - \cos(2x)}{2}$ :
$E_C = \dfrac{1}{4}C U_{Cm}^2\left(1 - \cos(2\omega_0 t + 2\phi_{u_C})\right) = \boxed{\dfrac{1}{4}C U_{Cm}^2\left(1 + \sin\left(2\omega_0 t + 2\phi_{u_C} - \dfrac{\pi}{2}\right)\right)}$
$E_L = \dfrac{1}{2}L i^2 = \dfrac{1}{2}L\left(C\dfrac{du_C}{dt}\right)^2 = \dfrac{1}{2}L C^2 U_{Cm}^2\omega_0^2\cos^2(\omega_0 t + \phi_{u_C})$ ; avec $LC\omega_0^2 = 1$ et $\cos^2 x = \dfrac{1 + \cos(2x)}{2}$ :
$E_L = \dfrac{1}{2}C U_{Cm}^2\cdot\dfrac{1 + \cos(2\omega_0 t + 2\phi_{u_C})}{2} = \boxed{\dfrac{1}{4}C U_{Cm}^2\left(1 + \sin\left(2\omega_0 t + 2\phi_{u_C} + \dfrac{\pi}{2}\right)\right)}$

**Qst 18 : Tracer les courbes de $E_C(t)$ et $E_L(t)$.** $E_C$ et $E_m$ oscillent en opposition entre 0 et $E_{em}$ ; $E_{em}$ = droite horizontale (constante). Ce sont des courbes périodiques de pulsation $\omega_{ene} = 2\omega_0$ : $\dfrac{2\pi}{T_{ene}} = 2\dfrac{2\pi}{T_0} \Rightarrow \boxed{T_{ene} = \dfrac{T_0}{2}}$

**Qst 19 : Tracer les courbes de $E_C$ et $E_L$ en fonction de $u_C$ (ou $q$), puis de $i$.** $E_L$ et $E_C$ sont des **branches paraboliques** : en fonction de $u_C$, $E_C$ est une parabole tournée vers le haut (nulle en 0, égale à $E_{em}$ en $\pm U_{Cm}$) et $E_L = E_{em} - E_C$ une parabole tournée vers le bas ; en fonction de $i$, c'est l'inverse. $E_{em}$ est une droite horizontale.
**En fonction de $u_C^2$ (ou $q^2$), puis de $i^2$ :** ce sont des **droites** : $E_C$ croissante de 0 à $E_{em}$, $E_L$ décroissante de $E_{em}$ à 0 (et l'inverse en fonction de $i^2$).

---

## LC libre — Exercice 1 (Correction ex1) — Oscillations non amorties, $q(t)$, $i(t)$, courbe $q^2 = f(i^2)$

### Énoncé
Un condensateur de capacité $C = 100\ \mu\text{F}$ est chargé à l'aide d'un générateur de f.é.m. $E_g$. Quand la charge est maximale, on l'isole du générateur et on relie ses bornes A et B à celles d'une bobine d'inductance $L$ et de résistance négligeable. *Oscillogramme de $u_{AB}$ : sinusoïde ; sensibilité verticale 2 V/div, horizontale 0,8 ms/div ; $u_{AB}$ part de son maximum (2 divisions) et une période vaut 2,5 divisions.*
1. a. Établir l'équation différentielle qui régit $u_{AB}$. b. Justifier l'allure de l'oscillogramme. c. Pourquoi les oscillations sont-elles dites libres non amorties ? d. Déterminer la période propre $T_0$ et la valeur maximale de $u_{AB}$, puis écrire $u_{AB}(t)$.
2. Établir en fonction du temps : a. la charge $q$ ; b. l'intensité $i$ ; c. représenter $q(t)$ et $i(t)$ sur le même système d'axes.
3. *Courbe $q^2 = f(i^2)$ : droite décroissante de $16 \times 10^{-8}\text{ C}^2$ (pour $i^2 = 0$) à 0 (pour $i^2 = 1{,}6\text{ A}^2$).*
 a. Montrer que $q^2 = A(I_m^2 - i^2)$ ; exprimer $A$ en fonction de $L$ et $C$. b. Vérifier l'accord avec l'allure de la courbe. c. Retrouver $Q_m$, $I_m$ et $\omega_0$. d. Déduire que l'énergie totale se conserve et calculer sa valeur.

### Corrigé (Taki)
**1) a.** Loi des mailles : $u_{AB} + u_{BA} = 0$ avec $u_{BA} = L\dfrac{di}{dt}$ et $i = \dfrac{dq}{dt} = C\dfrac{du_{AB}}{dt} \Rightarrow u_{BA} = LC\dfrac{d^2u_{AB}}{dt^2}$ :
$u_{AB} + LC\dfrac{d^2u_{AB}}{dt^2} = 0$ ; × $\dfrac{1}{LC}$ :
$$\boxed{\frac{d^2u_{AB}}{dt^2} + \omega_0^2\,u_{AB} = 0} \quad \text{avec } \omega_0 = \frac{1}{\sqrt{LC}}$$
**1) b.** L'équation différentielle admet une solution particulière de la forme $u_{AB}(t) = U_{ABm}\sin(\omega_0 t + \varphi_{AB})$ : les oscillations dans le circuit LC sont **sinusoïdales**.
**1) c.** **Libres** : les oscillations se font sans intervention d'un générateur (sans excitateur). **Non amorties** : l'amplitude des oscillations reste constante.
**1) d.** $T_0 = 2{,}5 \times 0{,}8 \times 10^{-3} = \boxed{2 \times 10^{-3}\text{ s}}$ ; $U_{AB\,max} = 2 \times 2 = \boxed{4\text{ V}}$ (*Rq :* $U_{ABm} = E_g = 4\text{ V}$).
$\omega_0 = \dfrac{2\pi}{T_0} = \dfrac{2\pi}{2 \times 10^{-3}} = 10^3\pi\ \text{rad.s}^{-1}$.
$\varphi_{AB}$ : à $t = 0$, $u_{AB} = U_{ABm}\sin\varphi_{AB} = 4 = 4\sin\varphi_{AB} \Rightarrow \sin\varphi_{AB} = 1 \Rightarrow \varphi_{AB} = \dfrac{\pi}{2}\text{ rad}$
$$\boxed{u_{AB}(t) = 4\sin\left(10^3\pi\,t + \frac{\pi}{2}\right)}$$

**2) a.** $q(t) = C\,u_C(t) = C\,u_{AB}(t) \Rightarrow \boxed{q(t) = 4 \times 10^{-4}\sin\left(10^3\pi\,t + \dfrac{\pi}{2}\right)}$ (C)
**2) b.** $i(t) = \dfrac{dq}{dt} = 4 \times 10^{-4} \times 10^3\pi\cos\left(10^3\pi\,t + \dfrac{\pi}{2}\right) = 0{,}4\pi\sin\left(10^3\pi\,t + \pi\right)$
$$\boxed{i(t) = 1{,}256\sin\left(10^3\pi\,t + \pi\right)} \ (\text{A})$$
**2) c.** $i(t)$ est en **quadrature avance** de phase par rapport à $q(t)$. *(Tracé : $q$ entre $\pm 4 \times 10^{-4}$ C partant du maximum ; $i$ entre $\pm 1{,}25$ A partant de 0 et décroissant ; repères $\frac{T}{4}$, $\frac{T}{2}$, $\frac{3T}{4}$, $T$.)*

**3) a.** $q(t) = Q_m\sin(\omega_0 t + \varphi_{AB})$ et $i(t) = Q_m\omega_0\cos(\omega_0 t + \varphi_{AB})$ avec $I_m = Q_m\omega_0$.
$q^2 = Q_m^2\sin^2(\omega_0 t + \varphi_{AB})$ ; $i^2 = I_m^2\cos^2(\omega_0 t + \varphi_{AB})$ ; avec $\sin^2 x = 1 - \cos^2 x$ :
$q^2 = Q_m^2\left[1 - \cos^2(\omega_0 t + \varphi_{AB})\right] = Q_m^2\left[1 - \dfrac{i^2}{I_m^2}\right] = \dfrac{Q_m^2}{I_m^2}\left(I_m^2 - i^2\right)$
$$\boxed{q^2 = A\left(I_m^2 - i^2\right)} \quad \text{avec } A = \frac{Q_m^2}{I_m^2} = \frac{Q_m^2}{\omega_0^2 Q_m^2} = \frac{1}{\omega_0^2} = LC$$
**3) b.** $q^2 = A I_m^2 - A i^2$, de la forme $q^2 = a\,i^2 + b$ avec $a = -A < 0$ et $b = A I_m^2$ : $q^2 = f(i^2)$ est une **droite affine décroissante**, en accord avec la courbe.
**3) c.** Si $i = 0$ : $q^2 = A I_m^2 = Q_m^2$ ; d'après la courbe $Q_m^2 = 16 \times 10^{-8}\text{ C}^2 \Rightarrow \boxed{Q_m = 4 \times 10^{-4}\text{ C}}$
Si $q = 0$ : $i = I_m$ ; $I_m^2 = 1{,}6\text{ A}^2 \Rightarrow I_m = \sqrt{1{,}6} \Rightarrow \boxed{I_m = 1{,}26\text{ A}}$
$A = LC = \dfrac{1}{\omega_0^2} \Rightarrow \omega_0^2 = \dfrac{1}{A} = \left(\dfrac{I_m}{Q_m}\right)^2 \Rightarrow \omega_0 = \dfrac{I_m}{Q_m} = \dfrac{1{,}26}{4 \times 10^{-4}} = \boxed{3{,}16 \times 10^3\text{ rad.s}^{-1}}$ (vérification : $\omega_0 = 10^3\pi = 3{,}14 \times 10^3\text{ rad.s}^{-1}$).
**3) d.** $E_T = E_{em} = E_e + E_m = \dfrac{1}{2}C u_C^2 + \dfrac{1}{2}L i^2 = \dfrac{1}{2}\dfrac{q^2}{C} + \dfrac{1}{2}L i^2$
$\dfrac{dE_T}{dt} = \dfrac{1}{2C}\left(2\dfrac{dq}{dt}q\right) + \dfrac{1}{2}L\left(2\dfrac{di}{dt}i\right) = \dfrac{q}{C}i + L\,i\dfrac{di}{dt}$ (rappel : $(f^2)' = 2f'f$).
De la courbe : $q^2 = \dfrac{1}{\omega_0^2}(I_m^2 - i^2)$ ; on dérive : $2q\dfrac{dq}{dt} = -\dfrac{1}{\omega_0^2}2i\dfrac{di}{dt}$ avec $\omega_0^2 = \dfrac{1}{LC}$ : $2q\,i = -LC\,2i\dfrac{di}{dt}$ ; × $\dfrac{1}{2C}$ : $\dfrac{q}{C}i = -L\,i\dfrac{di}{dt}$
$\Rightarrow \dfrac{q}{C}i + L\,i\dfrac{di}{dt} = 0 \Rightarrow \dfrac{dE}{dt} = 0$ : **l'énergie totale se conserve.**
*(Valeur non calculée dans le corrigé Taki. Elle vaut $E = \dfrac{Q_m^2}{2C} = \dfrac{16 \times 10^{-8}}{2 \times 10^{-4}} = 8 \times 10^{-4}\text{ J}$ — calcul ajouté, non issu de Taki.)*

---

## Série Taki « Le dipôle LC » — corrigé (magazine)

### Exercice 1 — Énoncé
Générateur idéal de f.é.m. $E$, condensateur $C = 1\ \mu\text{F}$, deux dipôles : (D₁) bobine d'inductance $L$ et de résistance nulle ; (D₂) bobine de même $L$ mais de résistance $r$ non nulle. **Expérience 1 :** on charge complètement le condensateur et on le branche aux bornes de (D₁). **Expérience 2 :** idem avec (D₂). On obtient les courbes (C₁) et (C₂) de $u_C(t)$ (figure 1 : C₁ sinusoïdale, 1 V/div, balayage $\frac{\pi}{4}$ ms/div ; C₂ amortie, 1 V/div, 0,8 ms/div, premier maximum 3,8 V après une pseudo-période).
1. Associer chaque expérience à une courbe. Justifier. 2. a. Déterminer graphiquement $T_0$ et $T$. b. En déduire $L$.
3. Pour l'expérience de la courbe (C₂) : a. Calculer les énergies $E_1$ et $E_2$ aux instants $t_1 = 0$ et $t_2 = T$. b. Préciser la cause de l'écart entre $E_1$ et $E_2$.

### Exercice 1 — Corrigé (Taki)
**1)** (C₁) → expérience 1 : bobine d'inductance $L$ et de résistance interne nulle ⇒ les oscillations sont **non amorties**. (C₂) → expérience 2 : bobine de résistance interne non nulle ⇒ les oscillations sont **amorties**.
**2) a.** $T_0 = 4 \times \dfrac{\pi}{4} = \pi\text{ ms} = 3{,}14\text{ ms}$ ; $T = 4 \times 0{,}8 = 3{,}2\text{ ms}$.
**2) b.** $T_0 = 2\pi\sqrt{LC} \Leftrightarrow T_0^2 = 4\pi^2 LC \Rightarrow L = \dfrac{T_0^2}{4\pi^2 C}$ ; AN : $L = \dfrac{(3{,}14 \times 10^{-3})^2}{4\pi^2 \times 10^{-6}} \Rightarrow \boxed{L = 0{,}25\text{ H}}$
**3) a.** À $t_1 = 0$ : $E_{C_1} = \dfrac{1}{2}C U_{Cm_1}^2 = \dfrac{1}{2}(10^{-6} \times 5^2) = 12{,}5 \times 10^{-6}\text{ J}$ et $E_{m_1} = 0$, d'où $\boxed{E_1 = E_{C_1} + E_{m_1} = 12{,}5 \times 10^{-6}\text{ J}}$
À $t_2 = T$ : $E_{C_2} = \dfrac{1}{2}C U_{Cm_2}^2 = \dfrac{1}{2}(10^{-6} \times 3{,}8^2) = 7{,}22 \times 10^{-6}\text{ J}$ et $E_{m_2} = 0$ : $\boxed{E_2 = 7{,}22 \times 10^{-6}\text{ J}}$
*(Le corrigé Taki prend $U_{Cm_1} = 5\text{ V}$ à $t = 0$, valeur lue sur la figure originale.)*
**3) b.** Cette variation d'énergie est due à la dissipation de l'énergie par effet Joule à travers la résistance interne $r$ de la bobine.

### Exercice 2 — Énoncé
Un condensateur de capacité $C$ est chargé à travers un conducteur ohmique $R = 1\text{ k}\Omega$ (K en position 1). En basculant K en position 2, le condensateur se décharge dans une bobine d'inductance $L$ de résistance négligeable. *Figure 1 : $u_C(t)$ croît exponentiellement (charge) jusqu'à 6 V, puis, à partir de $t = 5$ ms, oscille sinusoïdalement entre +6 V et −6 V ; 2 V/div, 1 ms/div.*
1. Évaluer la durée $\Delta t$ où K se trouve en position 1.
2. a. Déterminer la constante de temps $\tau$ et la f.é.m. $E$. b. En déduire $C$.
3. En régime permanent on bascule K en position 2. a. Quel est le régime des oscillations ? b. Sont-elles libres ? amorties ? Pourquoi ? c. Déterminer $T_0$ ; en déduire $L$ ($\pi^2 = 10$). d. Déterminer l'expression numérique de $u_C(t)$. e. En déduire $Q_m$ et $I_m$.
4. a. Montrer que l'énergie totale reste constante égale à $\dfrac{C U_{Cm}^2}{2}$. b. Montrer que $E_L = \dfrac{1}{2}C(U_{Cm}^2 - u_C^2)$.
5. Trois courbes représentent $E_L = f(i^2)$, $E_L = f(u_C)$ et $E_L = f(u_C^2)$. a. Les identifier. b. Remplir les cases (1), (2), (3), (4). c. Retrouver $L$ et $C$.

### Exercice 2 — Corrigé (Taki)
**1)** $\Delta t = 5 \times 1 = \boxed{5\text{ ms}}$
**2) a.** $\tau = 1\text{ ms}$ ; $E = U_{C\,p} = 3 \times 2 = \boxed{6\text{ V}}$ **b.** $C = \dfrac{\tau}{R} = \dfrac{10^{-3}}{10^3} \Rightarrow \boxed{C = 10^{-6}\text{ F}}$
**3) a.** Régime périodique sinusoïdal.
**3) b.** Il s'agit d'oscillations **libres** puisqu'elles s'effectuent sans apport continu d'énergie. Les oscillations sont **non amorties** car leur amplitude reste constante.
**3) c.** $T_0 = 4 \times 1 = \boxed{4\text{ ms}}$ ; $L = \dfrac{T_0^2}{4\pi^2 C} = \dfrac{(4 \times 10^{-3})^2}{4\pi^2 \times 10^{-6}} \Rightarrow \boxed{L = 0{,}406\text{ H}}$
**3) d.** Pour $t \in [0 ; 5\text{ ms}]$ : $u_C(t) = U_{C\,p}\left(1 - e^{-t/\tau}\right) \Rightarrow \boxed{u_C(t) = 6\left(1 - e^{-t/\tau}\right)}$
Pour $t \geq 5\text{ ms}$ : $u_C(t) = U_{Cm}\sin(\omega_0 t + \varphi)$ avec $\omega_0 = \dfrac{2\pi}{T_0} = \dfrac{\pi}{2} \times 10^3\ \text{rad.s}^{-1}$ et $U_{Cm} = 6\text{ V}$.
À $t = 5\text{ ms} = 1{,}25\,T_0$ : $u_C = U_{Cm} = 6\text{ V}$, d'où $\sin\left(\dfrac{2\pi}{T_0} \times 1{,}25\,T_0 + \varphi\right) = 1 \Rightarrow \sin\left(\dfrac{\pi}{2} + \varphi\right) = 1 \Rightarrow \boxed{\varphi = 0\text{ rad}}$
$$\boxed{u_C(t) = 6\sin\left(\frac{\pi}{2} \times 10^3\,t\right)} \quad (t \geq 5\text{ ms})$$
**3) e.** $Q_m = C\,U_{Cm} = \boxed{6 \times 10^{-6}\text{ C}}$ ; $I_m = \omega_0 Q_m = \dfrac{\pi}{2} \times 10^3 \times 6 \times 10^{-6} \Rightarrow \boxed{I_m = 9{,}42 \times 10^{-3}\text{ A}}$
**4) a.** $E_T = E_C + E_L = \dfrac{1}{2}C u_C^2 + \dfrac{1}{2}L i^2$ ; $\dfrac{dE_T}{dt} = L\,i\dfrac{di}{dt} + C u_C\dfrac{du_C}{dt} = LC^2\dfrac{du_C}{dt}\dfrac{d^2u_C}{dt^2} + C u_C\dfrac{du_C}{dt}$
$\dfrac{dE_T}{dt} = C\dfrac{du_C}{dt}\left[LC\dfrac{d^2u_C}{dt^2} + u_C\right]$ ; or, d'après la loi des mailles ($u_L + u_C = 0$) : $LC\dfrac{d^2u_C}{dt^2} + u_C = 0$
d'où $\dfrac{dE_T}{dt} = 0$ : $E_T = $ cte ; en particulier pour $u_C = U_{Cm}$, $i = 0$ : $\boxed{E_T = \dfrac{1}{2}C U_{Cm}^2}$
**4) b.** $E_L = E_T - \dfrac{1}{2}C u_C^2 = \dfrac{1}{2}C U_{Cm}^2 - \dfrac{1}{2}C u_C^2 \Rightarrow \boxed{E_L = \dfrac{1}{2}C\left[U_{Cm}^2 - u_C^2\right]}$
**5) a.** $E_L = f(i^2)$ est une droite linéaire (passe par l'origine) : **courbe (b)** ; $E_L = f(u_C^2)$ est une droite affine décroissante : **courbe (c)** ; $E_L = f(u_C)$ est une branche parabolique : **courbe (a)**.
**5) b.** (1) : $-U_{Cm}$ ; (2) : $U_{Cm}$ ; (3) : $I_m^2$ ; (4) : $U_{Cm}^2$.
**5) c.** $E_{Lm} = \dfrac{1}{2}L I_m^2 \Rightarrow L = \dfrac{2E_{Lm}}{I_m^2}$ ; AN : $L = \dfrac{2 \times 1{,}8 \times 10^{-5}}{(9{,}42 \times 10^{-3})^2} \Rightarrow \boxed{L = 0{,}406\text{ H}}$
⚠️ *Le corrigé Taki encadre $L = \dfrac{2E_{Lm}}{L I_m^2}$ : le « $L$ » au dénominateur est une faute de recopie ; l'application numérique utilise bien $\dfrac{2E_{Lm}}{I_m^2}$.*
$E_{Cm} = E_{Lm} = \dfrac{1}{2}C U_{Cm}^2 \Rightarrow C = \dfrac{2E_{Lm}}{U_{Cm}^2}$ ; AN : $C = \dfrac{2 \times 1{,}8 \times 10^{-5}}{6^2} \Rightarrow \boxed{C = 10^{-6}\text{ F}}$

---

## Entretien des oscillations — Exercice 1 (dipôle à résistance négative)

### Énoncé
Un circuit RLC est monté en série avec un dipôle D comprenant un amplificateur opérationnel idéal, deux résistances $R_0$ et une résistance variable $R'$ (montage à résistance négative ; tension $U_D$ aux bornes de D).
1. Reproduire le schéma et déterminer la relation entre $U_D$ et le courant $i$.
2. L'équation différentielle peut s'écrire $\dfrac{d^2q}{dt^2} + A\dfrac{dq}{dt} + Bq = 0$. Donner $A$ et $B$.
3. Le dipôle D joue le rôle d'un dispositif d'entretien des oscillations : pour quelle valeur de $R'$ obtient-on des oscillations sinusoïdales ? Expliquer énergétiquement.
4. En pratique l'entretien est obtenu pour $R'$ légèrement supérieur à la valeur théorique. Pourquoi ?
5. Un signal sinusoïdal de période 3 ms correspond-il au signal entretenu ? ($L = 0{,}3\text{ H}$, $C = 3\ \mu\text{F}$.)

### Corrigé (Taki)
**1)** Amplificateur opérationnel idéal : $\varepsilon = 0$ et $i^+ = i^- = 0$.
Maille (rouge, passant par $U_D$, $\varepsilon$ et $U'$) : $U_D + \varepsilon - U' = 0 \Rightarrow U_D = R'\,i'$ ①
Maille (verte, par les deux $R_0$) : $U_2 + U_1 + \varepsilon = 0 \Rightarrow R_0 i_2 = -R_0 i_1 \Rightarrow i_2 = -i_1$ ②
Au nœud A : $i = i_1 + i^- \Rightarrow i = i_1$ ③ ; au nœud B : $i_2 = i' + i^+ \Rightarrow i_2 = i'$ ④
② et ③ dans ④ : $i' = -i$ ⑤ ; ⑤ dans ① :
$$\boxed{U_D = -R'\,i}$$
C'est un **dipôle à résistance négative**.
**2)** Loi des mailles : $U_R + U_L + U_C + U_D = 0 \Rightarrow R\,i + L\dfrac{di}{dt} + \dfrac{q}{C} - R'\,i = 0 \Rightarrow (R - R')\,i + L\dfrac{di}{dt} + \dfrac{q}{C} = 0$ ; or $i = \dfrac{dq}{dt}$ :
$$A = \frac{R - R'}{L} \qquad B = \frac{1}{LC} = \omega_0^2$$
**3)** Lorsque $R = R'$, l'équation différentielle devient $\dfrac{d^2q}{dt^2} + \omega_0^2\,q = 0$ : les oscillations deviennent **sinusoïdales**. *(Énergétiquement : le dipôle D fournit à chaque instant l'énergie dissipée par effet Joule dans $R$, donc l'énergie totale reste constante.)*
**4)** Il y a présence des oscillations lorsque $R' > R$, à cause de : l'amplificateur opérationnel qui n'est pas parfaitement idéal ; les perturbations provoquées par l'oscilloscope.
**5)** On doit vérifier si $T = T_0 = 2\pi\sqrt{LC}$ : $T_0 = 2\pi\sqrt{0{,}3 \times 3 \times 10^{-6}} = 5{,}96 \times 10^{-3}\text{ s} = 5{,}96\text{ ms}$.
$T_0 \neq T = 3\text{ ms}$ : **ce signal ne correspond pas au signal entretenu.**
