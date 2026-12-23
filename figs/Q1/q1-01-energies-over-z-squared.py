"""Q1, Chapter 1, fig:col-over-z. The step from level 1 to level 2 divided by the square of the charge: law, measurement, theory."""

import csv
from pathlib import Path

from _q1 import GREY, PLUS, page
from _q1_01 import RY, graph

from chb.figlib import WIDE, figure

HERE = Path(__file__).resolve().parents[2] / "data/Q1/one-electron-ions/extract"
THEORY = [(int(r["Z"]), float(r["step_eV"])) for r in csv.DictReader((HERE / "theory.csv").open(encoding="utf-8"))]
LINES = [(int(r["Z"]), 1239.84198 / float(r["wave_nm"])) for r in csv.DictReader((HERE / "lines.csv").open(encoding="utf-8")) if r["use"] != "test"]
FLAT = 0.75 * RY
assert round(FLAT, 3) == 10.204 and len(LINES) == 8 and round(100 * (LINES[-1][1] / 324 / FLAT - 1), 1) == 0.5


@figure("q1-01-energies-over-z-squared", size=(WIDE, 2.9), kind="graph", aspect="auto",
        alt="A graph of the step divided by the square of the charge, from 10.19 to 10.28 electronvolts, against the charge from 0 to "
            "20. A flat line lies at 10.204. A curve starts just below it and rises to 10.27 at the charge 20. Eight points lie on "
            "the curve or a little below it.")
def over_z(c):
    page(c, WIDE, 2.9)
    f = graph(c, (0, 21), (10.18, 10.28), (1.6, 1.25, 10.3, 6.4), (0, 5, 10, 15, 20), (10.18, 10.20, 10.22, 10.24, 10.26, 10.28), "charge of the nucleus $Z$", "step divided by $Z^2$, in eV")
    c.segment(f(0, FLAT), f(21, FLAT), color=GREY, width=1.3)
    c.text(f(14, FLAT), "the law, 10.204", pos="below right", gap=4, color=GREY)
    c.path([f(z, e / z ** 2) for z, e in THEORY if z <= 20], color=PLUS, width=1.6, smooth=True)
    c.points([f(z, e / z ** 2) for z, e in LINES], color="ink", r=2.6)
    c.text(f(18, LINES[-1][1] / 324), "Ar", pos="above left", gap=3)
    c.text(f(1, LINES[0][1]), "H", pos="below right", gap=3)
