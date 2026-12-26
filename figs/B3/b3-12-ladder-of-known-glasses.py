"""B3, Chapter 12, fig:pcr-ladder. The twelve crossing points of Boggy and Woolf (data/B3/real-curves/extract/glasses.csv) with the line of least squares."""

import math

from _b3 import DNA, GREY, page
from _b3_01 import plot, words
from _b3_12 import GLASSES, TO_RIGHT
from chb.figlib import FULL, figure


@figure("b3-12-ladder-of-known-glasses", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Crossing point against the copies at the start on a log scale. Twelve points in six pairs fall from cycle 26.5 at 5000 copies to cycle 8.8 at 500 million, close to a straight line. A small triangle under the line shows ten times as much and 3.51 cycles fewer.")
def ladder(c):
    page(c, FULL, 2.8)
    pts = [(math.log10(n), q) for n, q in GLASSES.values()]
    mx, my = sum(p[0] for p in pts) / 12, sum(p[1] for p in pts) / 12
    slope = sum((a - mx) * (b - my) for a, b in pts) / sum((a - mx) ** 2 for a, _ in pts)
    if round(slope, 2) != -3.51:
        raise ValueError(f"the slope is {slope}")
    def line(a):
        return my + slope * (a - mx)
    at = plot(c, 1.2, 1.2, 11.9, 5.0, (3, 9), (5, 30), [3, 4, 5, 6, 7, 8, 9], [5, 10, 15, 20, 25, 30], "copies at the start", "crossing point, cycle", xwords=["1000", *[f"$10^{k}$" for k in range(4, 10)]])
    c.segment(at(3.3, line(3.3)), at(8.95, line(8.95)), color=GREY, width=1.2)
    for a, b in pts:
        c.circle(at(a, b), 0.1, fill=DNA, color="white", width=0.6)
    p, q, r = at(5, line(5)), at(5, line(6)), at(6, line(6))
    c.path([p, q, r], color=TO_RIGHT, width=1.2)
    words(c, p[0] - 0.1, (p[1] + q[1]) / 2, f"{-slope:.2f} cycles", "left", TO_RIGHT)
    words(c, (q[0] + r[0]) / 2, q[1] - 0.05, "ten times", "below", TO_RIGHT)
    words(c, 12.9, 5.7, "slope $-3.51$", "left")
