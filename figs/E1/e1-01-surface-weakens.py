"""E1, Chapter 1, fig:soa-surface-weakens. The pull of a water surface with sodium dodecyl sulfate, from a figure of mukerjee1971.

The points are in data/E1/sds-cmc. Two straight lines are drawn through them by least squares: one through the points below the
bend, against the logarithm of the amount, and one through those above it."""

import math

from _e1 import MINUS, TAIL, page
from _e1_01 import STRUT, rows

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

CLEAN = 72.0                                    # mN/m, water at 25 degrees Celsius, pubchem2026
DATA = [(float(r["c_mmol_per_L"]), float(r["gamma_mN_per_m"])) for r in rows("data/E1/sds-cmc/extract/surface-tension.csv")]
LAST = 25.0


def fit(points):
    """The line y = a + b ln x by least squares."""
    u, y = [math.log(p[0]) for p in points], [p[1] for p in points]
    mu, my = sum(u) / len(u), sum(y) / len(y)
    b = sum((s - mu) * (t - my) for s, t in zip(u, y, strict=True)) / sum((s - mu) ** 2 for s in u)
    return my - b * mu, b


LOW, HIGH = fit([p for p in DATA if p[0] < 8.2]), fit([p for p in DATA if 9 < p[0] < 31])
BEND = math.exp((LOW[0] - HIGH[0]) / (HIGH[1] - LOW[1]))
AT_BEND = HIGH[0] + HIGH[1] * math.log(BEND)
assert 8.0 < BEND < 8.6 and 39 < AT_BEND < 41        # the source gives 8.2 mmol/L at 25 degrees from many measurements


@figure("e1-01-surface-weakens", size=(FULL, 2.7), kind="graph",
        alt="The pull of the surface in millinewtons for a metre against the amount of surfactant from 0 to 25 thousandths of a mole in a litre. Clean "
            "water has 72. The measured points fall from 49 at 4.9 to 40 at about 8.3. There the line bends, and the points stay between 40 and 38.")
def surface_weakens(c):
    page(c, FULL, 2.7)
    f = pl.Frame(c, (0, LAST), (30, 76), box=(1.5, 1.25, 12.6, 6.1))
    c.text((7.0, 0.35), STRUT + "surfactant, in thousandths of a mole in a litre")
    f.axes("", "\\text{pull}", yunit="\\mathrm{mN/m}", xticks=[0, 5, 10, 15, 20, 25],
           yticks=[30, 40, 50, 60, 70])
    low = [(x, LOW[0] + LOW[1] * math.log(x)) for x in [3.2 + 0.1 * k for k in range(200)] if x < BEND]
    high = [(x, HIGH[0] + HIGH[1] * math.log(x)) for x in (BEND, 12, 16, 20, LAST)]
    c.path([f(*p) for p in [*low, *high[:1]]], color=MINUS, width=1.4)
    c.path([f(*p) for p in high], color=MINUS, width=1.4)
    c.path([f(0, CLEAN), f(1.2, 66.5), low[0] and f(*low[0])], color=MINUS, width=1.0, dash="dashed", smooth=True)
    for x, y in DATA:
        if x <= LAST:
            c.circle(f(x, y), 0.07, fill="white", color=MINUS, width=0.9)
    c.circle(f(0, CLEAN), 0.09, fill=MINUS, color=MINUS)
    c.text(f(0.8, CLEAN - 0.6), "clean water", pos="right")
    c.text(f(3.6, 57.5), "no points here", pos="right", color=TAIL)
    c.segment(f(BEND, 30), f(BEND, AT_BEND), color=TAIL, width=0.8, dash="dashed")
    c.text(f(BEND + 0.4, 45), "the bend", pos="right")
    c.text(f(16, 33.5), "more surfactant, and no change", color=TAIL)
