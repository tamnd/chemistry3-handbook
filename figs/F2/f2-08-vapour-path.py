"""F2, Chapter 8, fig:dis-vapour-path. One molecule of water on its way through the still, in four boxes; the dye stays in the first."""

import math
import random

from _f2_08 import DYE, PUSH, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

BOXES = (("the flask", 9, 3, 8.6), ("the still head", 3, 0, 9.6), ("the condenser", 7, 0, 9.6), ("the receiver", 13, 0, 8.6))


@figure("f2-08-vapour-path", size=(FULL, 2.0), panels=4, share=False, kind="particles",
        alt="Four boxes. In the flask many molecules of water lie close together, with three large particles of a blue dye between them. In the still head there are three molecules of "
            "water far apart, and no dye. In the condenser molecules of water lie in a layer on the cold glass. In the receiver many molecules of water lie close together, and no dye. "
            "One molecule of water has a ring in each box.")
def vapour_path(*cs):
    for k, (c, (name, water, dye, top)) in enumerate(zip(cs, BOXES, strict=True)):
        c.view(-0.4, 10.4, -0.4, 10.4)
        c.caption = name
        c.path([(0, 0), (10, 0), (10, 10), (0, 10)], closed=True, fill="white", color="muted", width=0.9)
        rng, spots = random.Random(31 + k), []

        def place(r, box, spots=spots, rng=rng):
            for _ in range(20000):
                p = (rng.uniform(box[0] + r, box[2] - r), rng.uniform(box[1] + r, box[3] - r))
                if all(math.hypot(p[0] - q[0], p[1] - q[1]) > r + s + 0.1 for q, s in spots):
                    spots.append((p, r))
                    return p
            raise ValueError("no room")
        if k == 2:                                          # the cold wall lies below, and the water runs down along it
            c.path([(0, 0), (10, 0), (10, 0.9), (0, 2.6)], closed=True, fill=tint("accent", 0.75), color="muted", width=0.8)
            along = [(1.3, 3.7), (3.3, 3.35), (5.3, 3.0), (7.3, 2.65), (9.0, 2.3)]
            free = [(2.4, 7.9), (6.9, 6.6)]
            c.arrow((3.0, 7.0), (3.8, 4.9), color="muted")
            places = along + free
            ring = along[2]
        else:
            for _ in range(dye):
                p = place(1.2, (0, 0, 10, top - 1.0))
                c.circle(p, 1.15, fill=DYE, color=DYE, width=0.5)
            places = [place(0.8 if k != 1 else 1.9, (0, 0, 10, top if k != 1 else 10)) for _ in range(water)]
            ring = places[0]
        for p in places:
            ch.molecule(c, p, "H2O", r=0.55, turn=rng.uniform(0, 360))
        c.circle(ring, 1.12, color=PUSH, width=1.4)
