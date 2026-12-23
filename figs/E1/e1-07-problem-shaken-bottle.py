"""E1, Chapter 7, fig:bak-problem-shaken-bottle. An open bottle that loses 0.6 g of gas at once when somebody shakes it after 18 hours."""

import math

from _e1_07 import page, ph

from chb.figlib import WIDE, figure

H = 2.8
START, LEFT, WHEN, AFTER = 3.0, 0.40, 18.0, 0.9
BEFORE = START * LEFT ** (WHEN / 24)
assert round(BEFORE, 1) == 1.5 and round(BEFORE - AFTER, 1) == 0.6
assert 13 < 24 * math.log(AFTER / BEFORE) / math.log(LEFT) < 14


@figure("e1-07-problem-shaken-bottle", size=(WIDE, H), kind="graph",
        alt="A graph of the gas in the drink against the time. It falls from 3 g in a curve to 1.5 g at 18 hours. There it drops straight down to 0.9 g. After that it falls "
            "slowly to 0.3 g at 48 hours.")
def problem_shaken_bottle(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 48), (0, 3), box=(0.9, 1.0, 9.6, 6.0))
    f.axes("", "", xticks=(0, 6, 12, 18, 24, 30, 36, 42, 48), yticks=(0, 1, 2, 3), over=(0.2, 0.25))
    for x in range(6, 49, 6):
        c.segment(f(x, 0), f(x, 3), color="#D4D4D8", width=0.4)
    for y in range(1, 11):
        c.segment(f(0, 0.3 * y), f(48, 0.3 * y), color="#D4D4D8", width=0.4)
    c.text((0.9, 6.6), "gas in the drink (g), one line is 0.3 g", pos="right", gap=2)
    c.text((9.6, 0.35), "time (h)", pos="left", gap=0)
    first, last = [i / 4 for i in range(73)], [18 + i / 4 for i in range(121)]
    ys = [START * LEFT ** (h / 24) for h in first] + [AFTER * LEFT ** ((h - WHEN) / 24) for h in last]
    c.path([tuple(p) for p in f.pts(first + last, ys)], color="#BE123C", width=1.7)
