# Taki Academy — Bobine, induction et dipôle RL — corrigés transcrits

> Transcription des corrigés manuscrits Taki Academy (usage personnel). Formules réécrites en LaTeX.
> Les passages illisibles sont notés **[illisible]**. Les figures sont décrites ; voir le PDF Taki pour le dessin exact.

---

## Bobine — Exercice 1 (vidéos 1 à 11) — Induction, loi de Lenz, auto-induction

### Énoncé
**I-** Un aimant est placé devant une bobine B en série avec un galvanomètre. L'axe pôle Sud–pôle Nord de l'aimant et l'axe de la bobine sont confondus (le pôle N de l'aimant fait face à la face A de la bobine).
1°) La bobine étant fixe, on lui approche l'aimant suivant son axe.
 a- Décrire ce qu'on observe. b- Y a-t-il un changement si on change le sens de déplacement ? Lequel ? c- Donner le nom de ce phénomène. À quelle cause attribuer ce phénomène ?
2°) a- Énoncer la loi de Lenz. b- La figure représente la face A de la bobine. Reproduire cette figure, préciser le sens du courant dans la bobine au cours d'un **éloignement** de l'aimant et donner le nom de la face.

**II-** Montage : générateur $E$, interrupteur K ; branche 1 : résistor $R$ en série avec la lampe $L_1$ ; branche 2 : bobine (B) en série avec la lampe $L_2$ (lampes identiques ; résistance de la bobine égale à celle du résistor).
1°) À la fermeture de K, les deux lampes ne s'allument pas simultanément. a- Quelle lampe s'allume la première ? b- Quel phénomène physique est mis en évidence ? c- Proposer une interprétation.
2°) En régime permanent, les deux lampes ont le même éclat. Expliquer.

**III-** Une bobine d'inductance $L$ et de résistance $r = 1\ \Omega$ est parcourue par un courant variable $i$. *Courbes : $i(t)$ croît linéairement de 0 à 1 A entre 0 et 200 ms puis décroît jusqu'à 0 à 300 ms ; $u_{AB}(t)$ croît linéairement de 2,5 V à 3,5 V entre 0 et 200 ms, puis vaut environ −4 V à −5 V entre 200 et 300 ms.*
a- Donner l'expression de $i(t)$ sur $[0 ; 200\text{ ms}[$. b- Donner l'expression de la tension aux bornes de la bobine sur $[0 ; 200\text{ ms}[$. c- Déduire $L$ et retrouver $r$. d- Déterminer l'énergie emmagasinée par la bobine à $t_1 = 100\text{ ms}$.

### Corrigé (Taki)
**I-1°) a et b :** *pas de corrigé manuscrit dans les documents Taki.*

**I-1°) c-** Le phénomène est appelé **phénomène d'induction magnétique** (induction électromagnétique). Cause : la variation du champ magnétique créé par l'inducteur (l'aimant) à l'intérieur de la bobine.

**I-2°) a- Loi de Lenz :** le courant induit a un sens tel que, par ses effets électromagnétiques, il **s'oppose à la cause** qui lui donne naissance.
*Tableau du professeur :* aimant au repos : $\|\vec B_a\|$ constante, pas de courant induit. Approche de l'aimant : $\|\vec B_a\|$ augmente, la bobine s'oppose à l'augmentation par un champ induit $\vec b_{induit}$ de sens contraire à $\vec B_a$. Éloignement de l'aimant : $\|\vec B_a\|$ diminue, la bobine s'oppose à la diminution par un champ induit $\vec b_{induit}$ de même sens que $\vec B_a$.

**I-2°) b-** Lors de l'éloignement, $\vec b_{induit}$ a le même sens que $\vec B_a$ ; la face A attire l'aimant qui s'éloigne : **la face A est une face Sud** (le courant tourne, vu de face, dans le sens des aiguilles d'une montre, symbole « S » dessiné sur la face A).

**II-1°) a-** La lampe $L_1$ s'allume la première.
**II-1°) b-** Le phénomène d'**auto-induction**.
**II-1°) c-** $\|\vec B\| = \mu_0\,n\,I$. À la fermeture de K, $I_2$ passe de 0 à une valeur non nulle : $I_2$ augmente $\Rightarrow \|\vec B\|$ augmente ; la bobine s'oppose à cette augmentation par un courant induit $i$ (champ $\vec b_i$). Le courant induit $i$ s'oppose à l'établissement du courant $I_2$ dans la bobine, d'où la lampe $L_2$ s'allume avec un peu de retard.

**II-2°)** Régime permanent : $i = I_2 = $ constante $\Rightarrow \dfrac{di}{dt} = \dfrac{dI_2}{dt} = 0$.
$u_B = L\dfrac{di}{dt} + r\,i \Rightarrow u_B = r\,I_2$ : la bobine se comporte, en régime permanent, comme un résistor.
$u_B = r I_2$ et $u_R = R I_1$ avec $r = R$ (et $u_B = u_R$, branches en parallèle) $\Rightarrow I_1 = I_2$ ; les deux lampes sont identiques, ce qui explique qu'elles ont le même éclat.

**III- a-** D'après la courbe, $i(t)$ est une droite linéaire : $i = a\,t$ avec $a = \dfrac{1}{200 \times 10^{-3}} = 5\ \text{A.s}^{-1}$
$$\boxed{i(t) = 5\,t}$$
**III- b-** La courbe $u(t)$ est une droite affine : $u(t) = a\,t + b$ avec $a = \dfrac{3{,}5 - 2{,}5}{(200 - 0) \times 10^{-3}} = 5\ \text{V.s}^{-1}$ et $b$ (ordonnée à l'origine) $= 2{,}5\text{ V}$ :
$$\boxed{u(t) = 5\,t + 2{,}5} \quad t \in [0 ; 200\text{ ms}[$$
**III- c-** $u(t) = L\dfrac{di}{dt} + r\,i = 5L + r \times 5t$ ; et $u(t) = 5t + 2{,}5$. Par identification : $5r = 5$ et $5L = 2{,}5$
$$\boxed{r = 1\ \Omega} \qquad \boxed{L = 0{,}5\text{ H}}$$
**III- d-** $E_L = \dfrac{1}{2}L\,i^2 = \dfrac{1}{2}L(5t)^2 = \dfrac{25}{2}L\,t^2$
AN : $E_L(t_1 = 100\text{ ms}) = \dfrac{25}{2} \times 0{,}5 \times (10^{-1})^2 \Rightarrow \boxed{E_L = 6{,}25 \times 10^{-2}\text{ J}}$

---

## Résumé Taki « La bobine » (magazine manuscrit, questions types et réponses modèles)

### Introduction
**Qst 1 : Donner la définition et le symbole d'une bobine.**
Une bobine est un dipôle constitué d'un enroulement, dans le même sens, d'un fil conducteur recouvert d'un isolant. *Symbole :* enroulement noté $(L, r)$.
Tension : $\boxed{u_b = L\,\dfrac{di}{dt} + r\,i}$ ; $L$ : l'inductance de la bobine, unité henry (H) ; $r$ : la résistance interne, unité ohm (Ω).

### Le phénomène d'induction électromagnétique
**Qst 2 : Interpréter ce phénomène.** *(Aimant droit S–N à côté d'une bobine reliée à un milliampèremètre.)*
- Lorsqu'on place un aimant (droit) immobile à côté d'une bobine liée à un milliampèremètre, l'aiguille ne dévie pas : l'intensité du courant est nulle dans ce circuit.
- Lorsqu'on déplace l'aimant (ou la bobine), l'aiguille du milliampèremètre dévie : il y a création d'un courant appelé **courant induit** à l'intérieur de la bobine.

**Qst 3 : Donner la cause de ce phénomène et identifier l'induit et l'inducteur.**
L'induction électromagnétique est due à la variation du champ magnétique $\vec B_a$ créé par l'aimant à l'intérieur de la bobine. L'aimant est l'**inducteur** ; la bobine est l'**induit**.

**Qst 4 : Énoncer la loi de Lenz.** Le courant induit a un sens tel qu'il s'oppose, par ses effets électromagnétiques, à la cause qui lui donne naissance.

**Qst 5 : Indiquer sur le schéma le sens de $\vec B_a$ (champ créé par l'aimant), $\vec b_i$ (champ induit), du courant induit et la nature de chaque face de la bobine.**
- $\vec B_a$ est toujours dirigé du Sud vers le Nord de l'aimant (à l'extérieur de l'aimant, il sort du pôle N).
- Lorsqu'on approche l'aimant, la valeur de $\vec B_a$ augmente et $\vec b_i$ va s'opposer à cette augmentation : $\vec B_a$ et $\vec b_i$ sont de sens contraires.
- On détermine le sens du courant induit à l'aide de la **règle de la main droite** (les doigts suivent le courant $i$, le pouce donne $\vec b_i$ ; $\vec b_i$ sort par la face Nord) ou de la **règle du bonhomme d'Ampère** (le bonhomme, traversé par le courant des pieds vers la tête et regardant l'intérieur, indique $\vec b_i$ avec sa main gauche).
- *Exemple (approche du pôle N vers la face A) :* $\vec b_i$ est dirigé de la face Sud vers la face Nord de la bobine (à l'intérieur), donc **face A : Nord** ; **face B : Sud** (la face A repousse le pôle N qui s'approche).

**Qst 6 : Définir la force électromotrice d'induction.**
Dans un circuit ordinaire, la circulation du courant est due à la présence d'un générateur ; or le courant induit est produit sans générateur. Il est donc dû à une **f.é.m. délocalisée**. Elle prend naissance dans le circuit avec la cause et cesse avec elle.

### Le phénomène d'auto-induction électromagnétique
**Interpréter ce phénomène.** *Données : $R = r$ ; $L_1$ et $L_2$ identiques. Montage : branche $R$ + $L_1$ en parallèle avec branche bobine ($r = R$) + $L_2$, générateur $E$ et interrupteur K.*

**1ᵉʳ cas : établissement du courant.** K ouvert : $I = 0$, $\|\vec B\| = 0$ ; K fermé : $I \neq 0$, $\|\vec B\| \neq 0$.
À la fermeture du circuit, le courant varie de 0 à $I \neq 0$, ce qui implique la variation du champ magnétique propre de la bobine, d'où la création d'un courant induit qui s'oppose à l'établissement du courant $I$. On remarque donc que la lampe $L_2$ s'allume avec un certain retard par rapport à $L_1$. Le courant $I$ délivré par le générateur et le courant induit sont de **sens contraires**.

**2ᵉ cas : annulation du courant.** K fermé : $I \neq 0$, $\|\vec B\| \neq 0$ ; K ouvert : $I = 0$, $\|\vec B\| = 0$.
À l'ouverture du circuit, le courant varie de $I \neq 0$ à 0, ce qui implique la variation du champ magnétique propre de la bobine, d'où la création d'un courant induit qui s'oppose à l'annulation du courant $I$. On remarque que la lampe $L_2$ s'éteint avec un certain retard par rapport à $L_1$. Le courant $I$ et le courant induit sont de **même sens**.

Ce phénomène est appelé **auto-induction électromagnétique** ; la bobine joue le rôle de l'induit et de l'inducteur à la fois.

**Qst 8 : Déterminer l'expression de la f.é.m. d'auto-induction.**
$$\boxed{e = -L\,\frac{di}{dt}} \quad (e \text{ en V})$$
**Qst 9 : Déterminer l'expression de l'énergie emmagasinée par la bobine (magnétique).**
$$\boxed{E_L = \frac{1}{2}L\,i^2} \quad E_L \text{ en J}, \ L \text{ en H}, \ i \text{ en A}$$

**Qst 10 : Qu'observe-t-on au niveau de l'interrupteur lorsqu'on ouvre K ? Proposer un circuit pour le protéger.**
On observe une **étincelle** au niveau de l'interrupteur. Circuit de protection : une **diode** placée en parallèle avec la bobine (montée en inverse par rapport au générateur, elle ne conduit pas en fonctionnement normal et laisse circuler le courant d'auto-induction à l'ouverture).

---

## Dipôle RL — Exercice 1 (ex1-corrigé) — Établissement du courant, détermination de E, r et L

### Énoncé
Un circuit est constitué de l'association en série d'un générateur de tension idéal de f.é.m. $E$, d'une bobine d'inductance $L$ et de résistance interne $r$, d'un conducteur ohmique de résistance $R = 50\ \Omega$, d'un ampèremètre et d'un interrupteur K (figure 1). On visualise $u_1(t)$ aux bornes du conducteur ohmique et $u_2(t)$ aux bornes de la bobine ; on ferme K à $t = 0$.
*Figure 2 : courbe 1 croissante de 0 vers 5 V (tangente à l'origine coupant l'asymptote 5 V à $t = 2$ ms) ; courbe 2 décroissante de 6 V vers 1 V ; abscisses $t$ en ms de 0 à 8.*

1. a. Montrer que $u_1(t)$ est régie par $\dfrac{du_1}{dt} + \dfrac{1}{\tau}u_1 = R\dfrac{E}{L}$ où $\tau = \dfrac{L}{R + r}$.
 b. La solution est de type $u_1(t) = A\,e^{-Kt} + B$. Trouver $u_1(t)$ en fonction de $r$, $R$, $L$ et $E$ sachant qu'à $t = 0$ l'intensité est nulle ; préciser l'expression de $K$.
 c. Montrer que $u_2(t) = U_0\,e^{-t/\tau} + b$ ; déterminer $U_0$ et $b$ en fonction de $r$, $R$ et $E$.
2. a. Reproduire le schéma et préciser les connexions de l'oscilloscope pour visualiser $u_1$ sur la voie X et $u_2$ sur la voie Y.
 b. Identifier, en le justifiant, les courbes (1) et (2).
 c. Déduire la valeur de la f.é.m. $E$ et celle de $U_0$.
3. a. Déterminer la valeur $I_p$ de $i(t)$ en régime permanent.
 b. Montrer que $r = \left(\dfrac{E}{U_0} - 1\right)R$. En déduire $r$.
 c. Déterminer graphiquement $\tau$ et déduire $L$.

### Corrigé (Taki)
**1) a.** Loi des mailles : $u_2 + u_1 - E = 0 \Rightarrow r\,i + L\dfrac{di}{dt} + u_1 = E$
$u_1 = R\,i \Rightarrow i = \dfrac{u_1}{R}$ : $r\dfrac{u_1}{R} + \dfrac{L}{R}\dfrac{du_1}{dt} + u_1 = E \Rightarrow u_1\left(\dfrac{r}{R} + 1\right) + \dfrac{L}{R}\dfrac{du_1}{dt} = E$ ; on multiplie par $R$ :
$(R + r)\,u_1 + L\dfrac{du_1}{dt} = R\,E$ ; on divise par $L$ : $\dfrac{du_1}{dt} + \dfrac{R + r}{L}u_1 = \dfrac{R}{L}E$ avec $\dfrac{R + r}{L} = \dfrac{1}{\tau}$ :
$$\boxed{\frac{du_1}{dt} + \frac{1}{\tau}u_1 = R\,\frac{E}{L}}$$

**1) b.** $u_1(t) = A\,e^{-Kt} + B$.
- À $t = 0$, $i = 0 \Rightarrow u_1 = R\,i = 0$ : $u_1(0) = A + B = 0 \Rightarrow \boxed{A = -B}$
- $\dfrac{du_1}{dt} = -KA\,e^{-Kt}$ ; on remplace : $-KA\,e^{-Kt} + \dfrac{1}{\tau}\left(A\,e^{-Kt} + B\right) = \dfrac{R}{L}E$
$\Rightarrow A\,e^{-Kt}\left(\dfrac{1}{\tau} - K\right) + \dfrac{B}{\tau} = \dfrac{R}{L}E$ avec $A\,e^{-Kt} \neq 0$ (et les autres termes constants) :
$\dfrac{1}{\tau} - K = 0$ et $\dfrac{B}{\tau} = \dfrac{E}{L}R$
$$\boxed{K = \frac{1}{\tau}} \qquad B = \tau\,\frac{E}{L}R = \frac{L}{R + r}\cdot\frac{ER}{L} \Rightarrow \boxed{B = \frac{R}{R + r}E} \qquad A = -\frac{R}{R + r}E$$
$$u_1(t) = -\frac{R}{R + r}E\,e^{-t/\tau} + \frac{R}{R + r}E \Rightarrow \boxed{u_1(t) = \frac{R\,E}{R + r}\left(1 - e^{-t/\tau}\right)}$$

**1) c.** $u_2(t) = E - u_1(t) = E - \dfrac{RE}{R + r}\left(1 - e^{-t/\tau}\right) = E - \dfrac{RE}{R + r} + \dfrac{RE}{R + r}e^{-t/\tau}$
$= \dfrac{RE + rE - RE}{R + r} + \dfrac{RE}{R + r}e^{-t/\tau}$
$$\boxed{u_2(t) = \frac{R\,E}{R + r}\,e^{-t/\tau} + \frac{r\,E}{R + r}} \quad \text{avec } U_0 = \frac{RE}{R + r} \text{ et } b = \frac{rE}{R + r}$$

**2) a.** La masse est placée au point M commun au résistor et à la bobine. Voie X : borne supérieure du résistor → $u_1$ ; voie Y : borne inférieure de la bobine → $u_2$ (avec **inversion** de la voie Y, car la masse est au point commun et $u_2$ est fléchée vers la masse).

**2) b.** *(Le corrigé Taki ne détaille pas cette question.)* À $t = 0$, $i = 0$ donc $u_1 = Ri = 0$ : la **courbe 1** (croissante, part de 0) correspond à $u_1(t)$ ; la **courbe 2** (décroissante, part de $E$) correspond à $u_2(t)$.

**2) c.** À $t = 0$ : $u_2 = E \Rightarrow \boxed{E = 6\text{ V}}$
$U_0 = \dfrac{RE}{R + r} = R\,I_0$ ; $\boxed{U_0 = U_{1\,max} = 5\text{ V}}$ (valeur limite de la courbe 1).

**3) a.** $U_0 = R\,I_p \Rightarrow I_p = \dfrac{U_0}{R} = \dfrac{5}{50} \Rightarrow \boxed{I_p = 0{,}1\text{ A}}$

**3) b.** En régime permanent : $E = (R + r)\,I_p$ ① et $U_0 = R\,I_p$ ②.
$\dfrac{①}{②} : \dfrac{E}{U_0} = \dfrac{R + r}{R} \Rightarrow R + r = R\dfrac{E}{U_0} \Rightarrow \boxed{r = R\left(\dfrac{E}{U_0} - 1\right)}$
AN : $r = 50\left(\dfrac{6}{5} - 1\right) \Rightarrow \boxed{r = 10\ \Omega}$

**3) c.** Méthode de la tangente à l'origine : $\tau = 2\text{ ms}$.
$\tau = \dfrac{L}{R + r} \Rightarrow L = (R + r)\,\tau = (50 + 10) \times 2 \times 10^{-3} \Rightarrow \boxed{L = 0{,}12\text{ H}}$

---

## Dipôle RL — Exercice 2 (ex2-corrigé) — Tensions $u_{AB}$ et $u_{BM}$, influence de L et de R

### Énoncé
Circuit série : générateur idéal $E = 6\text{ V}$, interrupteur K, bobine $(L, r)$ entre A et B, résistor $R_0 = 50\ \Omega$ entre B et M. À $t = 0$ on ferme K ; un oscilloscope à mémoire enregistre $u_{AB}$ (bobine) et $u_{BM}$ (résistor).
*Figure 2 : courbe (b) croissante de 0 vers 5 V ; $t$ en ms (graduations 40, 80).*

1. Faire les connexions pour visualiser $u_{AB}$ sur la voie 1 et $u_{BM}$ sur la voie 2.
2. Établir l'équation différentielle qui régit $u_{BM}(t)$.
3. En déduire que celle relative à $u_{AB}$ s'écrit $u_{AB} + \dfrac{L}{R}\dfrac{du_{AB}}{dt} = r\dfrac{E}{R}$.
4. a. Vérifier que $u_{AB}(t) = r\dfrac{E}{R} + \dfrac{R_0}{R}E\,e^{-t/\tau_1}$ est solution. b. En déduire $u_{BM}(t)$.
5. On obtient la courbe (b). a. Cette tension est-elle observée sur la voie 1 ou 2 ? Justifier.
 b1. Déterminer $I_0$ en régime permanent ; déduire $r$. b2. Déterminer graphiquement $\tau_1$ ; déduire $L$. b3. Tracer la courbe (a) visualisée sur l'autre voie.
6. Tracer l'allure de $u_{BM}(t)$ si : a. on remplace la bobine par $L' = 2L$ (même résistor) ; b. on remplace le résistor par $R' = 2R_0$ (même bobine).

### Corrigé (Taki)
**1)** Voie 1 au point A (→ $u_{AB}$) ; masse au point B (commun aux deux tensions) ; voie 2 au point M avec **inversion** (→ $u_{BM}$).

**2)** Loi des mailles : $u_{BM} + u_{AB} - E = 0 \Rightarrow R_0\,i + r\,i + L\dfrac{di}{dt} = E \Rightarrow (R_0 + r)\,i + L\dfrac{di}{dt} = E$
$\Rightarrow i + \dfrac{L}{R_0 + r}\dfrac{di}{dt} = \dfrac{E}{R_0 + r}$ ; on multiplie par $R_0$ ($u_{BM} = R_0\,i$) :
$$\boxed{u_{BM} + \frac{L}{R_0 + r}\,\frac{du_{BM}}{dt} = R_0\,\frac{E}{R_0 + r}}$$

**3)** $u_{BM} = E - u_{AB}$ ; l'équation devient : $E - u_{AB} + \dfrac{L}{R_0 + r}\dfrac{d}{dt}(E - u_{AB}) = \dfrac{R_0}{R_0 + r}E$
$\Rightarrow -u_{AB} - \dfrac{L}{R_0 + r}\dfrac{du_{AB}}{dt} = \dfrac{R_0}{R_0 + r}E - E$ ; on multiplie par $(-1)$ :
$u_{AB} + \dfrac{L}{R_0 + r}\dfrac{du_{AB}}{dt} = E - \dfrac{R_0}{R_0 + r}E = \dfrac{rE}{R_0 + r}$
$$\boxed{u_{AB} + \frac{L}{R}\,\frac{du_{AB}}{dt} = \frac{r}{R}\,E} \quad \text{avec } R = R_0 + r$$

**4) a.** $u_{AB} = \dfrac{r}{R}E + \dfrac{R_0}{R}E\,e^{-t/\tau_1}$ avec $\tau_1 = \dfrac{L}{R} = \dfrac{L}{R_0 + r}$ ; $\dfrac{du_{AB}}{dt} = -\dfrac{R_0}{R}\dfrac{E}{\tau_1}e^{-t/\tau_1}$
Dans l'équation : $\dfrac{rE}{R} + \dfrac{R_0}{R}E\,e^{-t/\tau_1} - \dfrac{L}{R}\cdot\dfrac{R_0 E}{R\,\tau_1}e^{-t/\tau_1} = \dfrac{rE}{R} + \dfrac{R_0}{R}E\,e^{-t/\tau_1} - \dfrac{R_0}{R}E\,e^{-t/\tau_1} = \dfrac{rE}{R}$ (car $\dfrac{L}{R\,\tau_1} = 1$) : $u_{AB}$ est une solution de l'équation différentielle.

**4) b.** $u_{BM} = E - u_{AB} = E - \dfrac{rE}{R} - \dfrac{R_0}{R}E\,e^{-t/\tau_1} = \dfrac{ER_0 + Er - Er}{R_0 + r} - \dfrac{R_0}{R}E\,e^{-t/\tau_1}$
$$\boxed{u_{BM}(t) = \frac{R_0}{R}E\left(1 - e^{-t/\tau_1}\right)}$$
Soit $U_0 = \dfrac{R_0}{R}E = R_0\,I_0$ ($u_{BM}$ en régime permanent, $I_0$ : $i$ en régime permanent).

**5) a.** À $t = 0$, $i = 0 \Rightarrow u_{BM} = R_0\,i = 0$ ; et $u_{AB}(0) = \dfrac{rE}{R} + \dfrac{R_0}{R}E = \dfrac{R_0 + r}{R}E = E$. Donc la courbe (b) (qui part de 0) → $u_{BM}(t)$ ; elle est observée sur la **voie 2**.

**5) b1.** $U_0 = R_0\,I_0 \Rightarrow I_0 = \dfrac{U_0}{R_0} = \dfrac{5}{50} = 0{,}1\text{ A}$
$E = (R_0 + r)\,I_0 \Rightarrow r = \dfrac{E}{I_0} - R_0 = \dfrac{6}{0{,}1} - 50 \Rightarrow \boxed{r = 10\ \Omega}$

**5) b2.** Méthode de la tangente à l'origine : $\tau_1 = 20\text{ ms}$.
$\tau_1 = \dfrac{L}{R_0 + r} \Rightarrow L = (R_0 + r)\,\tau_1 = (50 + 10) \times 20 \times 10^{-3} \Rightarrow \boxed{L = 1{,}2\text{ H}}$

**5) b3.** $u_{AB} = \dfrac{rE}{R} + \dfrac{R_0E}{R}e^{-t/\tau_1}$ : à $t = 0$, $u_{AB} = E = 6\text{ V}$ ; quand $t \to +\infty$, $u_{AB} = \dfrac{rE}{R} = r\,I_0 = 10 \times 0{,}1 = 1\text{ V}$. *Courbe (a) : décroissante de 6 V vers 1 V.*

**6) a.** $L' = 2L$ : $\tau' = \dfrac{L'}{R_0 + r} = 2\tau_1 = 40\text{ ms}$ ; $U_0 = \dfrac{R_0 E}{R_0 + r}$ **ne varie pas** (5 V). Le régime permanent est atteint pour $t = 5\tau' = 200\text{ ms}$. *Courbe plus lente, même asymptote 5 V.*

**6) b.** $R' = 2R_0$ : $\tau'' = \dfrac{L}{2R_0 + r} = \dfrac{1{,}2}{2 \times 50 + 10} = \dfrac{1{,}2}{110} \approx 10\text{ ms}$ ;
$U_0'' = 2R_0\dfrac{E}{2R_0 + r} = \dfrac{100 \times 6}{100 + 10} = 5{,}45\text{ V}$ ; le régime permanent est atteint à $t = 5\tau'' \approx 50\text{ ms}$. *Courbe plus rapide, asymptote un peu plus haute (5,45 V).*

---

## Dipôle RL — Exercice 3 (ex3-corrigé) — Établissement du courant, calcul de I, r, E, τ et L

### Énoncé
Circuit : générateur de tension continue de f.é.m. $E$, interrupteur K, bobine $(L, r)$ entre A et B, conducteur ohmique $R = 35\ \Omega$ entre B et C.
1. Établir l'équation différentielle relative à l'intensité $i$ au cours de son établissement.
2. Cette équation admet une solution de la forme $i = A\,e^{-\alpha t} + B$. Déterminer les expressions littérales de : a. $A$, $B$ et $\alpha$ ; b. $u_{AB}(t)$ et $u_{BC}(t)$.
3. En régime permanent, en déduire l'expression de : a. l'intensité $I$ ; b. $u_{AB}$ et $u_{BC}$.
4. *Courbe $u_{AB}(t)$ : décroissante de 9 V vers 2 V ; courbe $u_{BC}(t)$ : croissante de 0 vers 7 V, tangente à l'origine coupant l'asymptote à $t = 2$ ms ; $t$ en ms de 0 à 10.*
 a. Calculer $I$, $r$ et $E$. b. Calculer la constante de temps $\tau$ et en déduire $L$.

### Corrigé (Taki)
**1)** Loi des mailles : $u_{BC} + u_{AB} - E = 0 \Rightarrow R\,i + r\,i + L\dfrac{di}{dt} = E \Rightarrow (R + r)\,i + L\dfrac{di}{dt} = E$
$$\boxed{i + \frac{L}{R + r}\,\frac{di}{dt} = \frac{E}{R + r}}$$

**2) a.** $i(t) = A\,e^{-\alpha t} + B$ ; $\dfrac{di}{dt} = -\alpha A\,e^{-\alpha t}$. L'équation devient :
$A\,e^{-\alpha t} + B - \alpha A\dfrac{L}{R + r}e^{-\alpha t} = \dfrac{E}{R + r} \Rightarrow A\,e^{-\alpha t}\left(1 - \alpha\dfrac{L}{R + r}\right) + B = \dfrac{E}{R + r}$
(ceci est vrai $\forall t$ ; $A\,e^{-\alpha t} \neq 0$) :
$$\boxed{B = \frac{E}{R + r}} \qquad 1 - \alpha\frac{L}{R + r} = 0 \Rightarrow \boxed{\alpha = \frac{R + r}{L} = \frac{1}{\tau}}$$
À $t = 0$, $i = 0$ : $A + B = 0 \Rightarrow A = -B \Rightarrow \boxed{A = -\dfrac{E}{R + r}}$

**2) b.** $i = \dfrac{E}{R + r}\left(1 - e^{-t/\tau}\right)$
$u_{BC} = R\,i \Rightarrow \boxed{u_{BC} = \dfrac{RE}{R + r}\left(1 - e^{-t/\tau}\right)}$
$u_{AB} = E - u_{BC} = E - \dfrac{RE}{R + r} + \dfrac{RE}{R + r}e^{-t/\tau} = \dfrac{ER + rE - RE}{R + r} + \dfrac{RE}{R + r}e^{-t/\tau}$
$$\boxed{u_{AB} = \frac{rE}{R + r} + \frac{R}{R + r}E\,e^{-t/\tau}}$$

**3) a.** En régime permanent : $i = I_p = \dfrac{E}{R + r}$ (limite de $i(t) = \dfrac{E}{R + r}\left(1 - e^{-t/\tau}\right)$).
**3) b.** $U_{AB} = r\dfrac{E}{R + r} = r\,I_p$ ; $U_{BC} = \dfrac{RE}{R + r} = R\,I_p$.

**4) a.** En régime permanent : $U_{BC} = R\,I_p \Rightarrow I = \dfrac{U_{BC}}{R}$ ; AN : $I = \dfrac{7}{35} \Rightarrow \boxed{I = 0{,}2\text{ A}}$
$U_{AB} = r\,I_p \Rightarrow r = \dfrac{U_{AB}}{I_p} = \dfrac{2}{0{,}2} \Rightarrow \boxed{r = 10\ \Omega}$
$I = \dfrac{E}{R + r} \Rightarrow E = (R + r)\,I = (35 + 10) \times 0{,}2 \Rightarrow \boxed{E = 9\text{ V}}$

**4) b.** Graphiquement (tangente à l'origine sur $u_{BC}$) : $\tau = 2\text{ ms}$.
$\tau = \dfrac{L}{R + r} \Rightarrow L = \tau(R + r) = 2 \times 10^{-3} \times (35 + 10) \Rightarrow \boxed{L = 9 \times 10^{-2}\text{ H}}$

---

## Magazine Taki « Le dipôle RL » (questions types et réponses modèles)

*Schéma du circuit :* générateur $E$, commutateur (positions 1 et 2), bobine $(L, r)$ et résistor $R$ en série. **Position 1 :** établissement du courant ; **position 2 :** rupture du courant.

**Qst 1 : Établir l'équation différentielle relative à $i(t)$.**
*Position 1* — loi des mailles : $u_b + u_R - E = 0 \Rightarrow L\dfrac{di}{dt} + r\,i + R\,i = E \Rightarrow L\dfrac{di}{dt} + (r + R)\,i = E$
$$\boxed{\frac{di}{dt} + \frac{1}{\tau}\,i = \frac{E}{L}} \quad \text{avec } \tau = \frac{L}{r + R}$$
*Position 2* — loi des mailles : $u_b + u_R = 0 \Rightarrow L\dfrac{di}{dt} + (r + R)\,i = 0$
$$\boxed{\frac{di}{dt} + \frac{1}{\tau}\,i = 0} \quad \text{avec } \tau = \frac{L}{R + r}$$

**Qst 2 : Vérifier la solution de l'équation différentielle.**
*Position 1 :* $i(t) = I_0\left(1 - e^{-t/\tau}\right)$ avec $I_0 = \dfrac{E}{R + r}$.
$\dfrac{d}{dt}I_0\left(1 - e^{-t/\tau}\right) + \dfrac{1}{\tau}I_0\left(1 - e^{-t/\tau}\right) = \dfrac{I_0}{\tau}e^{-t/\tau} + \dfrac{I_0}{\tau} - \dfrac{I_0}{\tau}e^{-t/\tau} = \dfrac{I_0}{\tau}$ ; il faut $\dfrac{I_0}{\tau} = \dfrac{E}{L} \Rightarrow I_0 = \dfrac{\tau E}{L} = \dfrac{L}{R + r}\cdot\dfrac{E}{L} \Rightarrow \boxed{I_0 = \dfrac{E}{R + r}}$ : donc $i(t) = I_0\left(1 - e^{-t/\tau}\right)$ est solution.
*Position 2 :* $i(t) = I_0\,e^{-t/\tau}$ ; $\dfrac{di}{dt} = -\dfrac{I_0}{\tau}e^{-t/\tau}$ ; $\dfrac{di}{dt} + \dfrac{1}{\tau}i = -\dfrac{I_0}{\tau}e^{-t/\tau} + \dfrac{I_0}{\tau}e^{-t/\tau} = 0$ : $i(t) = I_0\,e^{-t/\tau}$ est une solution.

**Qst 3 : Tracer l'allure de $i(t)$.**
*Position 1 :* $i(0) = 0$ ; $i(+\infty) = I_0$ ; à $t = \tau$, $i = 0{,}63\,I_0$ (courbe croissante).
*Position 2 :* $i(0) = I_0$ ; $i(+\infty) = 0$ ; à $t = \tau$, $i = 0{,}37\,I_0$ (courbe décroissante).

**Qst 4 : Établir l'équation différentielle relative à $u_R(t)$.**
*Position 1 :* $\dfrac{di}{dt} + \dfrac{r + R}{L}i = \dfrac{E}{L}$ ; on multiplie par $R$ : $\boxed{\dfrac{du_R}{dt} + \dfrac{r + R}{L}u_R = \dfrac{RE}{L}}$
*Position 2 :* $L\dfrac{di}{dt} + (r + R)\,i = 0$ ; ×R : $\boxed{\dfrac{du_R}{dt} + \dfrac{r + R}{L}u_R = 0}$

**Qst 5 : En déduire celle relative à $u_b(t)$** (position 1).
$u_R = E - u_b$ : $\dfrac{d}{dt}(E - u_b) + \dfrac{R + r}{L}(E - u_b) = \dfrac{RE}{L} \Rightarrow -\dfrac{du_b}{dt} - \dfrac{R + r}{L}u_b = \dfrac{RE}{L} - \dfrac{(R + r)E}{L} = -\dfrac{rE}{L}$
$$\boxed{\frac{du_b}{dt} + \frac{R + r}{L}\,u_b = \frac{r\,E}{L}}$$

**Qst 6 : Établir les expressions des tensions $u_R$ et $u_b$.**
*Position 1 :* $u_R = R\,i = R\,I_0\left(1 - e^{-t/\tau}\right) \Rightarrow \boxed{u_R = \dfrac{RE}{R + r}\left(1 - e^{-t/\tau}\right)}$
Loi des mailles : $u_b = E - u_R = \dfrac{(R + r)E - RE\left(1 - e^{-t/\tau}\right)}{R + r} = \dfrac{RE + rE - RE + RE\,e^{-t/\tau}}{R + r}$
$$\boxed{u_b = \frac{rE}{R + r} + \frac{RE}{R + r}\,e^{-t/\tau}}$$
*Position 2 :* $u_R = R\,i = R\,I_0\,e^{-t/\tau} = \boxed{\dfrac{RE}{R + r}e^{-t/\tau}}$ ; loi des mailles $u_b + u_R = 0 \Rightarrow u_b = -u_R \Rightarrow \boxed{u_b = -\dfrac{RE}{R + r}e^{-t/\tau}}$

**Qst 7 : Tracer l'allure de $u_R$ et $u_b$.**
*Position 1 :* $u_R = R I_0\left(1 - e^{-t/\tau}\right)$ : $u_R(0) = 0$, $u_R(+\infty) = R I_0$ (croissante).
*Position 2 :* $u_R = R I_0\,e^{-t/\tau}$ : $u_R(0) = R I_0$, $u_R(+\infty) = 0$ (décroissante).
*Allure de $u_b$ (position 1) :* $u_b = E - R I_0\left(1 - e^{-t/\tau}\right)$ : $u_b(0) = E$ ; $u_b(+\infty) = E - R I_0$ (décroissante vers $r I_0$).
*Remarque :* en régime permanent ($t \to +\infty$), $i = I_0 = $ cte : $u_b = E - R I_0 = E - R\dfrac{E}{R + r} = \dfrac{(R + r)E - RE}{R + r} = \dfrac{rE}{R + r} = r\,I_0$.
*Remarque :* si la bobine est purement inductive, $r = 0$ : en régime permanent $u_b = 0$ (courbe décroissante de $E$ à 0). Dans ce cas la bobine est appelée **purement inductive**, **idéale** ou **de résistance négligeable** ; on note $u_L = L\dfrac{di}{dt}$.

**Qst 8 : Donner le nom, la définition et la signification physique de la constante $\tau$.**
- *Nom :* la constante de temps.
- *Définition :* grandeur physique qui renseigne sur la rapidité de l'établissement et de l'annulation du courant.
- *Signification physique :* c'est le temps nécessaire pour que l'intensité du courant atteigne 63 % de sa valeur maximale.
