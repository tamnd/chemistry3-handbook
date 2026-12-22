"""F2, Chapter 13, fig:was-three-beakers. The bench at five o'clock: the product, three beakers with leftovers, and a sink."""

import math

from _f2_01 import WAY, bend, person, table
from _f2_13 import BLUE, GOOD, STEEL, WATER, beaker, crystals, dish, sink, tap, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
TOP = 3.1


@figure("f2-13-three-beakers-and-a-sink", size=(FULL, 3.1), kind="drawing",
        alt="A laboratory bench. On the left stands a learner in a coat and goggles. On the bench lie blue crystals in a dish, and beside them stand three beakers without a label: a blue liquid, and two "
            "that look like water. To the right of them is a sink with a tap. Its pipe runs down and leaves the room to the right, with a question mark at its end. "
            "A clock on the wall shows five o'clock.")
def three_beakers(c):
    c.view(0, 13.4, 0, 6.9)
    c.segment((0, 0.35), (13.4, 0.35), width=0.9)
    table(c, 2.7, 9.3, TOP, floor=0.35)
    table(c, 11.55, 12.6, TOP, floor=0.35, legs=False)
    m, y = sink(c, 9.3, 11.55, TOP, 0.95)
    tap(c, 11.85, TOP, 1.45, 1.25)
    c.path([(m, y), (m, 1.05), (12.6, 1.05)], color=STEEL, width=5.0)
    c.path([(m, y), (m, 1.05), (12.6, 1.05)], color="white", width=2.6)
    c.arrow((12.55, 1.05), (13.2, 1.05), color=WATER, width=1.2)
    c.text((12.95, 1.6), "?", gap=0, size="Large", color=WATER)
    person(c, 1.5, 0.35, 5.2, cloth="#C9D1D8", arms=[[(0.12, 0.7), (0.21, 0.6), (0.27, 0.72)], [(-0.12, 0.7), (-0.17, 0.55), (-0.12, 0.43)]])
    c.path([(0.96, 4.92), (2.04, 4.92)], color=GOOD, width=1.6)
    c.rounded_rect(1.12, 4.74, 1.88, 5.08, 0.1, fill=tint(GOOD, 0.75), color=GOOD, width=1.2)
    dish(c, 4.0, TOP, 1.5)
    crystals(c, 4.0, TOP + 0.05, 0.95)
    for x, colour, k, level in ((5.6, BLUE, 0.4, 0.62), (7.0, WATER, 0.88, 0.4), (8.4, WATER, 0.88, 0.7)):
        beaker(c, x, TOP, 0.95, 1.25, level, colour, k)
    bend(c, (8.4, 4.75), (10.3, 4.05), 0.5, WAY, 1.3)
    c.circle((6.3, 6.05), 0.62, fill="white", width=1.0)
    for a in range(12):

        t = math.radians(30 * a)
        c.segment((6.3 + 0.52 * math.sin(t), 6.05 + 0.52 * math.cos(t)), (6.3 + 0.58 * math.sin(t), 6.05 + 0.58 * math.cos(t)), width=0.6)
    c.segment((6.3, 6.05), (6.3, 6.5), width=1.2)
    c.segment((6.3, 6.05), (6.46, 5.77), width=1.6)
    c.polygon([(8.0, 5.45), (9.2, 5.45), (9.2, 6.65), (8.0, 6.65)], fill=tint(STEEL, 0.92), width=0.7)
    words(c, 8.6, 6.23, ["yield", r"84 \%"])
