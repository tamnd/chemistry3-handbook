"""A2, Chapter 1, fig:clu-builder. The still picture of interactive/unsaturation-builder: places for hydrogen, and how many pairs are missing."""

from _a2 import CARBON, GREY, PROTON, WRONG, page, tint
from _a2_01 import words
from _a2_numbers import unsaturation

from chb.figlib import FULL, figure

H = 2.35
ROWS = (("C3H8O", "C$_3$H$_8$O", 3, 0, 8), ("C3H6O", "C$_3$H$_6$O", 3, 0, 6), ("C3H7N", "C$_3$H$_7$N", 3, 1, 7), ("C3H6N", "C$_3$H$_6$N", 3, 1, 6))
assert [unsaturation(r[0]) for r in ROWS] == [0, 1, 1, 1.5]


@figure("a2-01-unsaturation-builder", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four formulas, each with a row of places for hydrogen in pairs. C3H8O fills 8 of 8 places, D is 0. C3H6O fills 6 of 8, one pair is missing, D is 1. C3H7N fills 7 of 9, D "
            "is 1. C3H6N fills 6 of 9, one pair and a half, D is 1.5, with a warning mark.")
def builder(c):
    page(c, FULL, H)
    words(c, 1.2, 5.55, "formula", "mutedtext")
    words(c, 6.6, 5.55, "places for H: 2C + 2 + N", "mutedtext")
    words(c, 12.3, 5.55, "$D$")
    for k, (plain, f, nc, nn, nh) in enumerate(ROWS):
        y, room = 4.7 - 1.2 * k, 2 * nc + 2 + nn
        words(c, 1.2, y, f)
        for i in range(room):
            x = 2.9 + 0.75 * i + 0.12 * (i // 2)
            full = i < nh
            c.circle((x, y), 0.27, color=PROTON if full else WRONG, width=1.1, fill=tint(PROTON, 0.85) if full else "white", dash="solid" if full else "dashed")
            if full:
                words(c, x, y, "H", PROTON)
        for i in range(nh, room - 1, 2):
            x = 2.9 + 0.75 * i + 0.12 * (i // 2)
            c.rounded_rect(x - 0.36, y - 0.4, x + 1.12 + 0.12 * (i % 2), y + 0.4, 0.15, color=GREY, width=0.7)
        d, half = unsaturation(plain), unsaturation(plain) % 1
        c.rounded_rect(11.55, y - 0.4, 13.05, y + 0.4, 0.1, color=WRONG if half else CARBON, width=1.2, fill=tint(WRONG if half else CARBON, 0.88))
        words(c, 12.3, y, f"{d:g}", WRONG if half else CARBON)
