"""M1, Chapter 10: poisson and flory."""

from _m1_10 import BACK, GREY, ONE, TWO, chance, graph, page, poisson, tint, words

from chb.figlib import FULL, figure


H = 2.6


@figure("m1-10-poisson-and-flory", size=(FULL, H), aspect="auto", kind="graph",
        alt="Share of the chains against the length from 0 to 300 units. A narrow hill stands round 100 units and reaches 0.04. A flat slope begins at 0.01 at one unit "
            "and falls slowly. A shaded band goes from 80 to 120 units.")
def crowds(c):
    page(c, FULL, H)
    f = graph(c, (0, 300), (0, 0.045), (1.5, 1.2, 12.9, 5.75), (0, 50, 100, 150, 200, 250, 300), (0, 0.01, 0.02, 0.03, 0.04), "length in units", "share of the chains")
    (x0, y0), (x1, y1) = f(80, 0), f(120, 0.045)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(GREY, 0.82), color=None, layer=BACK)
    c.path([f(k, poisson(k, 100)) for k in range(50, 160)], color=ONE, width=1.9)
    c.path([f(k, chance(k, 100)) for k in range(1, 301)], color=TWO, width=1.9, dash="dashed")
    words(c, *f(126, 0.034), "equal age", ONE, "right")
    words(c, *f(126, 0.0305), "96 of a hundred in the band", "mutedtext", "right")
    words(c, *f(170, 0.0105), "ends by chance", TWO, "right")
    words(c, *f(170, 0.007), "15 of a hundred in the band", "mutedtext", "right")
