"""P3, Chapter 7, fig:pot-one-up-one-down. The law of Gibbs and Duhem in the table of 1913."""

import numpy as np
from _p3_07 import ALCOHOL, WATER, X, rooms

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
HALF, STEP = 4, 3
ROWS = np.arange(4, 95)
VA = np.array([rooms(i, HALF)[0] for i in range(101)])
VB = np.array([rooms(i, HALF)[1] for i in range(101)])
DX = X[ROWS + STEP] - X[ROWS - STEP]
A = (1 - X[ROWS]) * (VA[ROWS + STEP] - VA[ROWS - STEP]) / DX
B = X[ROWS] * (VB[ROWS + STEP] - VB[ROWS - STEP]) / DX
GOOD = X[ROWS] < 0.75                                         # past it the last digit of the density makes the slopes jump
assert np.abs(A + B)[GOOD].max() < 0.35


@figure("p3-07-one-up-one-down", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two curves over the mole fraction of alcohol from 0 to 0.75. The one of the alcohol starts below zero, rises to a "
            "peak near 0.15 and falls slowly. The one of the water is its mirror image below. Small grey points on the zero line are the sum.")
def mirror(c):
    xs = X[ROWS][GOOD]
    ph.plot_frame(c, 0, 0.8, -6, 6, x=r"x_\mathrm{B}", xticks=[0, 0.2, 0.4, 0.6, 0.8], yticks=[-6, -4, -2, 0, 2, 4, 6],
                  y=r"\text{slope}\times x", yunit="cm³/mol")
    for v, colour in ((A, WATER), (B, ALCOHOL)):
        c.path(list(zip(xs, v[GOOD], strict=True)), color=colour, width=1.7)
    for x, s in zip(xs, (A + B)[GOOD], strict=True):
        c.point((x, s), r=0.9, color="muted")
    print(round(float(B[GOOD].max()), 2), round(float(xs[B[GOOD].argmax()]), 3), round(float(B[GOOD].min()), 2), float(np.abs(A + B)[GOOD].max()))
    c.text((0.42, 2.6), r"alcohol, $x_\mathrm{B}\,\mathrm{d}V_\mathrm{B}/\mathrm{d}x_\mathrm{B}$", pos="right", color=ALCOHOL)
    c.text((0.42, -2.6), r"water, $x_\mathrm{A}\,\mathrm{d}V_\mathrm{A}/\mathrm{d}x_\mathrm{B}$", pos="right", color=WATER)
    c.text((0.66, 0.55), "the sum", color="mutedtext")
