"""I2, Chapter 10, fig:stb-chips-result. The game of the lab, played 1000 times by the program with a fixed seed: six metals, six fields, each
throw turns one field over. Dots: the count of ways, C(6, n)/64."""
import math
import random

from _i2 import STRUT, page
from _i2_10 import Frame

from chb.figlib import FULL, figure, tint

H = 2.6
BLUE, DOT = "#1D4ED8", "#B45309"


def games(times=1000, throws=72, seed=10):
    """The chips on each metal after each game: a throw turns one of the 36 fields over."""
    rnd, count = random.Random(seed), [0] * 7
    for _ in range(times):
        full = [[False] * 6 for _ in range(6)]
        for _ in range(throws):
            m, k = rnd.randrange(6), rnd.randrange(6)
            full[m][k] = not full[m][k]
        for row in full:
            count[sum(row)] += 1
    return [100 * v / sum(count) for v in count]


@figure("i2-10-chips-result", size=(FULL, H), aspect="auto", kind="graph",
        alt="Bars for the metals with 0 to 6 chips, out of 100: about 2, 9, 23, 31, 23, 9 and 2. A dot on each bar shows the count of ways, which is "
            "nearly the same.")
def result(c):
    page(c, FULL, H)
    got, ways = games(), [100 * math.comb(6, n) / 64 for n in range(7)]
    assert max(abs(a - b) for a, b in zip(got, ways)) < 1.5 and round(ways[3]) == 31
    f = Frame(c, 1.5, 0.95, 9.9, 5.8, (-0.6, 6.6), (0, 35))
    f.axes(range(7), [0, 10, 20, 30], xname="chips on the metal", yname="metals out of 100")
    for n in range(7):
        p, q = f.x(n - 0.32), f.x(n + 0.32)
        c.polygon([(p, f.low), (q, f.low), (q, f.y(got[n])), (p, f.y(got[n]))], fill=tint(BLUE, 0.7), color=BLUE, width=0.9)
        c.circle(f.at(n, ways[n]), 0.1, fill=DOT, color="white", width=0.8)
    c.polygon([(10.3, 4.02), (10.7, 4.02), (10.7, 4.38), (10.3, 4.38)], fill=tint(BLUE, 0.7), color=BLUE, width=0.9)
    c.text((10.85, 4.2), STRUT + "1000 games", pos="right", gap=0)
    c.circle((10.5, 3.4), 0.1, fill=DOT, color="white", width=0.8)
    c.text((10.85, 3.4), STRUT + "count of ways", pos="right", gap=0)
