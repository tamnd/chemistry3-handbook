"""P3, Chapter 10, fig:mix-same-mu-two-zeros. One level of the chemical potential above and below two zeros."""

import math

from _p3 import GIBBS, page
from _p3_10 import HENRY, K_HENRY, P_CHLOROFORM, R, T, lines

from chb.figlib import WIDE, figure

H = 3.0
ACTIVITIES = [round(111.6 / p, 3) for p in (P_CHLOROFORM, K_HENRY)]      # 0.381 and 0.754, as in the example
RAOULT, HENRYS = (R * T / 1000 * math.log(a) for a in ACTIVITIES)
assert (round(RAOULT, 2), round(HENRYS, 2)) == (-2.47, -0.72)
assert round(HENRYS - RAOULT, 2) == 1.75


@figure("p3-10-same-mu-two-zeros", size=(WIDE, H), kind="graph",
        alt="Three levels of the chemical potential of chloroform. At the top the pure liquid, the zero of Raoult's line. 1.75 kilojoules per mole lower, the "
            "zero of Henry's line. At the bottom the mixture, 2.47 below the first zero and 0.72 below the second.")
def zeros(c):
    page(c, WIDE, H)
    s = 1.95
    mix = 1.2
    y1, y2 = mix - s * RAOULT, mix - s * HENRYS
    c.path([(0.6, 0.5), (0.6, 7.0)], arrow="->", width=0.9)
    c.text((0.75, 6.95), r"$\mu$, kJ/mol apart", pos="right")
    c.segment((0.6, mix), (7.3, mix), color=GIBBS, width=2.4)
    c.text((7.4, mix), "in the glass", pos="right", color=GIBBS)
    c.segment((0.6, y1), (7.3, y1), color="muted", width=1.3, dash="dashed")
    lines(c, (7.4, y1), ("zero 1: the", "pure liquid"), "right", "mutedtext")
    c.segment((0.6, y2), (7.3, y2), color=HENRY, width=1.3, dash="dashdotted")
    lines(c, (7.4, y2), ("zero 2: only", "strangers around"), "right", HENRY)
    c.arrow((1.6, y1 - 0.08), (1.6, mix + 0.1), color="mutedtext", width=1.2)
    c.text((1.75, 3.55), r"$RT\ln 0.381 = -2.47$", pos="right", color="mutedtext")
    c.arrow((5.0, y2 - 0.08), (5.0, mix + 0.1), color=HENRY, width=1.2)
    c.text((4.85, (y2 + mix) / 2), r"$RT\ln 0.754 = -0.72$", pos="left", color=HENRY)
    c.arrow((6.6, y1 - 0.08), (6.6, y2 + 0.08), color="ink", width=0.9, both=True)
    c.text((6.5, (y1 + y2) / 2 + 0.5), "1.75", pos="left")
