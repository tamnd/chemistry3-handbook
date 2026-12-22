"""F2, Chapter 9, fig:tlc-two-that-climb-alike. Leucine and proline on paper in three liquids, from the values of 1944."""

import csv
import os

from _f2_09 import VIOLET, YELLOW, page, spot, strip

from chb.figlib import WIDE, figure

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F2", "paper-1944", "extract", "rf.csv")
with open(FILE, encoding="utf-8") as f:
    ROWS = {r["amino_acid"]: r for r in csv.DictReader(f)}
COLUMNS = ("phenol_coal_gas", "collidine", "butanol_cupron")
VALUES = [(float(ROWS["Leucine"][k]), float(ROWS["Proline"][k])) for k in COLUMNS]
assert VALUES == [(0.84, 0.87), (0.58, 0.35), (0.38, 0.12)]


@figure("f2-09-two-that-climb-alike", size=(WIDE, 2.75), kind="apparatus",
        alt="Three strips with a mixture of leucine and proline. In phenol the two spots lie on each other near the front, at 0.84 and 0.87. In collidine they stand at 0.58 and 0.35, and in butanol at 0.38 and 0.12.")
def two_that_climb_alike(c):
    page(c, WIDE, 2.75)
    k, front = 0.074, 60
    for i, (name, (leu, pro)) in enumerate(zip(("phenol", "collidine", "butanol"), VALUES, strict=True)):
        at = (0.9 + 3.6 * i, 0.95)
        p = strip(c, at, k, w=22, h=78, start=10, front=front)
        for share, colour in ((pro, YELLOW), (leu, VIOLET)):
            spot(c, p(11, share * front), colour, k * 3.4, k * 2.9)
        close = abs(leu - pro) < 0.05
        for share, mark, up in ((pro, "P", 1), (leu, "L", -1)):
            y = p(0, share * front)[1] + (0.2 * up if close else 0)
            c.segment(p(15, share * front), (p(22, 0)[0] + 0.1, y), color="muted", width=0.6)
            c.text((p(22, 0)[0] + 0.13, y), f"{mark} {share:.2f}", pos="right", gap=0, size="footnotesize")
        c.text((at[0] + 11 * k, 0.5), name, gap=0)
