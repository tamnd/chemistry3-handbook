"""T1, Chapter 10, problem 9. The points of the bedroom. The reader draws the line to which they go."""

from _t1_10 import FULL, WATER, dot, figure, page, plot

H = 3.0
POINTS = ((0, 420), (1, 816), (2, 1081), (3, 1259), (4, 1378), (6, 1511), (8, 1571))


@figure("t1-10-problem-bedroom", size=(FULL, H), kind="graph",
        alt="Seven points of carbon dioxide in parts per million against the time after going to bed: 420 at 0 hours, 816 at 1, 1081 at 2, 1259 at 3, 1378 at 4, 1511 at 6 and 1571 at 8 hours. They climb fast at first and then hardly at all.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.1, 11.6, 6.3), (0, 8.2), (0, 1900), range(9), range(0, 1801, 300), "Time after going to bed, h", "Carbon dioxide, ppm", grid=True)
    for p in POINTS:
        dot(c, at(*p), WATER, 0.12)
