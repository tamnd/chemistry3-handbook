"""A1, Chapter 1, fig:qst-pool. Four samples one by one, and the same four in one pot, beside a limit."""

import numpy as np
from _a1 import ANALYTE, STRUT, WRONG, page, tint
from _a1_01 import sack

from chb.figlib import FULL, figure

FOUR, LIMIT = (70, 14, 16, 12), 50
MEAN = sum(FOUR) / 4
assert MEAN == 28 and sum(v > LIMIT for v in FOUR) == 1


@figure("a1-01-pool-of-four", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Left: four sacks and four bars, 70, 14, 16 and 12 milligrams in a kilogram. The first one goes over the red line of the limit at 50. Right: arrows "
            "bring the four sacks into one pot, and its one bar is 28, below the limit.")
def pool(c):
    page(c, FULL, 2.35)
    y0, k = 1.9, 0.052
    c.segment((0.2, y0 + k * LIMIT), (13.2, y0 + k * LIMIT), color=WRONG, width=1.2)
    c.text((7.25, y0 + k * LIMIT), STRUT + "limit 50", pos="above", color=WRONG)
    for i, v in enumerate(FOUR):
        x = 0.95 + 1.45 * i
        colour = WRONG if v > LIMIT else ANALYTE
        c.polygon([(x - 0.4, y0), (x + 0.4, y0), (x + 0.4, y0 + k * v), (x - 0.4, y0 + k * v)], fill=tint(colour, 0.6), color=colour, width=0.9)
        c.text((x, y0 + k * v), STRUT + str(v), pos="above", color=colour)
        sack(c, x, 0.75, 0.75, 0.9)
        sack(c, 7.7 + 0.72 * i, 0.75, 0.6, 0.75)
    c.arrow((10.35, 1.1), (10.95, 1.1), color="muted", width=1.2)
    x = 11.95
    c.path([(x - 0.75, 1.55), (x - 0.65, 0.75), (x + 0.65, 0.75), (x + 0.75, 1.55)], color="ink", width=1.3)
    c.polygon([(x - 0.7, 1.2), (x + 0.7, 1.2), (x + 0.65, 0.78), (x - 0.65, 0.78)], fill="#EBD48E", color=None)
    c.polygon([(x - 0.4, y0), (x + 0.4, y0), (x + 0.4, y0 + k * MEAN), (x - 0.4, y0 + k * MEAN)], fill=tint(ANALYTE, 0.6), color=ANALYTE, width=0.9)
    c.text((x, y0 + k * MEAN), STRUT + f"{MEAN:.0f}", pos="above", color=ANALYTE)
    c.segment((0.3, y0), (6.0, y0), color="ink", width=0.9)
    c.segment((11.2, y0), (12.7, y0), color="ink", width=0.9)
    c.text((3.1, 0.3), STRUT + "four analyses", color="mutedtext")
    c.text((10.3, 0.3), STRUT + "one pot, one analysis", color="mutedtext")
    assert np.isclose(np.mean(FOUR), MEAN)
