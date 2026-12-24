"""T1, Chapter 10, Section 4. Three pots on the same plate and three curves. The reader sorts them."""

from _t1_10 import ENERGY, FULL, GREY, IN, OUT, curve, figure, math, page, plot, poly, words

H = 3.2
OPEN, LID, HALF = (50, 17.5), (100, 35), (50, 8.75)                           # the lead over the kitchen at the end, and the mean time
BOILS = 35 * math.log(100 / 20)


def warm(pot, t):
    return min(100, 20 + pot[0] * (1 - math.exp(-t / pot[1])))


@figure("t1-10-check-warming", size=(FULL, H), kind="graph",
        alt="The temperature of three pots from 20 degrees Celsius against the time from 0 to 80 minutes. Curve A climbs fast and stands at 70 degrees after about half an hour. Curve B climbs more slowly and comes to 70 degrees after more than an hour. Curve C goes on rising, reaches 100 degrees after 56 minutes and stays there.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.1, 11.4, 6.9), (0, 82), (10, 108), range(0, 81, 10), (20, 40, 60, 80, 100), "Time, min", "Temperature, °C", grid=True)
    curve(c, at, lambda t: warm(HALF, t), 0, 81, IN)
    curve(c, at, lambda t: warm(OPEN, t), 0, 81, OUT, dash="dashed")
    curve(c, at, lambda t: warm(LID, t), 0, BOILS, ENERGY)
    poly(c, at, [(BOILS, 100), (81, 100)], ENERGY)
    for name, u, v, colour in (("A", 11, 62, IN), ("B", 20, 47, OUT), ("C", 40, 93, ENERGY)):
        words(c, at(u, 0)[0], at(0, v)[1], name, size="large", colour=colour)
    words(c, 11.8, at(0, 100)[1], "it boils", pos="right", colour=GREY)
