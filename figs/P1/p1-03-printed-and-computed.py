"""P1, Chapter 3, fig:lim-printed-and-computed. The computed yield over the printed yield, for the products of the patents
of 1976 that have both. The numbers are in data/P1/ord-yields."""

import csv
import math
from pathlib import Path

from _p1_03 import CO2, MARK

from chb.figlib import figure
from chb.figlib import physics as ph

ROWS = list(csv.DictReader(Path("data/P1/ord-yields/extract/yields.csv").read_text(encoding="utf-8").splitlines()))
PAIRS = [(float(r["printed"]), float(r["computed"])) for r in ROWS if r["printed"] and r["computed"]]
assert len(PAIRS) == 569 and sum(abs(p - q) <= 5 for p, q in PAIRS) == 466
assert [sum(abs(q / p / k - 1) < 0.03 for p, q in PAIRS) for k in (1, 2, 10)] == [411, 19, 4]
assert (85.0, 7323.4) in PAIRS and (100.0, 199.4) in PAIRS                  # the two cases of the lab


@figure("p1-03-printed-and-computed", size=(4.6, 2.6), kind="graph", aspect="auto",
        alt="A graph with one dot for each of 569 products. To the right is the printed yield, from 0 to 100 percent. Upward, "
            "in steps of ten times, is the computed yield divided by the printed one, from 0.1 to 1000. Most dots lie on the "
            "line at 1. A few lie in a row on the line at 2, and single dots are far above, one at 850. Two dots are larger: "
            "case 1 at 86, and case 2 at 2.")
def printed_and_computed(c):
    f = ph.Frame(c, (0, 105), (-1.1, 3.1))
    f.axes("\\text{printed yield}", "\\text{computed over printed}", "\\%", "", [0, 20, 40, 60, 80, 100], [-1, 0, 1, 2, 3],
           None, ["0.1", "1", "10", "100", "1000"])
    c.segment((0, math.log10(2)), (105, math.log10(2)), color=CO2, width=0.7, dash="dashed")
    c.text((106, math.log10(2)), "2", color=CO2, pos="right", gap=1)
    seen = sorted({(round(p, 1), round(math.log10(q / p), 2)) for p, q in PAIRS})
    c.points(seen, color=MARK, r=1.1)
    for (p, q), name in (((85.0, 7323.4), "case 1"), ((100.0, 199.4), "case 2")):
        at = (p, math.log10(q / p))
        c.point(at, color=CO2, r=2.6)
        c.text(at, name, color=CO2, pos="above", gap=4)
