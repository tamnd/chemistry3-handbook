"""F1, Chapter 8, fig:vec-two-distances. The O-H distances of the file against those of the summary of the paper."""

import numpy as np
from _f1_08 import FIRST, OXYGEN, SECOND, place

from chb.figlib import WIDE, figure

HERE = place(OXYGEN)
SLANT = float(np.linalg.norm(place((0.437, 0.563, 0.028)) - HERE))
UP = float(np.linalg.norm(place((1 / 3, 2 / 3, 0.198)) - HERE))
assert (f"{SLANT:.3f}", f"{UP:.3f}") == ("0.846", "1.001") and round((UP - 0.82) / 0.03) == 6


@figure("f1-08-two-distances", size=(WIDE, 1.9), kind="graph",
        alt="A scale from 0.75 to 1.05 angstrom with two rows. In the slanting directions the point of the file, 0.846, lies in the bar "
            "of the paper, 0.85 with 0.02 to each side. In the upright direction the point of the file, 1.001, lies far to the right of the bar, 0.82 with 0.03 to each side.")
def two_distances(c):
    c.fixed = 1.0

    def x(d):
        return 24.0 * (d - 0.9)

    c.segment((x(0.75), 0), (x(1.05), 0), color="ink", width=1.0)
    for d in (0.75, 0.80, 0.85, 0.90, 0.95, 1.00, 1.05):
        c.segment((x(d), 0), (x(d), -0.1), color="ink", width=1.0)
        c.text((x(d), -0.1), f"{d:.2f}", pos="below", gap=3)
    c.text((x(0.9), -0.62), "distance from O to H, Å", pos="below", gap=3)
    for y, paper, error, ours, name in ((1.9, 0.85, 0.02, SLANT, "slanting"), (0.8, 0.82, 0.03, UP, "upright")):
        c.segment((x(0.75), y), (x(1.05), y), color="light", width=0.8)
        c.segment((x(paper - error), y), (x(paper + error), y), color=FIRST, width=5.0)
        c.segment((x(paper), y - 0.2), (x(paper), y + 0.2), color=FIRST, width=1.6)
        c.point((x(ours), y), r=3.6, color=SECOND)
        c.text((x(0.75), y), name, pos="left", gap=6)
    c.text((x(0.82), 1.0), "paper", pos="above", gap=5, color=FIRST)
    c.text((x(UP), 0.8), "file", pos="above", gap=6, color=SECOND)
