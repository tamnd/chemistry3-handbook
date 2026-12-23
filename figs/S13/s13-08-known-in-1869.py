"""S13, Chapter 8, fig:men-known-in-1869. How many elements were known, from data/S13/mendeleev-1871/extract/known.csv."""

import csv
from pathlib import Path

from _s13 import page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

with open(Path(__file__).resolve().parents[2] / "data/S13/mendeleev-1871/extract/known.csv", encoding="utf-8", newline="") as _f:
    ROWS = [(int(r["year"]), int(r["count"]), r["about"] == "yes") for r in csv.DictReader(_f)]
assert [(y, n) for y, n, _ in ROWS] == [(1789, 23), (1869, 63), (1897, 70), (2026, 118)]


@figure("s13-08-known-in-1869", size=(FULL, 2.6), kind="graph",
        alt="A graph of the number of known elements against the year. It has four points: 23 in 1789, 63 in 1869, about 70 in 1897 and "
            "118 in 2026. The point of 1869 has a ring.")
def known(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (1780, 2040), (0, 130), box=(1.1, 1.2, 12.9, 5.9))
    f.axes("", r"\text{Known elements}", "", "", xticks=range(1800, 2001, 50), yticks=range(0, 121, 20), grid=True)
    f.curve(([r[0] for r in ROWS], [r[1] for r in ROWS]), width=1.0, dash="dashed")
    for (y, n, about), pos in zip(ROWS, ("below right", "above left", "below right", "above left"), strict=True):
        c.point(f(y, n), r=2.2, color="accent")
        c.label(f(y, n), rf"\text{{{'about ' if about else ''}{n} in {y}}}", pos=pos, size="footnotesize", gap=5)
    c.circle(f(1869, 63), 0.19, color="#BE123C", width=1.2)
    c.text((7.0, 0.35), "Year")
