"""A2, Chapter 11, fig:noe-slider. Two protons at 2, 3 and 4 angstroms, and what is left of the effect."""

from _a2_11 import FULL, GREY, NOE, PROTON, between, elements, figure, page, tint, words

SCALE, LONG = 1.45, 4.6


@figure("a2-11-distance-slider", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Three rows with two hydrogen atoms, 2, 3 and 4 angstroms apart. At the right a bar shows what is left of the effect: 100, 8.8 "
            "and 1.6.")
def rows(c):
    page(c, FULL, 2.3)
    words(c, 3.6, 5.45, "distance")
    words(c, 10.2, 5.45, "effect")
    c.fixed = 1.0
    for y, r in ((4.5, 2.0), (2.75, 3.0), (1.0, 4.0)):
        a, b = (0.6, y), (0.6 + SCALE * r, y)
        between(c, a, b, colour=NOE, short=0.42, width=1.8)
        for p in (a, b):
            elements.atom(c, p, "H", 0.38)
        words(c, (a[0] + b[0]) / 2, y + 0.42, f"{r:.0f} Å")
        left = 100 * (2 / r) ** 6
        c.polygon([(7.9, y - 0.3), (7.9 + LONG, y - 0.3), (7.9 + LONG, y + 0.3), (7.9, y + 0.3)], color=GREY, width=0.6, fill="white")
        c.polygon([(7.9, y - 0.3), (7.9 + LONG * left / 100, y - 0.3), (7.9 + LONG * left / 100, y + 0.3), (7.9, y + 0.3)], color=PROTON, width=0.6,
                  fill=tint(PROTON, 0.4))
        words(c, 7.3, y, "100" if left > 99 else f"{left:.1f}")
