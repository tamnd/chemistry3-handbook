"""A2, Chapter 1, fig:clu-error-name. A label with a name and a label with a formula: one molecule and nine."""

from _a2 import GREY, RIGHT, WRONG, page, tint
from _a2_01 import NINE, draw, small, words

from chb.figlib import FULL, figure

H = 2.3


@figure("a2-01-error-formula-is-a-name", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left, a label with the word propanone and one arrow to one molecule. Right, a label with C3H6O and a fan of lines to nine different molecules.")
def error(c):
    page(c, FULL, H)
    for x, t, ink in ((2.0, "propanone", RIGHT), (8.86, "C$_3$H$_6$O", WRONG)):
        c.rounded_rect(x - 1.3, 4.7, x + 1.3, 5.6, 0.08, color=ink, width=1.5, fill=tint(ink, 0.9))
        words(c, x, 5.15, t)
    c.arrow((2.0, 4.6), (2.0, 3.4), color="ink", width=1.1)
    draw(c, 2, 2.0, 2.3, bond=0.7)
    words(c, 2.0, 0.45, "one substance", RIGHT)
    c.segment((4.05, 0.3), (4.05, 5.6), color="light", width=0.8)
    at = {}
    for n in NINE:
        k = n - 1
        at[n] = x, y = (5.2 + 1.83 * k, 2.95) if k < 5 else (5.92 + 1.96 * (k - 5), 1.35)
        c.segment((8.86, 4.65), (x, y + 0.65), color=WRONG, width=0.6, dash="solid" if k < 5 else "dotted")
    for n, (x, y) in at.items():
        c.rounded_rect(x - 0.8, y - 0.62, x + 0.8, y + 0.62, 0.06, color=GREY, width=0.6, fill="white")
        small(c, n, x, y, 1.3)
    words(c, 8.86, 0.35, "nine substances", WRONG)
