"""F3, Chapter 6, fig:prp-lab-budget. The budget of the thickness of one sheet."""

from math import sqrt

from _f3_06 import MEAN, READ, SPREAD, block
from _f3_06_lab import TOTAL, U

from chb.figlib import FULL, figure

NAMES = {"scale": "factor of the scale", "density": "density of the foil", "cuts": "ends of both sides", "ruler": "the ruler itself", "steps": "steps of the display"}
assert [f"{u:.2f}" for u in U.values()] == ["1.15", "0.29", "0.27", "0.19", "0.11"] and f"{TOTAL:.2f}" == "1.24"
assert f"{sqrt(TOTAL ** 2 - U['scale'] ** 2):.2f} {sqrt(U['cuts'] ** 2 + U['steps'] ** 2):.2f}" == "0.45 0.29"


@figure("f3-06-lab-budget", size=(FULL * 0.85, 2.3), kind="graph",
        alt="Horizontal bars in percent: factor of the scale 1.15, density of the foil 0.29, ends of both sides 0.27, the ruler itself 0.19, steps of the display "
            "0.11, and together 1.24.")
def lab_budget(c):
    rows = [(NAMES[k], U[k], MEAN if k == "scale" else READ) for k in NAMES] + [("together", TOTAL, SPREAD)]
    for i, (name, v, colour) in enumerate(rows):
        y = -0.72 * i - (0.2 if i == 5 else 0)
        c.text((-0.2, y), name, pos="left", gap=0)
        block(c, 0, y - 0.24, 6.5 * v, 0.48, colour)
        c.text((6.5 * v + 0.15, y), rf"{v:.2f}\%", pos="right", gap=0, color=colour)
    c.segment((0, 0.4), (0, -4.15), width=0.9)
