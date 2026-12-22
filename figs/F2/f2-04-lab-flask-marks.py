"""F2, Chapter 4, fig:wei-lab-flasks. The limits of error of volumetric flasks, in millilitres and in percent.

Numbers: data/F2/flask-tolerances/extract/flasks.csv, column "contain_ml" (NBS Circular 602, Table 9).
"""

import csv
import math
import os

from _f2_04 import PUSH, WATER

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
with open(os.path.join(ROOT, "data", "F2", "flask-tolerances", "extract", "flasks.csv"), newline="", encoding="utf-8") as f:
    FLASKS = {float(r["capacity_ml"]): float(r["contain_ml"]) for r in csv.DictReader(f)}
assert len(FLASKS) == 12 and FLASKS[100] == 0.08


@figure("f2-04-lab-flask-marks", size=(FULL, 2.7), panels=2, aspect="auto", kind="graph",
        alt="Two graphs with logarithmic axes for flasks from 1 to 2000 millilitres. Left: the limit of error climbs from 0.01 to 0.5 millilitres. Right: "
            "the same limit in percent falls from 1 to 0.025.")
def flask_marks(cs):
    log = math.log10
    xt = [1, 10, 100, 1000]
    for c, k, colour, ticks, y0, y1, words in ((cs[0], 0, PUSH, [0.01, 0.1, 1], -2.15, 0, "limit in mL"),
                                               (cs[1], 1, WATER, [0.01, 0.1, 1], -2, 0.15, "limit in percent")):
        f = ph.Frame(c, (-0.1, 3.4), (y0, y1))
        f.axes("", "", xticks=[log(t) for t in xt], xticklabels=[str(t) for t in xt], yticks=[log(t) for t in ticks],
               yticklabels=[str(t) for t in ticks], over=(0.05, 0.1))
        pts = [(log(v), log(100 * e / v if k else e)) for v, e in FLASKS.items()]
        c.path([f(*p) for p in pts], color=colour, width=1.0)
        for p in pts:
            f.point(*p, color=colour, r=2.6)
        c.caption = words
        c.text(f(3.4, y0), "mL", pos="below", gap=6)
