"""T1, Chapter 10, Section 2. A dye is washed out of a pool. The reader finds the mean time in two ways."""

from _t1_10 import FULL, GREY, SALT, curve, dot, figure, math, page, plot, poly, words

H = 3.1
TAU = 5


@figure("t1-10-check-mean-time", size=(FULL, H), kind="graph",
        alt="The concentration of a dye in milligrams in a litre against the time from 0 to 16 hours. It starts at 8.0 and falls fast at first and then more slowly: 5.4 at 2 hours, 2.9 at 5 hours, 1.1 at 10 hours and 0.4 at 15 hours. A dashed straight line touches the curve at its start and meets the axis of time at 5 hours.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.1, 11.6, 6.7), (0, 16.5), (0, 8.5), range(0, 17, 2), range(0, 9, 2), "Time, h", "Dye, mg/L", grid=True)
    curve(c, at, lambda t: 8 * math.exp(-t / TAU), 0, 16, SALT)
    poly(c, at, [(0, 8), (5, 0)], GREY, width=1.1, dash="dashed")
    dot(c, at(0, 8), SALT)
    words(c, at(7, 0)[0], at(0, 6.6)[1], "V = 60 m³", pos="right")
    words(c, at(7, 0)[0], at(0, 5.7)[1], "mean time = ?", pos="right", colour=SALT)
