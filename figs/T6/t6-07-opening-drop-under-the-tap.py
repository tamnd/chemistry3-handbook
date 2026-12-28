"""T6, Chapter 7, opening. A drop of colour in a pot under a running tap, at four moments."""

import math

from _t6 import GREY, page, says, tint, words
from _t6_07 import FULL, WATER, figure
from _vessels import shade

COLOURS = "real"
H = 2.75


@figure("t6-07-opening-drop-under-the-tap", size=(FULL, H), kind="drawing",
        alt="Four pictures of one pot under a running tap, with water that runs over the rim. At the start all the colour is in the pot, and it is dark. After one pot of water 37 of 100 parts of the colour are left, after two 14, after three 5. The water gets paler and never becomes fully clear.")
def way(c):
    page(c, FULL, H)
    for k, (head, left) in enumerate((("at the start", 100), ("after 1 pot of water", 37), ("after 2 pots", 14), ("after 3 pots", 5))):
        assert round(100 * math.exp(-k)) == left
        x = 1.75 + 3.33 * k
        c.path([(x - 1.25, 5.7), (x + 0.0, 5.7), (x + 0.0, 5.35)], color=GREY, width=6)
        c.segment((x, 5.2), (x, 3.9), color=tint(WATER, 0.35), width=4)
        c.path([(x - 1.0, 3.9), (x - 0.75, 1.75), (x + 0.75, 1.75), (x + 1.0, 3.9)], closed=True, color=GREY, width=2.0, fill=shade(left / 100))
        for s in (-1, 1):
            c.path([(x + s * 1.02, 3.92), (x + s * 1.16, 3.7), (x + s * 1.06, 1.8)], color=shade(left / 100), width=3)
        words(c, x, 6.35, head)
        words(c, x, 1.2, rf"{left} \%")
    says(c, 13.3, 0.35, "computed, well stirred; the shares are those of the colour that is left")
