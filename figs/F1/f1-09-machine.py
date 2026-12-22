"""F1, Chapter 9, fig:eig-machine. One mixture goes into the matrix and another one comes out, as arrows in the plane."""

import numpy as np

from _f1_09 import FIRST, KEEP, SECOND, M, matrix

from chb.figlib import FULL, figure

IN = np.array([100, 50])
OUT = M @ IN
assert np.allclose(OUT, (85.5, 64.5)) and np.allclose(100 * M[:, 0], (80, 20)) and np.allclose(50 * M[:, 1], (5.5, 44.5))


@figure("f1-09-machine", size=(FULL, 2.35), kind="drawing",
        alt="Left: squared paper with alpha to the right and beta up. An arrow goes to 100, 50, made of a blue step of 100 and a red-brown "
            "step of 50. Middle: a box with the matrix 0.80, 0.11, 0.20, 0.89. Right: the blue step now ends at 80, 20, the red-brown "
            "step adds 5.5, 44.5, and the sum is 85.5, 64.5.")
def machine(c):
    u = 3.6 / 100
    for x0, first, second, total, words, title in (
            (0, (100, 0), (0, 50), IN, "(100, 50)", "what goes in"),
            (10.2, 100 * M[:, 0], 50 * M[:, 1], OUT, "(85.5, 64.5)", "what comes out")):
        o = np.array([x0, 0.0])
        c.grid(x0, x0 + 120 * u, 0, 80 * u, step=20 * u, color="light")
        a, b, t = np.array(first) * u, np.array(second) * u, np.array(total) * u
        c.arrow(o, o + a, color=FIRST, width=2.0)
        c.arrow(o + a, o + a + b, color=SECOND, width=2.0)
        c.arrow(o, o + t, color=KEEP, width=2.0)
        c.text(o + t, words, pos="above", gap=4, color=KEEP)
        c.text(o + (120 * u, 0), "α", pos="right", gap=4)
        c.text(o + (0, 80 * u), "β", pos="above", gap=3)
        c.text(o + (60 * u, -1.0), title, pos="center", gap=0)
    c.text((50 * u, 0), "100", pos="below", gap=4, color=FIRST)
    c.text((100 * u, 24 * u), "50", pos="right", gap=4, color=SECOND)
    c.text((10.2 + 45 * u, 0), "100 × first column", pos="below", gap=4, color=FIRST)
    c.text((10.2 + 84 * u, 40 * u), "50 × second", pos="right", gap=4, color=SECOND)
    c.rounded_rect(5.75, 0.45, 9.05, 2.45, 0.2, color="ink", width=1.3)
    matrix(c, (7.4, 1.45), [[f"{v:.2f}" for v in r] for r in M], dx=1.25, dy=0.75)
    c.arrow((5.0, 1.45), (5.65, 1.45), width=1.4)
    c.arrow((9.15, 1.45), (9.8, 1.45), width=1.4)
    c.text((7.4, 2.8), "15 minutes", pos="center", gap=0)
    c.view(-0.25, 15.4, -1.2, 3.3)
