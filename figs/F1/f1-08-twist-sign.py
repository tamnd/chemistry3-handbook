"""F1, Chapter 8, fig:vec-twist-sign. The two forms of hydrogen peroxide, along the O-O bond."""

import math

import numpy as np
from _f1_08 import SECOND, chain, twist

from chb.figlib import FULL, elements, figure


@figure("f1-08-twist-sign", size=(FULL, 2.1), panels=2, kind="drawing",
        alt="Two views along the O-O bond. The front hydrogen stands at the top. On the left the "
            "back hydrogen is 113.7 degrees to the right of it, and on the right it is 113.7 degrees to the left.")
def twist_sign(left, right):
    for c, sign in ((left, 1), (right, -1)):
        c.fixed = 1.0
        assert round(twist(chain(sign * 113.7)), 1) == sign * 113.7
        far = 1.5
        t = math.radians(90 - sign * 113.7)
        back = far * np.array([math.cos(t), math.sin(t)])
        c.circle((0, 0), 0.42, color="ink", width=1.0)
        c.segment(tuple(back / far * 0.42), tuple(back), color="ink", width=1.6)
        c.segment((0, 0), (0, far), color="ink", width=1.6)
        c.point((0, 0), r=2.0)
        elements.atom(c, (0, far), "H", 0.25, "symbol")
        elements.atom(c, tuple(back), "H", 0.25, "symbol")
        way = [(0.85 * math.sin(sign * u), 0.85 * math.cos(u)) for u in np.radians(np.linspace(6, 108, 40))]
        c.path(way, color=SECOND, width=1.2, arrow="->")
        c.text((0.72 * sign, 0.7), "+113.7°" if sign > 0 else "−113.7°", pos="right" if sign > 0 else "left", gap=5, color=SECOND)
        c.text((0, far), "front", pos="left" if sign > 0 else "right", gap=10, color="muted")
        c.text(tuple(back), "back", pos="below", gap=10, color="muted")
        c.view(-2.3, 2.3, -1.35, 1.85)
        c.caption = "with the clock" if sign > 0 else "against the clock"
