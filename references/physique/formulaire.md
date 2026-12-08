# Formulaire — uniquement les formules du programme 4ème SI

> Toutes les formules sont écrites en LaTeX : c'est le format à utiliser dans les réponses.

## P1 — Dipôle RC
- $q = C\,u_C$ ; $\quad i = \dfrac{dq}{dt} = C\,\dfrac{du_C}{dt}$ ; $\quad E_C = \dfrac{1}{2}\,C\,u_C^2$
- Équation (charge sous tension $E$) : $$RC\,\dfrac{du_C}{dt} + u_C = E$$
- Charge : $u_C(t) = E\left(1 - e^{-\frac{t}{\tau}}\right)$ ; $\quad i(t) = \dfrac{E}{R}\,e^{-\frac{t}{\tau}}$
- Décharge : $u_C(t) = U_0\,e^{-\frac{t}{\tau}}$
- $\tau = R\,C$ ; à $t = \tau$ : $u_C = 0{,}63\,E$ (charge) ou $0{,}37\,U_0$ (décharge) ; régime permanent après $\approx 5\tau$

## P2 — Dipôle RL
- $u_L = L\,\dfrac{di}{dt} + r\,i$ ; $\quad E_L = \dfrac{1}{2}\,L\,i^2$
- Équation : $$L\,\dfrac{di}{dt} + (R + r)\,i = E$$
- Établissement : $i(t) = I_0\left(1 - e^{-\frac{t}{\tau}}\right)$ avec $I_0 = \dfrac{E}{R + r}$
- $\tau = \dfrac{L}{R + r}$

## P3 — RLC libre / LC
- Équation (RLC) : $$L\,\dfrac{d^2q}{dt^2} + R_t\,\dfrac{dq}{dt} + \dfrac{q}{C} = 0$$
- Énergie : $E = \dfrac{1}{2}\,L\,i^2 + \dfrac{q^2}{2C}$ ; $\quad \dfrac{dE}{dt} = -R_t\,i^2 < 0$
- LC idéal : $\dfrac{d^2q}{dt^2} + \omega_0^2\,q = 0$ ; $\quad \omega_0 = \dfrac{1}{\sqrt{LC}}$ ; $\quad T_0 = 2\pi\sqrt{LC}$
- $q(t) = Q_m \sin(\omega_0 t + \varphi_q)$ ; $\quad E = \dfrac{Q_m^2}{2C} = \dfrac{1}{2}\,L\,I_m^2 = \text{constante}$

## P4 — RLC forcé
- $u(t) = U_m \sin(2\pi N t)$ ; $\quad i(t) = I_m \sin(2\pi N t + \varphi)$
- $Z = \sqrt{R_t^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}$ ; $\quad I_m = \dfrac{U_m}{Z}$
- $\cos\varphi = \dfrac{R_t}{Z}$ ; $\quad \tan\varphi = \dfrac{\frac{1}{C\omega} - L\omega}{R_t}$ ($\varphi$ : phase de $i$ par rapport à $u$)
- $L\omega > \dfrac{1}{C\omega}$ : circuit inductif ($i$ en retard) ; $L\omega < \dfrac{1}{C\omega}$ : capacitif ($i$ en avance)
- Résonance d'intensité : $N_0 = \dfrac{1}{2\pi\sqrt{LC}}$ ; $Z = R_t$ ; $I_{m,\max} = \dfrac{U_m}{R_t}$ ; $\varphi = 0$
- Surtension : $Q = \dfrac{U_{Cm}}{U_m} = \dfrac{L\,\omega_0}{R_t} = \dfrac{1}{R_t\,C\,\omega_0}$
- Puissance moyenne : $P = U\,I\cos\varphi = R_t\,I^2$ (valeurs efficaces, $U = \dfrac{U_m}{\sqrt{2}}$)

## P5 — Ondes mécaniques progressives
- $\lambda = v\,T = \dfrac{v}{N}$
- $y_M(t) = y_S(t - \theta)$ avec $\theta = \dfrac{x}{v}$ (pour $t \geq \theta$ ; $y_M = 0$ avant)
- Si $y_S = a\sin(2\pi N t + \varphi)$ : $\quad y_M = a\sin\left(2\pi N t + \varphi - \dfrac{2\pi x}{\lambda}\right)$
- En phase : $d = k\lambda$ ; opposition de phase : $d = (2k+1)\dfrac{\lambda}{2}$
- Stroboscope : immobilité apparente si $N = k\,N_e$

## P6 — Filtres
- $T = \dfrac{U_{Sm}}{U_{Em}}$ ; $\quad G = 20\log T$ (dB) ; coupure : $G = G_0 - 3\text{ dB} \Leftrightarrow T = \dfrac{T_0}{\sqrt{2}}$
- Passe-bas RC : $T = \dfrac{1}{\sqrt{1 + (2\pi N R C)^2}}$ ; $\quad N_c = \dfrac{1}{2\pi R C}$
- Passe-bande RLC (sortie aux bornes de $R$) : $T = \dfrac{R}{Z}$ ; $T$ maximale à $N_0$ ; bande passante $\Delta N = N_2 - N_1 = \dfrac{R_t}{2\pi L}$ ; $Q = \dfrac{N_0}{\Delta N}$

## C1–C2 — Dosage et quantité de matière
- $n = \dfrac{m}{M}$ ; $\quad n = C\,V$ ; $\quad n = \dfrac{V}{V_m}$
- Équivalence acide-base : $C_a\,V_a = C_b\,V_{bE}$
- Acide faible : à $V_b = \dfrac{V_{bE}}{2}$, $\;\mathrm{pH} = \mathrm{p}K_a$
- Acide fort / base forte : $\mathrm{pH}_E = 7$ (à 25 °C) ; acide faible / base forte : $\mathrm{pH}_E > 7$

## C4 — Pile
- Symbole : $\mathrm{M_1 \;|\; M_1^{n+} \;||\; M_2^{n+} \;|\; M_2}$
- $E = E_{\text{droite}} - E_{\text{gauche}}$ ; si $E > 0$ : la borne de droite est le pôle $+$
- Pile Daniell ($n = 2$) : $E = E^\circ - 0{,}03\,\log\dfrac{[\mathrm{Zn^{2+}}]}{[\mathrm{Cu^{2+}}]}$
- Cas général : $E = E^\circ - \dfrac{0{,}06}{n}\log\pi$ ; à l'équilibre $E = 0 \Rightarrow E^\circ = \dfrac{0{,}06}{n}\log K$

## C5–C6 — Alcools
- $\mathrm{C_nH_{2n+1}OH}$ (soit $\mathrm{C_nH_{2n+2}O}$) ; classe selon le nombre de C liés au carbone fonctionnel
- Primaire $\longrightarrow$ aldéhyde ($\mathrm{R{-}CHO}$) $\longrightarrow$ acide ($\mathrm{R{-}COOH}$) ; secondaire $\longrightarrow$ cétone ($\mathrm{R{-}CO{-}R'}$) ; tertiaire : rien
- DNPH : précipité jaune avec aldéhyde ET cétone ; Fehling (rouge brique) / Schiff (rose) : aldéhyde seulement
