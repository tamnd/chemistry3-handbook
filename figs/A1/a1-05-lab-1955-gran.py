"""A1, Chapter 5, fig:abt-gran. The last eight points of the phthalate table of 1955 as a straight line."""

import csv
import math
from pathlib import Path

import numpy as np
from _a1_05 import ANALYTE, STRUT, TITRANT, dot, graph, page

from chb.figlib import FULL, figure

ROWS = [(float(r["x_mL"]), float(r["pH"])) for r in csv.DictReader(Path("data/A1/clark-lubs-1955/extract/buffers.csv").open()) if r["table"] == "3"]
LAST = [(x, x * 10 ** (5 - p)) for x, p in ROWS[-8:]]
M, B = np.polyfit(*zip(*LAST, strict=True), 1)
END = -B / M
assert f"{END:.1f}" == "50.2" and f"{M * 1e-5:.1e}" == "-8.5e-06" and f"{-math.log10(-M * 1e-5):.2f}" == "5.07", (END, M)


@figure("a1-05-lab-1955-gran", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Eight points from 28.8 to 43.7 mL on a straight line that falls. The line goes on as a dashed line and meets the axis at 50.2 mL.")
def gran(c):
    page(c, FULL, 2.7)
    f = graph(c, (25, 55), (0, 20), (1.2, 1.15, 13.0, 5.8), range(25, 56, 5), range(0, 21, 5), x=r"$x$, the volume of base in mL", y=r"$x \cdot 10^{-\mathrm{pH}}$, in $10^{-5}$ mL mol/L")
    c.segment(f(27, M * 27 + B), f(43.7, M * 43.7 + B), color=ANALYTE, width=1.6)
    c.segment(f(43.7, M * 43.7 + B), f(END, 0), color=ANALYTE, width=1.6, dash="dashed")
    for q in LAST:
        dot(c, f(*q), ANALYTE, 0.12)
    c.arrow(f(51.6, 4.6), f(50.35, 0.5), color=TITRANT, width=1.3)
    c.text(f(51.4, 5.4), STRUT + "50.2 mL", color=TITRANT)
