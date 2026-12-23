"""S14, Chapter 4, fig:shr-twelve-around-sulfur. SF6 as a Lewis structure with six lines."""

import math

from _s14_04 import Dots, draw, page, words
from chb.figlib import HALF, figure

RING = [(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in (90, 30, -30, -90, -150, 150)]
SF6 = Dots([("S", 0, 0), *(("F", x, y) for x, y in RING)], {(0, k): 1 for k in range(1, 7)}, [0] + [6] * 6)
assert SF6.brought == SF6.drawn == 48 and SF6.around(0) == 12 and all(SF6.around(k) == 8 for k in range(1, 7))


@figure("s14-04-twelve-around-sulfur", size=(HALF, 1.75), kind="drawing",
        alt="S in the middle with six lines to six F in a ring. Each F has three lone pairs, and sulfur has none.")
def twelve(c):
    page(c, HALF, 1.75)
    draw(c, SF6, (3.3, 2.5), bond=1.2)
    words(c, (3.3, 0.35), "six lines, twelve electrons", colour="muted", size="footnotesize")
