"""B3, Chapter 8, fig:cdn-two-pockets. The enzyme for isoleucine as a double sieve, after [@nureki1998]. A model: the sizes are not to scale."""

from _b3 import GREY, RIGHT, WRONG, page, tint
from _b3_01 import lines, words
from _b3_07 import curl
from _b3_08 import bead
from chb.figlib import FULL, figure

BODY = "#64748B"
SIZE = {"F": 0.52, "I": 0.38, "V": 0.29}


def enzyme(c, x, y):
    """A body with a wide pocket above and a narrow one below on the right."""
    c.rounded_rect(x - 1.7, y - 1.75, x + 1.7, y + 1.45, 0.5, fill=tint(BODY, 0.72), color=BODY, width=1.3)
    c.polygon([(x - 1.35, y + 1.6), (x - 1.35, y + 0.55), (x - 0.45, y + 0.55), (x - 0.45, y + 1.6)], fill="white", color=None)
    c.path([(x - 1.35, y + 1.45), (x - 1.35, y + 0.55), (x - 0.45, y + 0.55), (x - 0.45, y + 1.45)], color=BODY, width=1.3)
    c.polygon([(x + 1.85, y - 0.2), (x + 0.95, y - 0.2), (x + 0.95, y - 0.92), (x + 1.85, y - 0.92)], fill="white", color=None)
    c.path([(x + 1.7, y - 0.2), (x + 0.95, y - 0.2), (x + 0.95, y - 0.92), (x + 1.7, y - 0.92)], color=BODY, width=1.3)
    words(c, x - 0.9, y + 0.22, "loads")
    words(c, x + 0.8, y - 0.56, "cuts off", "left")


@figure("b3-08-two-pockets", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="The same enzyme three times. Phenylalanine is too large for the first pocket. Isoleucine fits the first pocket and is too large for the second one, so it stays on the transfer RNA. Valine fits both, and the second pocket cuts it off again.")
def two_pockets(c):
    page(c, FULL, 2.9)
    for k, (a, rows, good) in enumerate((("F", ["too large for", "the first pocket"], None), ("I", ["fits the first pocket,", "too large for the second: stays"], True), ("V", ["fits both pockets:", "is loaded, then cut off"], False))):
        x, y = 2.25 + 4.47 * k, 3.9
        enzyme(c, x, y)
        r = SIZE[a]
        if a == "F":
            bead(c, x - 0.9, y + 1.45 + r + 0.1, a, r=r)
        else:
            bead(c, x - 0.9, y + 0.6 + r, a, r=r)
            u = (x + 1.85 + r, y - 0.56) if a == "I" else (x + 1.0 + r, y - 0.56)
            curl(c, (x - 0.9, y + 0.75 + 2 * r), (u[0], u[1] + r + 0.06), 1.15, GREY, 1.2)
            bead(c, *u, a, r=r)
        lines(c, x, 1.35, rows, colour=RIGHT if good else WRONG if good is False else "ink")
