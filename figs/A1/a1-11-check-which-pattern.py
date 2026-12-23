"""A1, Chapter 11, fig:cal-check-pattern. What is left of four calibrations, without names."""

import numpy as np
from _a1_11 import STRUT, page, plot, rests
from _a1_11_shapes import ORDER, X10, arch, clean, cloud, drift, funnel

from chb.figlib import FULL, figure

LATE = drift(0.15, 8)
SETS = (("concentration", arch(X10, 7, 0.15)), ("order of reading", np.array([LATE[v - 1] for v in ORDER])), ("concentration", funnel(X10, 12)), ("concentration", clean(X10, cloud(21), 0.6)))


@figure("a1-11-check-which-pattern", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Four small plots of what is left, A to D. A, along the concentration: low, high, low. B, along the order of reading: the points climb. C, along the concentration: small on the left and large on the "
            "right, up and down. D, along the concentration: jumps of one size without order.")
def four(c):
    page(c, FULL, 1.95)
    for k, (under, d) in enumerate(SETS):
        x0 = 0.3 + 3.35 * k
        f = plot(c, (x0, 0.95, x0 + 2.95, 3.95), (0, 10.8), (-1.45, 1.45), (), ())
        rests(f, X10, d)
        c.text((x0 + 1.45, 4.5), STRUT + r"\textbf{" + "ABCD"[k] + "}")
        c.text((x0 + 1.45, 0.45), STRUT + under, color="mutedtext")
