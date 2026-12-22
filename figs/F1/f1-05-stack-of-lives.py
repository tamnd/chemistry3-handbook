"""F1, Chapter 5, fig:are-stack-of-lives. Twenty lives as bars; the ends of the bars are the decay curve.

Bar number i has the life at which the decay law expects i + 1/2 of the 20 nuclei to be left. Nothing here is drawn by chance.
"""

import math

from _f1_05 import AREA, CURVE, LIFE, MEAN_LIFE

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-stack-of-lives", size=(WIDE, 3.1), kind="graph",
        alt="Twenty level bars stacked on top of each other. The lowest is the longest, 32 hours, and the highest is shorter than half "
            "an hour. Their right ends follow a falling curve, the number of nuclei that are left. It is at 20 at the start, at 10 "
            "after 6 hours and at 5 after 12 hours.")
def stack_of_lives(c):
    n = 20
    f = ph.Frame(c, (0, 36), (0, 21.5), box=(0, 0, 11.6, 7.0))
    lives = [-MEAN_LIFE * math.log((i + 0.5) / n) for i in range(n)]
    assert round(max(lives)) == 32 and min(lives) < 0.5 and abs(sum(lives) / n / MEAN_LIFE - 1) < 0.02
    f.axes("", "", "", "", xticks=(0, 6, 12, 18, 24, 30, 36), yticks=(0, 5, 10, 15, 20), over=0.3)
    for i, life in enumerate(lives):
        (x0, y0), (x1, y1) = f(0, i + 0.14), f(life, i + 0.86)
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(AREA, 0.5), color="none", width=0)
    c.curve([f(0.3 * i, n * 0.5 ** (0.3 * i / LIFE)) for i in range(121)], color=CURVE, width=1.7)
    c.text(f(9.5, 9.4), "nuclei that are left", pos="right", color=CURVE, gap=0)
    c.text((0.1, 7.6), "nuclei", pos="right", gap=0)
    c.text((11.6, -1.25), "time (h)", pos="left", gap=0)
