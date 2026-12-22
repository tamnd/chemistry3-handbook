"""P2, Chapter 9, fig:buf-recipe-test. Two computed values and the measured one for the standard of 1961, at 25 and at 38 °C."""

import math

from _p2_09 import ACID, BASE
from _p2_09_nbs import ACID_1961, BASE_1961, BLOOD, ROOT_1961, STRAIGHT, crowd

from chb.figlib import FULL, figure, tint

RATIO = math.log10(BASE_1961 / ACID_1961)
SIMPLE = (7.742, 7.728)
CROWD = (7.396, 7.374)                                 # from the lines at 25 and 40 °C, as the lab computes them
assert round(7.198 + RATIO, 3) == SIMPLE[0] and abs(7.184 + 0 + RATIO - SIMPLE[1]) < 0.003
assert round(STRAIGHT[0] + STRAIGHT[1] * crowd(ROOT_1961) + RATIO, 3) == CROWD[0]
assert BLOOD[25] == 7.413 and BLOOD[38] == 7.382
S = 30.0                                               # units of the drawing for one step of pH


@figure("p2-09-recipe-test", size=(FULL, 1.7), kind="graph",
        alt="An axis of the pH from 7.3 to 7.8 with two rows. At 25 degrees the simple equation says 7.742, the line with the crowd 7.396, and the "
            "measured value is 7.413. At 38 degrees they are 7.728, 7.374 and 7.382. A band of a tenth of a step shows how far healthy blood moves.")
def recipe_test(c):
    def x(p):
        return S * (p - 7.3)
    c.path([(x(7.35), 0.4), (x(7.45), 0.4), (x(7.45), 4.0), (x(7.35), 4.0)], closed=True, color=None, fill=tint("accent", 0.85))
    c.text((x(7.40), 4.35), "healthy blood", pos="center", color="accent")
    c.segment((x(7.3), 0.4), (x(7.8), 0.4), width=0.9)
    for k in range(6):
        c.segment((x(7.3 + 0.1 * k), 0.4), (x(7.3 + 0.1 * k), 0.22), width=0.9)
        c.text((x(7.3 + 0.1 * k), -0.1), f"{7.3 + 0.1 * k:.1f}", pos="center")
    c.label((x(7.8) + 0.4, 0.4), "\\mathrm{pH}", pos="right", gap=0)
    for y, t, simple, line in ((2.9, 25, SIMPLE[0], CROWD[0]), (1.4, 38, SIMPLE[1], CROWD[1])):
        c.text((-0.5, y), f"{t} °C", pos="left", gap=0)
        c.segment((x(line), y), (x(simple), y), color="light", width=0.8)
        c.point((x(simple), y), color=ACID, r=3.4)
        c.point((x(line), y), color=BASE, r=3.4)
        c.circle((x(BLOOD[t]), y), 0.17, n=24, color="ink", width=1.3, fill="white")
    c.text((x(7.735), 3.55), "simple equation", pos="center", color=ACID)
    c.text((x(7.47), 3.3), "measured, open circle", pos="right", gap=0)
    c.text((x(7.47), 1.8), "with the crowd, dot", pos="right", gap=0, color=BASE)
    c.view(-2.0, 16.6, -0.4, 4.7)
