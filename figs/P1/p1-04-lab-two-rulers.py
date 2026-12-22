"""P1, Chapter 4, fig:nuc-lab-two-rulers. How far eight metals miss the straight line from calcium to zinc, once over the
place in the row and once over the atomic weight of 1913."""

import csv
from pathlib import Path

from _p1_04 import NEG, POS, root

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

WEIGHTS = "data/P1/moseley-1914/extract/weights-1913.csv"
ROWS = [(int(r["N"]), float(r["weight"]), root(float(r["alpha_1e-8cm"])))
        for r in csv.DictReader(Path(WEIGHTS).read_text().splitlines()) if r["alpha_1e-8cm"]]
SIGN = {20: "Ca", 22: "Ti", 23: "V", 24: "Cr", 25: "Mn", 26: "Fe", 27: "Co", 28: "Ni", 29: "Cu", 30: "Zn"}


def misses(k):
    """The distance of each root from the line through the first and the last metal, over the column k."""
    a, b = ROWS[0], ROWS[-1]
    slope = (b[2] - a[2]) / (b[k] - a[k])
    return {r[0]: (r[k], r[2] - a[2] - slope * (r[k] - a[k])) for r in ROWS}


PLACE, WEIGHT = misses(0), misses(1)
assert len(ROWS) == 10 and max(PLACE, key=lambda z: abs(PLACE[z][1])) == 28 and f"{PLACE[28][1]:.2f}" == "0.02"
assert max(WEIGHT, key=lambda z: abs(WEIGHT[z][1])) == 23 and f"{WEIGHT[23][1]:.2f}" == "-0.68"


@figure("p1-04-lab-two-rulers", size=(FULL, 2.5), aspect="auto", panels=2, share=False, kind="graph",
        alt="Two graphs of the distance from the straight line that joins calcium and zinc, with the same upright axis from "
            "minus 0.9 to 0.6. Over the place in the row all ten points lie on zero. Over the atomic weight of 1913 only "
            "calcium and zinc do: titanium is 0.58 and vanadium 0.68 below the line, and nickel is 0.34 above it.")
def two_rulers(left, right):
    for c, data, x0, x1, ticks in ((left, PLACE, 19, 31, (20, 22, 24, 26, 28, 30)),
                                   (right, WEIGHT, 38, 68, (40, 45, 50, 55, 60, 65))):
        pl.plot_frame(c, x0, x1, -0.9, 0.6, x="", y="", xticks=ticks, yticks=(-0.8, -0.4, 0, 0.4))
        c.segment((x0, 0), (x1, 0), color="muted", width=0.8)
        for z, (x, y) in data.items():
            c.segment((x, 0), (x, y), color=POS, width=0.9)
            c.point((x, y), color=NEG if c is left else POS, r=2.1)
            side = "above" if c is left or y >= -0.01 else "below"
            c.text((x, y), SIGN[z], pos=side, gap=3)
    left.caption = "over the place in the row"
    right.caption = "over the weight of 1913"
