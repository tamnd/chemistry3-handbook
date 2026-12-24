"""Q1, Chapter 1, fig:col-evidence. Table II of Davisson and Germer: the wavelength from the angle against that from the voltage."""

import csv
import math
from pathlib import Path

from _q1 import page
from _q1_01 import graph

from chb.figlib import WIDE, figure

HERE = Path(__file__).resolve().parents[2]
ROWS = list(csv.DictReader((HERE / "data/P1/davisson-germer-1927/extract/surface-beams.csv").open(encoding="utf-8")))
D = {"100": 215.0, "111": 215.0, "110": 248.0 / 2}        # pm, the distance of the rows (pages 723 and 724 of the paper)
POINTS = [(1226.43 / math.sqrt(float(r["volts"])), D[r["azimuth"]] * math.sin(math.radians(float(r["angle_deg"])))) for r in ROWS]
OFF = sorted(abs(y / x - 1) for x, y in POINTS)
assert len(POINTS) == 16 and OFF[14] < 0.03 < OFF[15] < 0.07, OFF


@figure("q1-01-diffraction-as-evidence", size=(WIDE, 2.7), kind="graph", aspect="auto",
        alt="A graph with the wavelength from the voltage on the horizontal axis and the wavelength from the angle on the vertical "
            "one, both from 100 to 230 picometres. Sixteen points in two groups, near 120 and near 200 picometres, lie close to the "
            "line on which both are equal. One point lies a little below it.")
def evidence(c):
    page(c, WIDE, 2.7)
    f = graph(c, (100, 230), (100, 230), (1.1, 1.25, 10.0, 5.85), (100, 140, 180, 220), (100, 140, 180, 220),
              "wavelength from the voltage, in pm", "wavelength from the angle, in pm")
    c.segment(f(100, 100), f(230, 230), color="#6B7280", width=1.1)
    c.text(f(150, 158), "both equal", pos="above left", gap=2, size="footnotesize", color="#6B7280")
    c.points([f(x, y) for x, y in POINTS], color="ink", r=2.3)
