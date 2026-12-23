"""O1, Chapter 8, fig:sub-either-or. The box with two drawers, which is wrong, beside the two streams of the same bromide."""

from _o1 import cross
from _o1_08 import CENTRE, IN, page, tint, words

from chb.figlib import FULL, figure


@figure("o1-08-error-either-or", size=(FULL, 1.95), kind="drawing",
        alt="Left, crossed out: a chest with two drawers with the names SN2 and SN1, and 2-bromopropane has to go into one of them. Right: a line of bars for 2-bromopropane at "
            "four amounts of base; the part of SN2 with the base grows from 17 percent at 0.01 mol/L through 50 and 67 to 95 percent at 1 mol/L.")
def either_or(c):
    page(c, FULL, 1.95)
    for y, t in ((2.55, "SN2"), (1.45, "SN1")):
        c.polygon([(0.9, y - 0.45), (4.1, y - 0.45), (4.1, y + 0.45), (0.9, y + 0.45)], fill=tint("ink", 0.92), color="ink", width=1.0)
        words(c, 2.5, y + 0.1, t)
        c.segment((2.2, y - 0.24), (2.8, y - 0.24), color="ink", width=1.6)
    words(c, 2.5, 4.2, "2-bromopropane")
    c.path([(2.5, 3.9), (2.5, 3.2)], color="ink", width=0.8, arrow="->")
    words(c, 3.0, 3.55, "which one?", "mutedtext", "right")
    cross(c, 4.75, 2.0, 0.3)
    c.segment((5.5, 0.4), (5.5, 4.6), color=tint("ink", 0.7), width=0.6)
    x0, x1 = 8.6, 12.9
    words(c, x0, 4.25, "with the base", IN, "right")
    words(c, x1, 4.25, "without", CENTRE, "left")
    for k, (q, s) in enumerate((("0.01", 17), ("0.05", 50), ("0.1", 67), ("1", 95))):
        y = 3.5 - 0.72 * k
        assert round(100 * 4.75 * float(q) / (0.237 + 4.75 * float(q))) == s
        m = x0 + (x1 - x0) * s / 100
        c.polygon([(x0, y - 0.24), (m, y - 0.24), (m, y + 0.24), (x0, y + 0.24)], fill=tint(IN, 0.25), color=None)
        c.polygon([(m, y - 0.24), (x1, y - 0.24), (x1, y + 0.24), (m, y + 0.24)], fill=tint(CENTRE, 0.35), color=None)
        words(c, x0 - 0.2, y, f"base {q} mol/L", "ink", "left")
        words(c, x0 + 0.1, y, r"%d \%%" % s, "white", "right")
    words(c, 10.7, 0.45, "2-bromopropane", "mutedtext")
