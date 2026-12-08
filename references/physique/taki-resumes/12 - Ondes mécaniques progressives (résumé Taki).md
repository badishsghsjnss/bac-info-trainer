# Ondes mécaniques progressives — résumé Taki
> Source : 12 - Ondes mécaniques progressives - Résumé 1 Les ondes mécaniques progressives.pdf (Taki Academy)
> Source : 12 - Ondes mécaniques progressives - Résumé 2 Les ondes mécaniques progressives.pdf (Taki Academy)

# Partie 1 — Résumé 1 (fiche de méthodes)

*Page de garde : « Physique — Classe : 4ème année — Chapitre : les ondes mécaniques progressives — Fiche de méthodes » (Taki Academy, Magazines). Fiche manuscrite.*

## Les ondes mécaniques progressives

**$Q_1$ : Définir une onde :**

Une onde est le phénomène résultant de la propagation d'une succession d'ébranlements dans un milieu matériel donné, avec transport d'énergie **sans** transport de matière.

**$Q_2$ : Qu'est-ce qu'une onde mécanique sinusoïdale progressive ?**

- → **Onde mécanique :** une onde qui se propage dans un milieu matériel.
- → **Onde sinusoïdale :** c'est une onde dont l'ébranlement est une sinusoïde.
- → **Onde progressive :** c'est une onde qui se propage dans un milieu ouvert.

**$Q_3$ : Déterminer l'amplitude $X_m$, la pulsation $\omega$ et la phase $\varphi_x$**

*Graphique : $x(t)$ en fonction de $t$ (s) : sinusoïde qui part de 0 en croissant ; l'amplitude $X_m$ est repérée sur l'axe vertical ; la période $T$ est mesurée depuis $t = 0$ jusqu'au retour au même état.*

- $\omega = \dfrac{2\pi}{T}$ $(\text{rad}\cdot\text{s}^{-1})$
- la phase $\varphi_x$ :

À $t = 0$ s $\Rightarrow X_m\,\sin\left(\omega t + \varphi_x\right) = 0$ (d'après la courbe ; $\omega t = 0$)
$$\Rightarrow X_m\,\sin\left(\varphi_x\right) = 0 \Rightarrow \sin\left(\varphi_x\right) = 0$$
d'où $\varphi_x = 0$ ou $\varphi_x = \pi - 0$.

Or, à $t = 0$ s, la courbe est **croissante** $\Rightarrow \cos\varphi_x > 0$, d'où $\boxed{\varphi_x = 0 \text{ rad}}$.

**Exemple 2 : Déterminer $\varphi_x$ :**

*Graphique : sinusoïde d'amplitude $X_m$ (pointillés) qui part, à $t = 0$, de la valeur $\dfrac{X_m}{2}$ en décroissant.*

À $t = 0$ s ; $X_m\,\sin\varphi_x = \dfrac{X_m}{2} \Rightarrow \sin\varphi_x = \dfrac{1}{2}$
$$\Rightarrow \varphi_x = \dfrac{\pi}{6} \quad \text{ou} \quad \varphi_x = \pi - \dfrac{\pi}{6} = \dfrac{5\pi}{6}$$
Or la courbe est décroissante $\Rightarrow \cos(\varphi_x) < 0 \Rightarrow \boxed{\varphi_x = \dfrac{5\pi}{6} \text{ rad}}$

**$Q_4$ : Définir les notions suivantes :**
- onde transversale
- onde longitudinale

- **Onde transversale :** c'est une onde dont la direction de l'ébranlement est perpendiculaire à la direction de propagation de l'onde. Exemple : de la corde.
  *Schéma : une bosse sur une corde ; flèche verticale « ébranlement », flèche horizontale « propagation de l'onde ».*
- **Onde longitudinale :** c'est une onde dont la direction de l'ébranlement est parallèle à la direction de propagation de l'onde. Exemple : du ressort.
  *Schéma : spires d'un ressort ; flèche horizontale double « ébranlement » et flèche « sens de propagation de l'onde » dans la même direction.*

*Arbre : Onde → 1 dimension (corde / ressort) ; 2 dimensions (eau) ; 3 dimensions (son).*

**$Q_5$ : Déterminer l'équation $y_M(x, t)$ :**

L'onde est une fonction à 2 variables $x$ et $t$, qu'on appelle $y_M(x, t)$.

### 1er cas :
On fixe $x = x_0$ et $t$ varie. Dans ce cas, on parle du **diagramme du temps** ou bien de l'**équation horaire**.

*Graphique : $y_M$ en fonction de $t$ (s) : nul jusqu'à $t = \theta$, puis sinusoïde d'amplitude $a$ (entre $-a$ et $a$) et de période $T$.*

- Pour déterminer $x_0$ :
$$V = \dfrac{x_0}{\theta} \quad \text{avec} \quad \lambda = V \cdot T$$
- On va chercher l'équation horaire du point M $y_M(t)$ à partir de l'équation au point S $y_S(t)$, telle que $y_S(t, x) = a\,\sin\left(\omega t + \varphi_S\right)$.
- M reproduit le mouvement de la source S après un retard $\theta$, avec $\boxed{\theta = \dfrac{x_0}{V}}$

$$y_M(t) = y_S(t - \theta) \quad \text{avec} \quad \theta = \dfrac{x_0}{V}$$
$$y_M(t) = a\,\sin\left(\omega(t - \theta) + \varphi_S\right) = a\,\sin\left(\omega t - \omega\theta + \varphi_S\right)$$
$$y_M(t) = a\,\sin\left(\dfrac{2\pi}{T}\,t - \dfrac{2\pi}{T} \cdot \dfrac{x_0}{V} + \varphi_S\right)$$
$$y_M(t) = a\,\sin\left(\dfrac{2\pi}{T}\,t \underbrace{- \dfrac{2\pi}{\lambda} \cdot x_0 + \varphi_S}_{\varphi_M}\right)$$

avec $\lambda = V \cdot T$ (en m ; $V$ en $\text{m}\cdot\text{s}^{-1}$, $T$ en s), appelée **la longueur d'onde**.

d'où
$$y_M(t) = \begin{cases} 0 & \text{si } t < \theta \\ a\,\sin\left(\dfrac{2\pi}{T} \cdot t + \varphi_M\right) & \text{si } t \geq \theta \end{cases} \quad \text{avec} \quad \varphi_M = -\dfrac{2\pi}{\lambda} \cdot x_0 + \varphi_S$$

### 2ème cas :
On fixe $t = t_0$ et $x$ varie. Dans ce cas, on parle de l'**aspect de la corde** ou **diagramme de l'espace**.

*Graphique : $y$ en fonction de $x$ (m) : sinusoïde d'amplitude $a$ partant de 0, de période spatiale $\lambda$ (graduations $\lambda$, $2\lambda$, $3\lambda$) ; elle s'arrête au **front d'onde** $x_F$ ; au-delà (jusqu'à $L$), la corde est au repos.*

- Pour déterminer $t_0$ : $V = \dfrac{x_F}{t_0}$ avec $\lambda = V \cdot T$.

$$y_M(x) : \begin{cases} 0 & \text{si } x \geq x_F \quad \text{avec } x_F = V \cdot t_0 \\ a\,\sin\left(\dfrac{2\pi}{T} \cdot t_0 - \dfrac{2\pi}{\lambda}\,x + \varphi_S\right) & \text{si } x < x_F \end{cases}$$

**$Q_6$ : Donner les différents aspects de la corde lors de l'utilisation d'un stroboscope de fréquence $N_e$ et de période $T_e$ :**

- **1er cas :** $\dfrac{T_e}{T} = \dfrac{N}{N_e} = k$ (entier) $(k \in \mathbb{N}^*)$ alors la corde a la forme d'une sinusoïde immobile (immobilité apparente).
- **2ème cas :** si $\dfrac{N}{N_e}$ est légèrement inférieur à $k$ $(k \in \mathbb{N}^*)$ alors l'onde se propage **au ralenti dans le sens inverse**.
- **3ème cas :** si $\dfrac{N}{N_e}$ est légèrement supérieur à $k$ $(k \in \mathbb{N}^*)$ alors l'onde se propage **au ralenti dans le sens réel**.

**$Q_7$ : Déterminer les abscisses $x$ des points qui vibrent :**
- en phase ;
- en opposition de phase ;
- en quadrature de phase,

avec $\Delta\varphi = \dfrac{2\pi}{\lambda} \cdot x$

- **1er cas :** S et M vibrent en phase :
$$\Delta\varphi = 2k\pi \Rightarrow x = \lambda \cdot k \;;\; k \in \mathbb{Z}$$
- **2ème cas :** S et M vibrent en opposition de phase :
$$\Delta\varphi = (2k + 1)\,\pi \Rightarrow x = (2k + 1)\,\dfrac{\lambda}{2} \;;\; k \in \mathbb{Z}$$
- **3ème cas :** S et M vibrent en quadrature avance de phase :
$$\Delta\varphi = (4k - 1)\,\dfrac{\pi}{2} \Rightarrow x = (4k - 1)\,\dfrac{\lambda}{4} \;;\; k \in \mathbb{Z}$$
- **4ème cas :** S et M vibrent en quadrature retard de phase :
$$\Delta\varphi = (4k + 1)\,\dfrac{\pi}{2} \Rightarrow x = (4k + 1)\,\dfrac{\lambda}{2}$$
(coquille ? par analogie avec le 3ème cas, on attend $x = (4k + 1)\,\dfrac{\lambda}{4}$)

Puis on met $0 \leq x \leq L$ et on cherche la valeur de $k$, tel que $L$ est la longueur du fil.

**Exemple :** soient S et M vibrent en opposition de phase :
$$\Delta\varphi = (2k + 1)\,\pi \Rightarrow x = (2k + 1)\,\dfrac{\lambda}{2}$$
$$0 \leq x \leq L \Rightarrow 0 \leq (2k + 1)\,\dfrac{\lambda}{2} \leq L \Rightarrow 0 \leq (2k + 1) \leq \dfrac{2L}{\lambda} \Rightarrow -\dfrac{1}{2} \leq k \leq \dfrac{L}{\lambda} - \dfrac{1}{2}$$

Si on prend $\dfrac{L}{\lambda} - \dfrac{1}{2} = 2{,}5 \Rightarrow -0{,}5 \leq k \leq 2{,}5$

| $k$ | 0 | 1 | 2 |
|---|---|---|---|
| $\lambda$ (coquille ? il s'agit de $x$) | $\dfrac{\lambda}{2}$ | $\dfrac{3\lambda}{2}$ | $\dfrac{5\lambda}{2}$ |

*(on passe d'une valeur à la suivante en ajoutant $\lambda$)*

**$Q_8$ : Tracer $y_M(x)$ et $y_M(t)$ :**

(∗) **Courbe de $y_M(x)$ ;** on calcule $\dfrac{x_F}{\lambda}$.
Exemple : $\dfrac{x_F}{\lambda} = 2{,}5 \Rightarrow x_F = 2{,}5\,\lambda$.

*Graphique : $y(x)$ en fonction de $x$ (m) : sinusoïde partant de 0 en montant, passant par 0 en $\lambda$ et $2\lambda$, s'arrêtant au front d'onde $x_F = 2{,}5\,\lambda$ (avant $L$).*

> **Remarque :** pour déterminer la phase $\varphi_S$ dans ce cas, on regarde la courbe au point $x_F$, non pas en 0 ⇒ $x = x_F$ : la courbe est croissante ⇒ $\boxed{\varphi_S = 0 \text{ rad}}$.

(∗∗) **Courbe de $y_M(t)$ :** on doit calculer $\dfrac{\theta}{T}$.
Exemple : $\dfrac{\theta}{T} = 1{,}5 \Rightarrow \theta = 1{,}5\,T$.

*Graphique : $y_M(t)$ nul jusqu'à $\theta = 1{,}5\,T$, puis sinusoïde d'amplitude $a$ qui démarre en montant (graduations $T$, $\theta$, $2T$, $3T$, $4T$).*

> **Remarque :** pour déterminer la phase dans ce cas, on écrit à $t = \theta$ au lieu de $t = 0$ ⇒ à $t = \theta$ : la courbe est croissante ⇒ $\boxed{\varphi_S = 0 \text{ rad}}$.

### Astuces :

(∗) *Quatre graphiques $y_S$ en fonction de $t$ (amplitude $a$) :*
- *départ de 0 en montant : $\varphi_S = 0$ rad ;*
- *départ de 0 en descendant : $\varphi_S = \pi$ rad ;*
- *départ au maximum $a$ : $\varphi_S = \dfrac{\pi}{2}$ ;*
- *départ au minimum $-a$ : $\varphi_S = -\dfrac{\pi}{2}$.*

(∗∗)
- Si on donne $y_S(t) \Rightarrow y_M(t) = y_S(t - \theta)$
- Si on donne $y_M(t) \Rightarrow y_S(t) = y_M(t + \theta)$
- Si on a une onde à 2 dimensions, on trace le miroir des courbes précédentes.

*Graphique : $y$ en fonction de $x$ : sinusoïde symétrique par rapport à l'axe des ordonnées (l'onde part de la source en 0 vers les deux côtés).*

*La page 13 est la couverture arrière (Magazines, adresses des locaux), sans contenu de cours.*

# Partie 2 — Résumé 2 : Fiche méthodes : Les Ondes

*Page de garde : « Magazines — physique — Bac math — Enseignante : yosr ben brahem — TakiAcademy ». Fiche manuscrite de 2 pages ; la page 4 est la couverture arrière (« Nos Locaux »). Le PDF s'arrête au milieu de la question 4.*

**Q1 : Définir une onde ?**
Une onde est le phénomène résultant de la propagation d'une succession d'ébranlements dans un milieu matériel donné, avec transport d'énergie **sans** transport de matière.

**Q2 : Définir les deux termes suivants : onde transversale / onde longitudinale**
- → **onde transversale :** c'est une onde dont la direction de l'ébranlement est perpendiculaire à la direction de propagation de l'onde. Exemple de la corde.
- → **onde longitudinale :** c'est une onde dont la direction de l'ébranlement est parallèle à la direction de propagation de l'onde. Exemple du ressort.

**Q3 : Qu'est-ce qu'une onde mécanique sinusoïdale progressive ?**
- → **onde mécanique :** une onde qui se propage dans **un milieu matériel**.
- → **onde sinusoïdale :** c'est une onde dont l'ébranlement est une sinusoïde.
- → **onde progressive :** c'est une onde qui se propage dans un milieu ouvert.

**Q4 : Sachant que $y_S(t) = a\,\sin\left(\omega t + \varphi_S\right)$, déterminer l'équation horaire du point M situé à une distance $x = x_0$ ?**

D'après le principe de propagation de l'onde, le point M reprend le même mouvement de la source « S » après un retard $\theta$ avec $\theta = \dfrac{x_0}{V}$

$$y_M(t) = y_S(t - \theta) \quad \text{av[ec]}$$
$$= a\,\sin\left(\omega\,(t - \theta) + \varphi_S\right)$$

*(La suite de la réponse n'est pas dans le PDF.)*
