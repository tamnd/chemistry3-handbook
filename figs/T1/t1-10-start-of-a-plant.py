"""T1, Chapter 10, Section 4. Three stirred tanks in a row, and one tank with the same total volume."""

from _t1_10 import FULL, GREY, IN, OUT, WATER, curve, dot, figure, math, page, plot, words

H = 3.3
TAU = 20


def share(n, t):
    """What comes out behind the tank number n of the row, in percent of the end."""
    x = t / TAU
    return 100 * (1 - math.exp(-x) * sum(x ** k / math.factorial(k) for k in range(n)))


assert all(abs(share(n, t) - 95) < 0.35 for n, t in ((1, 60), (2, 95), (3, 126))) and abs(100 * (1 - math.exp(-3)) - 95) < 0.1


@figure("t1-10-start-of-a-plant", size=(FULL, H), kind="graph",
        alt="What comes out in percent of the end against the time from 0 to 180 minutes. Behind the first tank the curve begins to rise at once and reaches 95 percent after 60 minutes. Behind the second tank it is 95 minutes. Behind the third tank nearly nothing happens for ten minutes, and 95 percent come after 126 minutes. A grey dashed curve for one tank with the same total volume reaches 95 percent only after 180 minutes.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.1, 11.6, 7.1), (0, 185), (0, 108), (0, 20, 60, 95, 126, 180), (0, 50, 95), "Time, min", "Good mixture, percent")
    c.segment(at(0, 95), at(185, 95), color="light", width=0.8)
    for n, colour in ((1, IN), (2, OUT), (3, WATER)):
        t95 = {1: 60, 2: 95, 3: 126}[n]
        curve(c, at, lambda t, n=n: share(n, t), 0, 184, colour)
        c.segment(at(t95, 0), at(t95, 95), color="light", width=0.8)
        dot(c, at(t95, 95), colour)
        u = {1: 16, 2: 42, 3: 58}[n]
        side = -1 if n == 2 else 1            # the 2 stands left of its curve, away from the grey one
        words(c, at(u, 0)[0] + 0.12 * side, at(0, share(n, u))[1] - 0.12 * side, str(n), pos="right" if side > 0 else "left", colour=colour, size="large")
    curve(c, at, lambda t: 100 * (1 - math.exp(-t / 60)), 0, 184, GREY, dash="dashed")
    c.segment(at(180, 0), at(180, 95), color="light", width=0.8)
    dot(c, at(180, 95), GREY)
    words(c, at(98, 0)[0], at(0, 66)[1], "one tank, as large as", pos="right", colour=GREY)
    words(c, at(98, 0)[0], at(0, 58)[1], "all three together", pos="right", colour=GREY)
    words(c, at(77, 0)[0], at(0, 20)[1], "1, 2, 3: behind the first, second, third tank", pos="right")
