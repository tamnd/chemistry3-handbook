"""S15, Chapter 12, fig:sig-data-lab-ten-silver. Ten ratios of silver chloride to silver, and an empty line for ten masses of chlorine."""

import csv
from pathlib import Path

from _s15 import STRUT, page
from _s15_12 import SEEN, line

from chb.figlib import FULL, figure

ROOT = Path(__file__).resolve().parents[2]
with open(ROOT / "data" / "A1" / "richards-1905" / "extract" / "ratios.csv", encoding="utf-8") as table_file:
    RATIOS = sorted(round(100 * float(r["chloride_g"]) / float(r["silver_g"]), 3) for r in csv.DictReader(table_file))
assert len(RATIOS) == 10 and (RATIOS[0], RATIOS[-1]) == (132.862, 132.870)


@figure("s15-12-data-lab-ten-silver", size=(FULL, 1.75), kind="graph",
        alt=("A line with marks from 132.860 to 132.870 and ten dots between 132.862 and 132.870, three of them at 132.866 and two each at "
             "132.868 and 132.870. Under it an empty line with marks from 35.445 to 35.460 for the masses in u."))
def draw(c):
    page(c, FULL, 1.75)
    x = line(c, 1.0, 12.0, 2.7, 132.858, 132.874, (132.860, 132.865, 132.870), digits=3, unit="")
    for k, r in enumerate(RATIOS):
        c.circle((x(r), 2.95 + 0.27 * RATIOS[:k].count(r)), 0.1, color=SEEN, fill=SEEN, width=0.4)
    c.text((0.3, 4.1), STRUT + "silver chloride from 100 parts of silver", pos="right")
    line(c, 1.0, 12.0, 0.75, 35.444, 35.461, (35.445, 35.450, 35.455, 35.460), digits=3, unit="u")
    c.text((0.3, 1.6), STRUT + "your ten masses of a chlorine atom", pos="right")
