"""F2, Chapter 8, fig:dis-never-to-dryness. A flask with a rest of liquid, and the same flask when it is dry."""

import math

from _f2_08 import DYE, GOOD, PUSH, bath, liquid, note, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f2-08-never-to-dryness", size=(FULL, 2.3), panels=2, kind="apparatus",
        alt="Two flasks in a hot bath. In the first a little liquid covers the floor, and an arrow shows that heat goes into it and leaves with the vapour. In the second the floor is dry, "
            "with a crust on it, and the glass takes the temperature of the bath.")
def dry(a, b):
    for c, words in ((a, "stop here"), (b, "too late")):
        c.view(-6.8, 17.5, -1.2, 11.5)
        c.caption = words
        bath(c, h=5.0, level=4.0)
        f = ch.glass.round_flask(c, (0, 0), 250)
        if c is a:
            liquid(c, f, ch.glass.level(f.outline, 22), fill=tint(DYE, 0.3), line=DYE)
            for x in (-1.0, 0.0, 1.0):
                c.arrow((x, 2.2), (x, 4.6), color=GOOD, width=1.1)
            note(c, (5.0, 8.4), "vapour takes heat away", (1.2, 3.8), pos="right", color=GOOD)
        else:
            r = f.port("side")[0]
            c.path([(0.93 * r * math.cos(math.radians(t)), r + 0.93 * r * math.sin(math.radians(t))) for t in range(-125, -54, 5)], color=PUSH, width=2.6)
            for t in (-110, -90, -70):
                c.circle((0.88 * r * math.cos(math.radians(t)), r + 0.88 * r * math.sin(math.radians(t))), 0.16, fill=DYE, color=None)
            note(c, (5.0, 8.4), "glass as hot as the bath", (1.4, 0.75), pos="right", color=PUSH)
