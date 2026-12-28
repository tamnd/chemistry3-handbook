"""P5, Chapter 14, fig:unk-floor. A bent floor that looks like a wide band, before and after the floor is taken away."""

import math

from _p5_14 import BROWN, CO_B0, CO_B1, FULL, Frame, base, figure, page, say, says, seen, side, straight

H = 2.6
TEETH = straight(2143.27, CO_B0, CO_B1, top=30)


def floor(v):
    return 92 - 34 * math.exp(-((v - 2380) / 260) ** 2)


@figure("p5-14-floor-that-bends", size=(FULL, H), kind="graph",
        alt="Left: a curve from 1900 to 2700 that sinks to a wide valley near 2380, with a comb of fine teeth near 2143 on its flank. A dashed curve goes along its upper edge. Right: the same curve divided by the dashed one. It is flat, and only the teeth are left.")
def draw(c):
    page(c, FULL, H)
    for k, words in enumerate(("as it comes from the machine", "divided by the floor")):
        f = Frame(c, (1900, 2700), (0, 105), (1.2 + 6.4 * k, 1.05, 6.4 + 6.4 * k, 5.3))
        c.path([f(1900 + 0.8 * i, 10 ** -(0.12 * seen(TEETH, 1900 + 0.8 * i, 2.4)) * (100 if k else floor(1900 + 0.8 * i))) for i in range(1001)], width=0.6)
        if not k:
            c.path([f(1900 + 8 * i, floor(1900 + 8 * i) + 3) for i in range(101)], color=BROWN, width=1.2, dash="dashed")
            say(c, *f(2380, 72), "the floor", pos="center", color=BROWN)
        base(c, f, "", range(2000, 2701, 200))
        side(c, f, "", (0, 50, 100), over=0.35)
        say(c, 3.8 + 6.4 * k, 6.05, words, pos="center")
    say(c, 0.1, 0.25, "light in \\% against the wavenumber in cm⁻¹", color="mutedtext")
    says(c, 13.3, 0.25, "calculated, with an invented floor")
