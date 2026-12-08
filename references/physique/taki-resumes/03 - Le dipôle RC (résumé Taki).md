# Le dipôle RC — résumé Taki
> Source : 03 - Le dipôle RC - Fiche Méthode - Le dipôle RC (2).pdf (Taki Academy)

*Page de garde : « Physique — Réponse d'un dipôle RC à un échelon de tension — Fiche Méthode » (Taki Academy, Magazines). Fiche manuscrite, titre de la page 1 : « Résumé : Le dipôle RC ». L'autre PDF de ce chapitre sur Taki (« Le Dipôle RC : Questions/Réponses ») est le même fichier que celui du chapitre 1 : voir « 01 - Le condensateur (résumé Taki).md ».*

## Réponse d'un dipôle RC à un échelon de tension

**Échelon de tension :** c'est une tension qui passe brutalement de 0 V à une valeur constante $E$.

*Graphique : tension (axe noté « N », coquille ? on attend $u$) nulle puis qui saute brusquement à la valeur $E$ et reste constante.*

**Réponse d'un dipôle :** comportement de la tension aux bornes du dipôle suite à l'application d'une tension.

### Étude expérimentale

*Schéma : générateur de tension $E$, interrupteur K, résistor $R$ (tension $u_R$) et condensateur $C$ (tension $u_C$) en série ; courant $i$.*

*Graphique : $u_C$ en fonction de $t$ : courbe croissante qui part de 0 et tend vers l'asymptote en pointillés $E$. Une ligne verticale en pointillés sépare le **régime transitoire** (montée de $u_C$) du **régime permanent** ($u_C = E$).*

### Étude théorique

**Question :** Établir l'équation différentielle en fonction de : $u_C$, $q$ ou $i$.

**Démarche :**
1. Représenter le courant et les tensions par des flèches.
2. $$\begin{cases} u_R = R \cdot i \\ i = \dfrac{dq}{dt} \Rightarrow q = \displaystyle\int i\,dt \\ q = C \cdot u_C \end{cases}$$
3. Appliquer la loi des mailles.

*Schéma : générateur $E$, commutateur K (positions 1 et 2), résistor $R$ ($u_R$), condensateur $C$ ($u_C$) ; sens de parcours de la maille indiqué par une flèche « + ».*

$$E - u_R - u_C = 0 \quad (K = 1) \Rightarrow \boxed{u_R + u_C = E}$$

#### Équation différentielle en fonction de $u_C$ :

$$u_R + u_C = E \Rightarrow Ri + u_C = E \Rightarrow R\,\dfrac{dq}{dt} + u_C = E \Rightarrow R \cdot \dfrac{d\,C u_C}{dt} + u_C = E$$

> ⚠ $u_R = Ri$ ; $i = \dfrac{dq}{dt}$ ; $q = C \cdot u_C$

$$\Rightarrow \left(RC\,\dfrac{du_C}{dt} + u_C = E\right) \times \dfrac{1}{RC}$$

$$\boxed{\dfrac{du_C}{dt} + \dfrac{1}{RC} \cdot u_C = \dfrac{E}{RC}} \quad ⚠$$

#### Équation différentielle en fonction de $q$ :

$$u_R + u_C = E \Rightarrow Ri + \dfrac{q}{C} = E \Rightarrow \left(R \cdot \dfrac{dq}{dt} + \dfrac{q}{C} = E\right) \times \dfrac{1}{R}$$

$$\Rightarrow \boxed{\dfrac{dq}{dt} + \dfrac{q}{RC} = \dfrac{E}{R}} \quad ⚠$$

#### Équation différentielle en fonction de $i$ :

$$u_R + u_C = E \Rightarrow Ri + u_C = E \Rightarrow Ri + \dfrac{q}{C} = E$$
$$\Rightarrow \dfrac{d}{dt}\left(R \cdot i + \dfrac{1}{C} \cdot \int i\,dt\right) = \dfrac{dE}{dt} \quad \text{(on dérive cette équation)}$$
$$\Rightarrow \left(R \cdot \dfrac{di}{dt} + \dfrac{1}{C} \cdot i = 0\right) \times \dfrac{1}{R}$$

$$\Rightarrow \boxed{\dfrac{di}{dt} + \dfrac{1}{RC} \cdot i = 0} \quad ⚠$$

#### Équation différentielle en fonction de $u_R$ :

$$u_R + u_C = E \Rightarrow u_R + \dfrac{q}{C} = E$$
$$\Rightarrow \dfrac{d\left(u_R + \dfrac{1}{C}\displaystyle\int i\,dt\right)}{dt} = \dfrac{dE}{dt} \quad \text{(on dérive l'équation)}$$
$$\Rightarrow \dfrac{du_R}{dt} + \dfrac{1}{C} \cdot i = 0$$

$$\Rightarrow \boxed{\dfrac{du_R}{dt} + \dfrac{1}{RC} \cdot u_R = 0}$$

### Solution de l'équation différentielle :

$$\dfrac{du_C}{dt} + \dfrac{1}{RC}\,u_C = \dfrac{E}{RC}$$

$u_C(t)$ est la solution de l'équation différentielle ; elle s'écrit sous la forme :

$$\boxed{u_C(t) = A\,e^{-\alpha t} + B}$$

$A$, $B$ et $\alpha$ sont des constantes.

**Question ?** Déterminer $A$, $B$ et $\alpha$.

> ⚠ $u_C(t)$ a une forme exponentielle.

**Caractéristiques de la fonction $e^t$ :**
1. $e^0 = 1$
2. $\dfrac{d\,e^{at}}{dt} = \left(e^{at}\right)' = a \cdot e^{at}$
3. $e^{+\infty} = +\infty$
4. $e^{-\infty} = 0$

$$\boxed{\dfrac{du_C}{dt} + \dfrac{1}{RC} \cdot u_C = \dfrac{E}{RC}} \quad \text{: c'est l'équation différentielle en fonction de } u_C$$

**① Déterminer $A$, $B$ et $\alpha$**

$$u_C(t) = A\,e^{-\alpha t} + B$$

**1 – Conditions aux limites (à $t = 0$ et à $t = +\infty$)**

À $t = 0$, le condensateur est déchargé : $u_C(t) = 0$.
$$u_C(t = 0) = 0 \Rightarrow A\,e^0 + B = 0 \Rightarrow A + B = 0 \Rightarrow \boxed{A = -B}$$

À $t \to +\infty$, le condensateur est totalement chargé, donc $u_C = E$.
$$u_C(t \to +\infty) = E \text{ d'où } A\,e^{-\alpha t} + B = E \quad (e^{-\alpha t} \to 0) \Rightarrow \boxed{B = E}$$

donc $\begin{cases} B = E \\ A = -E \end{cases}$, d'où $u_C(t) = -E\,e^{-\alpha t} + E$

$$\boxed{u_C(t) = E\left(1 - e^{-\alpha t}\right)}$$

**2 – Calculer $\dfrac{du_C}{dt}$**

$$\dfrac{du_C}{dt} = \left(E - E\,e^{-\alpha t}\right)' = 0 - \left(E\,e^{-\alpha t}\right)' = \alpha\,E\,e^{-\alpha t}$$

$$\boxed{\dfrac{du_C}{dt} = \alpha\,E\,e^{-\alpha t}}$$

**3 – On remplace dans l'équation différentielle :**

$$\dfrac{du_C}{dt} + \dfrac{1}{RC} \cdot u_C = \dfrac{E}{RC} \Rightarrow \alpha\,E\,e^{-\alpha t} + \dfrac{E}{RC}\left(1 - e^{-\alpha t}\right) = \dfrac{E}{RC}$$

*(Sur la fiche, les $E$ sont barrés : on simplifie par $E$.)*

$$\Rightarrow \alpha\,e^{-\alpha t} + \dfrac{1}{RC} - \dfrac{1}{RC}\,e^{-\alpha t} = \dfrac{1}{RC}$$
$$\Rightarrow e^{-\alpha t} \cdot \left(\alpha - \dfrac{1}{RC}\right) = 0 \quad \left(e^{-\alpha t} \neq 0\right)$$

d'où $\alpha - \dfrac{1}{RC} = 0$, donc
$$\boxed{\alpha = \dfrac{1}{RC} = \dfrac{1}{\tau}}$$

**Conclusion :**
$$\boxed{u_C(t) = E\left(1 - e^{-\frac{t}{\tau}}\right)}$$
est la solution de l'équation différentielle $\dfrac{du_C}{dt} + \dfrac{1}{RC}\,u_C = \dfrac{E}{RC}$.

## La constante de temps ($\tau$)

**Définition :** on définit la constante de temps $\tau$ comme une grandeur qui caractérise la rapidité de la charge du condensateur d'un dipôle RC.

$$\boxed{\tau = RC} \quad ⚠$$

$\tau$ en (s) (un temps), $R$ en ($\Omega$), $C$ en (F).

**$\tau$ peut être déterminée par :**
1. un calcul direct → A.N. : $\tau = R \cdot C$
2. méthode graphique : la tangente à l'origine ; la méthode de 63 %.

### Méthode de 63 %

$$u_C(t) = E\left(1 - e^{-\frac{t}{\tau}}\right)$$

Si $t = \tau$ alors $u_C(\tau) = E\left(1 - e^{-\frac{\tau}{\tau}}\right) = E\left(1 - e^{-1}\right) = 0{,}63 \cdot E$ (avec $e^{-1} \approx 0{,}37$)

d'où
$$\boxed{u_C = 0{,}63 \cdot E}$$

**Exemple :** si $E = 5$ V :
$$u_C(t = \tau) = 0{,}63\,E = 0{,}63 \times 5 \Rightarrow \boxed{u_C(t = \tau) = 3{,}15 \text{ V}}$$

*Graphique : $u_C$ en fonction de $t$ ; asymptote $E = 5$ V (100 %) ; on lit 3,15 V sur l'axe des ordonnées, on projette sur la courbe puis sur l'axe des temps : $\tau$ (graduations 0, 10, 20 ; $\tau$ tombe sur 20).*

**Conclusion :** à $\tau$, le condensateur se charge de 3,15 V, c.-à-d. 63 % de sa charge complète (5 V), donc
$$\boxed{\tau = 20 \text{ ms}}$$

### Méthode de la tangente

1. On trace la tangente à la courbe à l'origine (c.-à-d. au point de démarrage de la courbe).
2. L'intersection de la tangente avec l'asymptote $E$ est un point $A$.
3. On projette le point $A$ sur l'axe des temps $t$ pour trouver directement le point $\tau$.

*Graphique : $u_C$ en fonction de $t$ ; la tangente à l'origine (verte) coupe l'asymptote $E = 5$ V au point $A$ ; la projection de $A$ sur l'axe des temps donne $\tau$ (graduation 20, après 10).*

> **Remarque ⚠**
> Déterminer la valeur de $\tau$ à partir de la courbe $u_R(t)$ (même cas pour $i(t)$).
>
> On sait que $u_R(t) + u_C(t) = E$ (d'après la loi des mailles).
> D'où, à $t = \tau$ : $u_R(\tau) = E - u_C(\tau) = E - 0{,}63 \cdot E$
> $$\boxed{u_R(\tau) = 0{,}37 \cdot E}$$
>
> *Graphique : $u_R$ en fonction de $t$ : courbe décroissante partant de $E$ ; on lit $0{,}37\,E$ sur l'axe des ordonnées et on projette : $\tau$ (graduation 20).*
>
> **Conclusion :** à $\tau$, la tension aux bornes du résistor est $\boxed{u_R = 0{,}37\,E}$.

## Décharge du condensateur

*Schéma : même circuit avec le commutateur K sur la position 2 : le générateur $E$ est hors circuit, le dipôle RC ($R$, $u_R$ ; $C$, $u_C$) est fermé sur lui-même ; sens de parcours « + ».*

### Allure de la courbe $u_C(t)$ :

- à $t = 0$ s, $u_C(t) = E$
- à $t \to +\infty$, $u_C(t) = 0$ V

*Graphique : $u_C$ (V) en fonction de $t$ (s) : courbe décroissante de $E$ vers 0.*

### Allure de la courbe $u_R(t)$ :

- à $t = 0$ s, $u_R(t) = -E$
- à $t \to +\infty$, $u_R(t) = 0$ V

*Graphique : $u_R$ (V) en fonction de $t$ (s) : courbe croissante de $-E$ vers 0 (sous l'axe des temps).*

*La page 13 est la couverture arrière (Magazines, adresses des locaux), sans contenu de cours.*
