"""M1, Chapter 7: pairs are narrower."""

from _m1_07 import ONE, RADICAL, TWO, dot, graph, page, words

from chb.figlib import FULL, figure


H = 2.2


@figure("m1-07-pairs-are-narrower", size=(FULL, H), aspect="auto", kind="graph",
        alt="The dispersity climbs from 1.5 at the left, where all chains join in pairs, to 2 at the right, where each hands over a hydrogen atom. Styrene is "
            "marked at 0.1 with 1.60 and methyl methacrylate at 0.63 with 1.93.")
def pairs(c):
    page(c, FULL, H)
    law = lambda s: (3 - s) * (1 + s) / 2
    assert abs(law(0.1) - 1.595) < 1e-9 and round(law(0.63), 2) == 1.93
    f = graph(c, (0, 1), (1.4, 2.1), (1.5, 1.15, 9.0, 4.8), (0, 0.2, 0.4, 0.6, 0.8, 1), (1.4, 1.6, 1.8, 2), r"$\lambda$, share of the deaths that hand over a hydrogen atom", r"dispersity $\text{Đ}$")
    f.curve(law, 0, 1, color=ONE, width=1.9)
    dot(c, f(0.1, law(0.1)), "circle", RADICAL, 0.1)
    dot(c, f(0.63, law(0.63)), "square", TWO, 0.1)
    words(c, *f(0.14, 1.56), "styrene, 1.60", RADICAL, "right")
    words(c, *f(0.63, 1.83), "methyl methacrylate, 1.93", TWO, "center")
    words(c, 9.3, f(0, 1.5)[1], "left end: all join in pairs", "mutedtext", "right")
    words(c, 9.3, f(0, 2.0)[1], "right end: none join", "mutedtext", "right")
