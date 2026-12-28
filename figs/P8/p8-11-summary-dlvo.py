"""P8, Chapter 11, fig:dlv-summary. The chapter in five pictures"""

import math

from _p8_11 import BLUE, GRAIN, ORANGE, RED, VIOLET, Paper, arrow, clouded, grain, hill, page, pull, push, total, words

from chb.figlib import figure


@figure("p8-11-summary-dlvo", size=(5.3, 3.0), kind="drawing",
     alt="Five small pictures in a row. Pull: two grains with blue arrows towards each other. Push: two grains with overlapping clouds and orange arrows apart. Hill: a curve with a high hill. Salt: the same axes with a high, a low and no hill. Time: a clock.")
def summary_dlvo(c):
    page(c, 5.3, 3.0)
    W = 2.55
    for k, (t, u) in enumerate((("pull", "bodies attract"), ("push", "clouds repel"), ("hill", "the sum of both"), ("salt", "melts the hill"), ("time", "the hill sets it"))):
        x = 0.12 + 2.64 * k
        c.polygon([(x, 1.6), (x + W, 1.6), (x + W, 6.6), (x, 6.6)], fill=None, color="light", width=0.8)
        words(c, x + W / 2, 7.1, f"{k + 1}. {t}", colour=(BLUE, ORANGE, "ink", RED, VIOLET)[k])
        words(c, x + W / 2, 1.1, u, size="small")
        m = x + W / 2
        if k < 2:
            for s in (-1, 1):
                if k == 0:
                    grain(c, m + s * 0.62, 4.6, 0.42, GRAIN, 0.6)
                    arrow(c, (m + s * 1.0, 3.6), (m + s * 0.35, 3.6), BLUE, 2.0)
                else:
                    clouded(c, m + s * 0.62, 4.6, 0.36, 0.28, n=6)
                    arrow(c, (m + s * 0.35, 3.6), (m + s * 1.0, 3.6), ORANGE, 2.0)
        elif k < 4:
            p = Paper(c, (x + 0.2, x + W - 0.1), (2.1, 6.2), (0, 8), (-25, 70))
            c.segment(p.at(0, -25), p.at(0, 70), width=0.8)
            c.segment(p.at(0, 0), p.at(8, 0), color="mutedtext", width=0.7)
            for i, d, w in (((0.01, "solid", 2.2),) if k == 2 else ((0.01, "solid", 1.4), (0.1, "dashed", 1.4), (0.3, "solid", 2.2))):
                p.curve(lambda h, i=i: total(h, i), 0.15, 8, 600, color="ink" if k == 2 else RED, width=w, dash=d)
        else:
            c.circle((m, 4.2), 0.95, fill="white", color=VIOLET, width=1.8)
            for j in range(12):
                q = math.pi * j / 6
                c.segment((m + 0.8 * math.cos(q), 4.2 + 0.8 * math.sin(q)), (m + 0.9 * math.cos(q), 4.2 + 0.9 * math.sin(q)), color=VIOLET, width=1.0)
            c.segment((m, 4.2), (m, 4.9), color="ink", width=1.8)
            c.segment((m, 4.2), (m + 0.45, 4.0), color="ink", width=1.8)
