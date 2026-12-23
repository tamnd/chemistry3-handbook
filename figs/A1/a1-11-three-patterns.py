"""A1, Chapter 11, fig:cal-three-patterns. An arch, a funnel, and a drift that shows itself along the time."""

import numpy as np
from _a1_11 import STRUT, WRONG, page, plot, rests
from _a1_11_shapes import ORDER, X10, arch, drift, funnel

from chb.figlib import FULL, figure

LATE = drift()
IN_TIME = np.array([LATE[v - 1] for v in ORDER])
assert np.corrcoef(np.arange(10), IN_TIME)[0, 1] > 0.9 and abs(np.corrcoef(X10, LATE)[0, 1]) < 0.35
SETS = (("an arch", "concentration", arch(X10)), ("a funnel", "concentration", funnel(X10)), ("a drift", "concentration", LATE), ("the same drift", "order of reading", IN_TIME))


@figure("a1-11-three-patterns", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Four small plots of what is left. An arch: low, high, low along the concentration. A funnel: small jumps on the left and large ones on the right. A drift along the concentration: a cloud without "
            "order. The same drift along the order of reading, in red: the points climb from the lower left to the upper right.")
def patterns(c):
    page(c, FULL, 1.95)
    for k, (name, under, d) in enumerate(SETS):
        x0 = 0.3 + 3.35 * k
        f = plot(c, (x0, 0.95, x0 + 2.95, 3.95), (0, 10.8), (-1.45, 1.45), (), ())
        rests(f, X10, d, WRONG if k == 3 else "#1D4ED8")
        c.text((x0 + 1.45, 4.5), STRUT + name)
        c.text((x0 + 1.45, 0.45), STRUT + under, color=WRONG if k == 3 else "mutedtext")
