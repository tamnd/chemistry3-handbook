"""P3, Chapter 5, fig:low-problem-back. The entropy of an invented substance, with two tangents."""

import math

from _p3_05 import ENTROPY, WORK, curve, dot, draw, page, physics, top, words

from chb.figlib import WIDE, figure

B = 250000


def cold(T):
    return 50 / 3 * math.log((T**3 + B) / B)


def hot(T):
    return cold(200) + 40 + 80 * math.log(T / 200)


@figure("p3-05-problem-hot-end", size=(WIDE, 3.1), aspect="auto", kind="graph",
        alt="Entropy against temperature from 0 to 300 K. The curve starts flat at zero, passes 27 at 100 K and 58 at 200 K, jumps there to 98 and climbs to 131 at 300 K. Dashed tangents touch the curve at 100 K and at 250 K.")
def hot_end(c):
    page(c, WIDE, 3.1)
    f = physics.Frame(c, (0, 308), (0, 148), box=(1.1, 1.1, 10.5, 7.0))
    f.axes("", "", "", "", xticks=(0, 50, 100, 150, 200, 250, 300), yticks=(0, 20, 40, 60, 80, 100, 120, 140))
    assert (round(cold(100), 1), round(cold(200), 1), round(hot(250), 1), round(hot(300), 1)) == (26.8, 58.3, 116.1, 130.7)
    draw(c, f, [*curve(cold, 0, 200), *curve(hot, 200, 300, 90)], ENTROPY)
    for T, y, k, d0, d1 in ((100, cold(100), 0.40, 60, 80), (250, hot(250), 0.32, 90, 45)):
        draw(c, f, [(T - d0, y - k * d0), (T + d1, y + k * d1)], WORK, 1.1, "dashed")
        dot(c, f(T, y), WORK, 0.09)
    words(c, *f(207, 78), "40", ENTROPY, pos="right")
    top(c, 7.45, r"$S_\mathrm{m}$ \strut in J/(mol K)")
    words(c, 5.8, 0.35, "temperature in K")
