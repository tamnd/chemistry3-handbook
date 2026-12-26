"""B2, Chapter 7, fig:cit-empties. A store of helpers from which 2 percent leave in each turn, with and without a filling."""

import math

from _b2_07 import ACCENT, FULL, LABEL, SMALL, Frame, figure, page, say

H = 2.6


@figure("b2-07-circle-that-empties", size=(FULL, H), kind="graph",
        alt="Helpers against turns from 0 to 100. A falling curve starts at 100, passes 50 at turn 34 and is at 13 after 100 turns. A level line stays at 100: here 2 new helpers come in each turn.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 100), (0, 120), (1.5, 1.15, 12.4, 5.5))
    f.axes(range(0, 101, 20), (0, 25, 50, 75, 100), "turns", "helpers in the circle")
    c.path([f(0, 100), f(100, 100)], color=ACCENT, width=2)
    row = [100.0]
    for _ in range(100):
        row.append(row[-1] * 0.98)
    half = math.log(0.5) / math.log(0.98)
    assert abs(half - 34.3) < 0.05
    c.path([f(n, v) for n, v in enumerate(row)], color=LABEL, width=2)
    c.path([f(half, 0), f(half, 50)], color="muted", dash="dashed", width=0.9)
    c.circle(f(half, 50), 0.09, fill=LABEL, color=LABEL)
    say(c, *f(half + 1.5, 56), "half after 34 turns", "right", LABEL)
    say(c, *f(98, 108), "2 of 100 go, 2 new ones come", "left", ACCENT)
    say(c, *f(66, 34), "2 of 100 go, none comes", "right", LABEL)
    say(c, 12.6, 5.95, "computed for a model", "left", "mutedtext", SMALL)
