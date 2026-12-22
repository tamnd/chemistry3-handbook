"""F2, Chapter 8, fig:dis-drying-agent. Magnesium sulfate in a wet and in a dry solvent."""

import math
import random

from _f2_08 import note
from _f2_08_funnel import LIGHT

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch


@figure("f2-08-drying-agent", size=(WIDE, 2.2), panels=2, kind="apparatus",
        alt="Two conical flasks with a solvent. In the first the white powder lies in lumps on the floor and sticks to the glass. In the second there are lumps too, and over them fine loose powder "
            "floats like snow.")
def powder(*cs):
    for k, c in enumerate(cs):
        c.view(-5.5, 9.0, -0.5, 10.6)
        c.caption = ("still wet", "dry")[k]
        ch.glass.conical_flask(c, (0, 0), 100, liquid=80, colour=LIGHT)
        rng = random.Random(11 + k)
        for x in (-2.0, -1.1, -0.2, 0.7, 1.7):
            r = rng.uniform(0.34, 0.5)
            c.path([(x + rng.uniform(0.8, 1.15) * r * math.cos(t), 0.42 + rng.uniform(0.7, 0.95) * r * math.sin(t)) for t in [2 * math.pi * i / 9 for i in range(9)]],
                   closed=True, fill="white", color="muted", width=0.7)
        if k == 0:
            note(c, (3.9, 3.4), "lumps", (1.8, 0.6))
        else:
            for _ in range(70):
                y = rng.uniform(1.0, 2.5)
                c.circle((rng.uniform(-1, 1) * (2.35 - 0.42 * y), y), 0.055, fill="white", color="ink", width=0.35)
            note(c, (3.6, 4.4), "loose powder", (0.9, 1.9))
