"""F2, Chapter 6, fig:bat-bar-that-lost-its-grip. The magnet under the plate and the bar in the flask, together and apart. The dial shows the same number."""

import math

from _f2_06 import COLD, HOT, STEEL, bar, cross, good, hung, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"


@figure("f2-06-bar-that-lost-its-grip", size=(FULL * 0.92, 2.9), panels=2, kind="drawing",
        alt="Two flasks on two stirrers. Both dials show the number 400. On the left the bar lies over the turning magnet, and the surface of the liquid has a shallow dent. "
            "On the right the bar lies crooked at the wall of the flask, away from the magnet, and the surface is flat.")
def grip(a, b):
    for c in (a, b):
        c.view(-9, 9, -6.8, 11.2)
        c.rounded_rect(-7, -6.2, 7, -0.2, 0.4, fill=tint(STEEL, 0.86), width=1.0)
        c.rounded_rect(-6.6, -0.2, 6.6, 0.1, 0.1, fill=tint(STEEL, 0.4), width=0.8)
        c.path([(-2.6, -2.2), (0, -2.2), (0, -1.4), (-2.6, -1.4)], closed=True, fill=tint(HOT, 0.35), width=0.8)
        c.path([(0, -2.2), (2.6, -2.2), (2.6, -1.4), (0, -1.4)], closed=True, fill=tint(COLD, 0.35), width=0.8)
        c.path([(2.4 * math.cos(math.radians(t)), -2.9 + 0.55 * math.sin(math.radians(t))) for t in range(200, 341, 10)], arrow="->", width=1.2)
        c.rounded_rect(3.0, -5.6, 6.2, -4.0, 0.2, fill="white", width=0.9)
        c.text((4.6, -4.8), "400", gap=0, size="small")
        z = 0.35 + ch.glass.level(hung(c, (0, 0.35), 250, 110, neck=3.2).outline, 110)
    a.path([(-2.3, z + 0.1), (-1.2, z), (-0.5, z - 0.55), (0, z - 0.75), (0.5, z - 0.55), (1.2, z), (2.3, z + 0.1)], closed=True, smooth=True, fill="white", color=COLD, width=0.8)
    a.segment((-2.4, z + 0.12), (2.4, z + 0.12), color="white", width=1.6)
    bar(a, (0, 0.95), w=2.8)
    bar(b, (2.35, 1.95), w=2.6, turn=48)
    good(a, (-7.2, 9.4))
    cross(b, (-7.2, 9.4))
    a.caption, b.caption = "the bar follows", "the bar has let go"
