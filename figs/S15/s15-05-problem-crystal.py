"""S15, Chapter 5, fig:pct-problem-crystal. The mass that is left of 100 g of Epsom salt while it becomes warmer, from data/F4/epsomite-2007."""

import csv
from pathlib import Path

from _s15 import MARK, page
from _s15_05 import axes

from chb.figlib import FULL, figure

FILE = Path(__file__).resolve().parents[2] / "data/F4/epsomite-2007/extract/curve.csv"
with FILE.open(encoding="utf-8") as h:
    CURVE = [(float(r["temperature_c"]), float(r["mass_left_percent"])) for r in csv.DictReader(h)]
assert dict(CURVE)[220] == 56.6 and CURVE[-1] == (360, 49.2)


@figure("s15-05-problem-crystal", size=(FULL, 2.9), kind="graph",
        alt="Mass left of 100 g of crystals against the temperature from 40 to 360 degrees Celsius. The points fall slowly to 100 degrees, fast between 120 and 180 degrees, reach 56.6 g at 220 degrees, and fall slowly to 49.2 g at 360 degrees.")
def f(c):
    page(c, FULL, 2.9)
    X, Y = lambda v: 1.5 + 0.029 * v, lambda m: 1.25 + 0.0525 * m
    axes(c, X, Y, list(range(0, 361, 40)), list(range(0, 101, 20)), r"temperature, $^\circ$C", "mass left, g")
    c.path([(X(a), Y(b)) for a, b in CURVE], color=MARK, width=1.1)
    for a, b in CURVE:
        c.circle((X(a), Y(b)), 0.075, fill=MARK, width=0.4)
    c.path([(X(220), Y(56.6) + 0.1), (X(228), Y(56.6) + 0.75)], width=0.5, color="muted")
    c.text((X(228), Y(56.6) + 0.75), "56.6 g at 220", pos="above right", gap=1, halo=True)
    c.text((X(360), Y(49.2) - 0.15), "49.2 g", pos="below", gap=1, halo=True)
