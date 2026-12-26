"""A3, Chapter 11: why two electrodes."""

from _a3_11 import GREY, INK, RIGHT, WRONG, page, tint, words
from chb.figlib import FULL, figure


@figure("a3-11-why-two-electrodes", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Two pictures of the same hill. On the left the floor is at the usual place and the height is 5 steps. On the right the "
            "floor has sunk by one step, and the same hill now has a height of 6 steps.")
def why_two_electrodes(c):
    page(c, FULL, 2.4)
    for x, low, n in ((0.6, 1.6, 5), (7.3, 1.0, 6)):
        c.path([(x + 0.2, 1.6), (x + 1.2, 2.3), (x + 2.0, 3.9), (x + 2.6, 4.6), (x + 3.1, 4.1), (x + 3.9, 2.4), (x + 4.7, 1.6)], color=RIGHT, width=1.6, fill=tint(RIGHT, 0.8), closed=True)
        c.segment((x, low), (x + 5.5, low), color=INK if n == 5 else WRONG, width=2.2)
        for k in range(n + 1):
            c.segment((x + 5.05, low + 0.6 * k), (x + 5.3, low + 0.6 * k), color=INK, width=0.9)
        c.arrow((x + 5.18, low), (x + 5.18, 4.62), color=INK, width=1.1)
        words(c, x + 5.45, 3.1, str(n), pos="right")
        c.segment((x + 2.6, 4.6), (x + 5.3, 4.6), color=GREY, width=0.8, dash="dashed")
    words(c, 3.3, 5.35, "hill: the sample")
    words(c, 10.0, 5.35, "the same hill")
    words(c, 3.3, 1.2, "floor: the reference")
    words(c, 10.0, 0.6, "the floor has sunk", WRONG)
