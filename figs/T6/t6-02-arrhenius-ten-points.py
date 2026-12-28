"""T6, Chapter 2, fig:rfd-arrhenius-ten-points. Ten constants evenly spaced from 305 to 335 K with a random error of 5 percent (random.Random(1)), the line through them, and the fan of one error of slope and height."""

import math
import random

from _t6 import A, curve, page, plot, ring, says, words
from _t6_02 import GAS, band, line, same, whisker

from chb.figlib import FULL, figure


@figure("t6-02-arrhenius-ten-points", size=(FULL, 3.6), kind="graph",
        alt="The logarithm of k against 1000 over T. Ten rings with small error bars from 335 to 305 K lie close to a line. The fan "
            "of possible lines is narrow at the points and opens a little on both sides.")
def views(c):
    page(c, FULL, 3.6)
    rnd = random.Random(1)
    Ts = [305 + 30 * i / 9 for i in range(10)]
    k = lambda T: math.log(0.0100) - 60 / GAS * (1 / T - 1 / 315)
    rows = [(1000 / T, k(T) + rnd.gauss(0, 0.05)) for T in Ts]
    s, foot, sxx = line(rows)
    err = 0.05 / math.sqrt(sxx) * 1000 * GAS
    same(err, 1.4, 1)
    assert abs(-s * 1000 * GAS - 60) < 2 * err, -s * 1000 * GAS
    m = sum(u for u, _ in rows) / 10
    off = lambda u: 2 * 0.05 * math.sqrt(1 / 10 + (u - m) ** 2 / sxx)
    f = lambda u: foot + s * u
    at = plot(c, (1.6, 1.5, 12.6, 7.4), (2.88, 3.36), (-6.0, -2.4), (2.9, 3.0, 3.1, 3.2, 3.3), (-6, -5, -4, -3), "1000/T, with T in kelvins", "", tick=lambda u: f"{u:.1f}", ytick=lambda v: str(v).replace("-", "−"))
    band(c, at, 2.9, 3.34, lambda u: f(u) - off(u), lambda u: f(u) + off(u), colour=A, share=0.8)
    curve(c, at, f, 2.9, 3.34, colour=A, width=1.2)
    for u, v in rows:
        whisker(c, at(u, v - 0.05), at(u, v + 0.05), r=0.09, width=0.9)
        ring(c, *at(u, v), r=0.06)
    y = at(0, -2.4)[1]
    c.segment((1.6, y), (12.6, y), color="ink", width=0.8)
    for T in (300, 305, 315, 325, 335, 340):
        p = at(1000 / T, -2.4)
        c.segment(p, (p[0], p[1] + 0.1), width=0.8)
        words(c, p[0], p[1] + 0.32, f"{T} K")
    words(c, *at(2.89, -5.3), "ln k, with k in 1/min", pos="right", colour="mutedtext")
    words(c, *at(2.89, -5.68), "fan: two errors on each side", pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "invented constants")
