"""F2, Chapter 5, fig:mak-heat-at-the-drop. A molecule of sulfuric acid gives a hydrogen ion to water, and the water gathers at the ions."""

import math

from _f2_05 import PUSH

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

D, E = 0.78, 0.78 * 0.86
ACID = [("S", 0, 0), ("O", D, 0), ("O", 0, D), ("O", -D, 0), ("O", 0, -D)]
SHAPES = {"H2SO4": [*ACID, ("H", D + 0.4, E * 0.8), ("H", -D - 0.4, -E * 0.8)], "HSO4-": [*ACID, ("H", -D - 0.4, -E * 0.8)]}
WATERS = 7
LEFT, RIGHT = {"H2SO4": 1, "H2O": WATERS}, {"HSO4-": 1, "H3O+": 1, "H2O": WATERS - 1}
ch.conserved(LEFT, RIGHT)


def water(c, p, towards, oxygen_first):
    """A water molecule at p that turns its oxygen, or its hydrogen, to the point `towards`. The oxygen of the shape lies up."""
    a = math.degrees(math.atan2(towards[1] - p[1], towards[0] - p[0]))
    ch.molecule(c, p, "H2O", r=0.52, turn=a - 90 if oxygen_first else a + 90)


@figure("f2-05-heat-at-the-drop", size=(FULL, 2.7), panels=2, kind="particles",
        alt="Two boxes. On the left a molecule of sulfuric acid lies among seven water molecules that point in all directions. On the right it has given a hydrogen ion to one of them. "
            "Three water molecules turn their hydrogen to the negative ion, three turn their oxygen to the positive one, and heat goes out.")
def heat(a, b):
    for c, cap in ((a, "before"), (b, "after")):
        c.view(-7.6, 7.6, -4.6, 4.8)
        c.caption = cap
    ch.molecule(a, (-2.2, 0.2), "H2SO4", r=0.72, shapes=SHAPES)
    for p, turn in zip(((0.9, 2.9), (3.6, 2.8), (5.6, 0.4), (2.6, 0.2), (0.2, -2.7), (4.6, -2.9), (-5.6, 2.7)), (20, 200, 110, 260, 60, 150, 310), strict=True):
        ch.molecule(a, p, "H2O", r=0.52, turn=turn)
    minus, plus = (-3.6, 0.1), (3.4, 0.1)
    ch.molecule(b, minus, "HSO4-", r=0.72, shapes=SHAPES)
    ch.molecule(b, plus, "H3O+", r=0.6)
    for deg in (20, 95, 285):
        water(b, (minus[0] + 2.9 * math.cos(math.radians(deg)), minus[1] + 2.9 * math.sin(math.radians(deg))), minus, False)
    for deg in (50, 170, 290):
        water(b, (plus[0] + 2.3 * math.cos(math.radians(deg)), plus[1] + 2.3 * math.sin(math.radians(deg))), plus, True)
    b.text((minus[0] - 1.35, minus[1] + 1.1), "$-$", size="large", gap=0)
    b.text((plus[0] + 1.0, plus[1] + 0.9), "$+$", size="large", gap=0)
    for x, y in ((0.0, 3.0), (0.2, -3.0)):
        s = 1 if y > 0 else -1
        b.path([(x, y), (x, y + 1.3 * s)], color=PUSH, width=1.4, arrow="->")
    b.text((0.3, 3.6), "heat", pos="right", color=PUSH)
    ch.not_to_scale(a, (-7.4, -4.2), pos="right")
