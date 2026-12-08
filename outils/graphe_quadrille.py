"""Graphes « papier millimétré » pour les sujets et corrigés (style annexe du bac).

Utilisation dans un script :
    import sys; sys.path.insert(0, "outils")
    from graphe_quadrille import repere, enregistrer
    fig, ax = repere(xmin=0, xmax=10, ymin=0, ymax=12, xpas=1, ypas=2,
                     xlabel="$t$ (ms)", ylabel="$u_C$ (V)")
    ax.plot(t, u, color=COULEUR)
    enregistrer(fig, "sorties/<dossier>/img/courbe.png")

- Grand carreau = une graduation (xpas, ypas), petit quadrillage = 1/5 de graduation.
- Axes fléchés, graduations numérotées, nom des grandeurs AVEC unités (mathtext : "$u_C$ (V)").
- unite_cm : taille d'une graduation en cm à l'impression (pour lire les valeurs à la règle).
Vérifier toujours que les valeurs tracées sont celles du corrigé (constante de temps, asymptotes, points).
"""
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

COULEUR = "#1f4e9c"
COULEUR2 = "#c0392b"


def repere(xmin, xmax, ymin, ymax, xpas, ypas, xlabel="x", ylabel="y",
           unite_cm=1.0, origine_axes=True, nb_sous=5, etiquettes_x=None, etiquettes_y=None):
    nx = (xmax - xmin) / xpas
    ny = (ymax - ymin) / ypas
    w_in = nx * unite_cm / 2.54 + 1.1
    h_in = ny * unite_cm / 2.54 + 0.9
    fig, ax = plt.subplots(figsize=(w_in, h_in), dpi=220)
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymin, ymax)
    ax.set_xticks(np.arange(xmin, xmax + xpas / 2, xpas))
    ax.set_yticks(np.arange(ymin, ymax + ypas / 2, ypas))
    ax.set_xticks(np.arange(xmin, xmax + 1e-9, xpas / nb_sous), minor=True)
    ax.set_yticks(np.arange(ymin, ymax + 1e-9, ypas / nb_sous), minor=True)
    ax.grid(which="major", color="#e0a96d", lw=0.7)
    ax.grid(which="minor", color="#f3d9bd", lw=0.35)
    ax.set_axisbelow(True)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(which="both", length=0, labelsize=7)
    fmt = lambda v: (f"{v:g}").replace(".", ",").replace("-", "−")
    ax.set_xticklabels(etiquettes_x or [fmt(v) for v in ax.get_xticks()])
    ax.set_yticklabels(etiquettes_y or [fmt(v) for v in ax.get_yticks()])
    x0 = 0 if (origine_axes and xmin <= 0 <= xmax) else xmin
    y0 = 0 if (origine_axes and ymin <= 0 <= ymax) else ymin
    ax.annotate("", xy=(xmax, y0), xytext=(xmin, y0), arrowprops=dict(arrowstyle="-|>", lw=0.9, color="#111"))
    ax.annotate("", xy=(x0, ymax), xytext=(x0, ymin), arrowprops=dict(arrowstyle="-|>", lw=0.9, color="#111"))
    ax.text(xmax, y0, xlabel + " ", ha="right", va="bottom", fontsize=8.5)
    ax.text(x0, ymax, "  " + ylabel, ha="left", va="top", fontsize=8.5)
    return fig, ax


def point(ax, x, y, nom=None, pointilles=True, decal=(4, 4)):
    ax.plot([x], [y], "o", ms=3, color="#111", zorder=5)
    if pointilles:
        ax.plot([x, x], [ax.get_ylim()[0] if ax.get_ylim()[0] > 0 else 0, y], ls=":", lw=0.8, color="#333")
        ax.plot([ax.get_xlim()[0] if ax.get_xlim()[0] > 0 else 0, x], [y, y], ls=":", lw=0.8, color="#333")
    if nom:
        ax.annotate(nom, (x, y), xytext=decal, textcoords="offset points", fontsize=8)


def enregistrer(fig, chemin):
    chemin = pathlib.Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout(pad=0.3)
    fig.savefig(chemin)
    plt.close(fig)
    print(f"graphe : {chemin}")


if __name__ == "__main__":
    # Démo : charge d'un condensateur, E = 10 V, tau = 2 ms.
    t = np.linspace(0, 10, 400)
    fig, ax = repere(0, 10, 0, 12, 1, 2, xlabel="$t$ (ms)", ylabel="$u_C$ (V)")
    ax.plot(t, 10 * (1 - np.exp(-t / 2)), color=COULEUR, lw=1.6)
    ax.plot([0, 2], [0, 10], color=COULEUR2, lw=0.9, ls="--")
    point(ax, 2, 6.32, r"$(\tau\,;\,0{,}63E)$")
    enregistrer(fig, "demo_quadrille.png")
