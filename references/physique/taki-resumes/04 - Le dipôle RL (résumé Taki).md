# Le dipôle RL — résumé Taki
> Source : 04 - Le dipôle RL - le Dipôle RL.pdf (Taki Academy)

*Page de garde : « Physique — Classe : 4ème Informatique — Chapitre : Le Dipôle RL » (Taki Academy, Magazines). Fiche manuscrite.*

## Le schéma du circuit

*Schéma : générateur de tension $E$, commutateur à deux positions 1 et 2, bobine $(L, r)$ et résistor $R$ en série. En position 1 le générateur alimente la bobine et le résistor ; en position 2 la bobine et le résistor forment une maille sans générateur.*

- position 1 : établissement du courant
- position 2 : rupture du courant.

**Qst 1 : Établir l'équation différentielle relative à $i(t)$ :**

**Position 1 :** *(schéma : $E$, courant $i$, bobine de tension $u_b$, résistor de tension $u_R$)*

D'après la loi des mailles :
$$u_b + u_R - E = 0 \Rightarrow u_b + u_R = E$$
$$\Rightarrow L\,\dfrac{di}{dt} + ri + Ri = E \Rightarrow L\,\dfrac{di}{dt} + (r + R)\,i = E \Rightarrow \dfrac{di}{dt} + \dfrac{(r + R)}{L}\,i = \dfrac{E}{L}$$
$$\Rightarrow \boxed{\dfrac{di}{dt} + \dfrac{1}{\tau}\,i = \dfrac{E}{L}} \quad \text{avec} \quad \tau = \dfrac{L}{(r + R)}$$

**Position 2 :** *(schéma : bobine $(L, r)$ de tension $u_b$ et résistor $R$ de tension $u_R$ en série, courant $i$)*

Loi des mailles :
$$u_b + u_R = 0 \Rightarrow L\,\dfrac{di}{dt} + ri + Ri = 0 \Rightarrow L\,\dfrac{di}{dt} + (r + R)\,i = 0$$
$$\Rightarrow \boxed{\dfrac{di}{dt} + \dfrac{1}{\tau}\,i = 0} \quad \text{avec} \quad \tau = \dfrac{L}{R + r}$$

**Qst 2 : Vérifier la solution de l'équation différentielle**

**Position 1 :**
$$\boxed{i(t) = I_0\left(1 - e^{-\frac{t}{\tau}}\right)} \quad \text{avec} \quad \boxed{I_0 = \dfrac{E}{R + r}}$$

$$\dfrac{d}{dt}\,i + \dfrac{1}{\tau}\,i = \dfrac{E}{L}$$
$$\Rightarrow \dfrac{d}{dt}\,I_0\left(1 - e^{-\frac{t}{\tau}}\right) + \dfrac{1}{\tau}\,I_0\left(1 - e^{-\frac{t}{\tau}}\right) = \dfrac{E}{L}$$
$$\Rightarrow \underbrace{\dfrac{d}{dt}I_0}_{0} - \dfrac{d}{dt}\,I_0\,e^{-\frac{t}{\tau}} + \dfrac{I_0}{\tau} - \dfrac{I_0}{\tau}\,e^{-\frac{t}{\tau}} = \dfrac{E}{L}$$
$$\Rightarrow \dfrac{I_0}{\tau}\,e^{-\frac{t}{\tau}} + \dfrac{I_0}{\tau} - \dfrac{I_0}{\tau}\,e^{-\frac{t}{\tau}} = \dfrac{E}{L}$$
*(les deux termes en $e^{-\frac{t}{\tau}}$ sont barrés : ils s'annulent)*
$$\Rightarrow \dfrac{I_0}{\tau} = \dfrac{E}{L} \Rightarrow I_0 = \dfrac{\tau E}{L} = \dfrac{L}{R + r}\,\dfrac{E}{L}$$
*(sur la fiche, « $\tau E$ » est écrit « $2E$ », le $\tau$ ressemblant à un 2 ; les $L$ sont barrés)*
$$\Rightarrow \boxed{I_0 = \dfrac{E}{R + r}}$$

⇒ donc $i(t) = I_0\left(1 - e^{-\frac{t}{\tau}}\right)$ est solution de l'équation différentielle.

**Position 2 :**
$$\dfrac{d}{dt}\,i + \dfrac{1}{\tau}\,i = 0 \;;\; \boxed{i(t) = I_0\,e^{-\frac{t}{\tau}}}$$

$$\dfrac{d}{dt}\,i(t) = \dfrac{d}{dt}\,I_0\,e^{-\frac{t}{\tau}} = -\dfrac{I_0}{\tau}\,e^{-\frac{t}{\tau}}$$
$$\Rightarrow \dfrac{d}{dt}\,i + \dfrac{1}{\tau}\,i = -\dfrac{I_0}{\tau}\,e^{-\frac{t}{\tau}} + \dfrac{I_0}{\tau}\,e^{-\frac{t}{\tau}} = 0.$$

⇒ $i(t) = I_0\,e^{-\frac{t}{\tau}}$ est une solution de l'équation différentielle.

**Qst 3 : Tracer l'allure de $i(t)$ :**

**Position 1 :** $i(t) = I_0\left(1 - e^{-\frac{t}{\tau}}\right)$
- $t \to 0 \Rightarrow i(0) = 0$
- $t \to +\infty \Rightarrow i(+\infty) = I_0$

*Graphique : $i(t)$ croissante de 0 vers l'asymptote en pointillés $I_0$ ; on repère $0{,}63\,I$ en ordonnée, dont la projection donne $\tau$ en abscisse.*

**Position 2 :** $i(t) = I_0\,e^{-\frac{t}{\tau}}$
- $t \to 0 \Rightarrow i(0) = I$
- $t \to +\infty \Rightarrow i(+\infty) = 0$

*Graphique : $i(t)$ décroissante de $I_0$ vers 0 ; on repère $0{,}37\,I$ en ordonnée, dont la projection donne $\tau$ en abscisse.*

**Qst 4 : Établir l'équation différentielle relative à $u_R(t)$ :**

**Position 1 :** D'après la loi des mailles :
$$u_b + u_R - E = 0 \Rightarrow L\,\dfrac{di}{dt} + (r + R)\,i = E \Rightarrow \dfrac{di}{dt} + \dfrac{(r + R)}{L}\,i = \dfrac{E}{L}$$
On multiplie par $R$ ($\times R$ des deux côtés) :
$$\boxed{\dfrac{du_R}{dt} + \dfrac{(r + R)}{L}\,u_R = \dfrac{RE}{L}}$$

**Position 2 :** Loi des mailles :
$$u_b + u_R = 0 \Rightarrow L\,\dfrac{di}{dt} + (r + R)\,i = 0$$
On multiplie par $R$ ($\times R$ des deux côtés) :
$$\dfrac{du_R}{dt} + \dfrac{(r + R)}{L}\,u_R = 0$$

*(Sur la fiche, la ligne intermédiaire de la position 2 est écrite sans diviser par $L$ ; la division par $L$ est implicite.)*

**Qst 5 : En déduire celle relative à $u_b(t)$ :**

$$\boxed{\dfrac{du_R}{dt} + \dfrac{(r + R)}{L}\,u_R = \dfrac{RE}{L}}$$

D'après la loi des mailles : $u_R = E - u_b$
$$\Rightarrow \dfrac{d}{dt}\left(E - u_b\right) + \dfrac{R + r}{L}\left(E - u_b\right) = \dfrac{RE}{L}$$
$$\Rightarrow \underbrace{\dfrac{dE}{dt}}_{0} - \dfrac{du_b}{dt} + \dfrac{R + r}{L}\,E - \dfrac{R + r}{L}\,u_b = \dfrac{RE}{L}$$
$$\Rightarrow -\dfrac{du_b}{dt} - \dfrac{R + r}{L}\,u_b = \dfrac{RE}{L} - \dfrac{R + r}{L}\,E$$
$$-\dfrac{du_b}{dt} - \dfrac{R + r}{L}\,u_b = \dfrac{RE - RE - rE}{L}$$
*(les deux $RE$ sont barrés)*
$$\Rightarrow \boxed{\dfrac{du_b}{dt} + \dfrac{R + r}{L}\,u_b = \dfrac{rE}{L}}$$

**Qst 6 : Établir les expressions de chacune des tensions $u_R$ et $u_b$**

**Position 1 :**
$$u_R = Ri \Rightarrow u_R = R\,I_0\left(1 - e^{-\frac{t}{\tau}}\right) \Rightarrow \boxed{u_R = R\,\dfrac{E}{R + r}\left(1 - e^{-\frac{t}{\tau}}\right)}$$

D'après la loi des mailles :
$$u_b = E - u_R = E - \dfrac{RE}{R + r}\left(1 - e^{-\frac{t}{\tau}}\right) = \dfrac{(R + r)\,E - RE\left(1 - e^{-\frac{t}{\tau}}\right)}{R + r}$$
$$\Rightarrow u_b = \dfrac{RE + rE - RE + RE\,e^{-\frac{t}{\tau}}}{R + r}$$
*(les deux $RE$ sont barrés)*
$$\boxed{u_b = \dfrac{rE}{R + r} + R\,\dfrac{E}{R + r}\,e^{-\frac{t}{\tau}}}$$

**Position 2 :**
$$u_R = Ri = R\,I_0\,e^{-\frac{t}{\tau}} = \boxed{R\,\dfrac{E}{R + r}\,e^{-\frac{t}{\tau}}}$$

Loi des mailles : $u_b + u_R = 0 \Rightarrow u_b = -u_R$
$$\boxed{u_b = -R\,\dfrac{E}{R + r}\,e^{-\frac{t}{\tau}}}$$

**Qst 7 : Tracer l'allure de $u_R$ et $u_b$**

**Position 1 :** $u_R = R\,I_0\left(1 - e^{-\frac{t}{\tau}}\right)$
- $t \to 0 \Rightarrow u_R(0) = 0$
- $t \to +\infty \Rightarrow u_R(+\infty) = R\,I_0$

*Graphique : $u_R$ croissante de 0 vers l'asymptote en pointillés $R\,I_0$.*

**Position 2 :** $u_R = R\,I_0\,e^{-\frac{t}{\tau}}$
- $t \to 0 \Rightarrow u_R(0) = R\,I_0$
- $t \to +\infty \Rightarrow u_R(+\infty) = 0$

*Graphique : $u_R$ décroissante de $R\,I_0$ vers 0.*

**L'allure de $u_b$ :**
$$\boxed{u_b = E - RI\left(1 - e^{-\frac{t}{\tau}}\right)}$$
- $t \to 0 \Rightarrow u_b(0) = E$
- $t \to +\infty \Rightarrow u_b(+\infty) = E - R\,I_0$

*Graphique (axe noté $u_L$) : courbe décroissante partant de $E$ et tendant vers l'asymptote en pointillés $r\,I_0$.*

> **Rq :** En régime permanent ($t \to +\infty$) : $i = I_0 = \text{cte}$
> $$u_b = E - RI = E - R\,\dfrac{E}{R + r} = \dfrac{(R + r)\,E - RE}{R + r} = \dfrac{rE}{R + r} = r\,I_0$$

> **Rq :** Si la bobine est purement inductive alors $r = 0$.
> - En régime permanent : $u_b = 0$
>
> *Graphique : $u_b$ décroissante de $E$ vers 0.*
>
> - Dans ce cas la bobine est appelée :
>   - purement inductive
>   - idéale
>   - de résistance négligeable
>
> On la note : $u_L = L\,\dfrac{di}{dt}$

**Qst 8 : Donner le nom, la définition et la signification physique de la constante $\tau$ (tau) :**

- **Nom :** c'est la constante de temps.
- **Définition :** c'est une grandeur physique qui nous renseigne sur la rapidité de l'établissement et de l'annulation du courant.
- **Signification physique :** c'est le temps nécessaire pour que l'intensité du courant atteigne 63 % de sa valeur maximale.

*La page 15 est la couverture arrière (Magazines, adresses des locaux), sans contenu de cours.*
