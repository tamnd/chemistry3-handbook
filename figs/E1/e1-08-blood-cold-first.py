"""E1, Chapter 8, fig:lau-blood. Folded protein between two fibres in cold water, and the net that it makes in hot water."""

import math
import random

from _e1 import page, solid, tint, water
from _e1_08 import BLOOD, STRUT

from chb.figlib import FULL, figure


def folded(c, p, r=0.3):
    c.circle(p, r, color=BLOOD, width=0.9, fill=tint(BLOOD, 0.75))
    pts = [(p[0] + r * 0.8 * math.sin(2.1 * a) * math.cos(a), p[1] + r * 0.8 * math.cos(1.7 * a) * math.sin(a)) for a in [0.12 * k for k in range(58)]]
    c.path(pts, color=BLOOD, width=0.7)


@figure("e1-08-blood-cold-first", size=(FULL, 2.35), kind="particles",
        alt="Two pictures of two fibres in water. Cold: seven folded balls of protein between them, and some of them leave with the water. Hot: the balls have "
            "opened, and their chains make a tangled net round the fibres.")
def blood(c):
    page(c, FULL, 2.35)
    for x0, head, foot in ((0.1, "cold water", "single balls: they can be washed out"), (6.9, "hot water", "a net: it holds on to the fibres")):
        water(c, x0, 0.7, x0 + 6.45, 5.25, skin=False)
        c.text((x0 + 3.22, 5.6), STRUT + head)
        c.text((x0 + 3.22, 0.33), STRUT + foot)
        for y in (1.2, 4.0):
            solid(c, x0, y, x0 + 6.45, y + 0.72, "fibre")
    for p in ((0.8, 2.4), (1.6, 3.4), (2.3, 2.5), (3.1, 3.2), (3.9, 2.45), (4.7, 3.3), (5.5, 2.75)):
        folded(c, p)
    for p in ((5.05, 3.0), (5.9, 2.75)):
        c.arrow((p[0], p[1] + 0.3 * (p[0] < 5.5)), (p[0] + 0.6, p[1] + 0.3 * (p[0] < 5.5)), width=1.1)
    dice = random.Random(5)
    for k in range(12):                                    # opened chains, wound round each other, from fibre to fibre
        a, b, lean = dice.uniform(0, 6.3), dice.uniform(0, 6.3), dice.uniform(-0.9, 0.9)
        x, pts = 7.45 + 0.49 * k, []
        for i in range(81):
            s = i / 80
            u = x + lean * (s - 0.5) + 0.5 * math.sin(9.5 * s + a) + 0.2 * math.sin(21 * s + b)
            v = 1.93 + 2.06 * s + 0.24 * math.sin(16 * s + b) * math.sin(math.pi * s)
            pts.append((min(max(u, 6.96), 13.29), v))
        c.path(pts, color=BLOOD, width=1.0)
