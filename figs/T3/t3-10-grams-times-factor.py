"""T3, Chapter 10, fig:lca-grams-factor. The masses of two products, the row of factors, and the sums."""

from _t3 import GONE, GREY, MASS, page, says, tint, words
from _t3_10 import GASES, GWP, footprint

from chb.figlib import figure


@figure("t3-10-grams-times-factor", size=(5.3, 3.1), kind="drawing",
        alt="A table. For product P: 2.0 kilograms of carbon dioxide, 0.100 of methane, 0.004 of nitrous oxide. For product R: 4.5, 0.010 and 0.002. Under each column its factor: 1, 28, 265. On the right the sums: 5.86 for P and 5.31 for R.")
def fig(c):
    page(c, 5.3, 3.1)
    xs = (3.6, 6.1, 8.6)
    for x, t, g in zip(xs, ("CO$_2$, kg", "methane, kg", "N$_2$O, kg"), GWP):
        words(c, x, 7.1, t)
        c.rounded_rect(x - 1.05, 1.75, x + 1.05, 2.75, 0.12, fill=tint(GONE, 0.8), color=GONE, width=1.0)
        words(c, x, 2.25, f"$\\times\\ {GWP[g]}$")
    for y, p in ((5.9, "P"), (4.4, "R")):
        words(c, 0.5, y, f"product {p}", pos="right")
        for x, g in zip(xs, GWP):
            m = GASES[p][g]
            words(c, x, y, f"{m:.1f}" if m > 1 else f"{m:.3f}")
            c.segment((x - 1.05, y - 0.55), (x + 1.05, y - 0.55), color="light", width=0.8)
        c.arrow((9.8, y), (10.7, y), width=1.0)
        words(c, 11.8, y, f"{footprint(p):.2f} kg", size="large")
    words(c, 0.5, 2.25, "factor", pos="right", colour=GONE)
    words(c, 11.8, 7.1, "CO$_2$e")
    words(c, 11.8, 2.25, ["times, then", "add up"], colour="mutedtext")
    says(c, 13.2, 0.5, "invented masses, factors for 100 years")
