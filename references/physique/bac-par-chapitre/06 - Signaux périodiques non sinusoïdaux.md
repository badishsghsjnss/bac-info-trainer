# Signaux périodiques non sinusoïdaux — exercices réels du bac (section Sciences de l'informatique)

> Texte obtenu par reconnaissance de caractères (OCR) des sujets officiels : les formules et les figures peuvent être imparfaites.
> Pour les figures exactes, ouvrir le PDF « 06 - Signaux périodiques non sinusoïdaux.pdf » (même numérotation des références).


---

## Référence 1 — Bac 2022 Session principale — Physique — Exercice 2 (6,5 points)

### Énoncé

Exercice n°2 : (6,5 points) On réalise un multivibrateur astable par l'association d’un dipôle rie] (RC) et d'un comparateur. Ce dernier est constitué d'un amplificateur opérationnel et de deux conducteurs ohmiques de = s résistances R; et R2, comme le montre la figure-3. La tension de “ p: saturation de l’amplificateur opérationnel est U.4+ = 15V. 4-a- Montrer que la tension u4, aux bornes de R;, a pour M AH {us expression : R2 u: [] R4 u= Ri+R; Us b- Déduire que l'expression de la tension différentielle 7777 de l'amplificateur opérationnel s'écrit : figure-3 = R Us -Uc. Ri+R3 c- L'amplificateur opérationnel fonctionne en régime saturé. Montrer que les expressions des tensions de basculement U4& du haut vers le bas et Us4 du R R bas vers le haut s'écrivent respectivement : Up =—1Ù,, et Ugy =-——1—Ù.,. P HB R+R sat BH R +R sat 2- La durée At nécessaire pour que a passe de sa valeur initiale U; à une valeur donnée U, est =Uo a- On rappelle qu'au cours des de charge et de décharge les tensions finales Us visées sont respectivement En = +Usa et Es = - Usa. Montrer que les durées de l'état haut T; et de l'état bas T, du multivibrateur ont la même exprimée par la relation : At = RC Log expression : T, = T, = RCLog(1+ 2). 2 b- En déduire l'expression de la période T du multivibrateur. 3- On obtient les courbes de la figure-4 traduisant l'évolution au cours du temps des tensions uc(t) et us{t) du multivibrateur considéré. a- Montrer que la courbe (2) correspond à la (2) tension de sortie us(t). b- Déterminer graphiquement les valeurs : b.- E; de l’état haut et Es de l'état bas de Â ù / CA 4 la tension de sortie du multivibrateur ; 04 b:- des seuils de basculement Uy et Uzy i du multivibrateur ; pol ent \* DR En \ = b;- des durées T; et T; correspondant respectivement aux états haut et bas du multivibrateur. Sensibilité horizontale : 2 ms.div ‘ c- Déduire le rapport cyclique 5 sachant que 5 = 1 % Sensibilité verticale : S5V.div'! d- Déterminer la valeur de : figure-4 d:- la résistance R,. On donne R; = 2 kQ; d2- la capacité C. On donne R = 3,64 kQ. Page 3 sur 4

### Corrigé officiel

4-a- Explication des étincelles de rupture :

        À l’ouverture du circuit inductif, l’énergie magnétique EL  1 Li 2 qui était emmagasinée par la
                                                                            2
       bobine va s’annulerbrusquement car i bascule vers zéro en ouvrant le circuit. Ceci se manifeste par
       l’apparition d’étincelles de rupture au niveau de l’interrupteur.
  b-
    Pour éviter ce phénomène on branche une diode, montée dans le sens bloquant, parallèlement au
    dipôle RL.
                                       E
                                                      K




                                       R0          (L,r)



Exercice 2
1-a- La loi des nœuds en A :          i2 = i1 + i+ = i1 avec i+ = 0
    La loi des mailles dans la maille (MASM)
                                    uS
    uS = (R1 + R2) i1  i1 =
                                  R1 + R 2

    et on a : u1 = R1 . i1

                    R1
    donc u1 =              . uS
                  R1 + R 2

                                                                                        R1
b- La loi des mailles dans la maille (MABM) : u1 - ε = uC  ε = u1 - uC  ε =                  uS - uC
                                                                                      R1 + R 2

c- Expressions de UBH et UHB
                                    R1                            R1
  - Siε> 0 on a us = Usat  ε =            Usat - uC > 0  uC           Usat  UHB
                                  R1 + R 2                      R1  R 2
                                                                                                                  R
                  R1
   Donc : UHB =          Usat                                                                    i
                R1 + R 2                                                                             B
                                                                                                                                  S
                                                                                                              ε
                                        R1                              R1
- Siε < 0, on a us = - Usat  ε = -            Usat - uC < 0  uC            Usat  UBH        C                      u2
                                      R1 + R 2                        R1  R 2              uC                               i2
                                                                                                              A                   uS
                                                                                                                  i1    R2
                   R1
Donc UBH = -              Usat                                                                           u1        R1
                 R1 + R 2
                                                                                                                   M
2-a- Expressions de T1 et T2

    -     T1 correspond à la durée de l’état haut.


                                                       Page 4 / 6

Pendant la charge :

                                                                           Uf -Ui 
Ui = UBH ; Uf = EH = Usat ; U0 = UHB. On remplace dans Δt = RC . Log              
                                                                           Uf -U0 

                                       2R1 
On obtient : T1 = RC . Log  1+             
                                       R2 

    -    T2 correspond à la durée de l’état bas.
Pendant la décharge :

                                                                            Uf -Ui 
Ui = UHB ; Uf = EB = - Usat et U0 = UBHon remplace dans Δt = RC . Log              
                                                                            Uf -U0 

                   2R1 
T2 = RC . Log  1 +     
                   R2 

b- Période du multivibrateur T

                                            2R1 
    T = T1 + T2 = 2 T1  T = 2R C . Log  1+     
                                            R2 

3-a- montrons que la courbe (2) correspond à uS :
    La tension uC(t) comprend une partie de charge et une partie de décharge.
    Pour la courbe (1), u1(t) comprend une partie croissante et une partie décroissante.
    Pour la courbe (2), u2(t) comprend une partie constante positive et une partie constante négative. Donc
    la courbe (1) correspond à uC(t) et la courbe (2) à uS(t).

 b-b1- Détermination graphique de EH et EB :

        EH = 15 V et      EB = - 15 V
    b2- Détermination graphique de UBH et UHB :
         UBH = - 7,5 V et UHB = +7,5 V
    b3- Détermination graphique de T1 et T2 :
         T1 = T2 = 4 ms
 c- Le rapport cyclique :

         T1   T                      4.10-3
           1         A.N : δ =                   et      δ = 50 %
         T   2T1                     8.10-3

Exercice 3
1- Définition de l’ultrason :
   - Infrasons : perturbations trop « graves »
   - ultrasons : perturbations trop « aiguës »




                                                   Page 5 / 6

*(La page du corrigé peut aussi contenir la fin ou le début d'un autre exercice.)*

---

## Référence 2 — Bac 2018 Session principale — Physique — Exercice 1 (6,75 points)

### Énoncé

Exercice 1 (6,75 points) 1) Le circuit de la figure-2 est constitué d'un amplificateur opérationnel supposé idéal polarisé par une tension électrique symétrique et de deux conducteurs ohmiques de résistances Ri et Rz. -1- Montrer que la tension u, aux bornes de R; s'écrit sous la forme: ist à, R,+R, figure-2 -2- Montrer que l'expression de la tension différentielle £ de Page 1/5 ; ; R l’amplificateur opérationnel est donnée par : £= TS Ta -u,. + L ? -3- L'amplificateur fonctionne en régime saturé de sorte que si £ est positif, us= +Usa, et si £ est négatif, us= - Usa. Exprimer les tensions de basculement de haut vers le bas Unnet de bas vers le haut Ugn en fonction de Usur, Ra et R2. II) On modifie le montage précédent, en insérant un condensateur de capacité € et un conducteur ohmique de résistance R= 10 KQ, comme l'indique la figure-3. On suit l’évolution au cours du temps de la tension de sortie us(t} et la tension uc(t) aux bornes du condensateur. De la succession des phases de charge et de décharge du condensateur, on retient l'enregistrement de la figure-4. Dans cet enregistrement les durées T; et T2 sont respectivement celles des états haut et bas du cycle du multivibrateur, Tension (V}) 7777 Migure-3 1, b F ; É E figure -4 -1- Montrer que l'équation différentielle régissant les variations de la tension u.{t) aux bornes du ut dt condensateur est donnée par : RCI +uç(t=u, (0. -2- La solution de cette équation différentielle permet de déterminer l'expression de la durée T; d'un état haut: T,= RC.Log( Cut) : où Urest la tension visée et non atteinte par u.(t). af a-Donner l'expression de Us. b-En déduire que T, = RC.Log (1+2 2) LU -3-a-Déterminer graphiquement les valeurs de T, et T2. Expliquer pourquoi Ti= T2. TT, b-Calculer le rapport cyclique & du multivibrateur sachant que à = c-Déterminer graphiquement Uny et Upn et déduire que Ri= R2. d-Déduire la valeur de C. Page 2/5 -4- Dans le but de faire varier le rapport cyclique ô, on modifie le montage précédent, comme l'indique la figure-5. Les deux diodes (D,) et (D2) sont supposées idéales. a-Donner, en justifiant la réponse, les nouvelles expressions des durées T’; et T’ respectivement des états haut et bas du cycle du multivibrateur. En déduire la nouvelle valeur à’ du rapport cyclique. b-Représenter, sur la figure-6 de l’annexe, l'évolution au cours du temps de us(t) et uc(t). 2 0 figure-5

### Corrigé officiel

Corrigé officiel non publié pour cette session.

---

## Référence 3 — Bac 2015 Session principale — Physique — Exercice 2 (6 points)

### Énoncé

Exercice Z (6 points) 1- On considère le montage de la figure 4, constitué d’un amplificateur opérationnel supposé idéal et de deux conducteurs ohmiques de résistances Ri et R2 La tension de polarisation de l’amplificateur est + Usar. Fig 4 2/4 R, 1- a1- Montrer, par application de la joi des mailles, que : £ = — ut) u,(t). R, +R, R - Justifi :>0. ; t) < 2 U.. a- Justifier que pour £ ona: ur(t) R, +R, Sat R ; Us ° R, + R, 2- En déduire qu’il s’agit d’un comparateur à deux seuils de basculement. a3- Justifier que pour & < Q, on : ug(t) > — 11- À l’amplificateur opérationnel et les conducteurs ohmiques R; et R2 du montage de ja figure 4, on associe un condensateur de capacité C et un conducteur ohmique de résistance R. On obtient ainsi le montage de la figure 5. ue OI C Fig 5 Un oscilloscope, convenablement branché, donne l’évolution des tensions ug(t) et us(t). Après une certaine durée de fonctionnement, on obtient les oscillogrammes & et €, de la figure 6. so 1 ms Echelle Fig 6 3/4 1-a- Justifier que €, correspond à la tension de sortie us(t). b-Préciser ce qui se passe au niveau de la tension de sortie du montage de la figure 5, aux instants t, et t mentionnés sur la figure 6. 2- Par exploitation des oscillogrammes de la figure 6 : a-préciser les valeurs des seuils de basculement bas up et haut une du multivibrateur, b-donner les valeurs des tensions des niveaux bas Eg et haut Ex du multivibrateur, lors de son fonctionnement, c- donner la durée T; du niveau haut et la durée T2 du niveau bas du multivibrateur, d- en déduire la valeur du rapport cyclique & = à , avec T = T; + TT), e- déterminer la valeur de la résistance R du conducteur ohmique sachant que : T, =T, = RC.Log L à) , avec R2=4RietC=0,11urF. 1

### Corrigé officiel

Section :Sciences de l’informatique     Epreuve : Sciences physiques 2015
Session principale              Corrigé




Suite Exercice 1                                                 PHYSIQUE
4-d-




                                                         =
                                                         E
                                                         -
                                                         u
                                                         (B
                                                         t2
                                                         )
                                                         =
                                                         R
                                                         I0
                                                   uR




                                                          0
                                                     0
                                                  uR R
En régime permanent on a : uB(t2) = 1 V 




                                                   =

                                                              =
                                                              4
                                                              0
                                                              m
                                                              A
                                                              .
                                                   I0


                                                          0
                                                          0
4-e- En régime permanent uB(t2) = rI0 = 1V  r = 25 Ω.
      L +0
     =



               L
               =
               (

               +
               r
               )
               .
               ⇒

               τ
               R
        r




                                            L = 1,5 H
        R




                 0




Commentaire :
Pour l'établissement de l'équation différentielle régissant l'évolution temporelle d'une grandeur
électrique dans un circuit série, les éléments de réponse exigibles sont:

 Schéma du circuit série,
 Représentation du sens positif du courant,
 Représentation des tensions le long du circuit,
Ecriture de l'équation traduisant la loi des mailles (u=uR + uL)

 Déduction de l'équation différentielle.
La réponse d'un dipôle RL en courant est constituée de deux régimes : un régime transitoire au cours
duquel l'intensité augmente en exponentielle à partir de la valeur zéro en tendant vers la valeur
         E
      R




I0=          et un régime permanent caractérisé par un courant continu d'intensité I0.
         o
         t
         a
         l
         t




La constante de temps est une grandeur caractéristique du dipôle RL, elle renseigne sur le retard
avec lequel s'établit le régime permanent ou la rupture du courant dans le dipôle. ayant la
dimension d'un temps, elle s'exprime en seconde.

Le régime permanent intervient dès que le régime transitoire est considéré comme terminé. En
régime permanent:
                                                                                            u t
                                                                                            d d
                                                                                             =
                                                                                             0




les grandeurs physiques telles que la tension u sont indépendantes du temps                           .

Exercice 2                                               PHYSIQUE
I-1-a1- Dans la maille d’entrée uE(t)+ε-uR2(t)=0 ε =-uE(t)+uR2(t)                                    i
                                                                                                                        S
d’autre part us(t)= (R1+R2)i2                                                                             

      uS                      R2
i2=          uR2(t)= R2i2 =          . uS(t)
    (R1+R2)                 (R2+R1)                                                              uE
                                                                                                                   R1
                                                                                                                            uS
                                                                                                 (t           R2            (t)
                R2
 (1) ε =             uS(t)-uE(t).                                                               )
            (R1+R2)                                                                                            M

                                            R2                                      R2
1-a2 ε > 0 alors uS(t) = + USat ; ε=              USat(t)-uE(t) > 0 uE(t) <               USat(t).
                                        (R1+R2)                                 (R1+R2)
                                           R2                                       R2
1-a3 ε <0 alors uS(t) = - uSat ; ε =              USat(t)-uE(t) < 0 uE(t) > -             USat(t)
                                       (R1+R2)                                  (R1+R2)
                                                    R2
 2- uE(t) < ßUSat(t)  uS(t) = USat avec ß=               ; uE(t) > - ßUSat(t)  uS(t) = - USat
                                                (R1+R2)



                                                        Page 2

Section :Sciences de l’informatique     Epreuve : Sciences physiques 2015
Session principale              Corrigé


Suite Exercice 2                                        PHYSIQUE
II-1-a-
C’est une tension caractérisée par deux états  (C1) correspond à uS(t).
1-b
Basculement de la tension de sortie : - pour t1 : du niveau haut vers le niveau bas ;
                                      - pour t2 : du niveau bas vers le niveau haut.
2- a- UBH = - 12 V , UHB = 12 V.
2-b- EH = 15 V et EB = -15 V.
2-c- T1 = 2 ms et T2 = 2 ms.
       T 1T R




2-d-  =     = 0,5
           R R =)
            =
            C
            .
            L
            o
            g
            1
            +

            =
            2
            m
            s
            .
            T1




                         
            2 1 1




                         
2-e-                     
               T 1g
                =




                2
                ,
                4
                k
                Ω
                .
                R

                  .
                  L
                  o
                  (
                  5
                  C




Exercice 3
1-Le domaine de fréquences audibles pour l’être humain: 16 Hz à 20 kHz
 2-Le son aigu correspond à une fréquence élevée. Par contre, le son grave correspond à une
fréquence faible.
3-Les fréquences correspondantes à l’ultra-son sont telles que :
 N > 20 kHz. Donc elles n’appartiennent pas au domaine audible.
                                         Correction élaborée par l’inspecteur Hedi KHALED




                                                Page 3

*(La page du corrigé peut aussi contenir la fin ou le début d'un autre exercice.)*

---

## Référence 4 — Bac 2013 Session de contrôle — Physique — Exercice 2 (5,5 points)

### Énoncé

Exercice 2 : (5,5 points) Le multivibrateur astable de la figure 6 est constitué d’un amplificateur opérationnel supposé idéal et polarisé par une tension électrique symétrique + U,u, d’un condensateur de capacité C et de trois conducteurs ohmiques de résistance R, R, et R2. La tension usy(t) à la sortie du multivibrateur ne peut prendre que deux valeurs + Us. Elle est périodique de période T=2RCLog(1+ Ru, “4 E= : partie (1) partie (IF) figure 6 Lorsque la tension ugm(t), aux bornes du condensateur, atteint les valeurs seuils Ung et Un, la tension usy(t) bascule respectivement de +Usu à -U,ur et de -Usar à +Usat: 1-a-Définir un multivibrateur astable. b-Nommer les parties (I) et (II) du montage de la figure 6, délimitées en pointillés. 2-a-Montrer que la tension uam(t) aux bornes du conducteur ohmique de résistance R; figure 5 où Log désigne le logarithme népérien. s’exprime par la relation : u,,,(t)= = Æ usu(t) - 1 b-Donner l’expression de la tension ugm(t) aux bornes du condensateur en fonction de R;, R; et usu(t). c- En déduire les expressions de Uus et Ugn en fonction de R;, R3 et Usur. d-Montrer que les résistances R, et R; sont liées par la relation : R,. Us ’ R, Ux-U,y e-Etablir l'expression de la période T en fonction de R, C, Up et Usat. 3-Un oscilloscope bicourbe permet de visualiser simultanément la tension ugm(t) aux bornes du condensateur et la tension usw(t) à la sortie du multivibrateur. On obtient alors les chronogrammes de la figure 7. 3/5 Atension (V) usm(t} En exploitant les chronogrammes de la Î À A DEA ueu(t) figure 7, déterminer : Î a a-les valeurs de Us ,Uns et Upu: PA \ À L. b-la période T de la tension usu(t) produite ‘| / \ | À \ (ms) par le multivibrateur. 4-Déterminer les valeurs de R et R,, sachant que C = 10 nF et R; = 5 KO. Horizontalement : 1 carreau représente 0,04 ms Verticalement : 1 carreau représente 2,5 V

### Corrigé officiel

Physique : (15 points)
 Exercice 1 : (6,5 points)

  Q                                            Corrigé                                            Barème
       La courbe (C1) traduit l’établissement du régime permanent car elle présente un
I-1-a-                                                                                            2 x 0, 25
       pallier.
       E = uC en régime permanent , E = 10 V.
 1-b-                                                                                             4 x 0, 25
       Q0 = CE = 10-5 C.
 1-c- 1 = 1 ms, 2 = 5 ms                                                                        2 x 0,25
         τ1                τ                    τ     τ
  2-         = 10-6 s.Ω-1, 2 = 10-6 s.Ω-1donc 1 = 2 = C                                           3 x 0, 25
        R1                 R2                   R1 R 2
       - plus R augmente, plus  = RC augmente et plus la durée tc augmente.
       - d’après la loi des mailles E = uC + uR
          En régime permanent i = 0 d’où uR = 0 donc uC = E . La valeur de R est sans
          influence sur la valeur de uC en régime permanent.
  3-                                                                E
                                                                                                   3 x 0,5
        - à t = 0, q = 0 donc uC = 0 alors E = R.I0, autrement I0 =   ainsi plus R
                                                                    R
          augmente plus I0 est faible.

II-1-a Amorties, libres, pseudopériodiques.                                                        0, 25
 1-b- L’amortissement est dû à la présence de la résistance r de la bobine.                        0, 25
 2-a- T = 2 ms                                                                                     0, 25
 2-b-                                 T2
       On a T0 = 2π LC d’où L = 02 or T0 = T = 2 ms
                                     4π C                                                         2 x 0, 25
       et C = 1 µF donc L = 0,1H.
                                                                d2 u
       D’après la loi des mailles uC + uB + uD = 0 d’où u C + LC 2C + ri + u D = 0 or
                                                                 dt
 III-1           2
                du                                                                                2 x 0, 25
       u C + LC 2C = 0
                 dt
       D’où uD = - ri
        D’après la loi d’ohm, le dispositif D est équivalent à un conducteur ohmique de
 2-                                                                                                 0,25
        résistance RD = - r.

 3-     N = N0 = 1/T0 or T0 = 2 ms ainsi N0 = 500 Hz.                                              0, 25


 Exercice 2 : (5,5 points)

 Q                                              Corrigé                                           Barème
1-a-    Un multivibrateur astable est un générateur autonome délivrant un signal périodique non
                                                                                                   0, 25
        sinusoïdal.
        Partie I : circuit RC ou réservoir d’énergie.
1-b-
        Partie II : comparateur à hystérésis ou comparateur à deux seuils ou circuit de           2 x 0, 25
        commande.



                                                 Page 2/3

       On a uAM = R1i1 et uSM = R2i2 + R1i1 . On a i2 = i1 + i+ or l’AOP est idéal i+ = 0
                                                  u AM       R1
       d’où i1 = i2 ainsi uSM = (R1+ R2 )i1 d’où       =             donc
                                                  u SM R 1 + R 2
2-a-                                                                                                      3 x 0, 25
                            R1
       u AM =                        u SM
                    R 1 +R 2

       uEM +  - uAM = 0 or l’AOP est idéal  = 0 ainsi uEM = uAM
2-b-                                     R1                                                               2 x 0, 25
       d’où u EM (t) =                           u SM (t)
                                    R1 + R 2
                                                                                     R1
       Pour uEM = UHB on a uSM = Usat alors U HB =                                             U sat
                                                                                   R 1 +R 2
2-c-                                                                                                      4 x 0, 25
                                                                                          R1
       Pour uEM = UBH on a uSM = - Usat alors U BH = -                                            U sat
                                                                                     R 1 +R 2
                                    R1                    R1            U HB
2-d-   On a U HB =                           U sat d’où          =                                          0, 25
                                R 1 +R 2                  R2         Usat - U HB

                                                 2U HB
2-e-   On a : T = 2RCLog (1 +                                )                                              0, 25
                                               Usat - U HB

3-a-   Usat = 15 V; UHB = 10 V et UBH = -10 V                                                             3 x 0,25
3-b-   T = 0,32 ms                                                                                          0, 25
                       T
       R=                            AN : R = 10 k
                           2UHB
             2CLog (1+             )
                         Usat -UHB
 4-                                                                                                       4 x 0, 25
                   U HB
       et R1 =              R2       AN : R1 = 2R2 = 10 k
                 Usat-U HB


Exercice 3 : (3 points)

 Q                                           Corrigé                                                      Barème
       Le signal analogique contient une quantité infinie de valeurs alors que le signal
1-a-                                                                                                      2 x 0, 25
       numérique contient une quantité finie.
       Stockage aisé de l’information, une excellente reproductibilité des traitements,
1-b-   possibilité de développer aisément des fonctionnalités complexes, réduction des                    4 x 0, 25
       coups de production.
       Pour mieux représenter le signal analogique de départ il faut un nombre assez élevé
1-c-                                                                                                        0, 25
       d’échantillons.
       (C.A.N) convertisseur analogique-numérique. (C. N.A) convertisseur numérique-
 2-                                                                                                       2 x 0, 25
       analogique.
       Pour assurer une meilleure résolution de conversion de signaux, il faut que r soit
 3-                                                                                                       2 x 0, 25
       petit c.a.d n élevé.
            1           1           1
 4-    r=       n
                    =       4
                                =        .                                                                  0, 25
            2           2           16


                                                                          Page 3/3

*(La page du corrigé peut aussi contenir la fin ou le début d'un autre exercice.)*

---

## Référence 5 — Bac 2010 Session principale — Physique — Exercice 2 (6 points)

### Énoncé

EXERCICE 2 (6 points) : EE s El ——e À — Le circuit de la figure 3 est constitué d’un A amplificateur opérationnel supposé parfait i , et polarisé par une tension électrique symétrique UE us +U et de deux résistors de résistances Ri et R2. R lu R n 77 7 7 M Figure 3 214 1- Montrer que l'expression de la tension u1, aux bornes de Ru, s'écrit: u= Rt_u q pi b 0 1 R+R s 2- En appliquant la loi des mailles à la maille EAME de la figure 3, montrer que l’expression de la tension différentielle £ de l’amplificateur opérationnel est : 1 = u, -u RitR, * © 3- L’amplificateur fonctionne en régime saturé. Si £ est positif alors u, = + Usret si € est négatif alors u, = - Us. a- Déduire les expressions des tensions de basculement du haut vers le bas Ung et du bas vers le haut Ugx en fonction de Usa, Ri et R2. b- Nommer ce montage et préciser son rôle. B- On associe au circuit précédent un condensateur de capacité C et i rs un résistor de résistance R comme l’indique la figure 4. On visualise E R s sur l’écran d’un oscilloscope les tensions u.(t) aux bornes du 7 A condensateur et us(t) à la sortie du circuit ( figure 5). ÿ L É uc | c ! | | us Les deux voies de l'oscilloscope ont la même sensibilité pi verticale 5V/div et le même balayage horizontal S0us/div. M Figure 4 qq pr r png CEE EEE mnt bons Figure 5 1- Montrer que la tension u. vérifie l’équation différentielle : RC +u, =u, 2- En exploitant la figure 5, déterminer les valeurs de Ung, Usa et la période T de la tension ut). 3- Sachant que R; = R = 10 kQ et que Uug a la même expression qu'à la question A- 3-a, calculer R: et C. On rappelle que la période T a pour expression T = 2 RC.Ln (1+2 RL) avec Ln = Log. 2 3/4

### Corrigé officiel

1                        1
Alors : N  Nc =            et à la limite Ni =
                       2RC                     2 R i C
                  1
d'où : Rci =
                2CNci
La bande passante (-3 dB) d’un filtre est l’intervalle des fréquences [Nb, Nh] pour les quelles
G  G0 – 3

4- b- Nc' = 7.102 Hz
                                       1                                       1
4- c- Nc = 7.103 Hz  Rc1 =                 = 22,7 , Nc' = 7.102 Hz  Rc2 =         = 227 
                                     2CN c                                  2CN 'c
EXERCICE 2
Corrigé et consignes
Partie A
1- uS = u2 + u1 = R2.i2 + R1.i1 avec i1 = i2 + i-  i2 car i- = 0
Alors: uS = (R2 + R1)i1 et ayant : u1 = R1.i1
               u1
   Donc :         = R1 et par suite u1 =          R1 uS
               uS  R1 R2                        R1 R2
Remarque : on définit le gain d’un quadripôle comme étant le rapport d’une grandeur obtenue
à la sortie sur la même grandeur obtenue à l’entrée.
                                                 R1
2- uE = -  + R1.i1 = -  + R1 uS                 us - uE
                            R1 R2            R1 + R 2
3- a- uS = Usat si  0  UHB =   R1 Usat
                                R1 R2
 uS = -Usat si  0  UBH = - R1 Usat
                             R1 R2

3- b- Le système bascule autour de  = 0.
C'est un montage comparateur à deux seuils; il permet de comparer de comparer uE aux deux
tensions de référence UHB et UBH à chaque fois que uE franchit l'un de ces seuils alors uS bascule
de la valeur Usat à la valeur –Usat et inversement
Partie B
                                    q                       dq   du
1- uc = - R.i + uS avec uC =           donc q = C uC et i =    =C C
                                    C                       dt    dt
              du C                            du C
uc = - R. C        + uS       uS = uc + R. C
               dt                              dt

2- UHB = 5 V ; UBH = - 5 V ; Usat = 15 V;           T = 225 s

                R1
3- UHB =              Usat   avec UHB = 5 V, Usat = 15 V et R1 = 10 k  R2 = 20 k
              R1 +R 2
                   T
   C=                         = 16 ηF
                  R
        2RLn(1  2 1 )
                  R2




                                                                                             3/3

EXERCICE 3 : Etude d’un document scientifique
Consigne : On répond à chaque question du document scientifique après l’avoir trop lue
plusieurs fois.

corrigé
1- L'étincelle de rupture se produit dans un interrupteur placé dans un circuit inductif
(comportant une bobine), parcouru par un courant intense.
Il en est de même avec des circuits parcourus par des courants peu intenses mais qui font
l’objet de communications rapides (électronique).
2-Le phénomène physique responsable de cette étincelle est d’auto-induction

3- La fem d’auto-induction est d’autant plus grande :
- que le courant interrompu est plus intense,
- que l’interruption est plus rapide.
4- Il peut en résulter une surtension importante entre les pôles des appareils de coupure et
un danger pour le manipulateur (risque d’électrocution).


                                                     L’inspecteur principal Hédi Khaled
                                                             C.R.E.Tunis1
                                                              Tel : 24484552




                                                                                               4/3

*(La page du corrigé peut aussi contenir la fin ou le début d'un autre exercice.)*