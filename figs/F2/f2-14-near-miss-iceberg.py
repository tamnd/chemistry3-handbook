"""F2, Chapter 14, fig:emg-iceberg. The 261 incidents of data/F2/csb-lab-incidents as squares above the water, and what no list has below it."""

import csv
import pathlib

from _f2_14 import BAD, GOOD, STEEL, WATER, tint, words

from chb.figlib import FULL, figure

HERE = pathlib.Path(__file__).resolve().parents[2]
ROWS = list(csv.DictReader((HERE / "data/F2/csb-lab-incidents/extract/incidents.csv").open(encoding="utf-8")))
FREE = sum(int(r["dead"]) + int(r["injured"]) == 0 for r in ROWS)
WIDE = list(range(37, 20, -2))                     # squares in each row, from the water up
assert sum(WIDE) == len(ROWS) == 261 and FREE == 76


@figure("f2-14-near-miss-iceberg", size=(FULL, 2.4), kind="graph",
        alt="An iceberg. Above the water 261 small squares in nine rows: 185 are brown, incidents with somebody hurt or dead, and 76 are green, incidents with nobody hurt. Below the water is a much larger pale body with question marks and no number: the near misses that nobody has written down.")
def iceberg(c):
    c.view(0, 13.4, 0, 6.07)
    sea, d, mid = 3.05, 0.27, 6.7
    c.polygon([(0.1, 0.05), (13.3, 0.05), (13.3, sea), (0.1, sea)], fill=tint(WATER, 0.86), color=None)
    c.path([(1.75, sea), (0.95, 2.3), (1.5, 1.2), (3.3, 0.45), (6.2, 0.2), (9.5, 0.4), (11.6, 1.05), (12.4, 2.2), (11.7, sea)], closed=True, fill=tint(STEEL, 0.9), color=tint(STEEL, 0.4), width=0.9)
    k = 0
    for j, n in enumerate(WIDE):
        for i in range(n):
            x, y = mid + (i - n / 2) * d, sea + 0.07 + j * d
            c.polygon([(x + 0.02, y), (x + d - 0.03, y), (x + d - 0.03, y + d - 0.05), (x + 0.02, y + d - 0.05)], fill=GOOD if k < FREE else tint(BAD, 0.3), color=None)
            k += 1
    c.segment((0.1, sea), (13.3, sea), color=WATER, width=1.6)
    words(c, 0.15, 5.65, r"\textbf{261 incidents of the list}", pos="right")
    words(c, 10.35, 5.2, ["185: somebody hurt", "or dead"], pos="right", color=BAD)
    words(c, 11.85, 3.95, ["76: nobody", "hurt"], pos="right", color=GOOD)
    words(c, mid, 2.45, r"\textbf{near misses that nobody has written down}")
    words(c, mid, 1.85, ["the bottle that was caught, the pan that began to smoke,", "the foot on the wet stairs"], color="mutedtext")
    for x, y in ((2.2, 1.95), (3.6, 1.0), (5.4, 0.72), (6.7, 0.85), (8.1, 0.72), (9.8, 1.0), (11.2, 1.95)):
        c.text((x, y), r"\textbf{?}", gap=0, color=STEEL)
