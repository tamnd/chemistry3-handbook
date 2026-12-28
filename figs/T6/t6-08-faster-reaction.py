"""T6, Chapter 8, Section 1. The same crowd with a slow and with a fast reaction: when the A at the outlet came through."""

import math

from _t6 import A, REAL, curve, page, plot, says, under, words
from _t6_08 import E_PULSE, FULL, MEAN, TIME, figure, same

H = 2.75
OUT = {}
for k in (0.1, 2.0):
    part = [e * math.exp(-k * t) for t, e in zip(TIME, E_PULSE, strict=True)]
    OUT[k] = (sum(part), sum(part[:3]) / sum(part), math.exp(-k * MEAN))
same(1 - OUT[0.1][0], 0.273, 3)
same(1 - OUT[2.0][0], 0.975, 3)
same(OUT[2.0][1], 0.98, 2)
same(OUT[0.1][1], 0.47, 2)


def crowd(t):
    i = min(int(t), 8)
    return E_PULSE[i] + (E_PULSE[i + 1] - E_PULSE[i]) * (t - i)


@figure("t6-08-faster-reaction", size=(FULL, H), kind="graph",
        alt="Two graphs with the same grey hill of the ages. On the left a slow reaction with k of 0.1 per minute: the violet area of what is left covers most of the hill, 73 of 100 parts are left. On the right a fast reaction with k of 2 per minute: only a small violet area at the first two minutes remains, 2.5 of 100 parts.")
def way(c):
    page(c, FULL, H)
    for x0, k, head, note in ((1.0, 0.1, "slow: $k = 0.1$ per min", ["73 of 100", "left"]), (7.85, 2.0, "fast: $k = 2$ per min", ["2.5 of 100 left,", "nearly all of it", "from the first", "two minutes"])):
        at = plot(c, (x0, 1.75, x0 + 5.0, 5.0), (0, 9), (0, 0.25), (0, 2, 4, 6, 8), (0, 0.1, 0.2), "time in the vessel in min", "$E$ in 1/min")
        curve(c, at, crowd, 0, 9, REAL, width=1.8, n=180)
        under(c, at, lambda t, k=k: crowd(t) * math.exp(-k * t), 0, 9, A, share=0.45, n=180)
        words(c, x0 + 3.1, 6.35, head)
        words(c, x0 + 3.95, 4.3, note)
    says(c, 13.3, 0.3, "computed, grey: all bags, violet: the A that is left in them")
