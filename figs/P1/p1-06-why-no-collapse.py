"""P1, Chapter 6, fig:orb-why-no-collapse. An electron near a proton: the energy of the pull, the energy of motion of a wave
whose length is the way round, 2 pi r, and their sum. The lowest point of the sum lies at the radius of Bohr."""

import math

from _p1_06 import A0, H, ME, NEG, QE, RYD
from _p1_06b import BROWN

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

COST = (H / (2 * math.pi)) ** 2 / (2 * ME) / QE * 1e24          # eV pm^2
PULL = 1439.964                                                  # eV pm


def cost(r):
    return COST / r ** 2


def pull(r):
    return -PULL / r


def total(r):
    return cost(r) + pull(r)


low = min(range(200, 3000), key=lambda k: total(k / 10)) / 10
assert abs(low - A0) < 0.1 and abs(total(A0) + RYD) < 1e-3
assert [round(total(r)) for r in (20, 30, 40, 80, 106, 200)] == [23, -6, -12, -12, -10, -6]
assert round(cost(A0), 1) == 13.6 and round(pull(A0), 1) == -27.2


@figure("p1-06-why-no-collapse", size=(WIDE, 2.9), kind="energy-profile", aspect="auto",
        alt="Three curves of energy in electronvolts against the distance from the nucleus from 0 to 250 picometres. The cost "
            "of the small room is positive and climbs steeply near the nucleus. The energy of the pull is negative and "
            "falls toward the nucleus. Their sum has its lowest point, minus 13.6 electronvolts, at 53 picometres; to the "
            "left of it the sum shoots up.")
def why_no_collapse(c):
    f = ph.Frame(c, (0, 250), (-50, 50), box=(0, 0, 8.6, 5.0))
    f.axes("", "", xticks=(0, 50, 100, 150, 200, 250), yticks=(-40, -20, 0, 20, 40))
    c.segment(f(0, 0), f(250, 0), color="muted", width=0.6)
    c.text((4.3, -0.42), "distance from the nucleus in pm", pos="below", gap=3)
    c.text((0, 5.0), "energy in eV", pos="above right", gap=4)
    f.curve(cost, math.sqrt(COST / 50), 250, color=BROWN, width=1.2, dash="dashed")
    f.curve(pull, PULL / 50, 250, color=NEG, width=1.2, dash="dashed")
    a = next(k / 10 for k in range(100, 400) if total(k / 10) < 50)
    f.curve(total, a, 250, color="ink", width=1.8)
    p = f(A0, total(A0))
    c.points([p], color="ink", r=2.6)
    c.segment(p, f(A0, -50), color="ink", width=0.5, dash="dotted")
    c.text(f(56, -44), "53 pm", pos="right", gap=2, size="footnotesize")
    c.text(f(56, 18), "cost of the small room", pos="right", gap=2, color=BROWN)
    c.text(f(56, -31), "pull of the nucleus", pos="right", gap=2, color=NEG)
    c.text(f(56, -6), "sum of both", pos="right", gap=2)
