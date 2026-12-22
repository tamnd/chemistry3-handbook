"""P1, Chapter 6, fig:orb-lab-darts-paper. The sheet with ten rings of 1 cm and 100 simulated dots."""

import math

from _p1_06 import page
from _p1_06_lab import DOT, DOTS, RING

from chb.figlib import figure


@figure("p1-06-lab-darts-paper", size=(3.3, 3.3), kind="graph",
        alt="Ten rings around one point, each one centimetre wide. The three outer rings have their numbers, 8, 9 and 10. "
            "A hundred dots lie on the sheet. They are close together in the middle and thin out, and the outermost dot lies in ring 8.")
def darts_paper(c):
    s = 0.4
    page(c, 8.3, 8.3)
    o = (4.15, 4.15)
    for k in range(10, 0, -1):
        c.circle(o, s * k, color=RING, width=0.6)
    for r, a in DOTS:
        c.circle((o[0] + s * r * math.cos(a), o[1] + s * r * math.sin(a)), 0.05, color=None, fill=DOT)
    c.segment((o[0] - 0.12, o[1]), (o[0] + 0.12, o[1]), color="ink", width=0.8)
    c.segment((o[0], o[1] - 0.12), (o[0], o[1] + 0.12), color="ink", width=0.8)
    for k in (8, 9, 10):
        c.text((o[0], o[1] - s * (k - 0.5)), str(k), pos="center", gap=0, size="scriptsize", color="muted")
