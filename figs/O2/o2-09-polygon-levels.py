"""O2, Chapter 9, fig:bnz-polygon-levels. From the circle to the levels, with electrons. The moving figure has the same name."""

from _o2_09 import CENTRE, OUT, RIGHT, bar, compass, filling, ladder, page, polygon_levels, words

from chb.figlib import FULL, figure

H = 2.75
MID, UNIT = 3.75, 1.2


@figure("o2-09-polygon-levels", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left, a circle with a hexagon that stands on one corner. Dotted lines lead from its corners to the levels in the middle: 2, two times 1, two times minus 1, and minus 2. Six electrons "
            "fill the lowest three. Right, two bars: the ring has 8, and three separate double bonds have 6, in units of beta.")
def levels(c):
    page(c, FULL, H)
    n, e = 6, 6
    x = polygon_levels(n)
    c.path([(0.4, MID), (8.9, MID)], color="muted", width=0.9, dash="dotted")
    p = compass(c, 2.75, MID, 2 * UNIT, n, CENTRE)
    for v in sorted({round(a, 9) for a in x}):
        q = max((q for q in p if abs(q[1] - (MID - UNIT * v)) < 1e-6), key=lambda q: q[0])
        c.path([q, (6.0 if abs(abs(v) - 1) < 1e-6 else 6.45, q[1])], color=CENTRE, width=0.7, dash="dotted")
        words(c, 8.55, MID - UNIT * v, f"${v:g}$", "muted")
    words(c, 8.55, MID + 0.3, r"$\alpha$", "muted")
    ladder(c, 7.0, MID, x, filling(x, e), UNIT, 0.85, 0.2, OUT, 0.5)
    words(c, 2.75, 0.45, "corners")
    words(c, 7.0, 0.45, "levels")
    base, unit = 1.35, 0.55
    c.path([(9.7, base), (13.2, base)], color="ink", width=1.2)
    for xx, v, colour, name in ((10.6, 8, RIGHT, "the ring"), (12.35, 6, "muted", "pairs")):
        bar(c, xx, base, base + unit * v, 1.1, colour, 0.75)
        words(c, xx, base + unit * v + 0.35, f"${v}$", colour if colour == RIGHT else "ink")
        words(c, xx, base - 0.4, name, colour if colour == RIGHT else "ink")
    words(c, 11.45, 0.45, r"energy, in units of $\beta$", "muted")
