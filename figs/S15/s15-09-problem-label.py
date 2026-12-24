"""S15, Chapter 9, fig:mlr-problem-label. An invented label with one number under a blot."""

import math

from _s15 import WATER, page, table
from _s15_09 import LABEL, molar

from chb.figlib import FULL, figure, tint

SIGN = {k: (s, n, molar(a), q) for k, s, n, _, a, q in LABEL}
LINES = [("HCO3", None), ("Ca", 100), ("SO4", 96), ("Cl", 35), ("Mg", 24), ("Na", 23)]
CHARGE = {k: mg / SIGN[k][2] * SIGN[k][3] for k, mg in LINES if mg}
assert f"{sum(CHARGE.values()):.2f}" == "4.98"
assert round(sum(CHARGE.values()) * SIGN["HCO3"][2]) == 304


def blot(c, x, y):
    """A drop of water that has made the ink run."""
    pts = [(x + (0.72 + 0.12 * math.sin(3 * a) + 0.05 * math.cos(5 * a)) * math.cos(a), y + (0.3 + 0.05 * math.sin(4 * a)) * math.sin(a)) for a in [k * math.pi / 24 for k in range(48)]]
    c.path(pts, closed=True, color=WATER, width=0.7, fill=tint(WATER, 0.62))
    c.path([(x - 0.35, y), (x - 0.15, y + 0.07), (x + 0.1, y - 0.06), (x + 0.32, y + 0.04)], color="muted", width=1.0)


@figure("s15-09-problem-label", size=(FULL, 2.15), kind="drawing",
        alt="A label with six lines, in milligrams for each litre. The number for hydrogencarbonate is under a blot. " + " ".join(f"{SIGN[k][1]} {mg}." for k, mg in LINES if mg))
def f(c):
    page(c, FULL, 2.15)
    rows = [(f"${SIGN[k][0]}$", SIGN[k][1], str(mg) if mg else blot) for k, mg in LINES]
    table(c, 1.7, 5.2, [2.6, 4.4, 2.9], rows, heads=["ion", "name", "milligrams"], high=0.72, head=0.6)
