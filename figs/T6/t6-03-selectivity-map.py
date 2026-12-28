"""T6, Chapter 3, fig:sel-selectivity-map. B against the conversion of A for three ratios of the constants, in a tube and in a stirred tank, with the tops marked."""

from _t6 import B, GREY, mark, page, plot, says, words
from _t6_03 import hillx, same, tankx

from chb.figlib import FULL, figure


@figure("t6-03-selectivity-map", size=(FULL, 3.6), kind="graph",
        alt="A square graph with a thin diagonal. Three pairs of curves for the ratios 0.01, 0.1 and 1 leave the diagonal and bend "
            "down to 0 at full conversion. In each pair the full line of the tube lies above the broken line of the tank. The tops "
            "lie at 0.955, 0.774 and 0.368 for the tube and at 0.826, 0.577 and 0.250 for the tank.")
def views(c):
    page(c, FULL, 3.6)
    at = plot(c, (1.4, 1.35, 9.4, 8.2), (0, 1), (0, 1), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.2, 0.4, 0.6, 0.8, 1), "conversion of A", "B, as a share of the feed")
    c.segment(at(0, 0), at(1, 1), color=GREY, width=0.8, dash="dotted")
    for ka, ink, v1, v2 in ((0.01, "#0F6868", 0.955, 0.826), (0.1, B, 0.774, 0.577), (1, "#9D174D", 0.368, 0.250)):
        for f, dash, v in ((hillx, "solid", v1), (tankx, "dashed", v2)):
            us = [1 - 10 ** (-0.03 * i) for i in range(400)] + [1]
            c.path([at(u, f(u, ka)) for u in us], color=ink, width=2.3 if dash == "solid" else 1.7, dash=dash)
            best = max(us, key=lambda u: f(u, ka))
            same(f(best, ka), v, 3)
            mark(c, *at(best, f(best, ka)), ink, r=0.1)
    words(c, 11.4, 8.3, "the tops of B", colour="mutedtext")
    for y, row, ink in ((7.75, ("$k_2/k_1$", "tube", "tank"), "ink"), (7.2, ("0.01", "0.955", "0.826"), "#0F6868"), (6.7, ("0.1", "0.774", "0.577"), B), (6.2, ("1", "0.368", "0.250"), "#9D174D")):
        for x, t in zip((10.2, 11.5, 12.7), row):
            words(c, x, y, t, colour=ink)
    c.segment((9.9, 5.2), (10.8, 5.2), width=2.3)
    words(c, 10.95, 5.2, "tube", pos="right")
    c.segment((9.9, 4.65), (10.8, 4.65), width=1.7, dash="dashed")
    words(c, 10.95, 4.65, "stirred tank", pos="right")
    c.segment((9.9, 4.1), (10.8, 4.1), width=0.8, dash="dotted", color=GREY)
    words(c, 10.95, 4.1, "no second step", pos="right")
    says(c, 13.2, 0.3, "computed, first order")
