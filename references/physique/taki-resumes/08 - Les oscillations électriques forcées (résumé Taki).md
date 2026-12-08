# Les oscillations électriques forcées — résumé Taki
> Source : 08 - Les oscillations électriques forcées - fiche méthodes Les oscillations électriques Forcées.pdf (Taki Academy)

*Page de garde : « Physique — Classe : 4ème année — Chapitre : Oscillations électriques forcées — Fiche de méthodes » (Taki Academy, Magazines). Fiche manuscrite. L'autre item de la section « Résumés » de ce chapitre sur Taki (« fiche méthodes : La nature du circuit RLC ») est le fichier « résumé RLC forcé.pdf », déjà dans le dépôt : « 08 - LES OSCILLATIONS ELECTRIQUES FORCEES - résumé RLC forcé.pdf ».*

## Oscillations électriques forcées

**Montage :** *un GBF en série avec un condensateur $C$, un résistor $R$ et une bobine $(L, r)$.*

- le **résonateur** : le circuit RLC
- l'**excitateur** : le G.B.F

**$Q_1$ : Déterminer l'équation différentielle relative à $i(t)$**

*Schéma : GBF (tension $u(t)$, courant $i$), condensateur ($u_C$), résistor ($u_R$), bobine $L, r$ ($u_L$).*

Loi des mailles :
$$u_R + u_L + u_C - u = 0$$
$$i = C\,\dfrac{du_C}{dt}$$
$$\Rightarrow Ri + L\,\dfrac{di}{dt} + ri + \dfrac{q}{C} = u(t)$$
$$i = \dfrac{dq}{dt} \rightarrow q = \int i(t)\,dt$$
$$\Rightarrow \boxed{(R + r)\,i + L\,\dfrac{di}{dt} + \dfrac{1}{C}\int i(t)\,dt = u(t)}$$

**$Q_2$ : Faire la construction de Fresnel :**

$$\underbrace{(R + r)\,i(t)}_{\vec{V}_1} + \underbrace{L\,\dfrac{di(t)}{dt}}_{\vec{V}_2} + \underbrace{\dfrac{1}{C}\int i(t)\,dt}_{\vec{V}_3} = \underbrace{u(t)}_{\vec{V}} \quad \text{et} \quad \boxed{i(t) = I_m\,\sin\left(\omega t + \varphi_i\right)}$$

- $\vec{V}_1 \rightarrow (R + r)\,i(t) = (R + r)\,I_m\,\sin\left(\omega t + \varphi_i\right)$
$$\Rightarrow \vec{V}_1 \begin{vmatrix} (R + r)\,I_m \\ \varphi_i \end{vmatrix}$$
- $\vec{V}_2 \rightarrow L\,\dfrac{di}{dt} = L\,\dfrac{d}{dt}\left(I_m\,\sin\left(\omega t + \varphi_i\right)\right) = L\,I_m\,\omega\,\sin\left(\omega t + \varphi_i + \dfrac{\pi}{2}\right)$
$$\Rightarrow \vec{V}_2 \begin{vmatrix} L\,I_m\,\omega \\ \varphi_i + \dfrac{\pi}{2} \end{vmatrix}$$
- $\vec{V}_3 \rightarrow \dfrac{1}{C}\int i(t)\,dt = \dfrac{1}{C}\int I_m\,\sin\left(\omega t + \varphi_i\right) = \dfrac{I_m}{C\omega}\,\sin\left(\omega t + \varphi_i - \dfrac{\pi}{2}\right)$
$$\Rightarrow \vec{V}_3 \begin{vmatrix} \dfrac{I_m}{C\omega} \\ \varphi_i - \dfrac{\pi}{2} \end{vmatrix}$$
- $\vec{V} \rightarrow u(t) = U_m\,\sin\left(\omega t + \varphi_u\right)$, soit $\varphi_u = 0$
$$\Rightarrow \vec{V} \begin{vmatrix} U_m \\ \varphi_u = 0 \end{vmatrix}$$

### 1er cas : $\omega > \omega_0 \Rightarrow L\,\omega\,I_m > \dfrac{I_m}{C\omega} \Rightarrow$ circuit inductif

*Construction : $(R + r)\,I_m$ (bleu) horizontal suivant l'axe $\varphi_i$ ; au bout, $L\,I_m\,\omega$ (rouge) vertical vers le haut, puis $\dfrac{I_m}{C\omega}$ (vert, plus court) vers le bas ; $U_m$ (noir) va de l'origine à l'extrémité, au-dessus de l'horizontale, le long de l'axe des phases $\varphi_u = 0$ ; l'angle $\Delta\varphi = \varphi_u - \varphi_i$ est compté de $\varphi_i$ vers $U_m$ (sens + trigonométrique).*

- $\Delta\varphi = \varphi_u - \varphi_i > 0 \Rightarrow \varphi_u > \varphi_i$
- $u(t)$ est **en avance de phase** par rapport à $i(t)$.

### 2ème cas : $\omega < \omega_0 \Rightarrow L\,I_m\,\omega < \dfrac{I_m}{C\omega} \Rightarrow$ circuit capacitif

*Construction : $(R + r)\,I_m$ horizontal ; $L\,I_m\,\omega$ (rouge, court) vers le haut ; $\dfrac{I_m}{C\omega}$ (vert, long) vers le bas ; $U_m$ est sous l'horizontale ; l'angle $\Delta\varphi = \varphi_u - \varphi_i$ est négatif.*

- $\Delta\varphi = \varphi_u - \varphi_i < 0 \Rightarrow \varphi_u < \varphi_i$
- $u(t)$ est en retard de phase par rapport à $i(t)$. ⇒ $i(t)$ est en avance de phase par rapport à $u(t)$.

### 3ème cas : $\omega = \omega_0 \Rightarrow L\,I_m\,\omega = \dfrac{I_m}{C\omega} \Rightarrow$ circuit résistif

*Construction : $L\,I_m\,\omega$ et $\dfrac{I_m}{C\omega}$ ont la même longueur et se compensent ; $U_m$ est confondu avec $(R + r)\,I_m$.*

- $\Delta\varphi = \varphi_u - \varphi_i = 0 \Rightarrow \varphi_u = \varphi_i$
- $u(t)$ et $i(t)$ sont en phase.

Dans ce cas, on parle d'une **résonance d'intensité**.

**$Q_3$ : Déterminer l'expression de $I_m$ :**

*Construction (cas inductif) : triangle rectangle $ABC$ avec $AB = (R + r)\,I_m$, $BC = L\,I_m\,\omega - \dfrac{I_m}{C\omega}$ et $AC = U_m$.*

D'après Pythagore : $AC^2 = AB^2 + BC^2$
$$U_m^2 = \left[(R + r)\,I_m\right]^2 + \left[L\,I_m\,\omega - \dfrac{I_m}{C\omega}\right]^2$$
$$U_m^2 = (R + r)^2\,I_m^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2 I_m^2$$
$$U_m^2 = I_m^2\left[(R + r)^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2\right]$$

$$\Rightarrow \boxed{I_m = \dfrac{U_m}{\sqrt{(R + r)^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}}}$$

avec : $Z = \sqrt{(R + r)^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}$ : l'impédance électrique ($\Omega$)

$$\Rightarrow I_m = \dfrac{U_m}{Z} \Rightarrow \boxed{U_m = Z \cdot I_m}$$

**$Q_4$ : Calculer la puissance moyenne consommée par le circuit**

$$\boxed{\mathcal{P} = U\,I\,\cos\left(\varphi_u - \varphi_i\right) = (R + r)\,I^2}$$

avec :
$$\begin{cases} U = U_{eff} : \text{tension efficace (voltmètre)} \\ I = I_{eff} : \text{intensité efficace (ampèremètre)} \\ U_m : \text{tension maximale} \\ I_m : \text{intensité maximale} \end{cases}$$
($U_m$ et $I_m$ : oscilloscope)

avec $I_{eff} = \dfrac{I_m}{\sqrt{2}}$ et $U_{eff} = \dfrac{U_m}{\sqrt{2}}$.

Aussi :
$$\boxed{\mathcal{P} = \dfrac{U_m\,I_m}{2}\,\cos\left(\varphi_u - \varphi_i\right)}$$

**$Q_5$ : Calculer le facteur de surtension :**

\* Le facteur de résonance $Q$ se calcule à la résonance :
$$Q = \dfrac{U_{Cm}}{U_m} = \dfrac{\dfrac{I_m}{C\omega}}{I_m\,Z} = \dfrac{1}{(R + r)\,C\,\omega_0}, \quad \omega = \omega_0$$
aussi
$$Q = \dfrac{L\,\omega_0}{(R + r)} = \dfrac{1}{R + r}\sqrt{\dfrac{L}{C}}$$

> **Rque :**
> - À la résonance, $L\omega = \dfrac{1}{C\omega} \Rightarrow Z = R + r$
> - Si $Q > 1$ ⇒ il y a surtension

**$Q_6$ : Déterminer l'équation différentielle relative à $q(t)$ :**

*(même schéma que pour $Q_1$)*

D'après la loi des mailles :
$$u_C + u_R + u_L - u = 0$$
$$\dfrac{q}{C} + Ri + L\,\dfrac{di}{dt} + ri = u(t)$$
$$\dfrac{1}{C}\,q(t) + (R + r)\,i + L\,\dfrac{di}{dt} = u(t) \;;\; i = \dfrac{dq}{dt}$$
$$\boxed{\dfrac{1}{C}\,q(t) + (R + r)\,\dfrac{dq}{dt} + L\,\dfrac{d^2q}{dt^2} = u(t)}$$

## Astuces :

**1. Déterminer les tensions maximales $U_m$, $U_{Rm}$, $U_{Lm}$, $U_{Cm}$, $U_{Dm}$ :**

$$Z = \sqrt{(R + r)^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}$$

- $U_m = Z\,I_m$
- $U_{Rm} = R\,I_m$
- $U_{Cm} = \dfrac{1}{C\omega}\,I_m$
- $U_{Lm} = \sqrt{r^2 + (L\omega)^2}\;I_m$
- $U_{Dm} = \sqrt{r^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}\;I_m$ avec $\boxed{U_D = U_C + U_L}$

**2. Relations entre les phases :**
- $q = C\,u_C \Rightarrow \varphi_q = \varphi_{u_C}$
- $i = C\,\dfrac{du_C}{dt} \Rightarrow \varphi_i = \varphi_{u_C} + \dfrac{\pi}{2}$ ; $\varphi_i = \varphi_q + \dfrac{\pi}{2}$
- si $r = 0$ ; $u_L = L\,\dfrac{di}{dt} \Rightarrow \varphi_L = \varphi_i + \dfrac{\pi}{2}$

**3. Identification des courbes :**
- $u(t)$ et $u_L(t)$ : $u_L(t)$ est toujours en avance de phase par rapport à $u(t)$.
- $u(t)$ et $u_C(t)$ : $u_C(t)$ est toujours en retard de phase par rapport à $u(t)$.
- $u(t)$ et $u_R(t)$ :
$$Z > R \Rightarrow Z\,I_m > R\,I_m \Rightarrow U_m > U_{Rm}$$
→ $u(t)$ correspond à la courbe ayant l'amplitude maximale la plus grande.
- $$\sqrt{r^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}\;I_m < \sqrt{(R + r)^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}\;I_m \Rightarrow U_{Dm} < U_m.$$

**4. Montrer que le circuit est en état de résonance d'intensité dans les cas suivants :**

- $\varphi_{u_C} - \varphi_u = -\dfrac{\pi}{2}$ (1)

On a $i = \dfrac{du_C}{dt}$ (coquille ? $i = C\,\dfrac{du_C}{dt}$) $\rightarrow \varphi_i = \varphi_{u_C} + \dfrac{\pi}{2} \Rightarrow \varphi_{u_C} = \varphi_i - \dfrac{\pi}{2}$ (2)

(2) dans (1) : $\varphi_i - \dfrac{\pi}{2} - \varphi_u = -\dfrac{\pi}{2} \Rightarrow \varphi_i - \varphi_u = -\dfrac{\pi}{2} + \dfrac{\pi}{2} = 0$
$$\boxed{\varphi_i - \varphi_u = 0}$$

- $\varphi_L - \varphi_u = \dfrac{\pi}{2}$ $(r = 0)$ (∗)

$u_L = L\,\dfrac{di}{dt} \Rightarrow \varphi_L = \varphi_i + \dfrac{\pi}{2}$ (∗∗)

(∗∗) dans (∗) : $\varphi_i + \dfrac{\pi}{2} - \varphi_u = \dfrac{\pi}{2} \Rightarrow \varphi_i - \varphi_u = \dfrac{\pi}{2} - \dfrac{\pi}{2} = 0$
$$\boxed{\varphi_i - \varphi_u = 0}$$

*La page 11 est la couverture arrière (Magazines, adresses des locaux), sans contenu de cours.*
