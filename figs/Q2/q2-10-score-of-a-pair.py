"""Q2, Chapter 10, fig:irn-score. The likeness of the two bottles with each candidate for many widths, by two methods."""

from _q2_10 import EXACT, FACTOR, FULL, GRADIENT, GREY, HYBRID, curve, films, graph, lines, np, page, sqrt, through, words

from chb.figlib import figure

HUES = {"dimethyl-ether": EXACT, "ethanol-anti": HYBRID, "ethanol-gauche": GRADIENT}
WIDTHS = [5 * i for i in range(1, 31)]


def likeness(film, which, factor):
    got = [(w, v) for w, v in films(film) if 700 <= w <= 1600]
    grid, a, out = [w for w, _ in got], np.array([v for _, v in got]), []
    for width in WIDTHS:
        b = np.array([v for _, v in curve(which, width, factor, grid)])
        out.append((width, float(a @ b / sqrt((a @ a) * (b @ b)))))
    return out


@figure("q2-10-score-of-a-pair", size=(FULL, 3.5), kind="graph",
        alt="Four graphs with the width from 0 to 150 across and the likeness from 0 to 1 upward. B3LYP and bottle A: the ether lies high above anti ethanol. "
            "B3LYP and bottle B: the two lines cross near 27 and stay close. Hartree-Fock and bottle A: all three lines are low and close together. "
            "Hartree-Fock and bottle B: gauche ethanol lies far above the two others.")
def fig(c):
    page(c, FULL, 3.5)
    for i, method in enumerate(("B3LYP", "HF")):
        way = (method, "6-31g*")
        for j, (letter, film) in enumerate((("A", "dimethyl-ether"), ("B", "ethanol"))):
            x0, y0 = 0.95 + 3.3 * (2 * i + j), 1.55
            f = graph(c, (x0, y0, x0 + 2.6, 6.4), (0, 150), (0, 1), (0, 50, 100, 150), (0, 0.2, 0.4, 0.6, 0.8, 1) if 2 * i + j == 0 else (),
                      "", "", low=0.85)
            c.segment(f(40, 0), f(40, 1), color=GREY, width=0.8, dash="dotted")
            for name in ("dimethyl-ether", "ethanol-anti") + (("ethanol-gauche",) if method == "HF" else ()):
                through(c, f, likeness(film, lines(name, way), FACTOR[way]), color=HUES[name], width=1.8)
            words(c, x0 + 1.4, 6.95, f"{method}, bottle {letter}")
    words(c, 0.3, 7.6, "likeness", pos="right")
    words(c, 7.0, 0.55, "width / cm$^{-1}$")
    for x, name, label in ((3.0, "dimethyl-ether", "dimethyl ether"), (6.9, "ethanol-anti", "ethanol, anti"), (10.1, "ethanol-gauche", "ethanol, gauche")):
        c.segment((x, 8.3), (x + 0.6, 8.3), color=HUES[name], width=1.8)
        words(c, x + 0.75, 8.3, label, pos="right", color=HUES[name])
