"""F3, Chapter 8, fig:two-squares-of-scatter. The squares of two standard deviations as areas; their ratio is F."""

import math

from _f3_08 import AIR, COMPOUNDS, FROM_AIR, GAP, MADE, deviation, p_of_f, tint

from chb.figlib import WIDE, figure

S1, S2 = 1000 * deviation(COMPOUNDS), 1000 * deviation(FROM_AIR)
F = (S1 / S2) ** 2
assert f"{F:.0f}" == "93" and 46500 < 1 / (2 * p_of_f(F, 7, 6)) < 47500


@figure("f3-08-squares-of-scatter", size=(WIDE, 1.9), kind="drawing",
        alt="A large square with the side 1.38 milligrams. To its right a tiny square with the side 0.14 milligrams, inside a dashed "
            "square that has about 8 times its area. The large square has 93 times the area of the tiny one.")
def squares_of_scatter(c):
    k = 2.6
    a, b, d = S1 * k, S2 * k, S2 * math.sqrt(8.26) * k
    c.path([(0, 0), (a, 0), (a, a), (0, a)], closed=True, fill=tint(MADE, 0.7), color=MADE, width=0.8)
    c.text((a / 2, a / 2 + 0.25), "compounds", pos="center", color=MADE)
    c.text((a / 2, a / 2 - 0.3), "$s_1^2$", pos="center", color=MADE)
    x = a + 1.2
    c.path([(x, 0), (x + d, 0), (x + d, d), (x, d)], closed=True, color=GAP, width=0.8, dash="dashed")
    c.path([(x, 0), (x + b, 0), (x + b, b), (x, b)], closed=True, fill=tint(AIR, 0.2), color=AIR, width=0.6)
    c.text((x + d, 0.2), "air, $s_2^2$", pos="right", color=AIR, gap=4)
    c.text((x + d, d - 0.1), "limit, $8.26\\,s_2^2$", pos="right", color=GAP, gap=4)
    c.text((x - 0.1, a - 0.35), "$F = 93$", pos="right")
