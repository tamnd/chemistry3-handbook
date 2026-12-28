"""T4, Chapter 5: a check question about the time at the net"""

import math

from _t4_05 import curve, figure, FULL, mark, page, plot, RIGHT, says, words

H = 2.55


@figure("t4-05-check-too-slow", size=(FULL, H), kind="graph", aspect="auto",
        alt="The curve of the figure before with three marked points: A at the top at 0.9 milliseconds, B at 0.3 milliseconds on the steep part, and C at 1.9 milliseconds on the falling part.")
def f(c):
    page(c, FULL, H)
    def got(t):
        return 100 * 5 / 4.95 * (math.exp(-0.05 * t) - math.exp(-5 * t))


    at = plot(c, (1.4, 1.7, 12.6, 5.45), (0, 4), (0, 100), (0, 1, 2, 3, 4), (0, 25, 50, 75, 100), "time at the net in milliseconds", "NO that comes out, percent of the ammonia")
    curve(c, at, got, 0, 4, RIGHT, 2.0, n=200)
    for t, name, dx, dy in ((0.93, "A", 0, 0.38), (0.32, "B", 0.4, -0.15), (1.86, "C", 0, 0.38)):
        x, y = at(t, got(t))
        mark(c, x, y, r=0.1)
        words(c, x + dx, y + dy, name)
    says(c, 13.3, 0.3, "model with two speeds that we chose")
