"""S14, Chapter 4, fig:shr-carbon-monoxide. N2 and CO with the electrons of each atom in the bond in its own colour."""

import numpy as np
from _s14_04 import CO, LONE, N2, OUTER, SHARED, Dots, page, symbol, words
from chb.figlib import WIDE, figure
from _s14 import pair

assert CO.drawn == N2.drawn == 10 and CO.full and N2.full


def half(c, p, colour, solid):
    if solid:
        c.circle(p, 0.075, color=colour, fill=colour, width=0.4)
    else:
        c.circle(p, 0.075, color=colour, fill="white", width=1.0)


def triple(c, d: Dots, x, y, left):
    """Three pairs one under the other. left says how many of their six electrons the left atom brought."""
    a, b = d.atoms[0][0], d.atoms[1][0]
    assert left == OUTER[a] - 2 and 6 - left == OUTER[b] - 2
    s = 1.0
    symbol(c, (x - s, y), a, size="large")
    symbol(c, (x + s, y), b, size="large")
    for p, t in ((x - s - 0.42, 180), (x + s + 0.42, 0)):
        pair(c, (p, y), t, LONE, gap=0.1, r=0.06)
    n = 0
    for row in np.array([1, 0, -1]) * 0.33:
        for u in (-0.17, 0.17):
            first = u < 0 and n < left
            half(c, (x + u, y + row), SHARED if first else LONE, first)
            n += first


@figure("s14-04-carbon-monoxide", size=(WIDE, 1.5), kind="drawing",
        alt="Left, N and N with three pairs of dots between them: in each pair one full dot of the left atom and one open dot of the right "
            "atom. Right, C and O with three pairs: two pairs with one dot of each atom, and one pair with two open dots of oxygen.")
def monoxide(c):
    page(c, WIDE, 1.5)
    triple(c, N2, 2.7, 2.45, 3)
    triple(c, CO, 8.1, 2.45, 2)
    for x, a, b in ((2.7, "3 from N", "3 from N"), (8.1, "2 from C", "4 from O")):
        for u, t, solid, ink in ((-1.15, a, True, SHARED), (1.15, b, False, LONE)):
            half(c, (x + u - 0.75, 1.15), ink, solid)
            words(c, (x + u - 0.55, 1.15), t, size="footnotesize", pos="right")
    words(c, (2.7, 0.4), "10 electrons", colour="muted", size="footnotesize")
    words(c, (8.1, 0.4), "10 electrons", colour="muted", size="footnotesize")
