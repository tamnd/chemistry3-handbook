"""T1, Chapter 10, Section 2. The curve of the washed tank, with the straight line of the first moment."""

from _t1_10 import FULL, GREY, SALT, curve, dot, figure, math, page, plot, poly, words

H = 3.2


@figure("t1-10-washout-curve", size=(FULL, H), kind="graph",
        alt="The salt in the tank in percent of the start against the time from 0 to 80 minutes. The curve falls from 100 percent to 37 percent at 20 minutes, one mean time, to 14 percent at 40 and to 5 percent at 60 minutes. A dashed straight line with the slope of the first moment reaches zero at 20 minutes.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.1, 10.9, 6.9), (0, 85), (0, 105), (0, 20, 40, 60, 80), (0, 20, 40, 60, 80, 100), "Time, min", "Salt, percent of the start", grid=True)
    curve(c, at, lambda t: 100 * math.exp(-t / 20), 0, 84, SALT)
    poly(c, at, [(0, 100), (20, 0)], GREY, width=1.2, dash="dashed")
    for k, s in ((1, r"37 \% after one mean time"), (2, r"14 \% after two"), (3, r"5 \% after three")):
        v = 100 * math.exp(-k)
        dot(c, at(20 * k, v), SALT)
        words(c, at(20 * k + 1.5, 0)[0], at(0, v + 6)[1], s, pos="right", colour=SALT)
    words(c, at(13, 0)[0], at(0, 86)[1], "if it went on like in the first moment", pos="right", colour=GREY)
    c.segment((at(12.5, 0)[0], at(0, 86)[1]), at(5.2, 76), color="muted", width=0.6)
