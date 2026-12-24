"""O2, Chapter 12, fig:amn-free-ph. The free share of three amines against the pH, from equation 12.1."""

import numpy as np
from _o2_12 import BUSY, PAIR, SINGLE, WATER, free, lines, page, tint, words

from chb.figlib import FULL, figure

H = 2.75
AMINES = (("trimethoprim", 7.1, SINGLE), ("lidocaine", 7.9, PAIR), ("propranolol", 9.5, BUSY))


@figure("o2-12-free-against-ph", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three rising curves of the free share against the pH from 4 to 13. Each goes from 0 to 100 percent and passes 50 percent at the number of its partner: trimethoprim at 7.1, lidocaine at 7.9, "
            "propranolol at 9.5. A band marks pH 7.4, the blood. The curves cross it at 67, 24 and 0.8 percent.")
def share(c):
    page(c, FULL, H)
    x0, y0, y1 = 1.75, 1.1, 6.1

    def at(ph, f):
        return x0 + 1.22 * (ph - 4), y0 + (y1 - y0) * f

    c.path([at(7.4, 0), at(7.4, 1.06)], color=tint(WATER, 0.6), width=5)
    words(c, at(7.4, 0)[0], y1 + 0.55, "blood, pH 7.4", WATER)
    c.path([(x0, y0), (12.9, y0)], color="ink", width=1.0, arrow="->")
    c.path([(x0, y0), (x0, y1 + 0.55)], color="ink", width=1.0, arrow="->")
    for ph in range(4, 14):
        c.path([at(ph, 0), (at(ph, 0)[0], y0 - 0.1)], color="ink", width=1.0)
        words(c, at(ph, 0)[0], y0 - 0.36, f"{ph}")
    for f in (0, 0.5, 1):
        c.path([(x0 - 0.1, at(4, f)[1]), at(4, f)], color="ink", width=1.0)
        words(c, x0 - 0.2, at(4, f)[1], rf"{100 * f:.0f}\,\%", pos="left")
    words(c, 12.95, y0 + 0.32, "pH")
    words(c, x0 + 0.25, y1 + 0.55, "free", pos="right")
    c.path([at(4, 0.5), at(9.5, 0.5)], color="muted", width=0.7, dash="dashed")
    ph = np.linspace(4, 13, 181)
    for name, p, colour in AMINES:
        c.path([at(a, f) for a, f in zip(ph, free(p, ph), strict=True)], color=colour, width=1.7)
        c.circle(at(p, 0.5), 0.1, n=30, color=None, fill=colour)
        c.circle(at(7.4, float(free(p, 7.4))), 0.1, n=30, color=colour, fill="white", width=1.2)
    lines(c, *at(6.0, 0.62), ("trimethoprim", "7.1"), SINGLE)
    lines(c, *at(9.17, 0.74), ("lidocaine", "7.9"), PAIR)
    lines(c, *at(10.6, 0.5), ("propranolol", "9.5"), BUSY)
