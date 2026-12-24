"""T1, Chapter 10, problem 6. The content of a water tower during one day."""

from _t1_10 import FULL, WATER, dot, figure, page, plot, poly

H = 3.0
DAY = [(0, 200), (6, 440), (9, 260), (17, 260), (21, 100), (24, 200)]
TOWN = [50 - (b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(DAY, DAY[1:])]
assert [round(q, 1) for q in TOWN] == [10, 110, 50, 90, 16.7]


@figure("t1-10-problem-water-tower", size=(FULL, H), kind="graph",
        alt="The content of a water tower in cubic metres against the time of day. It climbs from 200 at midnight to 440 at 6 o'clock, falls to 260 at 9, is flat until 17 o'clock, falls to 100 at 21 and climbs back to 200 at midnight.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.1, 12.5, 6.3), (0, 24.3), (0, 480), range(0, 25, 3), range(0, 401, 100), "Time of day, h", "Content, m³", grid=True)
    poly(c, at, DAY, WATER, width=1.8)
    for p in DAY:
        dot(c, at(*p), WATER)
