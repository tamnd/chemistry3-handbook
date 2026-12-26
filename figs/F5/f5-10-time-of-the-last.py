"""F5, Chapter 10: when the last copy goes, in a thousand cells."""

import math

from _f5_10 import CHOSEN, LN2, LOST, Dice, Frame, decay, page, says

from chb.figlib import FULL, figure


@figure("f5-10-time-of-the-last", size=(FULL, 2.6), kind="graph",
        alt="A heap of bars, each 5 minutes wide, for the time of the last copy in a thousand cells. The heap begins near 20 minutes, is highest between 40 and 60, "
            "and has a long tail to the right that goes beyond 120 minutes. A line marks the mean at 57 minutes. An arrow at 49 minutes marks where "
            "the smooth curve falls below one copy.")
def last(c):
    page(c, FULL, 2.6)
    dice, bins, ends = Dice(10), [0] * 40, []
    for _ in range(1000):
        ends.append(decay(30, LN2 / 10, dice)[-1])
        bins[min(int(ends[-1] / 5), 39)] += 1
    mean = sum(ends) / 1000
    assert round(mean, 1) == 57.1 and sum(t > 150 for t in ends) < 5
    f = Frame(c, (1.05, 1.05, 13.2, 5.35), (0, 150), (0, 150), range(0, 151, 30), (0, 50, 100), xlabel="minutes until the last copy goes", ylabel="cells")
    for i, n in enumerate(bins[:30]):
        if n:
            f.bar(5 * i + 2.5, n, 5, color="muted", width=0.6, fill="#DBEAFE")
    (x, y0), (_, y1) = f(mean, 0), f(mean, 135)
    c.segment((x, y0), (x, y1), color=CHOSEN, width=1.9)
    says(c, x + 0.15, y1 - 0.05, "mean 57 min", color=CHOSEN)
    x, y = f(10 * math.log2(30), 0)
    c.arrow((x, y1 + 0.35), (x, f(0, bins[9])[1] + 0.05), color=LOST, width=1.6)
    c.segment((x, y0), (x, f(0, bins[9])[1]), color=LOST, width=1.0, dash="dashed")
    says(c, x - 3.6, y1 - 0.05, "49 min: curve below one", color=LOST)
