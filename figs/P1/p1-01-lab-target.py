"""P1, Chapter 1, fig:ato-lab-target. 500 simulated steps of a grain from one point, and Perrin's count in the rings.

The numbers are in data/P1/perrin-1909/extract/rings.csv.
"""

import csv
import math
import random
from pathlib import Path

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure, tint

DATA = Path(__file__).resolve().parents[2] / "data" / "P1" / "perrin-1909" / "extract" / "rings.csv"
with DATA.open(encoding="utf-8") as fh:
    RINGS = list(csv.DictReader(fh))
FOUND, LAW = [int(r["found"]) for r in RINGS], [int(r["calculated"]) for r in RINGS]
assert FOUND == [34, 78, 106, 103, 75, 49, 30, 17, 9]
RND = random.Random(1913)
DOTS = [(RND.gauss(0, 7.84 / math.sqrt(2)), RND.gauss(0, 7.84 / math.sqrt(2))) for _ in range(500)]
MEANSQ = sum(x * x + y * y for x, y in DOTS) / 500
assert abs(MEANSQ / 7.84 ** 2 - 1) < 0.1


@figure("p1-01-lab-target", size=(FULL, 2.75), kind="graph",
        alt="Left, a target of eight rings with 500 dots, dense near the middle and thin outside. Right, bars for the number of "
            "steps in each ring: 34, 78, 106, 103, 75, 49, 30, 17, and 9 outside. Dots of the law of chance lie at the tops.")
def lab_target(c):
    u = 0.19
    for k in range(1, 9):
        c.circle((0, 0), k * 1.96 * u, color="muted", width=0.5)
    for x, y in DOTS:
        if math.hypot(x, y) < 17.5:
            c.circle((x * u, y * u), 0.035, fill=GRAIN, color=GRAIN, width=0.2)
    x0, h, y0 = 5.4, 0.045, -2.3
    c.segment((x0 - 0.6, y0), (x0 + 8.6, y0), width=0.9)
    for k, (a, b) in enumerate(zip(FOUND, LAW, strict=True)):
        c.path([(x0 + k - 0.38, y0), (x0 + k + 0.38, y0), (x0 + k + 0.38, y0 + a * h), (x0 + k - 0.38, y0 + a * h)],
               closed=True, fill=tint(GRAIN, 0.55), color=GRAIN, width=0.7)
        c.circle((x0 + k, y0 + b * h), 0.09, fill=MARK, color=MARK)
        c.text((x0 + k, y0 + max(a, b) * h + 0.35), str(a))
        c.text((x0 + k, y0 - 0.4), str(k + 1) if k < 8 else "out")
    c.text((x0 + 4, y0 - 0.95), "ring, from the middle outwards")
    c.text((x0 + 8.6, 2.6), "steps in each ring", pos="left")
