"""A2, Chapter 1, fig:clu-pairs. Two hydrogen atoms leave propane: from the two ends (a ring) or from two neighbours (a double bond)."""

import math

from _a2 import PROTON, page
from _a2_01 import words

from chb.figlib import FULL, figure

H = 3.1


def atom(c, x, y, w, colour="ink"):
    c.circle((x, y), 0.19, color=None, fill="white")
    words(c, x, y, w, colour)


def chain(c, x, y, gone=(), double=False):
    """Propane with all its letters. gone are the hydrogens that leave: 0 left end, 1 right end, 2 to 4 up, 5 to 7 down."""
    cs = [(x + 1.0 * (k - 1), y) for k in range(3)]
    hs = [(cs[0][0] - 0.85, y), (cs[2][0] + 0.85, y)] + [(p[0], y + 0.8) for p in cs] + [(p[0], y - 0.8) for p in cs]
    of = [0, 2, 0, 1, 2, 0, 1, 2]
    for a, b in ((0, 1), (1, 2)):
        for d in ((-0.06, 0.06) if double and a == 1 else (0,)):
            c.segment((cs[a][0], y + d), (cs[b][0], y + d), color=PROTON if double and a == 1 else "ink", width=1.6 if double and a == 1 else 1.0)
    for k, h in enumerate(hs):
        if gone != "removed" and not (double and k in (3, 4)):
            c.segment(cs[of[k]], h, color=PROTON if k in gone else "ink", width=1.0, dash="dashed" if k in gone else "solid")
            atom(c, *h, "H", PROTON if k in gone else "ink")
    for p in cs:
        atom(c, *p, "C")
    return cs


@figure("a2-01-pairs-of-hydrogen", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left: propane C3H8 twice, once with one hydrogen atom marked at each end, once with two marked on neighbours. The marked pair leaves. Right: the ends join to a ring of "
            "three, or the neighbours get a second bond. Both are C3H6.")
def pairs(c):
    page(c, FULL, H)
    for y, gone in ((6.2, (0, 1)), (2.0, (3, 4))):
        chain(c, 2.4, y, gone)
        words(c, 2.4, y - 1.45, "C$_3$H$_8$")
        words(c, 6.6, y + 0.45, "2 H leave", PROTON)
        c.arrow((5.2, y), (8.0, y), color="ink", width=1.0)
    words(c, 6.6, 5.75, "one from each end", "mutedtext")
    words(c, 6.6, 1.55, "from two neighbours", "mutedtext")
    # the ring
    mid, at = (10.9, 6.15), []
    for k in range(3):
        a = math.radians(90 + 120 * k)
        at.append((mid[0] + 0.62 * math.cos(a), mid[1] + 0.62 * math.sin(a)))
    for k in range(3):
        on = k == 1
        c.segment(at[k], at[(k + 1) % 3], color=PROTON if on else "ink", width=1.8 if on else 1.0)
        a = 90 + 120 * k
        for d in (-28, 28):
            q = (at[k][0] + 0.8 * math.cos(math.radians(a + d)), at[k][1] + 0.8 * math.sin(math.radians(a + d)))
            c.segment(at[k], q, color="ink", width=1.0)
            atom(c, *q, "H")
    for p in at:
        atom(c, *p, "C")
    words(c, 10.9, 4.75, "C$_3$H$_6$, a ring")
    chain(c, 10.9, 2.0, (), True)
    words(c, 10.9, 0.55, "C$_3$H$_6$, a double bond")
