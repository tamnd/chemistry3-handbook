"""O2, Chapter 11, fig:dzn-carbon-beside. A plus, a minus and a single electron on the carbon atom beside a ring, each in four drawings."""

from _o2 import page
from _o2_11 import IN, OUT, CENTRE, Ring, group, heading, ion, minus, one, plus, same, say

from chb.figlib import FULL, figure

H = 3.6
B = 0.5


@figure("o2-11-carbon-beside-the-ring", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three rows with four drawings each. In every row the first drawing is a ring with CH2 on it, and the CH2 has the sign. In the other three the CH2 is joined to the ring by a double bond, and the sign is on place 2, on place 4 and on place 6. The sign is a plus in the first row, a minus in the second and a single electron in the third.")
def beside(c):
    page(c, FULL, H)
    marks = ((plus, "a plus", IN), (minus, "a minus", OUT), (lambda c, p: one(c, p, CENTRE, 0.075), "one electron", CENTRE))
    for n, (sign, words, colour) in enumerate(marks):
        y = 7.35 - 2.9 * n
        heading(c, 0.15, y, words, colour, pos="right")
        for k in range(4):
            x = 3.75 + 2.75 * k
            if k == 0:
                r = Ring(c, x, y, B)
                p = r.guest(1, "CH2", "ink")
                sign(c, p + (0.62, 0.2))
            else:
                place, double = ion(1)[k - 1]
                r = Ring(c, x, y, B, double)
                r.guest(1, "CH2", "ink", double=True)
                sign(c, r[place] + 0.28 * r.unit(place))
                same(c, x - 1.42, y, 0.42)
    for k, words in enumerate(("beside the ring", "on 2", "on 4", "on 6")):
        say(c, 3.75 + 2.75 * k, 0.2, words)
