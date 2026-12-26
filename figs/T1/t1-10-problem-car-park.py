"""T1, Chapter 10, problem 11. How many cars stand in a car park during a day."""

from _t1_10 import FULL, WATER, figure, page, plot, poly

H = 2.9
DAY = [(6, 0), (7, 0), (9, 200), (15, 200), (17, 60), (20, 0), (21, 0)]


@figure("t1-10-problem-car-park", size=(FULL, H), kind="graph",
        alt="The number of cars in a car park against the time of day from 6 to 21 o'clock. It is zero until 7 o'clock and climbs evenly to 200 at 9 o'clock. It is flat until 15 o'clock. Then it falls to 60 at 17 o'clock and to zero at 20 o'clock.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.1, 12.2, 6.1), (6, 21.3), (0, 225), range(6, 22, 3), (0, 50, 100, 150, 200), "Time of day, h", "Cars in the car park", grid=True)
    poly(c, at, DAY, WATER, width=1.8)
