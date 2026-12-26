"""P5, Chapter 5, fig:hcl-three-to-one. One hundred molecules with their two kinds of chlorine."""

import random

from _p5_05 import FULL, GREY, MARKED, SHARE37, STATE0, figure, page, say, says, tint

H = 2.6


@figure("p5-05-three-to-one", size=(FULL, H), kind="particles",
        alt="One hundred small molecules in five rows of twenty. In 76 of them the chlorine is a pale disc, in 24 it is a dark ring with a heavy edge. Below, the two signs with their names and numbers.")
def draw(c):
    page(c, FULL, H)
    n = round(100 * SHARE37 / (1 + SHARE37))
    assert n == 24
    heavy = set(random.Random(11).sample(range(100), n))
    for k in range(100):
        one(c, 0.75 + 0.62 * (k % 20), 5.75 - 0.88 * (k // 20), k in heavy)
    one(c, 2.2, 0.85, False)
    say(c, 2.65, 0.85, "76 with ³⁵Cl")
    one(c, 6.4, 0.85, True)
    say(c, 6.85, 0.85, "24 with ³⁷Cl", color=MARKED)
    says(c, 13.2, 0.85, "drawn")


def one(c, x, y, heavy):
    c.segment((x - 0.22, y - 0.18), (x, y), color=GREY, width=1.6)
    c.circle((x - 0.22, y - 0.18), 0.075, color=GREY, width=0.8, fill="white")
    c.circle((x, y), 0.17, color=MARKED if heavy else STATE0, width=2.0 if heavy else 0.8, fill=tint(MARKED, 0.75) if heavy else tint(STATE0, 0.88))
    if heavy:
        c.circle((x, y), 0.05, color=MARKED, width=0.6, fill=MARKED)
