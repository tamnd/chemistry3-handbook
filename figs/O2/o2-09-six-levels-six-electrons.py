"""O2, Chapter 9, fig:bnz-six-levels. The levels of benzene, and the ring from above with the sign and the share of each orbital."""

import math

from _o2_09 import MINUS, OUT, PLUS, corners, level, page, words

from chb.figlib import FULL, figure, tint

H = 3.5
MID, UNIT = 4.5, 1.72


def cloud(c, x, y, j, sine=False):
    """The ring from above. The area of each circle is the share of the corner, and the colour is the sign."""
    p = corners(x, y, 6, 0.62)
    c.polygon(p, color="ink", width=0.9)
    share = [(math.sin if sine else math.cos)(2 * math.pi * j * k / 6) for k in range(6)]
    top = max(abs(s) for s in share)
    norm = math.sqrt(sum(s * s for s in share))
    for q, s in zip(p, share, strict=True):
        if abs(s) > 1e-9 * top:
            colour = PLUS if s > 0 else MINUS
            c.circle(q, 0.46 * abs(s) / norm, n=40, fill=tint(colour, 0.45), color=colour, width=0.8)


@figure("o2-09-six-levels-six-electrons", size=(FULL, H), aspect="auto", kind="orbital",
        alt="The six levels of benzene. One at 2, two at 1, a dotted line at 0, two at minus 1 and one at minus 2, in units of beta, with 2 at the bottom. The lowest three levels have two electrons "
            "each. Beside each level is the ring from above with blue and orange circles for the two signs. The lowest has one colour, the highest changes at each corner.")
def six(c):
    page(c, FULL, H)
    y = lambda v: MID - UNIT * v  # noqa: E731
    c.path([(1.0, y(0)), (13.1, y(0))], color="muted", width=1.0, dash="dotted")
    words(c, 13.1, y(0) + 0.3, "a p orbital with no partner", "muted", "left")
    for v in (-2, -1, 0, 1, 2):
        words(c, 0.75, y(v), f"${v}$", "muted", "left")
    words(c, 0.25, 8.6, r"in units of $\beta$", "muted", "right")
    for v, e, places in ((2, 2, ((7.0, 0, False),)), (1, 2, ((4.7, 1, False), (9.3, 1, True))), (-1, 0, ((4.7, 2, False), (9.3, 2, True))), (-2, 0, ((7.0, 3, False),))):
        for x, j, sine in places:
            level(c, x - 1.05, y(v), e, 1.2, OUT if e else "muted", high=0.62)
            cloud(c, x + 0.75, y(v), j, sine)
    words(c, 10.4, y(2), "six electrons,", OUT, "right")
    words(c, 10.4, y(2) - 0.45, "below the line", OUT, "right")
