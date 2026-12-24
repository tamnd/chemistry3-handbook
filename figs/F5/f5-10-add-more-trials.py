"""F5, Chapter 10: the scatter of the answer for pi against the number of points."""

import math

from _f5_10 import CHOSEN, Frame, page, says

from chb.figlib import FULL, figure

SPREAD = 4 * math.sqrt(math.pi / 4 * (1 - math.pi / 4))


@figure("f5-10-add-more-trials", size=(FULL, 2.5), kind="graph",
        alt="A falling curve of the scatter against the number of points up to 3200. Three dots are marked: 0.164 at 100 points, 0.082 at 400 and 0.041 at 1600. Each "
            "has four times the points of the one before and half its scatter.")
def more(c):
    page(c, FULL, 2.5)
    assert round(SPREAD, 2) == 1.64
    f = Frame(c, (1.25, 1.05, 13.2, 5.65), (0, 3200), (0, 0.24), range(0, 3201, 400), (0, 0.05, 0.1, 0.15, 0.2), xlabel="points", ylabel="scatter of the answer",
              ynames=("0", "0.05", "0.10", "0.15", "0.20"))
    f.function(lambda n: SPREAD / math.sqrt(n), 48, 3200, n=300, color=CHOSEN, width=2.0)
    for n, words in ((100, "100 points: 0.164"), (400, "400 points: 0.082"), (1600, "1600 points: 0.041")):
        x, y = f(n, SPREAD / math.sqrt(n))
        c.segment((x, f(0, 0)[1]), (x, y), color="muted", width=0.7, dash="dashed")
        c.segment((f(0, 0)[0], y), (x, y), color="muted", width=0.7, dash="dashed")
        c.circle((x, y), 0.095, n=20, color=CHOSEN, width=0.8, fill=CHOSEN)
        says(c, x + 0.25, y + 0.25, words)
