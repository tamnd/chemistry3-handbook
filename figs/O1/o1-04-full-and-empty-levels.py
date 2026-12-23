"""O1, Chapter 4, fig:psh-levels. A full level and an empty one: the closer they are, the lower the pair comes down."""

from math import hypot

from _o1 import POOR, RICH
from _o1_04 import page, words

from chb.figlib import FULL, figure

H = 2.65
V = 1.0


@figure("o1-04-full-and-empty-levels", size=(FULL, H), aspect="auto", kind="orbital",
        alt="Two diagrams with energy upward. In each a full level on the left with two electrons and an empty level on the "
            "right mix and give a lower and a higher level in the middle, and the two electrons go to the lower one. Left "
            "diagram: the two levels are close together and the pair comes down a long way. Right diagram: they are far apart "
            "and it comes down only a little.")
def full_and_empty_levels(c):
    page(c, FULL, H)
    for x, gap, say in ((0.6, 0.9, "close together: a large gain"), (7.2, 2.9, "far apart: a small gain")):
        low, high = 2.35, 2.35 + gap
        down = hypot(gap / 2, V) - gap / 2                # two levels that mix with the strength V
        for px, y, colour, pair in ((x, low, RICH, True), (x + 4.4, high, POOR, False), (x + 2.2, low - down, "ink", True),
                                    (x + 2.2, high + down, "ink", False)):
            c.segment((px, y), (px + 1.2, y), color=colour, width=1.6, dash="solid" if pair else "dashed")
            if pair:
                for dx in (0.5, 0.7):
                    c.circle((px + dx, y + 0.13), 0.065, fill="ink", color=None)
        for y in (low - down, high + down):
            c.segment((x + 1.2, low), (x + 2.2, y), color="light", width=0.7, dash="dashed")
            c.segment((x + 4.4, high), (x + 3.4, y), color="light", width=0.7, dash="dashed")
        c.path([(x + 1.75, low), (x + 1.75, low - down)], color="accent", width=1.0, arrow="->")
        words(c, x + 0.6, low - 0.4, "full", RICH)
        words(c, x + 5.0, high + 0.35, "empty", POOR)
        words(c, x + 2.8, 0.45, say)
    c.segment((6.75, 0.3), (6.75, 6.4), color="light", width=0.8)
    c.path([(0.3, 1.0), (0.3, 6.2)], color="ink", width=0.8, arrow="->")
    c.label((0.3, 6.3), "E", pos="right")
