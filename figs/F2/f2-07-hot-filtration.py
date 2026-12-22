"""F2, Chapter 7, fig:cry-hot-filtration. Hot solution in a cold funnel with a stem, and in a warm funnel without one."""

import random

from _f2_06 import heat, plate
from _f2_07 import COS, DEEP, SIN, STEEL, TAN, WATER, cone, falling, funnel, pointer
from _f2_07_clean import PRODUCT, conical, plate_crystal, steam

from chb.figlib import FULL, figure


def filled(c, at, top, inset=0.65, fill=DEEP):
    c.path(cone(at, top - inset, inset=inset), closed=True, color=None, fill=fill)
    r = (top - inset) * TAN
    c.segment((at[0] - r, at[1] + top), (at[0] + r, at[1] + top), color=WATER, width=0.8)


@figure("f2-07-hot-filtration", size=(FULL, 3.1), panels=2, kind="apparatus",
        alt="Left: a glass funnel with a long stem over a flask; crystals line the paper and fill the stem, and only one drop hangs at its end. Right: a funnel without a stem sits on the neck of a "
            "flask that stands on a warm plate; steam rises round it, the liquid drips fast, and there are no crystals.")
def hot(a, b):
    for c in (a, b):
        c.view(-10.4, 10.4, -2.9, 17.6)
        c.segment((-9.4, -2.75), (9.4, -2.75), color=STEEL, width=3.0)
    conical(a, (0, -2.6), level=0.5)
    at = (0, 8.8)
    filled(a, at, 4.2)
    funnel(a, at)
    rnd = random.Random(3)
    for s in (-1, 1):
        for k in range(17):
            z = 0.35 + 0.27 * k
            plate_crystal(a, (s * (z * SIN - 0.02) if z * SIN > 0.3 else s * 0.2, 9.55 + z * COS), 0.27, rnd.uniform(-60, 60))
    for k in range(17):
        plate_crystal(a, (rnd.uniform(-0.15, 0.15), 9.2 - 0.3 * k), 0.22, rnd.uniform(-70, 70), PRODUCT)
    falling(a, (0.36, 3.05), 0.2)
    pointer(a, "crystals in", (5.0, 9.4), (0.45, 7.4), "right")
    a.text((5.0, 8.4), "the stem", pos="right", gap=2, size="small")
    plate(b, 0, 0.0, w=9.0, h=2.6)
    conical(b, (0, 0.05), level=2.4, fill=heat(0.75, 0.7))
    up = (0, 9.75)
    filled(b, up, 4.2, fill=heat(0.75, 0.7))
    funnel(b, up, stem=0.15, layers=False)
    for z in (8.1, 6.6, 5.1, 3.6):
        falling(b, (0.1, z), 0.2)
    steam(b, (0, 14.4), 2.6, 1.9)
    steam(b, (-2.9, 6.6), 1.0, 2.2, 2)
    steam(b, (2.9, 6.6), 1.0, 2.2, 2)
    pointer(b, "no stem", (5.0, 9.6), (0.6, 9.5), "right")
