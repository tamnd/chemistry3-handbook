"""M2, Chapter 1, fig:cub-face. The faces (100) and (111) of salt from above, on one scale, with balls of about the size of the ions."""

import math

from _m2_01 import A, FULL, GREY, W, ball, page, panels, words
from chb.figlib import figure

K = 1 / 330.0                                                  # cm on the page for one pm
CL, NA = 181.0, 102.0                                          # pm, only for the look of the balls
FLAT = 4 / (A / 1000) ** 2                                     # ions on one nm2 of (100)
SLANT = 4 / (math.sqrt(3) * (A / 1000) ** 2)                   # points of F on one nm2 of (111)
assert (round(FLAT, 1), round(SLANT, 1)) == (12.6, 7.3)
STEP = A / math.sqrt(2)
assert 2 * CL < STEP and CL + NA < A / 2 + 2


@figure("m2-01-ions-on-a-face", size=(FULL, 2.4), kind="crystal",
        alt="Left: the face (100), a chessboard of large chloride and small sodium ions. Right: the face (111), chloride ions only, in a net of triangles with small gaps. Below stand 12.6 ions and 7.3 ions on one square nanometre, and a ruler of one nanometre.")
def f(c):
    page(c, FULL, 2.4)
    x = panels(c, (0.05, 6.75, W - 0.05), 0.95, 5.45, ("(100)", "(111)"))
    d = A / 2 * K
    for i in range(-3, 4):
        for j in range(-2, 3):
            na = (i + j) % 2
            ball(c, (x[0] + d * i, 3.2 + d * j * 0.98), "Na" if na else "Cl", (NA if na else CL) * K * 0.98, show="none")
    s = STEP * K
    for j in range(-1, 3):
        for i in range(-2, 3 + (j % 2 == 0) * 0):
            p = (x[1] + s * (i + 0.5 * (j % 2)) - 0.25 * s, 3.2 + s * math.sqrt(3) / 2 * (j - 0.5))
            ball(c, p, "Cl", CL * K, show="none")
    words(c, x[0], 0.5, "12.6 ions on 1 nm²", GREY)
    words(c, x[1] + 0.9, 0.5, "7.3 ions on 1 nm²", GREY)
    c.arrow((5.2, 0.5), (5.2 + 1000 * K, 0.5), both=True, color="ink", width=0.8)
    words(c, 5.2 + 500 * K, 0.2, "1 nm")
