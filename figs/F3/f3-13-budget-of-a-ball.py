"""F3, Chapter 13, fig:con-budget-of-a-ball. The six lines of the budget of the first ball and their shares of the square."""

import math

from _f3_13 import DOUBT, OTHER, READ, rows, tint

from chb.figlib import FULL, figure

LINES = {r["part"]: float(r["Si28kg01a_PTB_ppb"]) for r in rows("data/F3/bartl-2017/extract/budget.csv")}
TOTAL = LINES.pop("total")
SQUARES = sum(v * v for v in LINES.values())
assert abs(math.sqrt(SQUARES) - TOTAL) < 0.15 and TOTAL == 14.1          # the paper rounds its lines
SHARE = {k: 100 * v * v / SQUARES for k, v in LINES.items()}
assert [round(SHARE[k]) for k in ("surface", "sphere volume", "sphere mass", "lattice parameter", "point defects", "molar mass")] == [30, 25, 19, 14, 11, 1]
NAMES = {"surface": "skin", "sphere volume": "volume of the ball", "sphere mass": "mass of the ball", "lattice parameter": "edge of the cell",
         "point defects": "faults in the crystal", "molar mass": "molar mass"}


@figure("f3-13-budget-of-a-ball", size=(FULL, 2.2), kind="graph",
        alt="Six bars with the share of each line in the square of the uncertainty: skin 30 percent, volume 25, mass 19, edge of the cell 14, "
            "faults in the crystal 11, molar mass 1. The uncertainties are 7.6, 7.0, 6.1, 5.2, 4.7 and 1.5 parts in a thousand million.")
def budget_of_a_ball(c):
    x0, u = 6.3, 0.2
    c.text((0, 4.75), "line of the budget", pos="right", gap=0)
    c.text((5.1, 4.75), "uncertainty", pos="center")
    c.text((x0, 4.75), "share of the square", pos="right", gap=0)
    for i, k in enumerate(sorted(LINES, key=lambda n: -LINES[n])):
        y = 4.05 - 0.7 * i
        colour = OTHER if k == "surface" else DOUBT if k == "point defects" else READ
        c.text((0, y), NAMES[k], pos="right", gap=0)
        c.text((5.1, y), f"{LINES[k]:.1f}", pos="center")
        c.polygon([(x0, y - 0.21), (x0 + u * SHARE[k], y - 0.21), (x0 + u * SHARE[k], y + 0.21), (x0, y + 0.21)], fill=tint(colour, 0.35), color=colour, width=0.8)
        c.text((x0 + u * SHARE[k] + 0.15, y), f"{SHARE[k]:.0f} percent", pos="right", gap=0)
    c.segment((x0, 0.2), (x0, 4.4), width=0.8)
    c.text((0, -0.2), "Uncertainties in parts in a thousand million. Together: 14.1.", pos="right", gap=0)
