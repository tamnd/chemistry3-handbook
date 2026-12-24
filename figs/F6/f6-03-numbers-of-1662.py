"""F6, Chapter 3, fig:scp-numbers. The 25 rows of Boyle's table of 1662: space against pressure, and the product.
The numbers are those of data/P1/boyle-1662."""

import csv
from pathlib import Path

from _f6_03 import FULL, SOURCE, W, canvas, dot, figure, plane, say

FILE = Path(__file__).resolve().parents[2] / "data" / "P1" / "boyle-1662" / "extract" / "pressure-volume.csv"
with open(FILE, newline="", encoding="utf-8") as f:
    ROWS = [(float(r["V_spaces"]), float(r["p_inHg"])) for r in csv.DictReader(f)]
PRODUCT = [v * p for v, p in ROWS]
mean = sum(PRODUCT) / len(PRODUCT)
assert len(ROWS) == 25 and round(min(PRODUCT)) == 1396 and round(max(PRODUCT)) == 1415 and abs(mean - 1408) < 0.5
assert max(PRODUCT) / min(PRODUCT) < 1.02 and 3.9 < ROWS[-1][1] / ROWS[0][1] < 4.1


@figure("f6-03-numbers-of-1662", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two graphs of the 25 rows of the table of 1662. Left: when the pressure grows from 29 to 118 inches of mercury, the space of the air falls from 48 to 12, on a curve. "
            "Right: the product of space and pressure lies in all rows between 1396 and 1415, on a flat line.")
def two(c):
    canvas(c, FULL, 2.6)
    left = plane(c, (0.95, 1.15, 6.2, 5.6), (0, 125), (0, 50), (0, 50, 100), (0, 10, 20, 30, 40, 50), "pressure (inches of mercury)", "space (marks)")
    right = plane(c, (8.05, 1.15, W - 0.2, 5.6), (0, 125), (0, 1600), (0, 50, 100), (0, 400, 800, 1200, 1600), "pressure (inches of mercury)", "space times pressure")
    c.segment(right(0, mean), right(125, mean), color="#93A3C8", width=1.0)
    for v, p in ROWS:
        dot(c, *left(p, v), r=0.075)
        dot(c, *right(p, v * p), r=0.075)
    say(c, right(62, 0)[0], right(0, 1130)[1], "all 25 rows: 1396 to 1415", color=SOURCE)
