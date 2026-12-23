"""O1, Chapter 9, fig:eli-two-hills. Two ways from one valley, counted for one hydrogen atom each: hills 5.0 apart, alkenes 6.4 apart."""

import math

import numpy as np
from _o1_09 import CENTRE, OUT, RT, SHARES, page, put_sk, words

from chb.figlib import FULL, figure

PASS = RT * math.log(SHARES["E2"] / (100 - SHARES["E2"]) * 6 / 2)
LAST = 41.5 - 35.1                                       # heats of formation, NIST: -41.5 and -35.1 kJ/mol
assert round(PASS, 1) == 5.0 and round(LAST, 1) == 6.4


@figure("o1-09-two-alkenes-two-hills", size=(FULL, 2.85), kind="energy-profile",
        alt="From one valley in the middle a curve goes to the left over a pass down to 2-methylbut-2-ene and to the right over a higher pass down to "
            "2-methylbut-1-ene. The passes differ by 5.0 kJ/mol and the two alkenes by 6.4 kJ/mol. The left way has 71 percent, the right one 29.")
def hills(c):
    page(c, FULL, 2.85)
    k = 0.17
    start, low = 2.6, 4.9
    ends = {-1: (low, 1.35, CENTRE), 1: (low + PASS * k, 1.35 + LAST * k, OUT)}
    x0 = 6.73
    for s, (top, end, colour) in ends.items():
        pts = []
        for t in np.linspace(0, 1, 90):
            q = (x0 + s * (0.2 + 4.6 * t))
            if t < 0.45:
                y = start + (top - start) * (1 - math.cos(math.pi * t / 0.45)) / 2
            else:
                y = end + (top - end) * (1 + math.cos(math.pi * min(1, (t - 0.45) / 0.45))) / 2
            pts.append((q, y))
        c.curve([(x0, start), *pts], color=colour)
    p = lambda s: x0 + s * (0.2 + 4.6 * 0.45)
    c.segment((p(-1), low), (p(1) + 0.9, low), color="muted", width=0.7, dash="dashed")
    c.segment((p(1), ends[1][0]), (p(1) + 0.9, ends[1][0]), color="muted", width=0.7, dash="dashed")
    c.path([(p(1) + 0.75, low), (p(1) + 0.75, ends[1][0])], color="ink", width=0.9, arrow="<->")
    words(c, p(1) + 0.95, (low + ends[1][0]) / 2, "%.1f kJ/mol" % PASS, "ink", "right")
    a, b = ends[-1][1], ends[1][1]
    c.segment((x0 - 4.6, a), (x0 + 4.55, a), color="muted", width=0.7, dash="dashed")
    c.path([(x0 + 4.4, a), (x0 + 4.4, b)], color="ink", width=0.9, arrow="<->")
    words(c, x0 + 4.25, (a + b) / 2, "%.1f kJ/mol" % LAST, "ink", "left")
    words(c, x0, start - 0.35, "bromide and base")
    put_sk(c, "2-methylbut-2-ene", 0.4, 2.35, 0.62)
    put_sk(c, "2-methylbut-1-ene", 11.4, 3.55, 0.62)
    words(c, 1.4, 3.35, r"71 \%", CENTRE)
    words(c, 12.4, 4.65, r"29 \%", OUT)
    c.path([(0.3, 0.7), (0.3, 1.5)], color="ink", width=0.8, arrow="->")
    c.label((0.55, 1.3), "E", pos="center")
    words(c, p(-1), 0.65, "inner hydrogen", CENTRE)
    words(c, p(1), 0.65, "outer hydrogen", OUT)
