# Systèmes d'équations linéaires — résumé Taki
> Source : 08 - Systèmes d'équations linéaires - Résumé du cours Matrices.pdf (Taki Academy)

*En-tête de la fiche : « Fiche Méthode — Matrices — Résumé du cours », www.TakiAcademy.com, **4ème Eco**. Fiche manuscrite, 10 pages.*

## Définition

$n$ et $p$ étant deux entiers naturels non nuls, on appelle **matrice** d'ordre $n \times p$ un tableau de nombres réels comportant **$n$ ligne** et **$p$ colonne**. Ces nombres sont appelés coefficients de la matrice.

Dans une matrice d'ordre $n \times p$, le coefficient situé à l'intersection de la $i^{e}$ ligne et de la $j^{e}$ colonne est noté $a_{ij}$ avec $1 \leq i \leq n$ et $1 \leq j \leq p$.

$$M = \begin{pmatrix} a_{11} & a_{12} & \cdots & a_{1p} \\ a_{21} & a_{22} & \cdots & a_{2p} \\ \vdots & & & \vdots \\ a_{n1} & a_{n2} & \cdots & a_{np} \end{pmatrix}$$

- Une matrice comportant une seule ligne et $p$ colonne s'appelle **matrice ligne d'ordre $p$**.
- Une matrice comportant une seule colonne et $n$ ligne s'appelle **matrice colonne d'ordre $n$**.
- Une matrice comportant $n$ lignes et $n$ colonnes s'appelle une **matrice carrée d'ordre $n$**.
- Une matrice dont tous les coefficients sont nuls est appelée **matrice nulle**.
- Une matrice carrée avec des 1 sur la diagonale et des 0 partout ailleurs est appelée **matrice unité** :

$$I_2 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} \text{ matrice unité d'ordre 2} \qquad I_3 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} \text{ matrice unité d'ordre 3}$$

> Deux matrices sont égales ssi elles sont de même ordre et leurs coefficients de mêmes indices sont égaux deux à deux.

## Somme et produit par un réel

Soient $A = (a_{ij})$ et $B = (b_{ij})$ deux matrices de même ordre $n \times p$.

- La **somme** des deux matrices $A$ et $B$, notée $A + B$, est la matrice $C = (a_{ij} + b_{ij})$ de même ordre $n \times p$.

  Exemple :
  $$\begin{pmatrix} 1 & 2 \\ -1 & 4 \end{pmatrix} + \begin{pmatrix} 5 & -3 \\ 1 & 1 \end{pmatrix} = \begin{pmatrix} 6 & -1 \\ 0 & 5 \end{pmatrix}$$

- La **différence** des deux matrices $A$ et $B$, notée $A - B$, est la matrice $C = (a_{ij} - b_{ij})$ de même ordre $n \times p$.

  Exemple :
  $$\begin{pmatrix} 1 & 4 & 1 \\ 3 & -2 & 2 \\ -1 & 0 & 0 \end{pmatrix} - \begin{pmatrix} 1 & 0 & 2 \\ 0 & 1 & 0 \\ -1 & 0 & 1 \end{pmatrix} = \begin{pmatrix} 0 & 4 & -1 \\ 3 & -3 & 2 \\ 0 & 0 & -1 \end{pmatrix}$$

- $A$, $B$ et $C$ trois matrices d'ordre $n \times p$ et $O$ la matrice nulle d'ordre $n \times p$ :

> $A + O = O + A = A$
> $A + B = B + A$
> $A + (B + C) = (A + B) + C$

- Le **produit** d'une matrice $A$ par un réel $k$ est la matrice notée $kA$ obtenue en multipliant chaque coefficient de $A$ par $k$.

  Exemple :
  $$5 \times \begin{pmatrix} 1 & 2 & -1 \\ -1 & 0 & 4 \\ 3 & 1 & 5 \end{pmatrix} = \begin{pmatrix} 5 & 10 & -5 \\ -5 & 0 & 20 \\ 15 & 5 & 25 \end{pmatrix}$$

> $kA$ et $A$ sont de même ordre.
> $(-1)A = -A$.
> $k(A + B) = kA + kB$

## Produit de deux matrices

Le produit de deux matrices ne peut se définir que si le nombre de colonnes de la première matrice est égal au nombre de lignes de la deuxième matrice.

Soit $A$ d'ordre $n \times p$ et $B$ d'ordre $p \times m$ : le produit $A \cdot B$ est une matrice d'ordre $n \times m$ où chaque coefficient $c_{ij}$ est la somme des produits des coefficients de la $i^{e}$ ligne de $A$ par les coefficients de la $j^{e}$ colonne de $B$.

*Schéma : la $i^{e}$ ligne $(a_{i1} \ldots a_{ik} \ldots a_{ip})$ de $A$ est surlignée, la $j^{e}$ colonne $(b_{1j} \ldots b_{pj})$ de $B$ est surlignée ; une flèche « × » relie la ligne à la colonne et une flèche « = » mène au coefficient $c_{ij}$ de la matrice produit (d'ordre $n \times m$).*

$$c_{ij} = a_{i1} \times b_{1j} + a_{i2} \times b_{2j} + \cdots + a_{ik} b_{kj} + \cdots + a_{ip} b_{pj}$$

> En général : $A \cdot B \neq B \cdot A$
> $I_2 M = M I_2 = M$
> $I_3 M = M I_3 = M$
> $A \cdot (B + C) = AB + AC$

## Déterminant d'une matrice carrée d'ordre 2 ou 3

- Soit $M = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ une matrice carrée d'ordre 2. Le **déterminant** de $M$ est le réel, noté $\det(M)$, défini par :

$$\det(M) = \begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc$$

- Soit $N = \begin{pmatrix} a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \\ c_1 & c_2 & c_3 \end{pmatrix}$ une matrice carrée d'ordre 3. Le déterminant de $N$ est le réel défini par (signes $+$, $-$, $+$ devant les lignes) :

$$\det(N) = \begin{vmatrix} a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \\ c_1 & c_2 & c_3 \end{vmatrix} = a_1 \begin{vmatrix} b_2 & b_3 \\ c_2 & c_3 \end{vmatrix} - b_1 \begin{vmatrix} a_2 & a_3 \\ c_2 & c_3 \end{vmatrix} + c_1 \begin{vmatrix} a_2 & a_3 \\ b_2 & b_3 \end{vmatrix}$$

$$\det(I_2) = \det(I_3) = 1$$

## Inverse d'une matrice carrée d'ordre 2 ou 3

- Soit $M$ une matrice carrée d'ordre $n$. On dit que $M$ est **inversible** si et seulement s'il existe une matrice $N$ de même ordre $n$ vérifiant : $M \times N = N \times M = I_n$, où $I_n$ est la matrice unité d'ordre $n$.
- La matrice $N$ est la matrice **inverse** de $M$ ; on écrit $M^{-1} = N$.
- Si une matrice est inversible, alors sa matrice inverse est unique.
- Si $M$ est une matrice carrée d'ordre $n$ vérifiant $M \times N = I_n$ **ou** $N \times M = I_n$, alors $M$ est inversible et son inverse est la matrice $N$.

> Soit $M$ une matrice carrée d'ordre 2 ou 3.
> $M$ inversible $\iff \det(M) \neq 0$

> Soit $M = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ telle que $\det(M) \neq 0$. L'inverse de $M$ est la matrice
> $$M^{-1} = \dfrac{1}{\det(M)} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$$

## Résolution des systèmes linéaires du premier degré à deux ou trois inconnues

Soit $A$ une matrice carrée d'ordre 2 ou 3 telle que $\det(A) \neq 0$.
Tout système d'écriture matricielle $A \cdot X = B$ a une seule solution et on a :

$$X = A^{-1} B$$

où $A^{-1}$ est la matrice inverse de $A$.

$$(S) : \begin{cases} a_1 x + b_1 y + c_1 z = \alpha \\ a_2 x + b_2 y + c_2 z = \beta \\ a_3 x + b_3 y + c_3 z = \gamma \end{cases}$$

$A = \begin{pmatrix} a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \\ a_3 & b_3 & c_3 \end{pmatrix}$ : matrice du système ; $X = \begin{pmatrix} x \\ y \\ z \end{pmatrix}$ et $B = \begin{pmatrix} \alpha \\ \beta \\ \gamma \end{pmatrix}$ :

> $(S) \Rightarrow AX = B$
