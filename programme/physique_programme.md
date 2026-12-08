# Programme — Sciences physiques, Bac Sciences de l'informatique (Tunisie)

> **Mise à jour (décembre 2026, bac-info-trainer).** Les sujets officiels 2015–2026 et les cours Taki « Bac Info » montrent que le programme réel compte **plus de chapitres** que la liste P1–P6 / C1–C6 ci-dessous (construite en octobre à partir de sites web). Ce tableau fait foi ; la liste détaillée plus bas reste valable pour le contenu de chaque chapitre.

| Code | Chapitre (dossier `references/physique/bac-par-chapitre/`) | Au bac 2015–2026 | Statut |
|---|---|---|---|
| P1 | Condensateur et dipôle RC | 8 exercices | au programme |
| P2 | Bobine, induction et dipôle RL | 9 | au programme |
| P3 | Oscillations libres (RLC, LC, entretien) | 2 | au programme |
| P4 | Oscillations électriques forcées (RLC série) | 6 | au programme |
| P5 | Filtres électriques (passe-bas, passe-haut, passe-bande, gain en dB) | 13 | au programme (passe-haut et filtres actifs présents dans les sujets 2010–2026) |
| P6 | Signaux périodiques non sinusoïdaux (astable, multivibrateur) | 3 | au programme |
| P7 | Conversion des signaux (CNA ; CAN ⚠️ à confirmer) | 7 | au programme |
| P8 | Ondes mécaniques progressives | 12 | au programme |
| P9 | Interaction onde-matière (diffraction) | 2 (documents scientifiques) | au programme, surtout en document |
| P10 | Transmission d'un signal (modulation / démodulation d'amplitude) | 9 | au programme |
| C1 | Quantité de matière et dosages | 5 | au programme |
| C2 | Pile électrochimique | 6 | au programme |
| C3 | Électrolyse | 7 | au programme |
| C4 | Alcools et composés organiques (oxydation ménagée) | 5 | au programme |

Toujours hors programme : nombres complexes et notation $j$ en électricité, mécanique de Newton, radioactivité et noyau, pendule élastique.

> **RÈGLE ABSOLUE pour Claude :** n'utiliser QUE les notions listées ci-dessous.
> Si une question demande une notion absente de cette liste, le dire clairement
> (« hors programme 4ème SI ») avant de répondre, et proposer la méthode du programme.

Statut : liste construite à partir de sources en ligne (voir fin du fichier).
Les lignes marquées ⚠️ sont **à confirmer avec le professeur** puis à corriger ici.

---

## PHYSIQUE

### P1 — Le condensateur et le dipôle RC (Trimestre 1)
- Condensateur : charge q, capacité C, relation q = C·u_C, intensité i = dq/dt
- Énergie électrique emmagasinée : E_C = ½ C u_C²
- Réponse d'un dipôle RC à un échelon de tension : charge et décharge
- Équation différentielle en u_C (ou q, ou i), solution exponentielle
- Constante de temps τ = RC : détermination (calcul, tangente à l'origine, 63 % / 37 %)
- Influence de R et de C sur la durée de charge

### P2 — La bobine et le dipôle RL (Trimestre 1)
- Phénomène d'auto-induction, inductance L, loi de Lenz (qualitatif)
- Tension aux bornes d'une bobine : u_L = L·di/dt + r·i
- Énergie magnétique : E_L = ½ L i²
- Réponse d'un dipôle RL à un échelon : établissement et rupture du courant
- Équation différentielle en i, constante de temps τ = L / R_total

### P3 — Oscillations électriques libres : RLC série (Trimestre 1)
- Décharge d'un condensateur dans une bobine
- Régimes : pseudo-périodique, critique, apériodique (identification sur courbe)
- Équation différentielle ; énergie totale E = ½ L i² + q²/(2C) ; dissipation par effet Joule (dE/dt = −R_t i²)
- Cas idéal LC (non amorti) : q(t) = Q_m sin(ω₀t + φ), T₀ = 2π√(LC), conservation de l'énergie

### P4 — Oscillations électriques forcées en régime sinusoïdal : RLC série (Trimestre 2)
- Excitateur / résonateur ; u(t) = U_m sin(ωt), i(t) = I_m sin(ωt + φ)
- Impédance Z, construction de Fresnel, déphasage φ (avance / retard)
- Résonance d'intensité : N₀ = 1/(2π√(LC)), Z = R_total, φ = 0
- Facteur de surtension Q = U_Cmax / U_m = L ω₀ / R_t = 1/(R_t C ω₀)
- Puissance moyenne P = U I cos φ ; facteur de puissance
- Influence de R sur l'acuité de la résonance

### P5 — Ondes mécaniques progressives (Trimestre 2)
- Onde transversale / longitudinale ; célérité v
- Onde progressive sinusoïdale : double périodicité (temporelle T, spatiale λ), λ = v·T = v/N
- Élongation d'un point M : y_M(t) = y_S(t − x/v) ; retard θ = x/v
- Points vibrant en phase (d = kλ) / en opposition de phase (d = (2k+1)λ/2)
- Corde, surface de l'eau ; aspect de la corde à un instant donné vs. diagramme de mouvement d'un point
- Éclairage stroboscopique (immobilité apparente, mouvement ralenti)

### P6 — Les filtres électriques (Trimestre 3)
- Transmittance T = U_Sm / U_Em ; gain G = 20 log T (dB)
- Fréquence(s) de coupure à −3 dB ; bande passante
- Filtre passe-bas RC (passif) : fréquence de coupure N_c = 1/(2πRC)
- Filtre passe-bande RLC (passif) : bande passante, lien avec la résonance
- Courbes de réponse T(N) et G(N) : lecture et exploitation
- ⚠️ Filtre passe-haut, filtres actifs (avec amplificateur opérationnel) : **à confirmer**

### ⚠️ À confirmer avec le professeur (NE PAS utiliser tant que non confirmé)
- Modulation / démodulation d'amplitude (citée par une source)
- Oscillations mécaniques (pendule élastique), interaction onde-matière / diffraction
- Spectre atomique, noyau atomique, radioactivité, réactions nucléaires
  (ces chapitres apparaissent sur un site, mais semblent appartenir au programme
  des sections Maths / Sciences expérimentales / Technique)

---

## CHIMIE

### C1 — Dosage (Trimestre 1)
- Réaction acide-base support du dosage ; équivalence : C_a V_a = C_b V_bE
- Dosage pH-métrique : courbe pH = f(V_b), point d'équivalence (méthode des tangentes)
- Acide fort / base forte ; acide faible / base forte : pH à la demi-équivalence = pKa
- Choix d'un indicateur coloré (zone de virage contenant le pH d'équivalence)
- ⚠️ Dosage d'oxydoréduction : à confirmer

### C2 — Détermination d'une quantité de matière (Trimestre 2)
- n = m/M ; n = C·V ; n = V_gaz / V_m
- Exploitation d'une réaction totale pour déterminer une quantité de matière
- Tableau d'avancement, réactif limitant, avancement maximal

### C3 — ⚠️ (chapitre manquant dans la source — sans doute oxydoréduction : à confirmer)

### C4 — Pile électrochimique (Trimestre 2)
- Couples redox, demi-équations ; pile Daniell (Zn/Cu) et autres piles du type M₁|M₁ⁿ⁺||M₂ᵖ⁺|M₂
- Symbole conventionnel, pont salin, polarité, sens du courant et des électrons
- Équation chimique associée à la pile
- f.é.m. E ; f.é.m. standard E° ; loi de Nernst appliquée à la pile
  (ex. pile Daniell : E = E° − 0,03 log([Zn²⁺]/[Cu²⁺]))
- Évolution de E pendant le fonctionnement ; pile usée (E = 0, équilibre)
- Potentiel standard d'électrode, classement des couples, électrode normale à hydrogène

### C5 — Les alcools aliphatiques saturés (Trimestre 3)
- Formule générale CₙH₂ₙ₊₁OH ; groupe hydroxyle
- Nomenclature ; classes : primaire, secondaire, tertiaire
- Isomérie de position / de chaîne

### C6 — Oxydation ménagée des alcools (Trimestre 3)
- Alcool primaire → aldéhyde → acide carboxylique
- Alcool secondaire → cétone ; alcool tertiaire : pas d'oxydation ménagée
- Oxydants : ion dichromate, ion permanganate (en milieu acide), dioxygène (catalyse)
- Tests d'identification : DNPH (composé carbonylé), liqueur de Fehling / réactif de Schiff (aldéhyde), BBT (acide)
- Équations des réactions (demi-équations redox)

---

## HORS PROGRAMME (ne jamais utiliser, même si « plus simple »)
- Calcul intégral non vu en maths, équations différentielles résolues par des méthodes universitaires (Laplace, nombres complexes en électricité, notation j)
- Mécanique de Newton approfondie, mécanique quantique, relativité
- Thermodynamique, cinétique chimique détaillée, chimie organique au-delà des alcools / aldéhydes / cétones / acides
- Méthodes de résolution des programmes français (Terminale) ou marocains quand elles diffèrent

---

### Sources consultées (octobre 2026)
- mathinfo.tn — Physique 4ème Sciences Informatiques (liste des chapitres par trimestre) : https://mathinfo.tn/physique/p4si.php
- tadris.tn — Programme Physique Bac Informatique : https://www.tadris.tn/app/85/Physique/Bac-Informatique (liste plus large, probablement d'une autre section)
- devoirplus.tn — Bac Sciences Physiques : https://devoirplus.tn/bac-sciences-tunisie
- bacweb.tn — corrigé Bac 2011 informatique (mentionne la pile Daniell)
