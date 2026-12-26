"""F7, Chapter 10, fig:cmb-wrong-row. The sum for the row A2 of ammonia: each atom is reached with plus and with minus."""

import math

from _f7_10 import ARRIVES, DARK, EDGE, FILL, INK, MIRROR, SAME, TURN, page, polar

from chb.figlib import WIDE, figure

NAMES = (("E", 1, SAME), ("C_3", 1, TURN), ("C_3^2", 1, TURN), (r"\sigma_1", -1, MIRROR), (r"\sigma_2", -1, MIRROR), (r"\sigma_3", -1, MIRROR))


@figure("f7-10-wrong-row-gives-zero", size=(WIDE, 2.2), kind="drawing",
        alt="The three hydrogen atoms of ammonia from above. Two balls stand on each atom, one with plus and one with minus, and beside each ball stands its move. Atom 1 gets plus from E and minus from sigma 1, atom 2 plus from C3 and minus from sigma 3, atom 3 plus from C3 squared and minus from sigma 2. At the right stands: each atom, plus one minus one is zero.")
def wrong(c):
    page(c, WIDE, 2.2)
    at = (3.6, 2.75)
    c.path([polar(1.6, 120 * k, at) for k in range(3)], closed=True, color="#94A3B8", width=1.6)
    c.circle(at, 0.16, fill="#3B5BDB", color=DARK, width=0.7)
    for k in range(3):
        p = polar(1.6, 120 * k, at)
        for (name, s, ink), to in zip(NAMES, ARRIVES, strict=True):
            if to != k:
                continue
            q = (p[0], p[1] + 0.36 * s)
            c.circle(q, 0.36, fill=FILL[s], color=EDGE[s], width=1.0)
            c.label(q, "+" if s > 0 else "-", pos="center", color=INK[s])
            f = 1 if k == 0 else -1
            c.label((q[0] + f * 0.5, q[1]), name, pos="right" if f > 0 else "left", gap=0, color=ink)
    assert math.isclose(sum(s for _, s, _ in NAMES), 0)
    c.text((8.6, 3.2), "for each atom")
    c.label((8.6, 2.5), "1 - 1 = 0", pos="center")
