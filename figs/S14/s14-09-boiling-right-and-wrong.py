"""S14, Chapter 9, fig:gec-boiling-right-and-wrong. A bubble with whole molecules, and a bubble with broken ones."""

import math

from _s14_09 import packed, tick, waters

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

RIGHT, WRONG = {"H2O": 6}, {"H": 12, "O": 6}
assert ch.conserved(RIGHT, WRONG)
HOLE = (3.1, 2.35, 1.95)


@figure("s14-09-boiling-right-and-wrong", size=(FULL, 2.3), panels=2, kind="particles",
        alt="Two drawings of a bubble in liquid water. (a) Right: the bubble holds six whole water molecules, far apart. (b) Wrong: the bubble holds twelve single hydrogen "
            "atoms and six single oxygen atoms.")
def bubbles(*panels):
    for c, inside, words in zip(panels, (RIGHT, WRONG), ("right", "wrong"), strict=True):
        c.caption = words
        c.fixed = 1.0
        c.view(0, 6.4, 0, 4.7)
        waters(c, packed((0.35, 0.35, 5.85, 4.35), 0.62, 4, hole=(*HOLE[:2], HOLE[2] + 0.28)), 0.23, 5)
        c.circle(HOLE[:2], HOLE[2], color="accent", width=1.0, fill="white")
        bodies = [s for s, n in inside.items() for _ in range(n)]
        for k, name in enumerate(bodies):
            far, a = (1.42 * math.sqrt((k + 0.4) / len(bodies)), 2.39996 * k + 0.4) if len(bodies) > 6 else (1.18 if k else 0.0, 2 * math.pi * k / 5)
            ch.molecule(c, (HOLE[0] + far * math.cos(a), HOLE[1] + far * math.sin(a)), name, r=0.23, turn=67 * k, show="none")
        tick(c, (6.1, 4.3), inside is RIGHT, 0.2)
