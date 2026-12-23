"""E1, Chapter 7, fig:bak-problem-twice-as-wide. One bubble in a glass after one, two and three seconds."""

from itertools import pairwise

from _e1_07 import WATER, page

from chb.figlib import BACK, FULL, figure, tint

H = 1.9
R = 0.42                                                             # cm on the page after the first second
GAS = [t ** 3 for t in (0, 1, 2, 3)]
assert GAS == [0, 1, 8, 27] and [b - a for a, b in pairwise(GAS)] == [1, 7, 19]


@figure("e1-07-problem-twice-as-wide", size=(FULL, H), kind="drawing",
        alt="Three bubbles in water side by side, after one, two and three seconds. Their widths are d, 2d and 3d.")
def problem_twice_as_wide(c):
    page(c, FULL, H)
    c.path([(0.1, 1.0), (13.36, 1.0), (13.36, 4.7), (0.1, 4.7)], closed=True, color=WATER, width=0.7, fill=tint(WATER, 0.86), layer=BACK)
    for t, x, words in ((1, 2.0, "after 1 second"), (2, 6.0, "after 2 seconds"), (3, 10.8, "after 3 seconds")):
        r, y = R * t, 3.15
        c.circle((x, y), r, n=72, color=WATER, width=1.1, fill="white")
        low = 1.42
        for s in (-1, 1):
            c.segment((x + s * r, low - 0.12), (x + s * r, low + 0.12), width=0.7)
        c.segment((x - r, low), (x + r, low), width=0.7)
        c.label((x + r, low), "d" if t == 1 else f"{t}\\,d", pos="right", gap=3)
        c.text((x, 0.5), words)
