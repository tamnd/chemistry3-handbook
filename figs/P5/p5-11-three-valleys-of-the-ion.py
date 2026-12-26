"""P5, Chapter 11, fig:pes-valleys. The valley of nitrogen and the three valleys of its ion."""

import numpy as np
from _p5 import LOST, STRUT, page, says
from _p5_11 import PRICES, STATES, level, valley

from chb.figlib import FULL, figure

X0, X1, A, B, S = 1.5, 9.4, 96.0, 132.0, 1.0


def x(r):
    return X0 + (X1 - X0) * (r - A) / (B - A)


def y(e):
    return 1.25 + S * e if e <= 1 else 2.95 + S * (e - 15)


@figure("p5-11-three-valleys-of-the-ion", size=(FULL, 3.5), kind="energy-profile",
        alt="Energy against the length of the bond. At the bottom lies the valley of the molecule. Above a gap in the scale lie three valleys of the ion near 15.6, "
            "16.7 and 18.8 electronvolts. A dashed upright line at 109.77 picometres meets the first and the third near the floor and the second on its slope.")
def valleys(c):
    page(c, FULL, 3.5)
    zero = level("N2", "X", 0)
    c.segment((X0, 1.0), (X0, y(1) + 0.05), width=1.0)
    c.arrow((X0, y(15) - 0.05), (X0, 8.35), width=1.0)
    for h in (y(1) + 0.05, y(15) - 0.05):
        c.segment((X0 - 0.14, h - 0.07), (X0 + 0.14, h + 0.07), width=1.0)
    for e in (0, 1, *range(15, 21)):
        c.segment((X0 - 0.1, y(e)), (X0, y(e)), width=0.8)
        c.text((X0 - 0.1, y(e)), f"{e}", pos="left", size="small", gap=2)
    c.text((X0 + 0.15, 8.55), STRUT + "energy in eV", pos="right", color="mutedtext")
    c.segment((X0, 1.0), (X1, 1.0), width=1.0)
    for r in (100, 110, 120, 130):
        c.segment((x(r), 0.9), (x(r), 1.0), width=0.8)
        c.text((x(r), 0.9), f"{r}", pos="below", size="small", gap=2)
    c.text(((X0 + X1) / 2, 0.2), STRUT + "length of the bond in pm")
    grid = np.linspace(A + 0.5, B - 0.5, 200)
    for species, state, top, floor, words in (("N2", "X", 1.0, 0.0, r"$\mathrm{N_2}$"),
                                              ("N2+", "X", 16.45, PRICES["X"], "first band"),
                                              ("N2+", "A", 18.2, PRICES["A"], "second band"),
                                              ("N2+", "B", 19.9, PRICES["B"], "third band")):
        f = valley(species, state)
        base = 0.0 if species == "N2" else floor + zero - level(species, state, 0)
        pts = [(x(r), y(base + f(r))) for r in grid if base + f(r) <= top]
        colour = "ink" if species == "N2" else LOST
        c.path(pts, color=colour, width=1.7)
        re = STATES[species, state]["re_pm"]
        c.point((x(re), y(base)), color=colour)
        c.text((X1 + 0.25, y(base) + 0.3), words if words.startswith("$") else STRUT + words, pos="right", color=colour)
        c.text((X1 + 0.25, y(base) - 0.18), STRUT + f"floor at {re:.2f} pm", pos="right", color="mutedtext")
        c.segment((x(re) + 0.15, y(base)), (X1 + 0.2, y(base)), color="light", width=0.6)
    c.segment((x(109.77), 1.25), (x(109.77), 8.2), dash="dashed", width=1.1)
    says(c, 13.35, 8.55, "calculated from measured constants")
