# Taki Academy — Condensateur et dipôle RC — corrigés transcrits

> Transcription des corrigés manuscrits Taki Academy (usage personnel). Formules réécrites en LaTeX.
> Les passages illisibles sont notés **[illisible]**. Les figures sont décrites ; voir le PDF Taki pour le dessin exact.

---

## Exercice 1 (vidéos 1.1 à 1.8) — Détermination de la capacité C avec un générateur de courant

### Énoncé
On souhaite déterminer la valeur de la capacité $C$ d'un condensateur. On utilise le montage de la figure 1 où G est un **générateur de courant** constant délivrant une intensité $I = 3{,}2\text{ mA}$. Un système permet de tracer $u_C = f(t)$ (figure 2).

*Figure 1 : générateur de courant G en série avec un ampèremètre A et le condensateur (armatures A et B), voltmètre V aux bornes du condensateur ; $u_C$ fléchée de B vers A.*
*Figure 2 : $u_C(t)$ est une droite passant par l'origine ; elle passe par le point $(t = 1\text{ ms} ;\ u_C = 1{,}6\text{ V})$.*

1. Écrire la relation entre l'intensité $I$ du courant, la charge $q_A$ portée par l'armature A et la durée $t$ de charge.
2. Écrire la relation reliant la charge $q_A$, la capacité $C$ et la tension $u_C$.
3. Déduire de ce qui précède et de la courbe de la figure 2 la valeur de la capacité $C$.
4. On applique aux bornes du condensateur une tension $U = 4\text{ V}$. a) Déterminer la charge $q$. b) En déduire l'énergie $W$ emmagasinée.
5. On éloigne les armatures l'une de l'autre de $2e$ (distance doublée). a) Calculer la nouvelle capacité $C'$ et la nouvelle d.d.p. $U'$. b) Calculer la nouvelle énergie $W'$.

### Corrigé (Taki)
**Rappel du professeur — 2 types de générateurs :**
- générateur de courant constant (G.c.c.) : $q = I \times t$
- générateur de tension : $q = \displaystyle\int i\,dt$

**1)** Le courant $I$ arrive sur l'armature A, donc $q_A > 0$ :
$$\boxed{q_A = I \times t}$$

**2)** $q_C = q_A = -q_B$, avec $q_A > 0$ :
$$\boxed{q_A = C \cdot u_C}$$

**3)** D'après la figure 2, $u_C(t)$ est une droite linéaire : $u_C(t) = a\,t$
avec la pente $a = \dfrac{1{,}6}{1 \times 10^{-3}} = 1{,}6 \times 10^{3}\ \text{V.s}^{-1}$, donc $u_C(t) = 1{,}6 \times 10^{3}\,t$.

Relation physique : $u_C = \dfrac{q}{C} = \dfrac{I\,t}{C} \Rightarrow u_C = \dfrac{I}{C}\,t$

Par identification : $\dfrac{I}{C} = a \Rightarrow C = \dfrac{I}{a} = \dfrac{3{,}2 \times 10^{-3}}{1{,}6 \times 10^{3}}$
$$\boxed{C = 2 \times 10^{-6}\text{ F}}$$

**4) a)** $q = C\,u_C$ ; AN : $q = 2 \times 10^{-6} \times 4$
$$\boxed{q = 8 \times 10^{-6}\text{ C}}$$

**4) b)** $W = \dfrac{1}{2} C u_C^2 = \dfrac{1}{2} q\,u_C = \dfrac{1}{2}\dfrac{q^2}{C}$

AN : $W = \dfrac{1}{2} \times 8 \times 10^{-6} \times 4$
$$\boxed{W = 1{,}6 \times 10^{-5}\text{ J}}$$

**5) a)** $C = \varepsilon\,\dfrac{S}{e}$ et $C' = \varepsilon\,\dfrac{S}{2e}$ $\Rightarrow \dfrac{C'}{C} = \dfrac{1/(2e)}{1/e} = \dfrac{1}{2}$
$$\boxed{C' = \frac{C}{2} = 10^{-6}\text{ F}}$$

La charge $q$ ne change pas (condensateur isolé) : $U = \dfrac{q}{C}$ et $U' = \dfrac{q}{C'}$ $\Rightarrow \dfrac{U'}{U} = \dfrac{C}{C'}$
$$U' = U \times \frac{C}{C'} = 4 \times 2 \Rightarrow \boxed{U' = 8\text{ V}}$$

**5) b)** $W' = \dfrac{1}{2} C' U'^2 = \dfrac{1}{2}\cdot\dfrac{C}{2}\cdot(2U)^2 = C\,U^2 = 2 \times \left(\dfrac{1}{2} C U^2\right) = 2W = 2 \times 1{,}6 \times 10^{-5}$
$$\boxed{W' = 3{,}2 \times 10^{-5}\text{ J}}$$

---

## Exercice 2 — Générateur de courant, résistor et condensateur (identification des courbes)

### Énoncé
Le circuit de la figure 1 comporte : un générateur de courant idéal (G) débitant un courant d'intensité $I_1$ constante ; un résistor de résistance $R_1 = 10\text{ k}\Omega$ ; un condensateur de capacité $C$ initialement déchargé ; un interrupteur K. On ferme K à $t = 0$. Un système d'acquisition trace $u_C(t)$ et $u_R(t)$ (figure 2).

*Figure 2 : courbe $C_1$ (rouge) = droite passant par l'origine, passant par $(2\text{ s} ; 1\text{ V})$ et $(4\text{ s} ; 2\text{ V})$ ; courbe $C_2$ (bleue) = droite horizontale $U = 2\text{ V}$.*

1. Identifier les deux courbes $C_1$ et $C_2$.
2. Trouver l'intensité $I_1$ débitée par le générateur.
3. Déterminer la capacité $C$ du condensateur.
4. On désire charger le condensateur sous une tension de $10\text{ V}$.
   a) Calculer le temps de charge $t_c$.
   b) Pour charger le condensateur **2 fois plus lentement**, on propose : soit $R_2 = 2R_1$, soit $I_2 = \dfrac{I_1}{2}$. Préciser laquelle des deux propositions est juste. Justifier.

### Corrigé (Taki)
**1)** Générateur de courant $\Rightarrow I = $ constante $\Rightarrow u_R = R_1 I$ est constante. Donc la courbe $C_2$ correspond à $u_R$.
Le condensateur est initialement déchargé $\Rightarrow$ à $t = 0$, $u_C = 0$ ; alors $C_1$ correspond à $u_C$.

**2)** Méthode : avec $I$ on a $q = I\,t$ ; $u_R = R\,I$ ; $u_C = \dfrac{q}{C} = \dfrac{I\,t}{C}$.
$u_R = R_1 I_1 \Rightarrow I_1 = \dfrac{u_R}{R_1}$, avec $R_1 = 10\text{ k}\Omega = 10^4\ \Omega$ et $u_R = 2\text{ V}$ (lecture sur $C_2$).
$$I_1 = \frac{2}{10^4} \Rightarrow \boxed{I_1 = 2 \times 10^{-4}\text{ A}}$$

**3)** $q = C\,u_C \Rightarrow C = \dfrac{q}{u_C} = \dfrac{I_1\,t}{u_C}$. Lecture sur $C_1$ : à $t = 2\text{ s}$, $u_C = 1\text{ V}$.
$$C = \frac{2 \times 10^{-4} \times 2}{1} \Rightarrow \boxed{C = 4 \times 10^{-4}\text{ F}}$$

**4) a)** $u_C = \dfrac{q}{C} = \dfrac{I_1}{C}\,t_c \Rightarrow t_c = \dfrac{C\,u_C}{I_1} = \dfrac{4 \times 10^{-4} \times 10}{2 \times 10^{-4}}$
$$\boxed{t_c = 20\text{ s}}$$

**4) b)** « 2 fois plus lentement » : la durée de charge $t_c$ est multipliée par 2.
$t_{c_1} = \dfrac{C\,u_C}{I_1}$ ; $t_{c_2} = 2\,t_{c_1} = 2\,\dfrac{C\,u_C}{I_1} = \dfrac{C\,u_C}{I_1/2}$, soit $t_{c_2} = \dfrac{C\,u_C}{I_2}$ avec $I_2 = \dfrac{I_1}{2}$.
**La 2ᵉ proposition est juste** : il faut diviser l'intensité du courant par 2 pour doubler la durée de charge ($t_c$ ne dépend pas de $R$ avec un générateur de courant).

---

## Exercice 3 (« Exercice 1 RC ») — Charge d'un condensateur à travers R₁ : courbes A et B

### Énoncé
Circuit : générateur de f.é.m. $E = 10\text{ V}$, résistor $R_1 = 500\ \Omega$, condensateur de capacité $C$, résistor $R_2 = 1\text{ k}\Omega$ et commutateur à 2 positions (position 1 : charge à travers $R_1$ ; position 2 : décharge dans $R_2$). Le condensateur est initialement déchargé. À $t = 0$, on bascule en position 1. L'oscilloscope donne les courbes A et B.

*Figure : courbe (A) = droite horizontale $u = 10\text{ V}$ ; courbe (B) = courbe croissante partant de 0 et tendant vers 10 V (régime permanent atteint vers $t = 5\text{ ms}$) ; axe des temps en ms de 0 à 8.*

1. Des courbes A et B, laquelle correspond à la tension aux bornes du condensateur ? Justifier.
2. Faire les branchements nécessaires à l'oscilloscope pour observer ces deux courbes.
3. Évaluer graphiquement la durée pour charger complètement le condensateur.
4. Quelle expérience proposez-vous pour charger moins vite le condensateur ? Représenter l'allure du graphe obtenu.
5. Établir l'équation différentielle relative à $u_C$.
6. Vérifier que $u_C = E\left(1 - e^{-\frac{t}{\tau}}\right)$ est solution si $\tau$ correspond à une expression que l'on déterminera.
7. Calculer $\dfrac{u_C}{E}$ si $t = \tau$. Déterminer $\tau$ graphiquement. En déduire la valeur de $C$.
8. Calculer $\dfrac{u_C}{E}$ si $t = 5\tau$. Comparer avec la question 3 et conclure.
9. Établir l'expression de $i(t)$. En déduire l'allure de $i(t)$ en précisant sa valeur initiale $I_0$.
10. À $t = 1\text{ ms}$, déterminer par deux méthodes l'intensité du courant.
11. Calculer l'énergie emmagasinée par le condensateur totalement chargé.

### Corrigé (Taki)
**1)** Le condensateur est initialement déchargé $\Rightarrow$ à $t = 0$, $u_C = 0$ $\Rightarrow$ **courbe (B) → $u_C(t)$** ; courbe (A) → $u_G = E$ (constante).
*2ᵉ méthode :* au cours de la charge, $u_C$ augmente avec le temps $\Rightarrow$ (B) → $u_C$, (A) → $u_G$.

**2)** $u_C$ : le condensateur est un récepteur (flèche de $u_C$ opposée au sens de $i$) ; $u_G = E$ : dipôle générateur (flèche dans le sens de $i$).
Oscilloscope : voie 1 ($Y_1$) branchée sur l'armature supérieure du condensateur (→ $u_C$), voie 2 ($Y_2$) sur la borne + du générateur (→ $E$) ; la **masse** est placée au point commun des deux tensions (borne − du générateur / armature inférieure).

**3)** Condensateur complètement chargé (régime permanent) : $q_C = Q_{max} = CE$ ; $u_C = E$ ; $i = 0$ ; $u_R = 0$.
Lecture : régime transitoire de 0 à 5 ms, puis régime permanent :
$$\boxed{\Delta t = 5\text{ ms}}$$

**4)** « Moins vite » : la durée de charge augmente, donc $\tau = RC$ doit augmenter. On propose **d'augmenter la résistance $R_1$** du résistor. *Allure : courbe qui monte plus lentement vers 10 V (avec $R > R_1$, la valeur 10 V n'est atteinte que vers 6 à 7 ms).*

**5)** Loi des mailles : $u_C + u_{R_1} - E = 0 \Rightarrow u_C + R_1 i = E$
avec $i = \dfrac{dq}{dt}$ et $q = C u_C \Rightarrow i = C\,\dfrac{du_C}{dt}$
$$\boxed{u_C + R_1 C\,\frac{du_C}{dt} = E}$$

**6)** On remplace $u_C = E - E\,e^{-t/\tau}$ et $\dfrac{du_C}{dt} = \dfrac{E}{\tau}e^{-t/\tau}$ :
$E - E\,e^{-t/\tau} + \dfrac{R_1 C E}{\tau}e^{-t/\tau} = E \Rightarrow E\,e^{-t/\tau}\left(-1 + \dfrac{R_1 C}{\tau}\right) = 0$
Comme $E\,e^{-t/\tau} \neq 0$ : $\dfrac{R_1 C}{\tau} - 1 = 0 \Rightarrow \boxed{\tau = R_1 C}$

**7)** *(Pas de corrigé manuscrit dans les documents Taki pour cette question.)* Le professeur utilise ensuite $\tau = 1\text{ ms}$ (question 8 : « $5\tau = 5 \times 1 = 5\text{ ms}$ ») et $C = 2 \times 10^{-6}\text{ F}$ (question 11), ce qui correspond à $\dfrac{u_C}{E} = 1 - e^{-1} = 0{,}63$ et $C = \dfrac{\tau}{R_1} = \dfrac{10^{-3}}{500}$.

**8)** $\dfrac{u_C(5\tau)}{E} = 1 - e^{-5} = 0{,}99 \Rightarrow u_C = 0{,}99\,E$ : le condensateur est chargé à 99 % (il lui reste 1 %), donc totalement chargé.
À $t = 5\tau = 5 \times 1 = 5\text{ ms}$ : ce qui est en accord avec la question 3.
**Conclusion : le condensateur est totalement chargé après une durée $\Delta t = 5\tau$.**

**9)** Rappels : $e^0 = 1$ ; $e^{-\infty} = 0$ ; $(e^{at})' = a\,e^{at}$.
$i = C\,\dfrac{du_C}{dt} = C\,\dfrac{E}{\tau}\,e^{-t/\tau} = \dfrac{CE}{R_1 C}\,e^{-t/\tau}$
$$\boxed{i(t) = \frac{E}{R_1}\,e^{-\frac{t}{\tau}}}$$
$I_0 = i(0) = \dfrac{E}{R_1} = \dfrac{10}{500} \Rightarrow \boxed{I_0 = 2 \times 10^{-2}\text{ A}}$

| $t$ | 0 | $\tau$ | $+\infty$ (≈ $5\tau$) |
|---|---|---|---|
| $i$ (A) | $2 \times 10^{-2}$ | $0{,}37\,I_0$ | 0 |

*Allure : exponentielle décroissante partant de $I_0$, valant $0{,}37\,I_0$ à $t = \tau$, quasi nulle à $5\tau$.*

**10)** *1ʳᵉ méthode (expression de $i$)* : $i(1\text{ ms}) = \dfrac{E}{R_1}e^{-1} = \dfrac{10}{500}e^{-1} = 7{,}4 \times 10^{-3}\text{ A}$
*2ᵉ méthode (loi des mailles)* : $i = \dfrac{u_{R_1}}{R_1} = \dfrac{E - u_C(1\text{ ms})}{R_1}$ avec $u_C(\tau) = 0{,}63\,E = 6{,}3\text{ V}$ :
$i = \dfrac{10 - 6{,}3}{500} = 7{,}4 \times 10^{-3}\text{ A}$
*3ᵉ méthode (graphique)* : $i = C\,\dfrac{du_C}{dt}$ où $\dfrac{du_C}{dt}$ = pente de la tangente à la courbe $u_C(t)$ à $t = 1\text{ ms}$.

**11)** $E_e = \dfrac{1}{2}C u_C^2 = \dfrac{1}{2}\dfrac{q^2}{C} = \dfrac{1}{2}q\,u_C$. Totalement chargé : $u_C = E$, $q = Q_{max} = CE$.
$E_e = \dfrac{1}{2}CE^2 = \dfrac{1}{2} \times 2 \times 10^{-6} \times 10^2 \Rightarrow \boxed{E_e = 10^{-4}\text{ J}}$

---

## Exercice 4 (« Exercice 2 RC ») — Dipôle RC alimenté par un GBF (tension rectangulaire)

### Énoncé
On associe en série un GBF, un résistor ($R = 1\text{ k}\Omega$), un condensateur ($C = 1\ \mu\text{F}$) et un interrupteur. Le GBF délivre une tension rectangulaire : $u(t) = E = 10\text{ V}$ sur $\left[0 ; \tfrac{T}{2}\right]$ et $u(t) = 0$ sur $\left[\tfrac{T}{2} ; T\right]$.

1. Représenter $u(t)$ sur l'intervalle $[0, T]$.
2. À $t = 0$ on ferme l'interrupteur et $u(t)$ prend la valeur $E$.
   a) Faire un schéma en indiquant le sens du courant, les tensions et les connexions à l'oscilloscope pour visualiser $u(t)$ et $u_C(t)$.
   b) Établir l'équation différentielle en $u_C(t)$ pendant la première demi-période.
   c) On donne la solution $u_C(t) = A\left(1 - e^{-\alpha t}\right)$. c1) Déterminer littéralement et numériquement $A$ et $\alpha$. c2) Que représentent physiquement $A$ et $\alpha$ ?
   d) Représenter l'allure de $u_C(t)$ dans les deux cas : $\tfrac{T}{2} = 2RC$ et $\tfrac{T}{2} = 8RC$.
   e) Trouver la fréquence maximale du GBF pour laquelle le condensateur est totalement chargé, en supposant qu'il est totalement chargé après $\Delta t = 5\tau$.
   f) Calculer l'énergie stockée par le condensateur totalement chargé.
   g) À quel instant la charge maximale est-elle atteinte au centième près, puis au millième près ?

### Corrigé (Taki)
Données : $R = 1\text{ k}\Omega = 10^3\ \Omega$ ; $C = 1\ \mu\text{F} = 10^{-6}\text{ F}$.

**1)** $u(t)$ : créneau valant $E$ de $0$ à $\tfrac{T}{2}$, puis $0$ de $\tfrac{T}{2}$ à $T$. *(Pendant $u = E$, le GBF se comporte comme un générateur de tension idéal ; pendant $u = 0$, comme un simple fil conducteur.)*

**2) a)** GBF (flèche $u(t)$ dans le sens du courant), condensateur et résistor en convention récepteur ($u_C$, $u_R$ fléchées en sens inverse de $i$). Oscilloscope : la **masse** au point commun de $u_C$ et $u(t)$ ; voie $Y_1$ → $u_C(t)$ ; voie $Y_2$ → $u(t)$.

**2) b)** Sur $\left[0 ; \tfrac{T}{2}\right]$, $u(t) = E$ (charge du condensateur). Loi des mailles : $u_C + u_R - u_g = 0$ avec $u_g = E$ $\Rightarrow u_C + u_R = E$
avec $u_R = R i$ et $i = \dfrac{dq}{dt} = C\dfrac{du_C}{dt}$ :
$$\boxed{u_C + RC\,\frac{du_C}{dt} = E}$$

**2) c1)** $\dfrac{du_C}{dt} = A\,\alpha\,e^{-\alpha t}$ (car $(e^{at})' = a\,e^{at}$). On remplace :
$A - A e^{-\alpha t} + RC\,A\alpha\,e^{-\alpha t} = E \Rightarrow A e^{-\alpha t}(-1 + RC\alpha) + A = E$
Par identification : $A = E$ et $A e^{-\alpha t}(-1 + RC\alpha) = 0$ avec $A e^{-\alpha t} \neq 0 \Rightarrow RC\alpha = 1$
$$\boxed{A = E = 10\text{ V}} \qquad \boxed{\alpha = \frac{1}{RC} = \frac{1}{10^3 \times 10^{-6}} = 10^3\ \text{s}^{-1}}$$
Donc $u_C(t) = E\left(1 - e^{-\frac{t}{RC}}\right)$.

**2) c2)** $A$ : la tension maximale aux bornes du condensateur. $\alpha = \dfrac{1}{\tau}$ : l'inverse de la constante de temps.

**2) d)** Pour visualiser une charge/décharge complète il faut $5\tau = 5RC \leq \tfrac{T}{2}$.
- *1ᵉʳ cas :* $\tfrac{T}{2} = 2RC$ : $u_C(2RC) = E\left(1 - e^{-2}\right) = 0{,}86\,E = 8{,}6\text{ V}$ → la charge n'est pas complète ; la courbe monte jusqu'à 8,6 V à $\tfrac{T}{2}$ puis redescend (décharge) sans atteindre 0.
- *2ᵉ cas :* $\tfrac{T}{2} = 8RC > 5\tau$ : on peut visualiser la charge complète (régime permanent). $u_C(8RC) = 10\left(1 - e^{-8}\right) \approx 10\text{ V} = E$ → la courbe atteint $E$ vers $5\tau$ et reste à $E$ jusqu'à $\tfrac{T}{2}$.

**2) e)** Pour que le condensateur soit complètement chargé : $\tfrac{T}{2} \geq \Delta t = 5\tau \Rightarrow T \geq 10\tau \Rightarrow \dfrac{1}{T} \leq \dfrac{1}{10\tau}$
$$N \leq \frac{1}{10RC} = 10^2 \Rightarrow \boxed{N_{max} = 100\text{ Hz}}$$
*(fréquence maximale ↔ période minimale)*

**2) f)** $E_e = \dfrac{1}{2}C u_C^2 = \dfrac{1}{2}\dfrac{q^2}{C} = \dfrac{1}{2}q\,u_C$ ; totalement chargé : $u_C = E$
$E_e = \dfrac{1}{2}CE^2 = \dfrac{1}{2} \times 10^{-6} \times 10^2 \Rightarrow \boxed{E_e = 5 \times 10^{-5}\text{ J}}$

**2) g)** Rappel : $\ln(e^x) = x$. Au centième près : $e^{-t/\tau} = 0{,}01 \Rightarrow -\dfrac{t}{\tau} = \ln(0{,}01) \Rightarrow t = -\tau\ln(0{,}01)$
$$\boxed{t = 4{,}6 \times 10^{-3}\text{ s}}$$
*(Le corrigé Taki ne traite pas le cas « au millième près ».)*

---

## Fiche méthode Taki « Magazine — Le dipôle RC » (questions types et réponses modèles)

*Magazine manuscrit Taki (4ème Informatique, chapitre : le dipôle RC). Chaque « Qst » est une question type du bac avec la réponse attendue.*

### Le condensateur
**Qst 1 : Déterminer la capacité $C$ du condensateur.**
$$\boxed{C = \varepsilon\,\frac{S}{e} = \varepsilon_r\,\varepsilon_0\,\frac{S}{e}}$$
$S$ : surface de la plus petite des armatures (m²) ; $e$ : épaisseur de l'isolant (m) ; $\varepsilon_0$ : permittivité du vide (F.m⁻¹) ; $\varepsilon_r$ : permittivité relative ; $\varepsilon = \varepsilon_r\,\varepsilon_0$ : permittivité absolue ; $C$ : capacité en farad (F).

### Charge du condensateur à l'aide d'un générateur de courant
**Qst 2 : Faire le schéma du montage.** Générateur de courant, interrupteur K, résistor ($u_R$), condensateur (armatures A et B, $u_C$), ampèremètre en série ; $u_G$ fléchée aux bornes du générateur.
*Rq :* on utilise un générateur de courant tel que $I = $ constante et $\boxed{I = \dfrac{q}{t}}$.

**Qst 3 : Tracer la courbe $u_C = f(t)$ en justifiant son allure.**
$u_C = \dfrac{q}{C} = \dfrac{I\,t}{C} = \left(\dfrac{I}{C}\right)t$, de la forme $y = a\,x$ : donc $u_C = f(t)$ est une **droite linéaire** (passant par l'origine).
*Rq :* $u_R = RI = $ cte car $R$ et $I$ sont constantes → droite horizontale.

**Qst 4 : En déduire l'allure de $u_G(t)$.**
Loi des mailles : $u_C + u_R - u_G = 0 \Rightarrow u_G = u_C + u_R = \dfrac{I}{C}\,t + RI$, de la forme $y = a\,x + b$ : $u_G(t)$ est une **droite affine** avec $a = \dfrac{I}{C}$ (pente) et $b = RI$ (ordonnée à l'origine).
*Rq :* $u_C(t)$ et $u_G(t)$ ont la même pente $a = \dfrac{I}{C}$ : ce sont deux droites parallèles ($u_G$ décalée de $b = RI$ ; $u_R$ horizontale à la hauteur $RI$).

**Qst 5 : Déterminer l'expression de l'énergie emmagasinée par le condensateur.**
$$\boxed{E_C = \frac{1}{2}C u_C^2} \qquad \boxed{E_C = \frac{q^2}{2C}} \qquad \boxed{E_C = \frac{1}{2}q\,u_C}$$
(en utilisant $u_C = \dfrac{q}{C}$ puis $C = \dfrac{q}{u_C}$).

**Qst 6 : Définir la tension de claquage et donner son expression.**
La tension de claquage est la plus petite tension qui provoque une étincelle entre les deux armatures du condensateur et peut provoquer sa détérioration.
$$\boxed{U_C(\text{claquage}) = U_{C\,max}} \Rightarrow U_C(\text{claquage}) = \frac{Q_{max}}{C} = \frac{I \times t_{max}}{C}$$

### Charge et décharge du condensateur à l'aide d'un générateur de tension
Le générateur de tension délivre un courant variable et une tension constante : $i = \dfrac{dq}{dt}$ et $u_G(t) = E = $ constante ($E$ : f.é.m. du générateur). On parle de la **réponse d'un dipôle RC à un échelon de tension**, qui est la charge progressive (non instantanée) du condensateur.
*Schéma :* générateur, commutateur K (positions 1 et 2), résistor $R_1$, condensateur (A, B), ampèremètre. Position 1 : charge ; position 2 : décharge. À $t = 0$ le condensateur est déchargé ($u_C(0) = 0$) ; en position 1, $u_C(t)$ augmente exponentiellement jusqu'à sa valeur maximale ($u_C = E$), puis on le décharge en mettant K en position 2.

### Charge du condensateur
**Qst 1 : Identifier les courbes de $u_C(t)$ et $u_G(t)$.** À $t = 0$, le condensateur est déchargé donc $u_C(0) = 0$ → courbe croissante partant de 0. Il s'agit d'un générateur de tension donc $u_G = E = $ cte → droite horizontale.

**Qst 2 : Déterminer l'équation différentielle relative à $q(t)$ puis à $u_C(t)$.**
Loi des mailles : $u_R + u_C - E = 0 \Rightarrow R\,i + u_C = E$ avec $i = \dfrac{dq}{dt}$ et $u_C = \dfrac{q}{C}$ :
$$R\,\frac{dq}{dt} + \frac{q}{C} = E \Rightarrow \boxed{\frac{dq}{dt} + \frac{q}{RC} = \frac{E}{R}}$$
Relative à $u_C$ : $R\,i + u_C = E$ avec $i = \dfrac{dq}{dt}$ et $q = C u_C \Rightarrow \boxed{i = C\,\dfrac{du_C}{dt}}$
$$RC\,\frac{du_C}{dt} + u_C = E \Rightarrow \boxed{\frac{du_C}{dt} + \frac{u_C}{RC} = \frac{E}{RC}}$$

**Qst 3 : Vérifier que $u_C(t) = E\left(1 - e^{-\frac{t}{RC}}\right)$ est solution de l'équation différentielle relative à $u_C(t)$.**
$\dfrac{du_C}{dt} = \dfrac{d}{dt}E - \dfrac{d}{dt}E\,e^{-\frac{t}{RC}} = \dfrac{E}{RC}e^{-\frac{t}{RC}}$. On remplace dans l'équation :
$\dfrac{E}{RC}e^{-\frac{t}{RC}} + \dfrac{E\left(1 - e^{-\frac{t}{RC}}\right)}{RC} = \dfrac{E}{RC} \Rightarrow \dfrac{E}{RC}e^{-\frac{t}{RC}} + \dfrac{E}{RC} - \dfrac{E\,e^{-\frac{t}{RC}}}{RC} = \dfrac{E}{RC} \Rightarrow \dfrac{E}{RC} = \dfrac{E}{RC}$
donc $u_C(t) = E\left(1 - e^{-\frac{t}{RC}}\right)$ est solution.

**Qst 4 : Donner l'allure de $u_C(t)$ et en déduire celle relative à $q(t)$.**
À $t = 0$ : $u_C(0) = 0$ ; quand $t \to +\infty$ : $u_C = E$ → courbe croissante de 0 vers l'asymptote $E$.
$q = C u_C$ : $q$ et $u_C$ sont proportionnelles, donc ont la même allure : $\boxed{q = CE\left(1 - e^{-\frac{t}{RC}}\right)}$, croissante de 0 vers $CE$.

**Qst 5 : Déterminer l'équation différentielle relative à $i(t)$ puis celle relative à $u_R(t)$.**
$R\,i + u_C = E$ ; on dérive : $R\,\dfrac{di}{dt} + \dfrac{du_C}{dt} = \dfrac{dE}{dt} = 0$ ; or $\dfrac{du_C}{dt} = \dfrac{i}{C}$ :
$$R\,\frac{di}{dt} + \frac{i}{C} = 0 \Rightarrow \boxed{\frac{di}{dt} + \frac{i}{RC} = 0}$$
On multiplie par $R$ : $R\dfrac{di}{dt} + \dfrac{R\,i}{RC} = 0 \Rightarrow \boxed{\dfrac{du_R}{dt} + \dfrac{u_R}{RC} = 0}$

**Qst 6 : Déduire les expressions de $u_R(t)$ et $i(t)$ à partir de $u_C(t)$, puis donner leurs allures.**
$u_R = E - u_C = E - E\left(1 - e^{-\frac{t}{RC}}\right) = E - E + E\,e^{-\frac{t}{RC}}$ :
$$\boxed{u_R = E\,e^{-\frac{t}{RC}}} \qquad \boxed{i = \frac{u_R}{R} = \frac{E}{R}\,e^{-\frac{t}{RC}}}$$
*Rq :* $u_R = R\,i$ : $u_R$ et $i$ sont proportionnelles et ont la même allure (exponentielle décroissante, de $E$ à 0 pour $u_R$, de $\dfrac{E}{R}$ à 0 pour $i$).

**Qst 7 : Donner le nom, la définition et la signification physique de la constante $\tau$ (tau).**
- *Nom :* la constante de temps.
- *Définition :* grandeur physique qui renseigne sur la rapidité de la charge et de la décharge du condensateur.
- *Signification physique :* c'est le temps nécessaire pour que le condensateur atteigne 63 % de sa charge maximale ($u_C = 63\,\%\,E$).

**Qst 8 : Déterminer la valeur de $\tau$ par trois méthodes.**
1. *Par le calcul :* $\boxed{\tau = RC}$
2. *Méthode de la tangente :* $\tau$ est l'abscisse de l'intersection de la tangente à l'origine à la courbe $u_C(t)$ avec la tangente horizontale (asymptote $u_C = E$).
3. *Méthode des 63 % :* à $t = \tau$, $u_C(\tau) = E\left(1 - e^{-1}\right)$ avec $e^{-1} \approx 0{,}37$, donc $u_C(\tau) = 0{,}63\,E$. On projette $0{,}63\,E$ sur la courbe et on lit la valeur de $\tau$ en abscisse.

### Décharge du condensateur
**Qst 9 : Déterminer l'équation différentielle relative à $q(t)$ puis celle relative à $u_C(t)$.**
Loi des mailles (pas de générateur) : $u_R + u_C = 0 \Rightarrow R\,i + u_C = 0$
avec $i = \dfrac{dq}{dt}$ et $u_C = \dfrac{q}{C}$ : $R\dfrac{dq}{dt} + \dfrac{q}{C} = 0 \Rightarrow \boxed{\dfrac{dq}{dt} + \dfrac{q}{RC} = 0}$
avec $i = C\dfrac{du_C}{dt}$ : $RC\dfrac{du_C}{dt} + u_C = 0 \Rightarrow \boxed{\dfrac{du_C}{dt} + \dfrac{u_C}{RC} = 0}$

**Qst 10 : Vérifier que $u_C(t) = E\,e^{-\frac{t}{\tau}}$ est solution de l'équation différentielle relative à $u_C(t)$.**
$\dfrac{du_C}{dt} = -\dfrac{E}{\tau}e^{-\frac{t}{\tau}}$ ; on remplace : $-\dfrac{E}{\tau}e^{-\frac{t}{\tau}} + \dfrac{E\,e^{-\frac{t}{\tau}}}{RC} = 0 \Rightarrow \dfrac{1}{\tau} = \dfrac{1}{RC} \Rightarrow \tau = RC$
donc $u_C(t) = E\,e^{-\frac{t}{\tau}}$ est solution.

**Qst 11 : Donner l'allure de $u_C(t)$ et en déduire celle relative à $q(t)$.**
À $t = 0$ : $u_C(0) = E$ ; quand $t \to +\infty$ : $u_C = 0$ → exponentielle décroissante de $E$ à 0.
$q = C u_C = CE\,e^{-\frac{t}{\tau}}$ : même allure, décroissante de $CE$ à 0.

**Qst 12 : Déterminer l'équation différentielle relative à $i(t)$ puis celle relative à $u_R(t)$.**
$R\,i + u_C = 0$ ; on dérive : $R\dfrac{di}{dt} + \dfrac{du_C}{dt} = 0$ ; or $\dfrac{du_C}{dt} = \dfrac{i}{C}$ :
$$\boxed{\frac{di}{dt} + \frac{i}{RC} = 0} \qquad \text{(×R)} \qquad \boxed{\frac{du_R}{dt} + \frac{u_R}{RC} = 0}$$

**Qst 13 : Déduire les expressions de $u_R(t)$ et $i(t)$ à partir de celle de $u_C(t)$, puis donner leurs allures.**
Loi des mailles : $u_R + u_C = 0$ …
$\Rightarrow u_R = -u_C \Rightarrow \boxed{u_R = -E\,e^{-\frac{t}{\tau}}}$ ; $u_R = R\,i \Rightarrow i = \dfrac{u_R}{R} \Rightarrow \boxed{i = -\dfrac{E}{R}\,e^{-\frac{t}{\tau}}}$
*Allures :* $u_R$ part de $-E$ et tend vers 0 (courbe négative croissante) ; $i$ part de $-\dfrac{E}{R}$ et tend vers 0 (le courant de décharge circule en sens inverse).

### Charge du condensateur dans un circuit contenant deux résistors
*Montage :* générateur $E$, résistor $R_1$, condensateur $C$ (armatures A, B) et résistor $R_2$ en série.

**Qst 14 : Déterminer l'équation différentielle relative à $u_C(t)$.**
Loi des mailles : $u_{R_2} + u_{R_1} + u_C = E \Rightarrow (R_2 + R_1)\,i + u_C = E$ avec $i = C\dfrac{du_C}{dt}$ :
$$(R_2 + R_1)\,C\,\frac{du_C}{dt} + u_C = E \Rightarrow \boxed{\frac{du_C}{dt} + \frac{u_C}{(R_2 + R_1)C} = \frac{E}{(R_2 + R_1)C}}$$
On note $\tau = (R_2 + R_1)\,C$ ; on peut donc conclure que $\boxed{\tau = R_T\,C}$ avec $R_T$ : la somme des résistances du circuit.

**Qst 15 : Déterminer l'équation différentielle relative à $u_{R_2}(t)$.**
$(R_2 + R_1)\,i + u_C = E$ ; on dérive : $(R_2 + R_1)\dfrac{di}{dt} + \dfrac{du_C}{dt} = 0$ ; or $\dfrac{du_C}{dt} = \dfrac{i}{C}$ :
$\dfrac{di}{dt} + \dfrac{i}{(R_2 + R_1)C} = 0$ ; on multiplie par $R_2$ :
$$\boxed{\frac{du_{R_2}}{dt} + \frac{u_{R_2}}{(R_2 + R_1)C} = 0}$$

**Qst 16 : Déterminer l'expression de $i(t)$ puis en déduire les expressions de $u_{R_2}(t)$ et $u_{R_1}(t)$.**
$i = C\dfrac{du_C}{dt} = C\dfrac{d}{dt}E\left(1 - e^{-\frac{t}{\tau}}\right) = \dfrac{CE}{\tau}e^{-\frac{t}{\tau}} = \dfrac{CE}{(R_2 + R_1)C}e^{-\frac{t}{\tau}}$
$$\boxed{i = \frac{E}{R_1 + R_2}\,e^{-\frac{t}{\tau}}}$$
$$\boxed{u_{R_2} = R_2\,i = \frac{R_2\,E}{R_1 + R_2}\,e^{-\frac{t}{\tau}}} \qquad \boxed{u_{R_1} = R_1\,i = \frac{R_1\,E}{R_1 + R_2}\,e^{-\frac{t}{\tau}}}$$
⚠️ *Le magazine Taki encadre $i = \dfrac{E}{(R_2+R_1)C}e^{-t/\tau}$ (et de même pour $u_{R_1}$, $u_{R_2}$) : le facteur $C$ au dénominateur est une erreur de recopie, car $\dfrac{CE}{(R_2+R_1)C} = \dfrac{E}{R_1+R_2}$ (vérification par les unités : $i$ en ampères). Les expressions ci-dessus sont corrigées.*

**Qst 17 : Tracer les courbes de $u_C(t)$, $u_{R_1}(t)$ et $u_{R_2}(t)$.** $u_C$ croît de 0 vers $E$ ; $u_{R_1}$ décroît de $U_{R_1 m} = \dfrac{R_1 E}{R_1 + R_2}$ vers 0 ; $u_{R_2}$ décroît de $U_{R_2 m} = \dfrac{R_2 E}{R_1 + R_2}$ vers 0.

### Charge et décharge du condensateur à l'aide d'un GBF (tension en créneaux)
*Allure :* $u_G$ vaut $E$ de 0 à $\tfrac{T}{2}$ (charge : $u_C$ croît) puis 0 de $\tfrac{T}{2}$ à $T$ (décharge : $u_C$ décroît). $T$ : période du GBF.

**Qst 18 : Dire si le condensateur atteint sa charge maximale ou non.**
On note $\Delta t = 5\tau$ : la durée pour que le condensateur se charge complètement, et $\tfrac{T}{2}$ : la durée pendant laquelle $u_G = E$ (non nulle).
- Si $5\tau \leq \tfrac{T}{2}$ : le condensateur sera complètement chargé.
- Si $5\tau > \tfrac{T}{2}$ : le condensateur ne sera pas complètement chargé.

**Qst 19 : Déterminer la condition sur la fréquence du GBF pour que le condensateur se charge complètement.**
Il faut que $\tfrac{T}{2} \geq 5\tau$ avec $T = \dfrac{1}{N}$ : $\dfrac{1}{2N} \geq 5\tau \Rightarrow 2N \leq \dfrac{1}{5\tau}$
$$\boxed{N \leq \frac{1}{10\,\tau}}$$

### Les unités dans ce chapitre
| Grandeur | Unité |
|---|---|
| $C$ | farad (F) |
| $R$ | ohm (Ω) |
| $u_G$, $u_R$, $u_C$, $E$ | volt (V) |
| $i$ | ampère (A) |
| $t$, $\tau$, $T$ | seconde (s) |
| $q$ | coulomb (C) |
| $N$ | hertz (Hz) |

$1\text{ mF} = 10^{-3}\text{ F}$ ; $1\ \mu\text{F} = 10^{-6}\text{ F}$ ; $1\text{ nF} = 10^{-9}\text{ F}$.

### Résumé : $u_C(t)$ et $q(t)$
| | Charge | Décharge |
|---|---|---|
| $u_C$ | $u_C(t) = E\left(1 - e^{-\frac{t}{\tau}}\right)$ : croît de 0 vers $E$ | $u_C(t) = E\,e^{-\frac{t}{\tau}}$ : décroît de $E$ vers 0 |
| $q$ | $q(t) = CE\left(1 - e^{-\frac{t}{\tau}}\right)$ : croît de 0 vers $CE$ | $q(t) = CE\,e^{-\frac{t}{\tau}}$ : décroît de $CE$ vers 0 |

### Résumé : $u_R(t)$ et $i(t)$
| | Charge | Décharge |
|---|---|---|
| $u_R$ | $u_R(t) = E\,e^{-\frac{t}{\tau}}$ : décroît de $E$ vers 0 | $u_R(t) = -E\,e^{-\frac{t}{\tau}}$ : croît de $-E$ vers 0 |
| $i$ | $i(t) = \dfrac{E}{R}\,e^{-\frac{t}{\tau}}$ : décroît de $\dfrac{E}{R}$ vers 0 | $i(t) = -\dfrac{E}{R}\,e^{-\frac{t}{\tau}}$ : croît de $-\dfrac{E}{R}$ vers 0 |

---

## Fiche méthode Taki — Réponse d'un dipôle RC à un échelon de tension

### Résumé : le dipôle RC
- **Échelon de tension :** tension qui passe brutalement de 0 V à une valeur constante $E$.
- **Réponse d'un dipôle :** comportement de la tension aux bornes du dipôle suite à l'application d'une tension.
- **Étude expérimentale :** circuit $E$, K, $R$, $C$ en série ; $u_C$ croît de 0 vers $E$ : **régime transitoire** puis **régime permanent** ($u_C = E$).

### Étude théorique — établir l'équation différentielle en fonction de $u_C$, $q$ ou $i$
**Démarche :**
1. Représenter le courant et les tensions par des flèches.
2. Écrire les relations : $u_R = R\,i$ ; $i = \dfrac{dq}{dt} \Rightarrow q = \displaystyle\int i\,dt$ ; $q = C\,u_C$.
3. Appliquer la loi des mailles (K en position 1) : $E - u_R - u_C = 0 \Rightarrow u_R + u_C = E$.

**En fonction de $u_C$ :** $R\,i + u_C = E \Rightarrow R\dfrac{dq}{dt} + u_C = E \Rightarrow RC\dfrac{du_C}{dt} + u_C = E$ ; on multiplie par $\dfrac{1}{RC}$ :
$$\boxed{\frac{du_C}{dt} + \frac{1}{RC}\,u_C = \frac{E}{RC}}$$
**En fonction de $q$ :** $R\,i + \dfrac{q}{C} = E \Rightarrow \left(R\dfrac{dq}{dt} + \dfrac{q}{C} = E\right) \times \dfrac{1}{R}$ :
$$\boxed{\frac{dq}{dt} + \frac{q}{RC} = \frac{E}{R}}$$
**En fonction de $i$ :** $R\,i + \dfrac{1}{C}\displaystyle\int i\,dt = E$ ; on dérive cette équation : $\left(R\dfrac{di}{dt} + \dfrac{1}{C}\,i = 0\right) \times \dfrac{1}{R}$ :
$$\boxed{\frac{di}{dt} + \frac{1}{RC}\,i = 0}$$
**En fonction de $u_R$ :** $u_R + \dfrac{1}{C}\displaystyle\int i\,dt = E$ ; on dérive : $\dfrac{du_R}{dt} + \dfrac{1}{C}\,i = 0$ :
$$\boxed{\frac{du_R}{dt} + \frac{1}{RC}\,u_R = 0}$$

### Solution de l'équation différentielle $\dfrac{du_C}{dt} + \dfrac{1}{RC}u_C = \dfrac{E}{RC}$
$u_C(t)$ s'écrit sous la forme $\boxed{u_C(t) = A\,e^{\alpha t} + B}$ (forme exponentielle), $A$, $B$ et $\alpha$ étant des constantes. **Question : déterminer $A$, $B$ et $\alpha$.**
*Caractéristiques de la fonction exponentielle :* $e^0 = 1$ ; $\dfrac{d\,e^{at}}{dt} = (e^{at})' = a\,e^{at}$ ; $e^{+\infty} = +\infty$ ; $e^{-\infty} = 0$.
*(Dans la suite la fiche écrit la solution sous la forme $u_C = A\,e^{-\alpha t} + B$.)*

**1. Conditions aux limites** ($t = 0$ et $t \to +\infty$) :
- À $t = 0$ le condensateur est déchargé : $u_C(0) = 0 \Rightarrow A\,e^0 + B = 0 \Rightarrow \boxed{A = -B}$
- À $t \to +\infty$ le condensateur est totalement chargé : $u_C = E \Rightarrow A \times 0 + B = E \Rightarrow \boxed{B = E}$
Donc $B = E$ et $A = -E$, d'où $u_C(t) = -E\,e^{-\alpha t} + E$, soit $\boxed{u_C(t) = E\left(1 - e^{-\alpha t}\right)}$.

**2. Calculer $\dfrac{du_C}{dt}$ :** $\dfrac{du_C}{dt} = \left(E - E\,e^{-\alpha t}\right)' = 0 - \left(E\,e^{-\alpha t}\right)' \Rightarrow \boxed{\dfrac{du_C}{dt} = \alpha E\,e^{-\alpha t}}$

**3. On remplace dans l'équation différentielle :**
$\alpha E\,e^{-\alpha t} + \dfrac{E}{RC}\left(1 - e^{-\alpha t}\right) = \dfrac{E}{RC} \Rightarrow \alpha\,e^{-\alpha t} + \dfrac{1}{RC} - \dfrac{1}{RC}e^{-\alpha t} = \dfrac{1}{RC}$
$\Rightarrow e^{-\alpha t}\left(\alpha - \dfrac{1}{RC}\right) = 0$ avec $e^{-\alpha t} \neq 0$ d'où $\alpha - \dfrac{1}{RC} = 0$, donc $\boxed{\alpha = \dfrac{1}{RC} = \dfrac{1}{\tau}}$

**Conclusion :** la solution de l'équation différentielle $\dfrac{du_C}{dt} + \dfrac{1}{RC}u_C = \dfrac{E}{RC}$ est $\boxed{u_C(t) = E\left(1 - e^{-t/\tau}\right)}$.

### La constante de temps $\tau$
**Définition :** on définit la constante de temps $\tau$, une grandeur qui caractérise la rapidité de la charge du condensateur d'un dipôle RC.
$$\boxed{\tau = RC} \quad (\text{s}) = (\Omega) \times (\text{F}) \text{ : } \tau \text{ est un temps}$$
$\tau$ peut être déterminée par :
1. un calcul direct : AN de $\tau = R\,C$ ;
2. méthode graphique : la tangente à l'origine ; la méthode de 63 %.

**Méthode de 63 % :** $u_C(t) = E\left(1 - e^{-t/\tau}\right)$ ; si $t = \tau$ alors $u_C(\tau) = E\left(1 - e^{-1}\right) = E(1 - 0{,}37) = 0{,}63\,E$, d'où $\boxed{u_C = 0{,}63\,E}$.
*Exemple :* si $E = 5\text{ V}$, $u_C(\tau) = 0{,}63 \times 5 = 3{,}15\text{ V}$. Sur la courbe, on projette 3,15 V et on lit l'abscisse.
*Conclusion :* à $\tau$, le condensateur se charge de 3,15 V, c'est-à-dire 63 % de sa charge complète (5 V), donc $\tau = 20\text{ ms}$ (lecture sur le graphe de l'exemple).

**Méthode de la tangente :**
1. On trace la tangente à la courbe à l'origine (au point de démarrage de la courbe).
2. L'intersection de la tangente avec l'asymptote $E$ est un point A.
3. On projette le point A sur l'axe des temps $t$ pour trouver directement $\tau$.

**Remarque — déterminer $\tau$ à partir de la courbe $u_R(t)$ (même cas pour $i(t)$) :**
On sait que $u_R(t) + u_C(t) = E$ (loi des mailles). D'où à $t = \tau$ : $u_R(\tau) = E - u_C(\tau) = E - 0{,}63\,E$ :
$$\boxed{u_R(\tau) = 0{,}37\,E}$$
*Conclusion :* à $\tau$, la tension aux bornes du résistor est $u_R = 0{,}37\,E$ (on projette $0{,}37\,E$ sur la courbe décroissante $u_R(t)$).

### Décharge du condensateur
*Montage :* K en position 2, le condensateur se décharge dans $R$.
- **Allure de $u_C(t)$ :** à $t = 0$, $u_C = E$ ; à $t \to +\infty$, $u_C = 0\text{ V}$ (exponentielle décroissante).
- **Allure de $u_R(t)$ :** à $t = 0$, $u_R = -E$ ; à $t \to +\infty$, $u_R = 0\text{ V}$ (courbe négative qui remonte vers 0).
