"""F3, Chapter 8, fig:two-big-n-small-gap. Two filling machines with a gap of a tenth of their scatter."""

import math

from _f3_08 import AIR, MADE, p_of_t, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GAP_ML, S, N = 0.1, 1.0, 2000
U = S * math.sqrt(2 / N)
assert (f"{U:.3f}", f"{GAP_ML / U:.1f}", f"{p_of_t(GAP_ML / U, 2 * N - 2):.3f}") == ("0.032", "3.2", "0.002")
ONE = S / math.sqrt(N)
assert f"{ONE:.3f}" == "0.022"
OVERLAP = math.erfc(GAP_ML / 2 / S / math.sqrt(2))                # the area that two bells have in common
assert f"{100 * OVERLAP:.0f}" == "96"


@figure("f3-08-big-n-small-gap", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="Left: two bell curves for single bottles, from 497 to 503 mL, that nearly cover each other. Right: a stretched axis "
            "from 499.9 to 500.2 mL with the two means and their short bars, clearly apart.")
def big_n_small_gap(c):
    f = ph.Frame(c, (0, 10), (-0.28, 1.15))

    def x(v):
        return 0.3 + (v - 497) / 6 * 4.6

    for m, colour in ((500.0, AIR), (500.0 + GAP_ML, MADE)):
        line = [f(x(497 + 0.05 * k), math.exp(-0.5 * (497 + 0.05 * k - m) ** 2)) for k in range(121)]
        c.path(line, color=colour, width=1.2)
    c.path([f(x(497), 0), f(x(503), 0)], width=0.8)
    for v in range(497, 504):
        c.tick(f(x(v), 0))
        if v % 2 == 0:
            c.text(f(x(v), 0), str(v), pos="below", gap=3)
    c.text(f(x(500), -0.32), "one bottle, mL", pos="center")

    def z(v):
        return 5.9 + (v - 499.9) / 0.3 * 3.6

    c.path([f(z(499.9), 0), f(z(500.2), 0)], width=0.8)
    for v in (499.9, 500.0, 500.1, 500.2):
        c.tick(f(z(v), 0))
        c.text(f(z(v), 0), f"{v:.1f}", pos="below", gap=3)
    for y, m, colour, words in ((0.75, 500.0, AIR, "machine A"), (0.4, 500.0 + GAP_ML, MADE, "machine B")):
        c.polygon([f(z(m - ONE), y - 0.05), f(z(m + ONE), y - 0.05), f(z(m + ONE), y + 0.05), f(z(m - ONE), y + 0.05)],
                  fill=tint(colour, 0.6), color=colour, width=0.6)
        c.point(f(z(m), y), color=colour, r=2.4)
        c.text(f(z(m), y + 0.13), words, pos="center", color=colour)
    c.text(f(z(500.05), -0.32), "mean of 2000 bottles, mL", pos="center")
