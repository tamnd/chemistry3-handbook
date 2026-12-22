"""P2, Chapter 10, fig:sto-q-over-k. The saturation ratio on a log axis with five waters."""

import math

from _p2_10 import K1, K2, KSP, MARK, STONE, tint

from chb.figlib import BACK, FULL, figure

K = 10 ** -9.75


def river(ca, hco3, ph):
    return ca * K2 * hco3 / 10 ** -ph / KSP


AMAZON, MISSISSIPPI = river(1.07e-4, 3.11e-4, 6.5), river(0.948e-3, 1.852e-3, 7.4)
TAP = 5.0e-4 * 5.6e-4 / 1.8e-10
assert round(AMAZON, 4) == 0.0015 and round(MISSISSIPPI, 2) == 0.62 and round(TAP, -2) == 1600 and K1 > K2
POINTS = ((AMAZON, "the Amazon", 1), (MISSISSIPPI, "the Mississippi", 2), (1.0, "water over silver chloride", 3),
          (1.54, "urine, people with stones", 2), (TAP, "tap water with a drop of silver nitrate", 1))


@figure("p2-10-q-over-k", size=(FULL, 2.3), kind="graph",
        alt="A flat log axis of the saturation ratio from 0.001 to 10000. The part below 1 is pale blue and says the solid "
            "dissolves, the part above 1 is sand and says the solid can form. Points: the Amazon 0.0015, the Mississippi "
            "0.62, water over silver chloride 1, urine of people with stones 1.5, tap water with a drop of silver nitrate 1600.")
def q_over_k(c):
    def x(w):
        return 0.8 + 3.4 * (math.log10(w) + 3)

    a, m, b = x(1e-3), x(1), x(1e4)
    c.path([(a, 0), (m, 0), (m, 1.3), (a, 1.3)], closed=True, color=None, fill=tint("#7FA9C9", 0.6), layer=BACK)
    c.path([(m, 0), (b, 0), (b, 1.3), (m, 1.3)], closed=True, color=None, fill=tint(STONE, 0.3), layer=BACK)
    c.text(((a + m) / 2, 0.65), "the solid dissolves")
    c.text(((m + b) / 2, 0.65), "the solid can form")
    c.segment((a, 0), (b, 0), width=1.0)
    for k in range(-3, 5):
        t = x(10.0 ** k)
        c.segment((t, 0), (t, -0.2), width=0.8)
        c.text((t, -0.65), "1" if k == 0 else f"{10.0 ** k:g}")
    c.text(((a + b) / 2, -1.6), "saturation ratio")
    c.segment((m, 0), (m, 1.3), width=1.6)
    for w, words, level in POINTS:
        t, y = x(w), 1.55 + 1.15 * level
        c.segment((t, 0), (t, y), color=MARK, width=0.8)
        c.circle((t, 0), 0.16, color=None, fill=MARK)
        left = words in ("the Mississippi", "tap water with a drop of silver nitrate")
        c.text((t + (-0.15 if left else 0.15), y), words, pos="left" if left else "right", gap=0, color=MARK)
