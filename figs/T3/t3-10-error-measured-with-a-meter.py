"""T3, Chapter 10, fig:lca-wrong-meter. A dial with one hand, and a dial with a hand for each choice."""

import math

from _t3 import GREY, WRONG, cross, hook, page, says, words
from _t3_10 import SHIRT, shirt

from chb.figlib import figure


@figure("t3-10-error-measured-with-a-meter", size=(5.3, 3.0), kind="drawing",
        alt="Two dials from 0 to 8 kilograms. The left one has one hand at 4.26. The right one has five hands: 3.35 to the shop, 3.6 with a line for drying, 4.26, 5.5 from another study, 6.70 on another grid.")
def fig(c):
    page(c, 5.3, 3.0)
    line = sum(shirt(line=True))
    assert round(line, 2) == 3.60
    for x, title, hands in ((3.4, "how it is told", [sum(SHIRT)]), (10.1, "how it is", [SHIRT[0], line, sum(SHIRT), 5.5, sum(shirt(0.702))])):
        y, r = 2.5, 2.7
        c.path([(x + r * math.cos(math.pi * i / 40), y + r * math.sin(math.pi * i / 40)) for i in range(41)], width=1.4)
        c.segment((x - r, y), (x + r, y), width=1.4)
        for v in range(9):
            a = math.pi * (1 - v / 8)
            c.segment((x + (r - 0.2) * math.cos(a), y + (r - 0.2) * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a)), width=1.0)
            if v % 2 == 0:
                words(c, x + (r + 0.35) * math.cos(a), y + (r + 0.3) * math.sin(a), str(v))
        for v in hands:
            a = math.pi * (1 - v / 8)
            c.arrow((x, y), (x + (r - 0.35) * math.cos(a), y + (r - 0.35) * math.sin(a)), color=WRONG if len(hands) == 1 else "ink", width=1.6)
        c.circle((x, y), 0.12, fill="ink", color="ink", width=0.5)
        words(c, x, 6.9, title)
    cross(c, 1.2, 6.9)
    hook(c, 8.4, 6.9)
    words(c, 3.4, 1.8, "4.26 kg", colour=WRONG)
    words(c, 10.1, 1.8, "one hand for each choice")
    says(c, 13.2, 0.55, "computed by us; the hand at 5.5 is from a study")
