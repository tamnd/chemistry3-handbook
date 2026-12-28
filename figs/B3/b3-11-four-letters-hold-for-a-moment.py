"""B3, Chapter 11, fig:gtl-for-a-moment. The share K c/(1 + K c) of the time in which a thread of 5386 pairs is a ring, for ends with k free letters at 37 degrees; K has k + 1 steps of -5.9 kJ/mol and a start of +8.1, c is the concentration of one end around the other. The ring is AATT with its own steps, -15.05 kJ/mol."""

import math

from _b3 import page
from _b3_01 import plot, words
from _b3_11 import HOST, RT, SEAM, closed, crowd
from chb.figlib import FULL, figure

AATT = -5.5 - 4.25 - 3.65 - 4.25 - 5.5 + 8.1
ONE = math.exp(-AATT / RT) * crowd(5386)


@figure("b3-11-four-letters-hold-for-a-moment", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A graph with a scale of powers of ten. The share of the time as a ring rises as a straight line from 2 in a million millions with 0 letters to a tenth near 8 letters, then it bends and reaches one at 12 letters. An open ring just under the line at 4 letters stands for the end AATT.")
def hold_on(c):
    page(c, FULL, 2.9)
    put = plot(c, 2.0, 1.2, 10.6, 5.35, (0, 14), (-8, 0), list(range(0, 15, 2)), list(range(-8, 1, 2)), "free letters at each end", "share of the time as a ring", True,
               None, [r"$10^{-8}$", r"$10^{-6}$", r"$10^{-4}$", "1 in 100", "always"])
    ks = [k for k in range(1, 15) if math.log10(closed(k, 5386)) > -8]
    c.path([put(k / 10, math.log10(closed(k / 10, 5386))) for k in range(10 * ks[0], 141)], color=HOST, width=1.4)
    for k in ks:
        c.circle(put(k, math.log10(closed(k, 5386))), 0.09, fill=HOST, color="white", width=0.6)
    p = put(4, math.log10(ONE / (1 + ONE)))
    c.circle(p, 0.12, fill="white", color=SEAM, width=1.8)
    words(c, p[0] + 0.25, p[1] - 0.15, "AATT: two millionths", "right", SEAM)
    q = put(12, math.log10(closed(12, 5386)))
    c.arrow((q[0], q[1] - 1.2), (q[0], q[1] - 0.2), color="ink", width=0.9)
    words(c, q[0], q[1] - 1.45, "lambda has twelve")
    words(c, 13.35, 6.95, "computed", "left", "mutedtext")
