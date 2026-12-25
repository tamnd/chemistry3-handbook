"""P6, Chapter 7, fig:keq-open-states. The factors of two ladders at two temperatures."""

from _p6_07 import ENERGY, FULL, GREY, MANY, SMALL, WAY, exp, page, rect, words

from chb.figlib import figure

E_Y, D_X, D_Y = 1.0, 0.95, 0.32                                                    # as in p6-07-two-ladders-one-floor


@figure("p6-07-ratio-of-open-states", size=(FULL, 2.7), kind="energy-profile",
        alt="Two panels with the ladders X and Y. A bar on each level has the length of its Boltzmann factor. In the cold X has one long bar "
            "and Y a few short ones, and the share of Y is 23 percent. In the heat Y has many long bars, and its share is 62 percent.")
def f(c):
    page(c, FULL, 2.7)
    for i, (kt, name, percent) in enumerate(((0.55, "cold", 23), (2.2, "hot", 62))):
        x0, y0, k = 0.7 + 6.7 * i, 1.15, 0.95
        sums = {}
        for x, color, e0, d, s in ((x0 + 0.3, WAY, 0, D_X, "X"), (x0 + 3.2, MANY, E_Y, D_Y, "Y")):
            sums[s] = sum(exp(-(e0 + d * j) / kt) for j in range(400))
            for j in range(20):
                e = e0 + d * j
                if e > 4.6:
                    break
                w = 2.3 * exp(-e / kt)
                c.segment((x, y0 + k * e), (x + 2.35, y0 + k * e), color=GREY, width=0.5)
                if w > 0.015:
                    rect(c, x, y0 + k * e, x + w, y0 + k * e + 0.2, color=color, fill=color, k=0.35, width=0.7)
            words(c, x + 1.15, 0.65, s, color=color)
        share = sums["Y"] / (sums["X"] + sums["Y"])
        assert round(100 * share) == percent, share
        words(c, x0 + 2.8, 6.3, name)
        words(c, x0 + 2.8, 0.2, f"Y has {percent} \\% of the molecules", size=SMALL, color=MANY)
    words(c, 0.2, 6.3, "invented", pos="right", size=SMALL, color=GREY)
    c.segment((6.73, 0.3), (6.73, 6.5), color=GREY, width=0.5)
    c.segment((0.45, 1.15), (0.45, 1.15 + 0.95 * E_Y), color=ENERGY, width=1.6, arrow="->")
    words(c, 0.45, 2.45, r"$\Delta E_0$", color=ENERGY, size=SMALL)
