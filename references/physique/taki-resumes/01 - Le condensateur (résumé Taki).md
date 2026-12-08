# Le condensateur — résumé Taki
> Source : 01 - Le condensateur - Le Condensateur + Le Dipôle RC.pdf (Taki Academy)

*Page de garde : « Physique — Classe : 4ème Informatique — Chapitre : Le Dipôle RC » (Taki Academy, Magazines). Fiche manuscrite qui couvre le condensateur puis le dipôle RC. Sur Taki, le même PDF est rangé dans le chapitre 1 (Le condensateur) et dans le chapitre 3 (Le dipôle RC, « Questions/Réponses »).*

## Le Condensateur

**Qst 1 : Déterminer la capacité $C$ du condensateur**

*Schémas : deux armatures planes (rouges) séparées par un isolant D (jaune) d'épaisseur $e$ ; symbole du condensateur : deux traits parallèles A et B séparés de $e$.*

$$\boxed{C = \varepsilon\,\dfrac{S}{e} = \varepsilon_r\,\varepsilon_0\,\dfrac{S}{e}} \quad ♡$$

- $S$ : surface de la plus petite des armatures en $\text{m}^2$
- $e$ : épaisseur de l'isolant en m.
- $\varepsilon_0$ : permittivité dans le vide en $\text{F}\cdot\text{m}^{-1}$
- $\varepsilon_r$ : permittivité relative.
- $\varepsilon$ : permittivité absolue : $\boxed{\varepsilon = \varepsilon_r \cdot \varepsilon_0}$ ♡
- $C$ : la capacité du condensateur en Farad (F)

## Charge du condensateur à l'aide d'un générateur de courant

**Qst 2 : Faire le schéma du montage :**

*Schéma : générateur de courant (tension $u_G$), interrupteur K, courant $I$, résistor (tension $u_R$), condensateur (armatures A et B, tension $u_C$) et ampèremètre A, tous en série.*

> **Rq :** dans ce cas on utilise un générateur de courant tel que :
> $$\boxed{I = \text{constante}} \qquad \boxed{I = \dfrac{q}{t}} \quad ♡$$

**Qst 3 : Tracer la courbe de $u_C = f(t)$ en justifiant cette allure :**

$$\boxed{u_C = \dfrac{q}{C}} \quad ♡$$

$$\Rightarrow u_C = \dfrac{I \times t}{C} \Rightarrow u_C = \left(\dfrac{I}{C}\right) \times t$$

de la forme $y = a\,x$, donc $u_C = f(t)$ est une droite linéaire.

*Graphique : $u_C$ (V) en fonction de $t$ (s) : droite croissante passant par l'origine.*

> **Rq :** $u_R = RI = \text{cte}$, car $R$ et $I$ ont deux valeurs constantes.

*Graphique : $u_R$ (V) en fonction de $t$ (s) : droite horizontale.*

**Qst 4 : En déduire l'allure de $u_G(t)$**

D'après la loi des mailles :
$$u_C + u_R - u_G = 0 \Rightarrow u_G = u_C + u_R \Rightarrow u_G = \dfrac{I}{C}\,t + RI$$

de la forme $y = a\,x + b$, donc $u_G(t)$ est une droite affine, tel que :
$$\begin{cases} a = \dfrac{I}{C} & \text{(la pente)} \\ b = RI & \text{(ordonnée à l'origine)} \end{cases}$$

*Graphique : $u_G$ (V) en fonction de $t$ (s) : droite croissante qui coupe l'axe des ordonnées en $b = RI$.*

> **Rq :** on remarque que $u_C(t)$ et $u_G(t)$ ont la même pente $a = \dfrac{I}{C}$, donc $u_C(t)$ et $u_G(t)$ sont deux droites parallèles.

*Graphique : sur les mêmes axes, $u_G$ (vert, part de $b = RI$), $u_C$ (rouge, part de 0, parallèle à $u_G$) et $u_R$ (noir, horizontale à $RI$).*

**Qst 5 : Déterminer l'expression de l'énergie emmagasinée par le condensateur :**

$$\boxed{E_C = \dfrac{1}{2}\,C\,u_C^2} \quad ♡$$

On a $u_C = \dfrac{q}{C} \Rightarrow E_C = \dfrac{1}{2}\,C\left(\dfrac{q}{C}\right)^2$

$$\boxed{E_C = \dfrac{1}{2C}\,q^2} \quad ♡$$

On a aussi $c = \dfrac{q}{c}$ (coquille ? il faut lire $C = \dfrac{q}{u_C}$) $\Rightarrow E_C = \dfrac{u_C}{2q} \cdot q^2$

$$\boxed{E_C = \dfrac{1}{2}\,q\,u_C} \quad ♡$$

**Qst 6 : Définir la tension de claquage et donner son expression :**

- La tension de claquage est la plus petite tension qui provoque une étincelle entre les deux armatures du condensateur et peut provoquer sa détérioration.

$$\boxed{U_C(\text{claquage}) = U_{C\max}} \quad ♡$$

$$\Rightarrow U_C(\text{claquage}) = \dfrac{Q_{\max}}{C} \Rightarrow U_C(\text{claquage}) = \dfrac{I \times t_{\max}}{C}$$

## Charge et décharge du condensateur à l'aide d'un générateur de tension

- Le générateur de tension délivre un courant électrique variable et a une tension constante :
$$\begin{cases} I = \dfrac{dq}{dt} \\ u_G(t) = E = \text{constante} \end{cases}$$
- $E$ est la f.e.m (force électromotrice) du générateur.
- Dans ce cas on parle de la réponse d'un dipôle RC à un **échelon de tension**, qui est la charge progressive du condensateur (n'est pas instantanée).

**Schéma du montage :** *générateur de tension, commutateur à deux positions ① et ②, résistor $R_1$, condensateur $C$ (armatures A et B) et ampèremètre A. En position ① le générateur est dans le circuit ; en position ② le dipôle RC est fermé sur lui-même.*

- position 1 : charge du condensateur
- position 2 : décharge du condensateur

À $t = 0$, le condensateur est déchargé ($u_C(0) = 0$) ; on met le commutateur K sur la position 1 : $u_C(t)$ augmente exponentiellement jusqu'à atteindre sa valeur maximale ($u_C = E$), puis on décharge le condensateur lorsque K est sur la position 2.

## Charge du condensateur

**Qst 1 : Identifier les courbes de $u_C(t)$ et $u_G(t)$.**

*Graphique : $u$ (V) en fonction de $t$ (s) ; $u_G = E$ est une droite horizontale (vert) ; $u_C$ (rouge) part de 0 et tend vers $E$.*

- À $t = 0$, le condensateur est déchargé, donc $u_C(0) = 0$.
- Il s'agit d'un générateur de tension, donc $u_G = E = \text{cte}$.

**Qst 2 : Déterminer l'équation différentielle relative à $q(t)$, puis celle relative à $u_C(t)$.**

D'après la loi des mailles :
$$u_R + u_C - E = 0 \Rightarrow Ri + u_C = E$$
avec $i = \dfrac{dq}{dt}$ et $u_C = \dfrac{q}{C}$ :
$$R\,\dfrac{dq}{dt} + \dfrac{q}{C} = E$$
$$\boxed{\dfrac{dq}{dt} + \dfrac{q}{RC} = \dfrac{E}{R}}$$

D'après la loi des mailles :
$$u_R + u_C - E = 0 \Rightarrow Ri + u_C = E$$
avec $i = \dfrac{dq}{dt}$ et $q = C\,u_C \Rightarrow i = \dfrac{d}{dt}\left(C\,u_C\right)$ :
$$\boxed{i = C\,\dfrac{du_C}{dt}} \quad ♡$$
$$RC\,\dfrac{du_C}{dt} + u_C = E$$
$$\boxed{\dfrac{du_C}{dt} + \dfrac{u_C}{RC} = \dfrac{E}{RC}}$$

**Qst 3 : Vérifier que $u_C(t) = E\left(1 - e^{-\frac{t}{RC}}\right)$ est solution de l'équation différentielle relative à $u_C(t)$ :**

$$\dfrac{du_C}{dt} = \dfrac{d}{dt}\,E\left(1 - e^{-\frac{t}{RC}}\right) = \dfrac{d}{dt}E - \dfrac{d}{dt}\,E\,e^{-\frac{t}{RC}} = \dfrac{E}{RC}\,e^{-\frac{t}{RC}}$$

On remplace cette expression dans l'équation différentielle :
$$\dfrac{E}{RC}\,e^{-\frac{t}{RC}} + \dfrac{E\left(1 - e^{-\frac{t}{RC}}\right)}{RC} = \dfrac{E}{RC}$$
$$\dfrac{E}{RC}\,e^{-\frac{t}{RC}} + \dfrac{E}{RC} - \dfrac{E\,e^{-\frac{t}{RC}}}{RC} = \dfrac{E}{RC}$$

*(Les deux termes en $e^{-\frac{t}{RC}}$ sont surlignés : ils s'annulent.)*

$$\Rightarrow \dfrac{E}{RC} = \dfrac{E}{RC}$$

donc $u_C(t) = E\left(1 - e^{-\frac{t}{RC}}\right)$ est solution de l'équation différentielle relative à $u_C(t)$.

**Qst 4 : Donner l'allure de $u_C(t)$ et en déduire celle relative à $q(t)$ :**

$$u_C(t) = E\left(1 - e^{-\frac{t}{RC}}\right)$$
- à $t = 0 \Rightarrow u_C(0) = 0$
- à $t \to +\infty \Rightarrow u_C = E$

*Graphique : $u_C$ (V) en fonction de $t$ (s) : courbe croissante partant de 0 et tendant vers l'asymptote horizontale $u_C = E$.*

- $q = C\,u_C$ : $q$ et $u_C$ sont proportionnelles et par suite ils ont la même allure.

$$\boxed{q = C\,E\left(1 - e^{-\frac{t}{RC}}\right)}$$

*Graphique : $q$ en fonction de $t$ (s) (axe noté « $q$ (V) », coquille ? l'unité de $q$ est le coulomb C) : courbe croissante partant de 0 et tendant vers l'asymptote en pointillés $q = CE$.*

**Qst 5 : Déterminer l'équation différentielle relative à $i(t)$, puis celle relative à $u_R(t)$ :**

D'après la loi des mailles :
$$u_R + u_C - E = 0 \Rightarrow Ri + u_C = E$$
On dérive à gauche et à droite :
$$R\,\dfrac{di}{dt} + \dfrac{du_C}{dt} = \dfrac{dE}{dt}$$
or $i = C\,\dfrac{du_C}{dt} \Rightarrow \dfrac{du_C}{dt} = \dfrac{i}{C}$
$$R\,\dfrac{di}{dt} + \dfrac{i}{C} = 0$$
$$\boxed{\dfrac{di}{dt} + \dfrac{i}{RC} = 0}$$

\* On multiplie à gauche et à droite par $R$ :
$$R\,\dfrac{di}{dt} + \dfrac{Ri}{RC} = 0$$
$$\boxed{\dfrac{du_R}{dt} + \dfrac{u_R}{RC} = 0}$$

**Qst 6 : Déduire les expressions de $u_R(t)$ et $i(t)$ à partir de celle de $u_C(t)$, puis donner leurs allures.**

D'après la loi des mailles :
$$u_R + u_C - E = 0 \Rightarrow u_R = E - u_C = E - E\left(1 - e^{-\frac{t}{RC}}\right) = E - E + E\,e^{-\frac{t}{RC}}$$
$$\boxed{u_R = E\,e^{-\frac{t}{RC}}}$$

or $u_R = Ri \Rightarrow i = \dfrac{u_R}{R} = \dfrac{E}{R}\,e^{-\frac{t}{RC}}$
$$\boxed{i = \dfrac{E}{R}\,e^{-\frac{t}{RC}}}$$

> **Rq :** $u_R = Ri$, donc $u_R$ et $i$ sont proportionnelles et par suite ils ont la même allure.

*Graphiques : $u_R$ (V) en fonction de $t$ (s) part de $E$ et décroît vers 0 ; $i$ (A) en fonction de $t$ (s) part de $\dfrac{E}{R}$ et décroît vers 0.*

**Qst 7 : Donner le nom, la définition et la signification physique de la constante $\tau$ (tau) :**

- **Nom :** c'est la constante de temps.
- **Définition :** c'est une grandeur physique qui nous renseigne sur la rapidité de la charge et de la décharge du condensateur.
- **Signification physique :** c'est le temps nécessaire pour que le condensateur atteigne 63 % de sa charge maximale ($u_C = 63\,\%\,E$).

**Qst 8 : Déterminer la valeur de $\tau$ par trois méthodes :**

1. Par le calcul :
$$\boxed{\tau = RC} \quad ♡$$

2. La méthode de la tangente : $\tau$ est l'abscisse de l'intersection de la tangente à l'origine à la courbe avec la tangente horizontale.

*Graphique : $u_C$ (V) en fonction de $t$ (s) ; la tangente à l'origine (droite verte) coupe l'asymptote horizontale $u_C = E$ en un point d'abscisse $\tau$ (pointillés).*

3. À $t = \tau$ :
$$u_C(\tau) = E\left(1 - e^{-\frac{\tau}{\tau}}\right) = E\left(1 - e^{-1}\right)$$
avec $e^{-1} \simeq 0{,}37$
$$u_C(\tau) = 0{,}63\,E$$
\* On projette sur la courbe et on dégage la valeur de $\tau$.

*Graphique : $u_C$ (V) en fonction de $t$ (s) ; on repère $0{,}63\,E$ sur l'axe des ordonnées, on projette sur la courbe puis sur l'axe des temps : abscisse $\tau$. Asymptote en pointillés à $E$.*

## Décharge du condensateur

**Qst 9 : Déterminer l'équation différentielle relative à $q(t)$, puis celle relative à $u_C(t)$.**

D'après la loi des mailles :
$$u_R + u_C = 0 \Rightarrow Ri + u_C = 0$$
avec $i = \dfrac{dq}{dt}$ et $u_C = \dfrac{q}{C}$ :
$$R\,\dfrac{dq}{dt} + \dfrac{q}{C} = 0$$
$$\boxed{\dfrac{dq}{dt} + \dfrac{q}{RC} = 0}$$

D'après la loi des mailles :
$$u_R + u_C = 0 \Rightarrow Ri + u_C = 0$$
avec $i = \dfrac{dq}{dt}$ et $q = C\,u_C \Rightarrow i = \dfrac{d}{dt}\left(C\,u_C\right)$ :
$$\boxed{i = C\,\dfrac{du_C}{dt}} \quad ♡$$
$$RC\,\dfrac{du_C}{dt} + u_C = 0$$
$$\boxed{\dfrac{du_C}{dt} + \dfrac{u_C}{RC} = 0}$$

**Qst 10 : Vérifier que $u_C(t) = E\,e^{-\frac{t}{\tau}}$ est solution de l'équation différentielle relative à $u_C(t)$ :**

$$\dfrac{du_C}{dt} = \dfrac{d}{dt}\,E\,e^{-\frac{t}{\tau}} = -\dfrac{E}{\tau}\,e^{-\frac{t}{\tau}}$$

On remplace cette expression dans l'équation différentielle :
$$-\dfrac{E}{\tau}\,e^{-\frac{t}{\tau}} + \dfrac{E\,e^{-\frac{t}{\tau}}}{RC} = 0 \Rightarrow -\dfrac{E}{\tau}\,e^{-\frac{t}{\tau}} = -\dfrac{E\,e^{-\frac{t}{\tau}}}{RC} \Rightarrow \dfrac{1}{\tau} = \dfrac{1}{RC} \Rightarrow \tau = RC$$

donc $u_C(t) = E\,e^{-\frac{t}{\tau}}$ est solution de l'équation différentielle relative à $u_C(t)$.

**Qst 11 : Donner l'allure de $u_C(t)$ et en déduire celle relative à $q(t)$ :**

$$u_C(t) = E\,e^{-\frac{t}{\tau}}$$
- à $t = 0 \Rightarrow u_C(0) = E$
- à $t \to +\infty \Rightarrow u_C = 0$

*Graphique : $u_C$ (V) en fonction de $t$ (s) : courbe décroissante partant de $E$ et tendant vers 0.*

- $q = C\,u_C = C\,E\,e^{-\frac{t}{\tau}}$

*Graphique : $q$ en fonction de $t$ (s) (axe noté « $q$ (V) », coquille ? unité C) : courbe décroissante partant de $CE$ et tendant vers 0.*

**Qst 12 : Déterminer l'équation différentielle relative à $i(t)$, puis celle relative à $u_R(t)$ :**

D'après la loi des mailles :
$$u_R + u_C = 0 \Rightarrow Ri + u_C = 0$$
On dérive à gauche et à droite :
$$R\,\dfrac{di}{dt} + \dfrac{du_C}{dt} = 0$$
or $i = C\,\dfrac{du_C}{dt} \Rightarrow \dfrac{du_C}{dt} = \dfrac{i}{C}$
$$R\,\dfrac{di}{dt} + \dfrac{i}{C} = 0$$
$$\boxed{\dfrac{di}{dt} + \dfrac{i}{RC} = 0}$$

\* On multiplie à gauche et à droite par $R$ :
$$R\,\dfrac{di}{dt} + \dfrac{Ri}{RC} = 0$$
$$\boxed{\dfrac{du_R}{dt} + \dfrac{u_R}{RC} = 0}$$

**Qst 13 : Déduire les expressions de $u_R(t)$ et $i(t)$ à partir de celle de $u_C(t)$, puis donner leurs allures.**

D'après la loi des mailles :
$$u_R + u_C = 0 \Rightarrow u_R = -u_C$$
$$\Rightarrow \boxed{u_R = -E\,e^{-\frac{t}{\tau}}}$$

\* $u_R = Ri \Rightarrow i = \dfrac{u_R}{R}$
$$\boxed{i = -\dfrac{E}{R}\,e^{-\frac{t}{\tau}}}$$

*Graphiques : $u_R$ (V) en fonction de $t$ (s) part de $-E$ et croît vers 0 ; $i$ (A) en fonction de $t$ (s) part de $-\dfrac{E}{R}$ et croît vers 0 (courbes sous l'axe des temps).*

## Charge du condensateur dans un circuit contenant deux résistors

**Qst 14 : Déterminer l'équation différentielle relative à $u_C(t)$**

*Schéma : générateur de tension $E$ en série avec un résistor $R_1$ (tension $u_{R_1}$), le condensateur $C$ (armatures A et B) et un résistor $R_2$ ; le courant $i$ circule dans la maille. (Sur le schéma, la flèche notée $u_{R_2}$ est dessinée à côté du condensateur.)*

D'après la loi des mailles :
$$u_{R_2} + u_{R_1} + u_C = E \Rightarrow (R_2 + R_1)\,i + u_C = E$$
avec $i = C\,\dfrac{du_C}{dt}$ :
$$(R_2 + R_1)\,C\,\dfrac{du_C}{dt} + u_C = E$$
$$\boxed{\dfrac{du_C}{dt} + \dfrac{u_C}{(R_2 + R_1)\,C} = \dfrac{E}{(R_2 + R_1)\,C}}$$

On note : $\tau = (R_2 + R_1)\,C$. On peut donc conclure que :
$$\boxed{\tau = R_T\,C} \quad ♡$$
avec $R_T$ : la somme des résistances dans le circuit.

**Qst 15 : Déterminer l'équation différentielle relative à $u_{R_2}(t)$ :**

D'après la loi des mailles :
$$u_{R_2} + u_{R_1} + u_C - E = 0 \Rightarrow (R_2 + R_1)\,i + u_C = E$$
On dérive à gauche et à droite :
$$(R_2 + R_1)\,\dfrac{di}{dt} + \dfrac{du_C}{dt} = \dfrac{dE}{dt}$$
or $i = C\,\dfrac{du_C}{dt} \Rightarrow \dfrac{du_C}{dt} = \dfrac{i}{C}$
$$(R_2 + R_1)\,\dfrac{di}{dt} + \dfrac{i}{C} = 0 \Rightarrow \dfrac{di}{dt} + \dfrac{i}{(R_2 + R_1)\,C} = 0$$

\* On multiplie à gauche et à droite par $R_2$ :
$$\dfrac{d\,R_2 i}{dt} + \dfrac{R_2 i}{(R_2 + R_1)\,C} = 0$$
$$\boxed{\dfrac{du_{R_2}}{dt} + \dfrac{u_{R_2}}{(R_2 + R_1)\,C} = 0}$$

**Qst 16 : Déterminer dans ce cas l'expression de $i(t)$, puis déduire les expressions de $u_{R_2}(t)$ et $u_{R_1}(t)$ :**

$$i = C\,\dfrac{du_C}{dt} = C\,\dfrac{d}{dt}\,E\left(1 - e^{-\frac{t}{\tau}}\right) = \dfrac{CE}{\tau}\,e^{-\frac{t}{\tau}} = \dfrac{CE}{(R_2 + R_1)\,C}\,e^{-\frac{t}{\tau}}$$
$$\Rightarrow \boxed{i = \dfrac{E}{(R_2 + R_1)\,C}\,e^{-\frac{t}{\tau}}}$$
(coquille ? après simplification par $C$ on obtient $i = \dfrac{E}{R_2 + R_1}\,e^{-\frac{t}{\tau}}$ ; le $C$ restant au dénominateur est en trop, ici et dans les deux formules suivantes)

- $u_{R_2} = R_2\,i$ :
$$\boxed{u_{R_2} = R_2\,\dfrac{E}{(R_2 + R_1)\,C}\,e^{-\frac{t}{\tau}}}$$
- $u_{R_1} = R_1\,i$ :
$$\boxed{u_{R_1} = R_1\,\dfrac{E}{(R_2 + R_1)\,C}\,e^{-\frac{t}{\tau}}}$$

**Qst 17 : Tracer dans ce cas les courbes de $u_C(t)$, $u_{R_1}(t)$ et $u_{R_2}(t)$**

*Graphique : $u_C$ (V), $u_{R_1}$ (V), $u_{R_2}$ (V) en fonction de $t$ (s). Droite horizontale à $E$ ; $u_C$ (rouge) croît de 0 vers $E$ ; $u_{R_1}$ (bleu) décroît de $U_{R_1 m}$ vers 0 ; $u_{R_2}$ (violet) décroît de $U_{R_2 m}$ (plus petit que $U_{R_1 m}$ sur le dessin) vers 0.*

## Charge et décharge du condensateur à l'aide d'un GBF (tension en créneaux)

*Graphique : $u_G$ (V), $u_C$ (V) en fonction de $t$ (s). $u_G$ (rouge) vaut une valeur constante de $0$ à $\dfrac{T}{2}$ puis 0 ; $u_C$ (vert) croît pendant la **charge** ($0 \to \dfrac{T}{2}$) puis décroît vers 0 pendant la **décharge** (après $\dfrac{T}{2}$). $T$ : la période du GBF.*

**Qst 18 : Dire si le condensateur atteint sa charge maximale ou non.**

On note :
- $\Delta t = 5\tau$ = la durée pour que le condensateur se charge complètement.
- $\dfrac{T}{2}$ = la durée au bout de laquelle la tension $u_G = E$ (non nulle).

- Si $5\tau \leq \dfrac{T}{2}$ : ⇒ le condensateur sera complètement chargé.
- Si $5\tau > \dfrac{T}{2}$ : ⇒ le condensateur ne sera pas complètement chargé.

**Qst 19 : Déterminer la condition sur la fréquence du GBF pour que le condensateur se charge complètement :**

\* Il faut que :
$$\dfrac{T}{2} \geq 5\tau \quad \text{avec} \quad T = \dfrac{1}{N}$$
$$\dfrac{1}{2N} \geq 5\tau \Rightarrow 2N \leq \dfrac{1}{5\tau}$$
$$\boxed{N \leq \dfrac{1}{10\,\tau}}$$

## Les unités dans ce chapitre

| Grandeur | Unité |
|---|---|
| $C$ | Farad (F) |
| $R$ | ohm ($\Omega$) |
| $u_G$, $u_R$, $u_C$, $E$ | volt (V) |
| $i$ | Ampère (A) |
| $t$ | seconde (s) |
| $\tau$ | seconde (s) |
| $q$ | Coulomb (C) |
| $T$ | seconde (s) |
| $N$ | Hertz (Hz) |

- $1 \text{ mF}$ (milli) $= 10^{-3} \text{ F}$
- $1\ \mu\text{F}$ (micro) $= 10^{-6} \text{ F}$
- $1 \text{ nF}$ (nano) $= 10^{-9} \text{ F}$

## On résume : $u_C(t)$ et $q(t)$

| | Charge | Décharge |
|---|---|---|
| $u_C(t)$ | $u_C(t) = E\left(1 - e^{-\frac{t}{\tau}}\right)$ — courbe croissante de 0 vers $E$ (asymptote $E$) | $u_C(t) = E\,e^{-\frac{t}{\tau}}$ — courbe décroissante de $E$ vers 0 |
| $q(t)$ | $q(t) = CE\left(1 - e^{-\frac{t}{\tau}}\right)$ — courbe croissante de 0 vers $CE$ (asymptote en pointillés) | $q(t) = CE\,e^{-\frac{t}{\tau}}$ — courbe décroissante de $CE$ vers 0 |

*(Sur les graphiques, l'axe de $q$ est noté « $q$ (V) » — coquille ? l'unité de $q$ est le coulomb.)*

## On résume : $u_R(t)$ et $i(t)$

| | Charge | Décharge |
|---|---|---|
| $u_R(t)$ | $u_R(t) = E\,e^{-\frac{t}{\tau}}$ — décroît de $E$ vers 0 | $u_R(t) = -E\,e^{-\frac{t}{\tau}}$ — croît de $-E$ vers 0 (sous l'axe) |
| $i(t)$ | $i(t) = \dfrac{E}{R}\,e^{-\frac{t}{\tau}}$ — décroît de $\dfrac{E}{R}$ vers 0 | $i(t) = -\dfrac{E}{R}\,e^{-\frac{t}{\tau}}$ — croît de $-\dfrac{E}{R}$ vers 0 (sous l'axe) |

*La page 41 est la couverture arrière (Magazines, adresses des locaux), sans contenu de cours.*
