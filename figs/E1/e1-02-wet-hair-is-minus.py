"""E1, Chapter 2, fig:hai-wet-minus. The surface of a hair in water: more minus than plus, and ions of the water near it."""

from _e1 import METAL, MINUS, PLUS, page, sign, water
from _e1_02 import STRUT, ground

from chb.figlib import FULL, figure

FIXED = (-1, -1, 1, -1, -1, -1, 1, -1, -1, 1, -1, -1, -1)
FREE = ((0.9, 2.45), (2.0, 2.75), (3.2, 2.4), (4.35, 2.95), (5.35, 2.35), (6.6, 2.7), (7.6, 2.3), (8.8, 2.85), (9.8, 2.4))


@figure("e1-02-wet-hair-is-minus", size=(FULL, 1.95), kind="particles",
        alt="The surface of a hair in water. On it sit ten groups with a minus and three with a plus. In the water near it float nine ions with a plus and, "
            "farther away, two with a minus.")
def wet_hair(c):
    page(c, FULL, 1.95)
    water(c, 0.15, 0.15, 10.6, 4.75, skin=False)
    ground(c, 0.15, 10.6, 0.2, 1.45, step=1.6, lift=0.16, plate=0.2)
    assert FIXED.count(-1) == 10 and FIXED.count(1) == 3 and len(FREE) == 9
    for k, s in enumerate(FIXED):
        p = (0.6 + 0.79 * k, 1.6)
        c.circle(p, 0.2, color="white", width=0.6, fill=PLUS if s > 0 else MINUS)
        sign(c, p, 0.11, s)
    for p in FREE:
        c.circle(p, 0.16, color=METAL, width=1.0, fill="white")
        sign(c, p, 0.08, 1, METAL)
    for p in ((3.3, 4.1), (8.3, 4.2)):
        c.circle(p, 0.16, color="#4B5563", width=1.0, fill="white")
        sign(c, p, 0.08, -1, "#4B5563")
    for y, one, two in ((4.1, "ions of", "the water"), (1.75, "groups of", "the hair")):
        c.text((10.85, y + 0.22), STRUT + one, pos="right", gap=0)
        c.text((10.85, y - 0.22), STRUT + two, pos="right", gap=0)
