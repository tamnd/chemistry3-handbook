"""P10, Chapter 7, section 7. Libby's samples of known age against the curve of decay."""

import csv
import math
import pathlib

from _p10_07 import CURVE, INK, curve, dot, page, plot, says, words

from chb.figlib import FULL, figure

H = 3.5
FILE = pathlib.Path(__file__).resolve().parents[2] / "data" / "P10" / "curve-of-knowns" / "extract" / "knowns.csv"
with open(FILE, encoding="utf-8", newline="") as _f:
    ROWS = [(r["sample"], r["laboratory"], float(r["known_age"]), float(r["share"]), float(r["arrow"])) for r in csv.DictReader(_f)]
assert len(ROWS) == 14


@figure("p10-07-known-ages-of-1949", size=(FULL, H), kind="graph",
        alt="The share of radiocarbon against the known age for fourteen measurements, from tree rings of 860 years with 0.89 to planks of royal tombs of 4,980 years with 0.55 to 0.58. The points follow the falling curve for a half-life of 5,568 years, some above it and some below it.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.15, 12.9, 7.8), (0, 5500), (0.45, 1.0), (0, 1000, 2000, 3000, 4000, 5000), (0.5, 0.6, 0.7, 0.8, 0.9, 1.0), "known age, years", "share $F$", grid=True, tick=lambda v: f"{v:,}")
    curve(c, at, lambda t: 2 ** (-t / 5568), 0, 5500, colour=CURVE, width=1.6)
    for _, _, t, f, u in ROWS:
        c.segment(at(t, f - u), at(t, f + u), color=INK, width=1.1)
        dot(c, *at(t, f), INK, 0.08)
    for t, f, what, pos in ((950, 0.90, "tree ring", "right"), (2100, 0.80, "linen of a scroll", "right"), (1850, 0.765, "bread from Pompeii", "left"), (4830, 0.64, "planks of tombs", "center")):
        words(c, *at(t, f), what, pos=pos)
    words(c, *at(3850, 0.77), ["the law of decay,", "half-life 5,568 years"], colour=CURVE)
    says(c, 13.35, 0.2, "measured, read by us")


assert math.isclose(2 ** (-5568 / 5568), 0.5)
