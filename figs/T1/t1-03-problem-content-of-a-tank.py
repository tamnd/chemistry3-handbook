"""T1, Chapter 3, problem. The content of a tank against the time, in three straight parts."""

from _t1 import WATER, page
from _t1_03 import plot

from chb.figlib import FULL, figure

H = 2.4
POINTS = ((0, 10), (2, 30), (5, 30), (6, 15))
STORED = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(POINTS, POINTS[1:])]
assert STORED == [10, 0, -15] and sum((12 - s) * (b[0] - a[0]) for s, a, b in zip(STORED, POINTS, POINTS[1:])) == 6 * 12 - 5


@figure("t1-03-problem-content-of-a-tank", size=(FULL, H), kind="graph",
        alt="A graph of the content of a tank in cubic metres against the hours from 0 to 6. The line rises straight from 10 at the start to 30 at 2 hours, is flat at 30 until 5 hours, and falls straight to 15 at 6 hours.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (2.2, 1.2, 11.8, 5.2), (0, 6.3), (0, 35), range(7), (0, 10, 20, 30), "hours", "content in m³", grid=True)
    c.path([at(*p) for p in POINTS], color=WATER, width=2.6)
    for p in POINTS:
        c.circle(at(*p), 0.09, color=WATER, fill="white", width=1.3)
