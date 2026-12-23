"""S13, Chapter 2, fig:foi-seven. Table VI of Geiger and Marsden, 1913: the count for foils of seven substances that slow the
particles by the same amount."""

import csv
import os

from _s13_02 import HERE

from chb.figlib import WIDE, figure

with open(os.path.join(HERE, "..", "..", "data/S13/geiger-marsden-1913/extract/metals.csv"), newline="", encoding="utf-8") as f:
    ROWS = [(r["substance"].lower(), float(r["N_same_air_equivalent"])) for r in csv.DictReader(f)]
ROWS.sort(key=lambda r: r[1])
assert ROWS[0] == ("carbon", 57) and dict(ROWS)["gold"] == 2400 and dict(ROWS)["aluminium"] == 151


@figure("s13-02-problem-other-metals", size=(WIDE, 2.3), aspect="auto", kind="graph",
        alt="Seven bars that lie, each with its number: carbon 57, aluminium 151, copper 570, silver 1060, tin 1290, gold 2400, platinum "
            "2900.")
def other_metals(c):
    c.view(-620, 3300, -0.6, 6.7)
    for k, (name, n) in enumerate(reversed(ROWS)):
        y = 6 - k
        c.polygon([(0, y - 0.32), (n, y - 0.32), (n, y + 0.32), (0, y + 0.32)], fill="#4C7391", color=None)
        c.text((0, y), name, pos="left", gap=4)
        c.text((n, y), f"{n:.0f}", pos="right", gap=4)
    c.segment((0, -0.5), (0, 6.5), color="ink", width=0.8)
