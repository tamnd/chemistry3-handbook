"""S14, Chapter 2, fig:giv-pulls-win-over-pushes. The three nearest groups of neighbours of one ion in the block of salt."""

import math
from itertools import product

from _s14_02 import EDGE, PULL, STRUT, View, ion, page

from chb.figlib import FULL, figure

RED = "#BE123C"


@figure("s14-02-pulls-win-over-pushes", size=(FULL, 2.2), kind="crystal",
        alt="Three pictures of one plus ion with a group of its neighbours. First: six minus ions at 282 pm, joined by blue lines, and they pull. Second: twelve plus ions "
            "at 399 pm, joined by red lines, and they push. Third: eight minus ions at 488 pm, joined by blue lines, and they pull.")
def pulls_win_over_pushes(c):
    page(c, FULL, 2.2)
    for k, (square, n, words) in enumerate(((1, 6, "6 pulls"), (2, 12, "12 pushes"), (3, 8, "8 pulls"))):
        v = View(2.3 + 4.45 * k, 3.4, 1.22, az=(28, 42, 14)[k], el=(24, 34, 24)[k])
        near = [p for p in product((-1, 0, 1), repeat=3) if sum(q * q for q in p) == square]
        assert len(near) == n
        plus = square == 2
        colour = RED if plus else PULL
        for p in sorted([*near, (0, 0, 0)], key=v.depth):
            if p == (0, 0, 0):
                ion(c, *v(p), True, 0.27)
                continue
            q = v(p)
            if v.depth(p) <= 0:
                c.segment(v((0, 0, 0)), q, color=colour, width=1.3, dash="dashed" if plus else "solid")
            ion(c, *q, plus, 0.24 if plus else 0.33)
        for p in near:
            if v.depth(p) > 0:
                a, b = v((0, 0, 0)), v(p)
                long = math.dist(a, b)
                r = 0.24 if plus else 0.33
                s, t = 0.27 / long, 1 - r / long
                if t > s:
                    c.segment([a[i] + s * (b[i] - a[i]) for i in (0, 1)], [a[i] + t * (b[i] - a[i]) for i in (0, 1)], color=colour, width=1.3,
                              dash="dashed" if plus else "solid")
        c.text((2.3 + 4.45 * k, 0.78), STRUT + words, color=colour)
        c.text((2.3 + 4.45 * k, 0.28), STRUT + f"each at {EDGE * math.sqrt(square):.0f} pm")
