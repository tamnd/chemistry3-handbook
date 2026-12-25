"""O3, Chapter 8, fig:kie-many. One, two and three steps that lead to the same height on a line of factors."""

import math

from _o3_08 import FILL, GREY, HEAVY, figure, page, say, tint
@figure("o3-08-many-protons-one-number", size=(4.77, 2.55), aspect="auto", kind="graph",
        alt="Three stairs that end at the same height, 2.97. The first has one step of 2.97, the second two steps of 1.72 each, the third three steps "
            "of 1.44 each.")
def many(c):
    page(c, 4.77, 2.55)
    y0, up = 1.0, 4.3 / math.log(2.97)
    top = y0 + 4.3
    c.segment((1.3, y0), (11.8, y0), color="ink", width=1.0)
    c.segment((1.3, top), (11.8, top), color=GREY, width=0.9, dash="dashed")
    c.text((1.2, y0), "$1$", pos="left")
    c.text((1.2, top), "$2.97$", pos="left")
    for k, (n, t) in enumerate(((1, "one proton"), (2, "two protons"), (3, "three protons"))):
        x, one = 1.7 + 3.4 * k, 2.97 ** (1 / n)
        w = 2.7 / n
        for j in range(n):
            a, b = y0 + up * math.log(one) * j, y0 + up * math.log(one) * (j + 1)
            c.polygon([(x + w * j, y0), (x + w * (j + 1), y0), (x + w * (j + 1), b), (x + w * j, b)], fill=tint(HEAVY, 0.86), color=None, layer=FILL)
            c.path([(x + w * j, a), (x + w * j, b), (x + w * (j + 1), b)], color=HEAVY, width=1.5)
            c.text((x + w * (j + 0.5), (a + b) / 2), f"${one:.2f}$" if n == 1 else f"$\\times {one:.2f}$", color="ink")
        say(c, x + 1.35, 0.5, t)
    say(c, 0.1, 5.95, "a factor for each step", "mutedtext", "right")
