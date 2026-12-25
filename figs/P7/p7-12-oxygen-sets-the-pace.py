"""P7, Chapter 12, fig:pou-oxygen-sets-the-pace. Three crossings with one iron line."""

import math

from _p7 import page
from _p7_12 import A1, B1, CEILING, MARK, OXIDIZED, TAKER, current, dissolve, oxygen, rest, say

from chb.figlib import FULL, figure

A3 = -0.118 + B1 * math.log10(0.5)                         # V, where the invented hydrogen line of pH 2 has 1 microampere
ACID = 10 ** ((A3 - A1) / 2 / B1)
assert [round(rest(j), 3) for j in (CEILING, 10 * CEILING, ACID)] == [-0.453, -0.335, -0.382] and round(ACID) == 86


@figure("p7-12-oxygen-sets-the-pace", size=(FULL, 3.2), kind="graph",
        alt="One rising line of iron and three lines that take electrons. Still water: a ceiling at 21.6, crossing at -0.453 volts. Moving water: a ceiling at 216, crossing at -0.335 volts. "
            "Acid of pH 2: a straight line that falls, crossing at 86 and -0.382 volts.")
def pace(c):
    page(c, FULL, 3.2)
    f = current(c, (1.6, 1.2, 12.9, 7.2), yr=(-1, 4), yt=(-1, 0, 1, 2, 3, 4))
    f.curve(c, dissolve, -0.7, 0.5, color=OXIDIZED, width=1.9)
    for j in (CEILING, 10 * CEILING):
        f.curve(c, lambda e, j=j: oxygen(e, j), -0.7, 0.5, color=TAKER, width=1.6, dash="dashed")
    f.curve(c, lambda e: 10 ** ((A3 - e) / B1), -0.62, 0.5, color="#0F766E", width=1.6, dash="dotted")
    for j in (CEILING, 10 * CEILING, ACID):
        c.circle(f.at(rest(j), j), 0.12, color="accent", fill="accent", layer=MARK)
    say(c, f.at(-0.05, 10 * CEILING * 1.1), "moving water, 216", pos="above", gap=2, color=TAKER)
    say(c, f.at(-0.1, CEILING * 1.1), "still water, 21.6", pos="above", gap=2, color=TAKER)
    say(c, f.at(-0.23, 4), "acid, pH 2", pos="left", gap=8, color="#0F766E")
    say(c, f.at(-0.19, 2500), "iron", pos="right", gap=6, color=OXIDIZED)
    say(c, f.at(rest(ACID) + 0.03, ACID), "86", pos="right", gap=3)
