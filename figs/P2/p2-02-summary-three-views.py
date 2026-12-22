"""P2, Chapter 2, fig:sol-summary. The chapter in three views: two clear solutions meet, and one pair of ions leaves."""

from _p2_02 import CLEAR, IONS, MIXED, SOLID, glass, ion, places, view_box

from chb.figlib import BACK, FULL, figure
from chb.figlib import chem as ch

assert sum(IONS[n][2] * k for n, k in MIXED.items()) == 0
FALLS = ch.equation({"Mg^2+": 1, "CO3^2-": 1}, {"MgCO3": 1}, {"Mg^2+": "aq", "CO3^2-": "aq", "MgCO3": "s"})


def spread(c, names, x0, y0, x1, y1, seed):
    order = [n for n in names for _ in range(MIXED[n])]
    for n, p in zip(order, places(x0, y0, x1, y1, [IONS[n][0] for n in order], seed=seed, gap=0.1), strict=True):
        ion(c, p, n)


@figure("p2-02-summary-three-views", size=(FULL, 3.35), kind="three-views",
        alt="Two rows of three pictures. Before: two clear glasses; one box with magnesium and sulfate ions and one with "
            "sodium and carbonate ions; the four ions as symbols. After: one glass with a white layer on its floor; the "
            "magnesium and carbonate ions sit in a block, and the sodium and sulfate ions are free; the net ionic equation.")
def summary(c):
    for x, words in ((2.9, "what you see"), (11.9, "what the particles do"), (22.2, "what the symbols say")):
        c.text((x, 15.9), words)
    for x in (0.0, 3.3):
        glass(c, x, 9.3, 2.6, 4.4, 0.7, fill=CLEAR)
    glass(c, 1.2, 1.0, 3.4, 5.4, 0.8, fill=CLEAR)
    c.path([(1.2, 1.0), (4.6, 1.0), (4.6, 1.7), (1.2, 1.7)], color="ink", width=0.4, closed=True, layer=BACK, fill="white")
    c.text((2.9, 0.35), "white solid")
    for x, a, b in ((1.3, "Epsom", "salt"), (4.6, "washing", "soda")):
        c.text((x, 8.7), a)
        c.text((x, 8.0), b)
    for x, names, seed in ((6.9, ("Mg^2+", "SO4^2-"), 4), (12.2, ("Na+", "CO3^2-"), 6)):
        view_box(c, x, 9.1, x + 4.9, 14.6)
        spread(c, names, x + 0.05, 9.15, x + 4.85, 14.55, seed)
    view_box(c, 6.9, 0.9, 17.1, 7.3)
    spread(c, ("Na+", "SO4^2-"), 7.0, 2.95, 17.0, 7.2, 3)
    for i in range(4):
        for j in range(2):
            ion(c, (10.4 + 1.0 * i, 1.5 + 0.98 * j), "Mg^2+" if (i + j) % 2 else "CO3^2-")
    c.arrow((12.0, 8.8), (12.0, 7.6), width=1.1)
    for y, a, b in ((12.6, "Mg^2+", "SO4^2-"), (10.8, "Na+", "CO3^2-")):
        for x, n in ((18.2, a), (23.3, b)):
            ion(c, (x, y), n)
            c.label((x + 0.8, y), ch.tex(n, "aq"), pos="right", gap=0)
    c.label((22.2, 4.1), FALLS)
    c.text((12.0, 0.2), "not to scale; the water is not drawn", color="muted")
    c.text((22.2, 2.6), "all else stays in the water", color=SOLID)
    c.view(0, 27.2, -0.2, 16.4)
