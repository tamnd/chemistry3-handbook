"""E1, Chapter 13, fig:cla-interval-by-people. The interval of Wilson for 90 percent, with four sizes of test."""

import math

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, GREY, note, quad, wilson

from chb.figlib import BACK, FILL, FULL, figure, tint

SIZES = (10, 20, 50, 200)
FOUND = [tuple(round(100 * v) for v in wilson(round(0.9 * n), n)) for n in SIZES]
assert FOUND == [(60, 98), (70, 97), (79, 96), (85, 93)]


@figure("e1-13-interval-by-people", size=(FULL, 2.45), kind="graph",
        alt="An axis from 50 to 100 percent and four bars, each with a dot at 90 percent. 10 people: 60 to 98 percent. 20 people: 70 to 97. 50 people: 79 to 96. "
            "200 people: 85 to 93. At the right the rule of thumb: 32, 22, 14 and 7 points.")
def bars(c):
    page(c, FULL, 2.45)
    x0, y0, up = 2.6, 1.05, 0.142
    for p in range(50, 101, 10):
        x = x0 + up * (p - 50)
        c.segment((x, y0), (x, y0 + 4.0), color=tint(GREY, 0.65), width=0.6, layer=BACK)
        note(c, x, y0 - 0.3, rf"{p}\,\%", "center")
    c.segment((x0, y0), (x0 + up * 50, y0), width=1.0)
    for k, (n, (low, high)) in enumerate(zip(SIZES, FOUND)):
        y = y0 + 3.5 - 0.95 * k
        quad(c, x0 + up * (low - 50), y - 0.17, x0 + up * (high - 50), y + 0.17, color=BACK_SIDE, width=1.0, fill=tint(BACK_SIDE, 0.6))
        c.circle((x0 + up * 40, y), 0.13, color="ink", width=0.8, fill=FRONT)
        note(c, 2.35, y, f"{n} people", "left")
        note(c, x0 + up * (low - 50) - 0.1, y, str(low), "left", BACK_SIDE)
        right = x0 + up * (high - 50)
        c.polygon([(right + 0.06, y - 0.2), (right + 0.5, y - 0.2), (right + 0.5, y + 0.2), (right + 0.06, y + 0.2)], fill="white", color=None, layer=FILL)
        note(c, right + 0.1, y, str(high), "right", BACK_SIDE)
        note(c, 11.9, y, f"{round(100 / math.sqrt(n))} points", "center", "mutedtext")
    note(c, 11.9, y0 + 4.45, "rule of thumb", "center", "mutedtext")
    note(c, x0 + up * 25, y0 + 4.45, r"result: 90\,\% in each test", "center", FRONT)
    note(c, x0 + up * 25, 0.25, "share of all people who would say yes", "center", "mutedtext")
