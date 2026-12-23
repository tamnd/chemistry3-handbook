"""S13, Chapter 6, fig:tea-pull-is-not-shared. Wrong: the pull as a cake. Right: each electron feels the whole nucleus."""

import math

from _s13 import ELECTRON, PROTON, electron, page
from _s13_06 import PRICES, core, cross, hook

from chb.figlib import FULL, figure, tint

NA = PRICES["Na"]
assert round(NA[0] * 11 / 10, 1) == 5.7            # a shared pull: ten eaters in place of eleven


@figure("s13-06-pull-is-not-shared", size=(FULL, 2.9), kind="drawing",
        alt="Left, crossed out: the pull of the nucleus as a cake that is cut into eleven pieces, one piece for each electron. "
            "Right, with the sign for right: a nucleus with 11 plus and electrons around it. An arrow of full length goes from each "
            "electron toward the nucleus. No arrow gets shorter because there are others.")
def shared(c):
    page(c, FULL, 2.9)
    x, y, r = 3.1, 3.9, 1.75
    c.circle((x, y), r, color=PROTON, width=1.0, fill=tint(PROTON, 0.85))
    for k in range(11):
        a = 2 * math.pi * k / 11 + 0.2
        c.segment((x, y), (x + r * math.cos(a), y + r * math.sin(a)), color=PROTON, width=0.8)
        b = a + math.pi / 11
        electron(c, x + 1.25 * r * math.cos(b), y + 1.25 * r * math.sin(b), 0.13)
    cross(c, 0.55, 6.6, 0.28)
    c.text((1.1, 6.6), "Wrong: eleven pieces of a cake", pos="right", gap=0)
    c.text((x, 0.75), "fewer electrons, larger pieces")
    x = 10.0
    for k in range(6):
        a = 2 * math.pi * k / 6 + 0.35
        p = (x + 2.1 * math.cos(a), y + 2.1 * math.sin(a))
        electron(c, *p, 0.15)
        c.arrow((x + 1.9 * math.cos(a), y + 1.9 * math.sin(a)), (x + 0.62 * math.cos(a), y + 0.62 * math.sin(a)), color=ELECTRON, width=1.7)
    core(c, x, y, 11, r=0.46)
    hook(c, 7.5, 6.6, 0.28)
    c.text((8.05, 6.6), "Right: the whole pull for each", pos="right", gap=0)
    c.text((x, 0.75), "6 of the 11 electrons are drawn")
