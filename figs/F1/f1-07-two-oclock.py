"""F1, Chapter 7, fig:req-two-oclock. What the two half-lives tell at eight and at two o'clock, and what they leave open."""

import math

from _f1_07 import A, B, K1, K2

from chb.figlib import FULL, figure, tint

MO, TC = 100 * math.exp(-6 * K1), 100 * math.exp(-6 * K2)
assert (round(MO), round(TC)) == (94, 50)


@figure("f1-07-two-oclock", size=(FULL, 2.3), kind="drawing",
        alt="Three pairs of bars for eight and two o'clock. The molybdenum on the column: 100 and 94. The technetium in the bottle: 100 and 50. "
            "The technetium on the column: 0 and a dashed bar with a question mark.")
def two_oclock(c):
    for x, name, where, colour, first, second in ((0, "molybdenum", "on the column", A, 100, MO), (7.2, "technetium", "in the bottle", B, 100, TC), (14.4, "technetium", "on the column", B, 0, None)):
        c.segment((x, 0), (x + 5.2, 0), width=1.0)
        for i, v in enumerate((first, second)):
            u = x + 0.6 + 2.3 * i
            if v is None:
                c.polygon([(u, 0), (u + 1.7, 0), (u + 1.7, 4.0), (u, 4.0)], fill="white", color=colour, width=1.2, dash="dashed")
                c.text((u + 0.85, 1.8), "?", pos="center", size="large", color=colour)
            else:
                if v:
                    c.polygon([(u, 0), (u + 1.7, 0), (u + 1.7, v / 25), (u, v / 25)], fill=tint(colour, 0.55), color=colour, width=1.0)
                c.text((u + 0.85, v / 25 + 0.12), f"{v:.0f}", pos="above", gap=0, color=colour)
            c.text((u + 0.85, -0.2), ("8 o'clock", "2 o'clock")[i], pos="below", gap=0, size="small")
        c.text((x + 2.6, 6.0), name, pos="center", color=colour)
        c.text((x + 2.6, 5.3), where, pos="center", size="small")
    c.view(-0.3, 20.0, -0.9, 6.4)
