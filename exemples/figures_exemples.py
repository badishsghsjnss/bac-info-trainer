"""Figures des exemples (à lancer depuis la racine du dépôt) : python -I exemples/figures_exemples.py"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "outils"))
import numpy as np
from graphe_quadrille import COULEUR, COULEUR2, enregistrer, point, repere

R = pathlib.Path(__file__).resolve().parent
A = R / "2026-12-08 - exercice - maths - logarithme niv2" / "img"
P = R / "2026-12-08 - exercice - physique - dipole RL niv2" / "img"
B = R / "2026-12-08 - bac blanc - maths - inedit 1" / "img"

# ---------- Exercice maths : f(x) = x + (1 + 2 ln x)/x ----------
fig, ax = repere(0, 5, -3, 6, 1, 1, xlabel="$x$", ylabel="$y$", unite_cm=1.4, etiquettes_x=None)
enregistrer(fig, A / "annexe_vide.png")
fig, ax = repere(0, 5, -3, 6, 1, 1, xlabel="$x$", ylabel="$y$", unite_cm=1.4)
x = np.linspace(0.3, 5, 600)
ax.plot(x, x + (1 + 2 * np.log(x)) / x, color=COULEUR, lw=1.6)
ax.plot([0, 5], [0, 5], color=COULEUR2, lw=1, ls="--")
ax.plot([0, 3], [0, 6], color="#2e8a57", lw=1)
ax.text(4.3, 3.7, r"$\Delta : y = x$", color=COULEUR2, fontsize=8)
ax.text(2.55, 5.5, r"$T : y = 2x$", color="#2e8a57", fontsize=8)
ax.text(3.2, 4.45, r"$(C)$", color=COULEUR, fontsize=9)
point(ax, 1, 2, r"$(1\,;\,2)$", pointilles=False, decal=(6, -6))
a = 0.528
point(ax, a, 0, r"$\alpha$", pointilles=False, decal=(2, 5))
e = math.exp(-0.5)
point(ax, e, e, r"$I$", pointilles=False, decal=(-12, 4))
enregistrer(fig, A / "courbe_corrige.png")

# ---------- Exercice physique : RL, E = 12 V, R0 = 40, r = 10, L = 0,2 H ----------
E, R0, r, L = 12.0, 40.0, 10.0, 0.2
tau = L / (R0 + r) * 1e3  # ms
U = R0 * E / (R0 + r)
t = np.linspace(0, 25, 500)
fig, ax = repere(0, 25, 0, 12, 2.5, 2, xlabel="$t$ (ms)", ylabel="$u_{R_0}$ (V)", unite_cm=0.75)
ax.plot(t, U * (1 - np.exp(-t / tau)), color=COULEUR, lw=1.6)
ax.plot([0, tau * 1.2], [0, U * 1.2], color="#333", lw=0.9, ls="--")
ax.text(5.2, 11.0, "(D) tangente à l'origine", fontsize=7)
enregistrer(fig, P / "figure2_uR0.png")
fig, ax = repere(0, 25, 0, 12, 2.5, 2, xlabel="$t$ (ms)", ylabel="$u_{R_0}$ (V)", unite_cm=0.75)
ax.plot(t, U * (1 - np.exp(-t / tau)), color=COULEUR, lw=1.6)
ax.plot([0, tau * 1.2], [0, U * 1.2], color="#333", lw=0.9, ls="--")
ax.axhline(U, color=COULEUR2, lw=0.9, ls="--")
ax.text(16, U + 0.3, r"$U_0 = 9{,}6$ V", color=COULEUR2, fontsize=8)
point(ax, tau, 0.63 * U, r"$0{,}63\,U_0 \approx 6{,}05$ V", decal=(6, -10))
point(ax, tau, U, None, pointilles=False)
ax.text(tau + 0.3, 0.4, r"$\tau = 4$ ms", fontsize=8)
# nouvelle courbe (question 4) : R0' = 90 ohms
U2, tau2 = 90 * E / (90 + r), 0.2 / (90 + r) * 1e3
ax.plot(t, U2 * (1 - np.exp(-t / tau2)), color="#2e8a57", lw=1.2, ls="-.")
ax.text(17, U2 + 0.3, r"$R_0' = 90\ \Omega$", color="#2e8a57", fontsize=8)
enregistrer(fig, P / "figure2_corrige.png")

# ---------- Bac blanc maths ----------
# Figure 1 : plan complexe
def plan_complexe(nom, points=False):
    fig, ax = repere(-3, 4, -1, 5, 1, 1, xlabel=r"$\vec{u}$", ylabel=r"$\vec{v}$", unite_cm=1.2)
    ax.set_aspect("equal")
    if points:
        th = np.linspace(0, 2 * np.pi, 400)
        ax.plot(1 + math.sqrt(2) * np.cos(th), 2 + math.sqrt(2) * np.sin(th), color=COULEUR2, lw=1)
        ax.text(-0.75, 0.75, r"$(\Gamma)$", color=COULEUR2, fontsize=9)
        P_ = {"A": (1, 2), "B": (2, 3), "C": (0, 3), "D": (1, 4)}
        xs = [P_[k][0] for k in "ABDC"] + [1]
        ys = [P_[k][1] for k in "ABDC"] + [2]
        ax.plot(xs, ys, color=COULEUR, lw=1.3)
        for k, (px, py) in P_.items():
            point(ax, px, py, f"${k}$", pointilles=False, decal=(5, 3))
    enregistrer(fig, B / nom)

plan_complexe("annexe_fig1_vide.png")
plan_complexe("annexe_fig1_corrige.png", points=True)

def courbe_f(nom, trace=False):
    fig, ax = repere(-4, 5, -4, 5, 1, 1, xlabel="$x$", ylabel="$y$", unite_cm=1.0)
    ax.set_aspect("equal")
    if trace:
        x = np.linspace(-2.3, 5, 600)
        f = x - 1 + (x + 2) * np.exp(-x)
        ax.plot(x, f, color=COULEUR, lw=1.6)
        ax.plot([-4, 5], [-5, 4], color=COULEUR2, lw=1, ls="--")
        ax.plot([-4, 5], [1, 1], color="#2e8a57", lw=1)
        ax.plot(f, x, color="#7a4fb0", lw=1.3, ls="-.")
        ax.plot([-4, 5], [-4, 5], color="#777", lw=0.8, ls=":")
        ax.text(3.3, 1.65, r"$\Delta : y = x - 1$", color=COULEUR2, fontsize=8)
        ax.text(2.6, 1.15, r"$T : y = 1$", color="#2e8a57", fontsize=8)
        ax.text(4.15, 2.75, r"$(C)$", color=COULEUR, fontsize=9)
        ax.text(1.75, 3.3, r"$(C')$", color="#7a4fb0", fontsize=9)
        ax.text(-3.9, -3.5, r"$y = x$", color="#777", fontsize=7)
        point(ax, 0, 1, None, pointilles=False)
        point(ax, -1.42, 0, r"$\alpha$", pointilles=False, decal=(-4, 5))
    enregistrer(fig, B / nom)

courbe_f("annexe_fig2_vide.png")
courbe_f("annexe_fig2_corrige.png", trace=True)
