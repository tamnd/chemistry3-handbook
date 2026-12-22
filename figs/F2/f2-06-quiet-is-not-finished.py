"""F2, Chapter 6, fig:bat-quiet-is-not-finished. Two flasks into which the same amount of reagent went. In one it has reacted, in the other it waits. The counts are equal and checked."""

import random

from _f2_06 import COLD, HOT, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

N = 12


@figure("f2-06-quiet-is-not-finished", size=(FULL, 2.7), panels=2, kind="particles",
        alt="Two squares, each with 12 particles of a substance as blue circles and 12 particles of the added reagent as red ones. On the left each red particle sits on a blue one, so all has reacted. "
            "On the right all red ones are free between the blue ones. The thermometer beside both squares shows the same low temperature.")
def quiet(a, b):
    rnd = random.Random(4)
    for c, cap in ((a, "it came, and the bath took it"), (b, "it has not come yet")):
        c.view(-1.2, 12.4, -0.7, 8.6)
        c.caption = cap
        c.path([(0, 0), (9, 0), (9, 8), (0, 8)], closed=True, fill=tint(COLD, 0.88), color="muted", width=0.9)
        got = []
        need = N if c is a else 2 * N
        while len(got) < need:
            p = (rnd.uniform(0.8, 8.0), rnd.uniform(0.6, 7.4))
            if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > (2.0 if c is a else 1.05) for q in got):
                got.append(p)
        blue = got if c is a else got[:N]
        red = [(x + 0.5, y + 0.22) for x, y in got] if c is a else got[N:]
        assert len(blue) == len(red) == N
        for p in blue:
            c.circle(p, 0.36, fill=tint(COLD, 0.2), width=0.7)
        for p in red:
            c.circle(p, 0.27, fill=tint(HOT, 0.15), width=0.7)
        c.rounded_rect(10.4, 1.2, 11.0, 7.4, 0.3, fill="white", width=0.9)
        c.path([(10.6, 1.0), (10.8, 1.0), (10.8, 2.6), (10.6, 2.6)], closed=True, color=None, fill=HOT)
        c.circle((10.7, 0.9), 0.5, fill=HOT, width=0.9)
        for k in range(6):
            c.segment((11.0, 2.2 + 0.9 * k), (11.3, 2.2 + 0.9 * k), width=0.7)
    ch.not_to_scale(b, (9.0, -0.45), pos="left")
