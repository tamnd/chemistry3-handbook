"""F2, Chapter 6, fig:bat-never-into-hot. A stone that goes in before the heat, and one that is dropped into a liquid that is too hot."""

import random

from _f2_06 import COLD, HOT, cross, good, hung, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"


@figure("f2-06-never-into-hot", size=(FULL * 0.8, 2.6), panels=2, kind="drawing",
        alt="Two flasks. On the left the liquid is cold, and a stone lies at the ground of it. On the right a stone has fallen into a liquid that is too hot: the whole flask is full of "
            "bubbles, and liquid jumps out of the neck.")
def hot(a, b):
    rnd = random.Random(8)
    for c, cap, line in ((a, "into the cold liquid", COLD), (b, "into the hot liquid", HOT)):
        c.view(-7.5, 7.5, -0.6, 14.0)
        c.caption = cap
        p = hung(c, (0, 0), 250, 110 if c is a else 190, neck=3.0, line=line)
        c.path([(-0.55, 0.2), (-0.65, 0.65), (0.0, 0.95), (0.6, 0.6), (0.45, 0.2)], closed=True, fill="#B9B1A6", width=0.8)
    z = ch.glass.level(p.outline, 190)
    got = []
    while len(got) < 46:
        x, y, r = rnd.uniform(-3.2, 3.2), rnd.uniform(0.9, z + 1.2), rnd.uniform(0.2, 0.5)
        if x * x + (y - 3.9) ** 2 < (3.6 - r) ** 2 and all((x - q[0]) ** 2 + (y - q[1]) ** 2 > (r + q[2]) ** 2 for q in got):
            got.append((x, y, r))
            b.circle((x, y), r, fill="white", color=HOT, width=0.7)
    for x, y, r in ((-0.6, 8.0, 0.4), (0.4, 8.9, 0.45), (-0.2, 9.8, 0.35), (0.6, 10.4, 0.3), (-1.7, 11.6, 0.35), (1.9, 11.9, 0.4), (-3.0, 11.0, 0.28), (3.3, 10.8, 0.3), (0.1, 12.4, 0.4)):
        b.circle((x, y), r, fill=tint(HOT, 0.5), color=HOT, width=0.7)
    b.path([(-1.0, 10.6), (-1.8, 12.3), (-3.4, 12.0)], smooth=True, arrow="->", color=HOT, width=1.4)
    b.path([(1.0, 10.6), (1.8, 12.6), (3.4, 12.2)], smooth=True, arrow="->", color=HOT, width=1.4)
    a.text((3.0, 0.4), "stone", pos="right", gap=0, size="small")
    a.segment((2.9, 0.45), (0.7, 0.55), width=0.6)
    good(a, (-6.2, 12.4), 0.8)
    cross(b, (-6.2, 12.4), 0.8)
