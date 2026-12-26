"""P6, Chapter 14, fig:top-factors. Measured factors divided by those of balls against the number of turns that are lost at a stiff top."""

from _p6_14 import (A_BALLS, AIR, BACK, ENERGY, exp, FULL, graph, GREY, LN_A, log10, LOST, MANY, MARK, measured, page, SMALL, ten, TEX,
                    tint, words)

from chb.figlib import figure


@figure("p6-14-a-factor-of-eight-reactions", size=(FULL, 3.3), kind="graph",
        alt="Eight filled dots on powers of ten from 1 down to one part in a million, against 0 to 5 lost turns. A band falls from 1 "
        "to the lower right. Seven air reactions lie in it or at its edge, 2 HI at three lost turns lies high above it, near one "
        "half.")
def f(c):
    page(c, FULL, 3.3)
    g = graph(c, (1.8, 1.35, 12.9, 7.4), (0, 5.6), (-6.5, 0.4), range(6), range(-6, 1), "turns lost at a stiff top",
              "measured $A$ divided by $A$ of balls",
              yticklabels=[ten(p) for p in range(-6, 1)])
    band = [g(0, 0), g(5.17, -5.17 * log10(3)), g(5.17, -5.17 * log10(18))]
    c.path(band, closed=True, color=None, fill=tint(MANY, 0.82), layer=BACK)
    c.segment(g(0, 0), g(5.17, -5.17 * log10(3)), color=MANY, width=1.0)
    c.segment(g(0, 0), g(5.17, -5.17 * log10(18)), color=MANY, width=1.0)
    c.segment(g(0, 0), g(5.6, 0), color=GREY, width=1.0, dash="dashed")
    words(c, *g(4.0, 0.2), "balls", pos="right", size=SMALL, color=GREY)
    side = {"O + O3": (0.15, 0.12), "O + H2O2": (-0.15, -0.1), "HO + H2": (0.15, 0.12), "HO + NH3": (0.15, 0.2), "HO + O3": (0.15, -0.02),
            "NO + O3": (-0.15, -0.12), "NO2 + O3": (-0.2, 0.25)}
    for name, v in AIR.items():
        x, y = g(LOST[name], log10(v))
        measured(c, [(x, y)], r=0.10)
        dx, dy = side[name]
        words(c, x + dx, y + dy, TEX[name], pos="right" if dx > 0 else "left", size=SMALL)
    x, y = g(3, log10(exp(LN_A) / A_BALLS))
    c.circle((x, y), 0.12, color=ENERGY, fill=ENERGY, layer=MARK)
    words(c, x + 0.2, y - 0.02, "2 HI", pos="right", color=ENERGY)
    words(c, *g(0.15, -4.6), "band: a factor from 3", pos="right", size=SMALL, color=MANY)
    words(c, *g(0.15, -5.1), "to 18 for each lost turn", pos="right", size=SMALL, color=MANY)
