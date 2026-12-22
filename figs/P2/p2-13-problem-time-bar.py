"""P2, Chapter 13, for exr:sea-time-bar. Five processes on a scale of tens of time, with letters. Times as in fig:sea-time-scales."""

import math

from _p2_13 import MARK, tint

from chb.figlib import BACK, FULL, figure

YEAR = 365.25 * 24 * 3600
ROWS = (("A", 19, None), ("B", YEAR, 2 * YEAR), ("C", 10 * YEAR, 1e3 * YEAR), ("D", 1e3 * YEAR, 1e4 * YEAR), ("E", 1e4 * YEAR, 1e6 * YEAR))


def x(seconds):
    return (math.log10(seconds) + 0.5) / 14.5 * 13.6


@figure("p2-13-problem-time-bar", size=(FULL, 2.1), kind="graph", aspect="auto",
        alt="Five marks with the letters A to E on a logarithmic scale of time. A: a dot at 19 seconds. B: a short bar from 1 to 2 years. C: "
            "10 to 1,000 years. D: 1,000 to 10,000 years. E: 10,000 to 1 million years.")
def problem_time_bar(c):
    for t, words in ((1, "1 s"), (60, "1 min"), (3600, "1 h"), (86400, "1 day"), (YEAR, "1 year"), (100 * YEAR, "100 years"), (1e4 * YEAR, "10,000"),
                     (1e6 * YEAR, "1 million years")):
        c.segment((x(t), 0), (x(t), 3.7), color="light", width=0.6, layer=BACK)
        c.text((x(t), 0), words, pos="below", tick=True, gap=4)
    c.segment((0, 0), (13.6, 0), width=0.9)
    for k, (name, a, b) in enumerate(ROWS):
        y = 3.3 - 0.7 * k
        if b is None:
            c.points([(x(a), y)], color=MARK, r=4)
        else:
            c.path([(x(a), y - 0.18), (x(b), y - 0.18), (x(b), y + 0.18), (x(a), y + 0.18)], closed=True, width=0.6, fill=tint(MARK, 0.45))
        c.text((x(a) - 0.25, y), name, pos="left", gap=0, halo=True)
