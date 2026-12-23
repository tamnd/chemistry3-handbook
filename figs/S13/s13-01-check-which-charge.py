"""S13, Chapter 1, fig:ray-three-balls. Three pairs of balls on threads; the sign of one ball in each pair is covered."""

import math

from _s13_01 import IRON, WIDE, electron, figure, page, proton, tint

R = 0.3


@figure("s13-01-check-which-charge", size=(WIDE, 1.6), kind="drawing",
        alt="Three pairs of balls on threads. Pair A: a minus ball and a ball with a question mark hang apart. Pair B: a plus ball "
            "and a ball with a question mark hang apart. Pair C: a minus ball and a ball with a question mark hang toward each other.")
def which(c):
    page(c, WIDE, 1.6)
    for k, (name, plus, apart) in enumerate((("A", False, True), ("B", True, True), ("C", False, False))):
        x = 1.8 + 3.6 * k
        c.segment((x - 1.35, 3.6), (x + 1.35, 3.6), color="ink", width=1.4)
        top, turn = (0.35, 17) if apart else (0.9, -13)
        for s in (-1, 1):
            a = math.radians(turn)
            p = (x + s * (top + 2.1 * math.sin(a)), 3.6 - 2.1 * math.cos(a))
            c.segment((x + s * top, 3.6), p, color="muted", width=0.8)
            if s < 0:
                (proton if plus else electron)(c, *p, R)
            else:
                c.circle(p, R, color="ink", width=0.8, fill=tint(IRON, 0.8))
                c.text(p, "?", pos="center")
        c.text((x, 0.75), name, pos="below", gap=2)
