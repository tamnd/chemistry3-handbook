"""F7, Chapter 1, fig:kal-half-turn-or-inversion. One drawing with a filled second wedge, and with a broken one."""

import math

from _f7 import INVERSION, TURN, around, mark, page

from chb.figlib import FULL, elements, figure


def wedge(c, a, b, front, r0=0.3, r1=0.36, half=0.15):
    """A bond from a to b that comes toward the reader (filled) or goes away from him (broken)."""
    d = math.dist(a, b)
    u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
    at = lambda s, w: (a[0] + s * u[0] - w * u[1], a[1] + s * u[1] + w * u[0])
    end = d - r1
    if front:
        c.path([at(r0, 0), at(end, half), at(end, -half)], closed=True, color=None, fill="ink")
        return
    for k in range(1, 9):
        s = r0 + (end - r0) * k / 8
        c.segment(at(s, half * k / 8), at(s, -half * k / 8), width=1.3)


@figure("f7-01-half-turn-or-inversion", size=(FULL, 2.2), kind="structure",
        alt="Two drawings with a carbon atom at the zero and chlorine atoms at the places 2, 1 and minus 2, minus 1. Left both wedges are filled, and a blue bent arrow leads from one chlorine atom to the other: a half turn. Right the second wedge is broken, and a purple straight dotted line leads through the middle: the inversion.")
def twice(c):
    page(c, FULL, 2.2)
    for k, (front, color, word) in enumerate(((True, TURN, "half turn"), (False, INVERSION, "inversion"))):
        x, y, s = 3.35 + 6.75 * k, 3.0, 0.98
        for j in range(-2, 3):
            c.segment((x + j * s, y - 1.6 * s), (x + j * s, y + 1.6 * s), color="light", width=0.5)
            if abs(j) < 2:
                c.segment((x - 2.6 * s, y + j * s), (x + 2.6 * s, y + j * s), color="light", width=0.5)
        a, b = (x + 2 * s, y + s), (x - 2 * s, y - s)
        wedge(c, (x, y), a, True)
        wedge(c, (x, y), b, front)
        elements.atom(c, (x, y), "C", 0.28)
        for p in (a, b):
            elements.atom(c, p, "Cl", 0.36)
        c.label((a[0], a[1] + 0.35), "(2, 1, 0.5)", pos="above", gap=3)
        c.label((b[0], b[1] - 0.35), "(-2, -1, 0.5)" if front else "(-2, -1, -0.5)", pos="below", gap=3)
        if front:
            around(c, (x, y), 1.35, 42, 154)
            mark(c, (x - 0.95, 0.35), 2, 0.18)
        else:
            c.arrow((x + 1.35, y + 1.15), (x - 1.75, y - 0.4), color=color, width=1.4, dash="dotted")
            mark(c, (x - 0.95, 0.35), 1, 0.22)
        c.text((x + 0.1, 0.35), word, color=color)
    c.segment((6.73, 0.3), (6.73, 5.3), color="light", width=0.8)
