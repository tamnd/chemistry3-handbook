"""F7, Chapter 12, fig:brk-summary. Moves that are taken away, and a shape that drops them by itself."""

import math

from _f7_12 import DARK, MIRROR, SIX, TURN, line, marble, page, paint, plot, shelf, six, small_row, tie

from chb.figlib import FULL, figure


@figure("f7-12-summary-breaks", size=(FULL, 3.2), kind="drawing",
        alt="Left, an octahedron with one ligand of another colour, and a pair of levels that falls into two single ones. Right, two curves over a shift: one with a corner in the middle and a valley on each side, from equal levels that are unequally filled, and one that starts flat on a top and then goes down on both sides.")
def two(c):
    page(c, FULL, 3.2)
    c.text((2.9, 7.7), "taken away", size="small", tick=True)
    c.text((9.9, 7.7), "dropped by itself", size="small", tick=True)
    c.segment((6.05, 0.4), (6.05, 7.4), color="#CBD5E1", width=0.8)
    for x, other in ((1.4, ()), (4.5, (0,))):
        paint(six(c, (28, 20, 0.95, (x, 5.4)), SIX, other=other, r=0.18))
    c.arrow((2.6, 5.4), (3.3, 5.4), color=DARK, width=1.6)
    shelf(c, 0.75, 1.9, 1.3, many=2, color=DARK)
    c.label((1.4, 1.45), small_row("Eg"), pos="center", size="small")
    for y, n in ((2.6, "A1"), (1.2, "B1")):
        shelf(c, 3.85, y, 0.75, small_row(n), color=TURN)
        tie(c, (2.1, 1.9), (3.8, y))
    for lo, f, w1, w2, color, m in ((6.6, lambda q: 0.9 * q * q - 1.45 * abs(q), "a slope", "equal levels", TURN, 1.45 / 1.8),
                                    (10.2, lambda q: 0.75 * q * q - 1.5 * math.sqrt(0.25 + q * q) + 0.75, "a flat top", "two near levels", MIRROR, math.sqrt(0.75))):
        p = plot(c, (lo, 2.0), (lo + 2.8, 6.6), (-1.6, 1.6), (-0.95, 0.65), "q", "E")
        line(c, p, f, -1.5, 1.5, color=color, width=2.4, n=151)
        assert f(m) <= min(f(m + 0.02), f(m - 0.02))
        for s in (1, -1):
            marble(c, p(s * m, f(m)))
        c.text((lo + 1.4, 1.35), w1, size="small", color=color, tick=True)
        c.text((lo + 1.4, 0.75), w2, size="small", color="mutedtext", tick=True)
