"""F2, Chapter 6, fig:bat-count-against-plate. For how many of the ten solvents a surface is hot enough to light the vapour, against its temperature.
The data are those of data/F2/solvent-table; where the file has two values, the lower one counts."""

import csv
import os

from _f2_06 import COLD, HOT, frame

from chb.figlib import FULL, figure

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F2", "solvent-table", "extract", "solvents.csv")
with open(PATH) as _file:
    ROWS = list(csv.DictReader(_file))
LOWEST = sorted(min(float(v.split("-")[0]) for v in (r["ignition_card_C"], r["ignition_hsdb_C"]) if v) for r in ROWS)


def count(t):
    return sum(v < t for v in LOWEST)


assert len(LOWEST) == 10 and [count(t) for t in (60, 200, 350, 550, 600)] == [0, 1, 3, 9, 10]


@figure("f2-06-count-against-plate", size=(FULL * 0.92, 2.6), kind="graph",
        alt="A staircase. Up to 160 °C no vapour of the ten is lit. Then the count goes up, to 1 at a plate of 200 °C, to 3 at 350 °C and to 9 at 550 °C. The tenth step, "
            "dichloromethane, comes at 556 °C. The first step is diethyl ether.")
def staircase(c):
    q = frame(c, (0, 600), (0, 10.6), range(0, 601, 100), (0, 2, 4, 6, 8, 10), "temperature of the surface, °C", "solvents that it can light", size=(14.6, 7.2), at=(1.0, 1.5))
    pts, n = [q(0, 0)], 0
    for t in LOWEST:
        pts.append(q(t, n))
        n += 1
        pts.append(q(t, n))
    pts.append(q(600, n))
    c.path(pts, color=HOT, width=2.0)
    for t in (60, 200, 350, 550):
        c.segment(q(t, 0), q(t, count(t)) if count(t) else q(t, 1.2), width=0.7, color=COLD, dash="dashed")
        c.circle(q(t, count(t)), 0.16, fill=COLD, color=None)
    c.text(q(60, 1.9), "water bath", gap=0, size="small", color=COLD)
    for t, words in ((200, "1 at 200 °C"), (350, "3 at 350 °C"), (550, "9 at 550 °C")):
        x, y = q(t, count(t))
        c.text((x - 0.25, y + 0.42), words, pos="left", gap=0, size="small", color=COLD)
    c.text(q(212, 0.55), "ether", pos="right", gap=0, size="small", color=HOT)
