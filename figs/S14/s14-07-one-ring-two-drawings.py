"""S14, Chapter 7, fig:rng-one-ring. The two drawings with their lengths, and the measured ring between them. The moving figure is
interactive/one-ring-two-drawings."""

import numpy as np
from _s14 import page
from _s14_07 import CC, second, uneven

from chb.figlib import FULL, figure

K = 0.0083                                                             # cm for 1 pm
REAL = CC["C6H6"]


def drawn(d):
    """The differences are five times too large."""
    return K * (REAL + 5 * (d - REAL))


@figure("s14-07-one-ring-two-drawings", size=(FULL, 1.9), kind="structure",
        alt="Three rings of six. Left, a ring with three short double lines and three long single lines. Right, the same ring with the short lines at the "
            "other three sides. In the middle, the measured ring with six equal sides, a circle, and the length 139.7 pm.")
def rings(c):
    page(c, FULL, 1.9)
    y, short, long = 2.75, drawn(CC["C2H4"]), drawn(CC["C2H6"])
    for x, one, two, which in ((2.0, short, long, 0), (11.4, long, short, 1)):
        p = uneven((x, y), one, two)
        c.polygon(p, width=1.3)
        for k in range(which, 6, 2):
            second(c, p[k], p[(k + 1) % 6], (x, y), short=0.12)
        q = [(p[k] + p[(k + 1) % 6]) / 2 for k in range(6)]
        for k, word in ((which, "134"), (3 - which, "154")):
            u = (q[k] - np.array([x, y])) / np.linalg.norm(q[k] - np.array([x, y]))
            c.text(q[k] + 0.42 * u, word, size="footnotesize", gap=0)
        c.text((x, 0.4), "drawing 1" if which == 0 else "drawing 2", size="small")
    p = uneven((6.7, y), K * REAL, K * REAL)
    c.polygon(p, width=1.6)
    c.circle((6.7, y), 0.6 * K * REAL, color="#0F6868", width=1.4)
    c.text((6.7, y + 1.65), "139.7 six times", size="small")
    c.text((6.7, 0.4), "the molecule", size="small")
