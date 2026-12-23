"""B1, Chapter 1, fig:cel-water-each. A flat slice of the ball of 7800 molecules of water with one mean protein in its middle, to
scale, and the same share as two numbers and two masses."""

import math

from _b1 import PROTEIN, STRUT, WATER, page, tint
from _b1_01 import ACROSS, COUNT, NEXT_WATER, WATER_WIDTH, ball, bar, frame, wet
from _b1_numbers import NA, PROTEIN_MASS, WATER_MASS

from chb.figlib import FULL, figure

EACH = COUNT["each"]
ONE_WATER = WATER_MASS / NA * 1e21                    # nm³ in the liquid, 1 g in each cm³
BALL = (6 / math.pi * (EACH * ONE_WATER + math.pi / 6 * ACROSS ** 3)) ** (1 / 3)
RATIO = EACH * WATER_MASS / PROTEIN_MASS
assert round(EACH, -2) == 7800 and abs(BALL - 8.0) < 0.1 and 4.1 < RATIO < 4.4 and abs(ONE_WATER ** (1 / 3) - NEXT_WATER) < 0.002


@figure("b1-01-water-for-each-protein", size=(FULL, 2.1), kind="particles",
        alt="Left, a round slice, 8 nm wide: a protein of 4.2 nm in the middle and about six layers of small dots around it, one dot for each molecule of water. Right, two comparisons. By number: 1 protein and 7800 molecules of water. By mass: a bar for the protein and a bar for the water that is about four times as long.")
def f(c):
    page(c, FULL, 2.1)
    s, x, y = 0.56, 2.6, 2.95                         # cm for 1 nm, the middle
    wet(c, x - 5 * s, y - 5 * s, x + 5 * s, y + 5 * s, NEXT_WATER * s, [(x, y, ACROSS / 2 * s)], part=WATER_WIDTH / NEXT_WATER,
        disc=(x, y, BALL / 2 * s))
    ball(c, x, y, ACROSS / 2 * s)
    c.text((x, y + 0.2), STRUT + "one protein")
    c.text((x, y - 0.22), STRUT + "4.2 nm")
    bar(c, x - 1.4, 0.32, 4 * s, "4 nm")
    x0, wide = 6.2, 1.35
    c.text((x0, 4.75), STRUT + "by number", pos="right", color="mutedtext", gap=0)
    c.text((x0, 4.2), STRUT + "1 protein", pos="right", gap=0)
    c.text((x0 + 2.2, 4.2), STRUT + "7800 molecules of water", pos="right", gap=0)
    c.text((x0, 3.05), STRUT + "by mass", pos="right", color="mutedtext", gap=0)
    frame(c, x0, 2.1, wide, 0.6, fill=tint(PROTEIN, 0.5), color=PROTEIN)
    frame(c, x0, 1.0, wide * RATIO, 0.6, fill=tint(WATER, 0.35), color=WATER)
    c.text((x0 + wide + 0.12, 2.4), STRUT + "the protein: 1", pos="right", gap=0)
    c.text((x0 + wide * RATIO / 2, 1.3), STRUT + "its water: 4.2")
