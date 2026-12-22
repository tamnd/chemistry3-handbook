"""F2, Chapter 6, fig:bat-three-views-reflux. The ring in a condenser in three views: what you see, the molecules at the ring, the symbols."""

import random

from _f2_06 import COLD, HOT, condenser, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f2-06-three-views-reflux", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three panels. What you see: a condenser that is wet with drops up to a ring and dry above it. What the particles do: below the ring molecules of water in the vapour and a film on the wall, above the ring "
            "only nitrogen and oxygen of the air. What the symbols say: water as a liquid and water as a gas, with arrows both ways, 2257 joules for each gram.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.4)

    class Half:
        """Draws with 0.56 of the size, so that the condenser fits into the panel."""
        def __init__(self, c, k, x, y):
            self.c, self.k, self.x, self.y = c, k, x, y

        def m(self, p):
            return self.x + self.k * p[0], self.y + self.k * p[1]

        def path(self, pts, **kw):
            self.c.path([self.m(p) for p in pts], **kw)

        def segment(self, p, q, **kw):
            self.c.segment(self.m(p), self.m(q), **kw)

        def circle(self, p, r, **kw):
            self.c.circle(self.m(p), r * self.k, **kw)
    s = Half(see, 0.62, 4.4, 0.75)
    k = condenser(s, (0, 0), length=11.5, height=0.32, side=1)
    ring = s.m((0, k["ring"]))[1]
    see.segment((5.45, ring), (6.9, ring), width=0.7)
    see.text((7.0, ring), "ring", pos="right", gap=0, size="small")
    rnd = random.Random(3)
    line = 6.2
    do.path([(0, 0), (1.9, 0), (1.9, line), (0, line)], closed=True, color=None, fill=tint(COLD, 0.78))
    do.path([(1.9, 0), (10, 0), (10, line), (1.9, line)], closed=True, color=None, fill=tint(HOT, 0.92))
    do.path([(0, line), (10, line)], width=0.9, dash="dashed", color=HOT)
    for i in range(6):
        ch.molecule(do, (0.76 + (0.4 if i % 2 else 0), 0.85 + 0.94 * i), "H2O", r=0.38, turn=rnd.uniform(-60, 60), show="none")
    for x, y, kind in ((3.6, 1.1, "H2O"), (6.0, 2.4, "H2O"), (8.6, 1.2, "H2O"), (3.7, 3.7, "H2O"), (8.4, 4.2, "H2O"), (5.7, 5.1, "H2O"),
                       (2.0, 7.6, "N2"), (5.0, 8.9, "N2"), (8.2, 7.5, "N2"), (8.0, 9.5, "O2"), (5.2, 7.2, "N2")):
        ch.molecule(do, (x, y), kind, r=0.42, turn=rnd.uniform(0, 360), show="none")
    symbols.label((5, 8.6), ch.tex("H2O") + r"\mathrm{(l)}", pos="center")
    symbols.label((5, 7.2), r"\rightleftharpoons", pos="center")
    symbols.label((5, 5.8), ch.tex("H2O") + r"\mathrm{(g)}", pos="center")
    symbols.text((5, 3.8), "up: takes 2257 J/g", gap=0, size="small", color=HOT)
    symbols.text((5, 2.6), "at the wall: gives", gap=0, size="small", color=COLD)
    symbols.text((5, 1.6), "2257 J/g back", gap=0, size="small", color=COLD)
