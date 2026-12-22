"""P1, Chapter 1, fig:ato-lab-fifty-looks. How often each number of grains was seen in fifty looks at two levels.

The numbers are in data/P1/perrin-1909/extract/fifty-looks.csv.
"""

import csv
import math
from pathlib import Path

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure, tint

DATA = Path(__file__).resolve().parents[2] / "data" / "P1" / "perrin-1909" / "extract" / "fifty-looks.csv"
with DATA.open(encoding="utf-8") as fh:
    LOOKS = list(csv.DictReader(fh))
SEEN = {k: [int(r[k]) for r in LOOKS] for k in ("lower", "upper")}
TALLY = {k: [v.count(n) for n in range(7)] for k, v in SEEN.items()}
MEAN = {k: sum(v) / 50 for k, v in SEEN.items()}
assert TALLY["lower"] == [6, 11, 12, 14, 6, 1, 0] and TALLY["upper"] == [22, 16, 7, 4, 1, 0, 0]
assert MEAN == {"lower": 2.12, "upper": 0.92}


@figure("p1-01-lab-fifty-looks", size=(FULL, 2.6), kind="graph",
        alt="Two bar charts. At the lower level the numbers 0 to 5 were seen 6, 11, 12, 14, 6 and 1 times. At the upper level "
            "the numbers 0 to 4 were seen 22, 16, 7, 4 and 1 times. Dots of the law of chance lie near the tops of the bars.")
def lab_fifty_looks(c):
    h = 0.17
    for x0, k in ((0, "lower"), (9.4, "upper")):
        c.segment((x0 - 0.7, 0), (x0 + 6.7, 0), width=0.9)
        for n, t in enumerate(TALLY[k]):
            if t:
                c.path([(x0 + n - 0.38, 0), (x0 + n + 0.38, 0), (x0 + n + 0.38, t * h), (x0 + n - 0.38, t * h)], closed=True,
                       fill=tint(GRAIN, 0.55), color=GRAIN, width=0.7)
            law = 50 * math.exp(-MEAN[k]) * MEAN[k] ** n / math.factorial(n)
            c.circle((x0 + n, law * h), 0.1, fill=MARK, color=MARK)
            c.text((x0 + n, -0.4), str(n))
        c.text((x0 + 3, -1.0), "grains in the window")
        c.text((x0 + 6.6, 3.6), f"{k} level", pos="left")
        c.text((x0 + 6.6, 3.1), f"mean {MEAN[k]:.2f}", pos="left", color="muted")
    for t in (0, 5, 10, 15, 20):
        c.segment((-0.7, t * h), (-0.85, t * h), width=0.8)
        c.text((-0.95, t * h), str(t), pos="left")
    c.segment((-0.7, 0), (-0.7, 22.5 * h), width=0.9)
    c.text((-0.8, 23.9 * h), "looks", pos="right")
