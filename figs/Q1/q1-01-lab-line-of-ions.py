"""Q1, Chapter 1, fig:col-lab-line. The measured energies divided by the square of the charge, the fit, and sulfur kept apart."""

import csv
from pathlib import Path

from _q1 import MINUS, page
from _q1_01 import graph

from chb.figlib import WIDE, figure

FILE = Path(__file__).resolve().parents[2] / "data/Q1/one-electron-ions/extract/lines.csv"
ROWS = [(int(r["Z"]) ** 2, 1239.84198 / float(r["wave_nm"]) / int(r["Z"]) ** 2, r["use"]) for r in csv.DictReader(FILE.open(encoding="utf-8"))]
FIT = [(x, y) for x, y, use in ROWS if use == "fit"]
MX, MY = (sum(p[k] for p in FIT) / len(FIT) for k in (0, 1))
SLOPE = sum((x - MX) * (y - MY) for x, y in FIT) / sum((x - MX) ** 2 for x, _ in FIT)
START = MY - SLOPE * MX
assert round(START, 4) == 10.2013 and round(SLOPE * 1e4, 3) == 1.682 and len(FIT) == 8


@figure("q1-01-lab-line-of-ions", size=(WIDE, 2.9), kind="graph", aspect="auto",
        alt="A graph of the energy divided by the square of the charge, from 10.19 to 10.27 electronvolts, against the square of the "
            "charge from 0 to 350. Eight filled points lie near a rising line. An open point for sulfur at 256 lies on it.")
def ions(c):
    page(c, WIDE, 2.9)
    f = graph(c, (0, 350), (10.19, 10.27), (1.6, 1.25, 10.3, 6.4), (0, 50, 100, 150, 200, 250, 300, 350), (10.19, 10.21, 10.23, 10.25, 10.27), "$Z^2$", "$E/Z^2$ in eV")
    c.segment(f(0, START), f(350, START + 350 * SLOPE), color=MINUS, width=1.4)
    c.points([f(x, y) for x, y in FIT], color="ink", r=2.6)
    for x, y, use in ROWS:
        if use == "test":
            c.circle(f(x, y), 0.11, color="ink", width=1.1, fill="white")
            c.text(f(x, y), "sulfur, not used", pos="below right", gap=5, size="footnotesize")
    for x, name in ((1, "H"), (121, "Na"), (324, "Ar")):
        y = next(q for p, q, _ in ROWS if p == x)
        c.text(f(x, y), name, pos="above left" if x > 1 else "below right", gap=4, size="footnotesize")
