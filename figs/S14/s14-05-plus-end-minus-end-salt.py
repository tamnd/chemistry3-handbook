"""S14, Chapter 5, fig:une-plus-end-minus-end-salt. Water around a sodium ion and around a chloride ion, with the signs of its ends."""

import math

from _s14_02 import ion
from _s14_05 import MINUS, PLUS, page, rule, water, words
from chb.figlib import FILL, FULL, figure, tint


@figure("s14-05-plus-end-minus-end-salt", size=(FULL, 2.75), kind="particles",
        alt="Left, a red sodium ion with plus, and six water molecules around it. The red oxygen balls look inward. Right, a larger blue chloride ion with minus and "
            "six water molecules around it. One white hydrogen ball of each looks inward.")
def salt(c):
    page(c, FULL, 2.75)
    for x, plus, r, d in ((3.35, True, 0.55, 1.42), (10.1, False, 0.86, 1.98)):
        y = 3.75
        c.circle((x, y), d + 0.62, fill=tint(PLUS if plus else MINUS, 0.93), color=None, layer=FILL)
        for k in range(6):
            a = 60 * k + (30 if plus else 0)
            p = (x + d * math.cos(math.radians(a)), y + d * math.sin(math.radians(a)))
            # around the minus ion one H of each molecule looks straight inward
            water(c, p, a if plus else a + 180 + 52.25, r=0.32)
        ion(c, x, y, plus, r, "Na^{+}" if plus else "Cl^{-}")
    words(c, (3.35, 0.45), "the minus end, O, looks inward", size="footnotesize", colour=MINUS)
    words(c, (10.1, 0.45), "a plus end, H, looks inward", size="footnotesize", colour=PLUS)
    rule(c, 6.55, 0.4, 6.5)
