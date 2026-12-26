"""T1, Chapter 5, Section 6, check question. A filter for salty well water, with a side road."""

from _t1 import MASS, arrow, page, words
from _t1_05 import block, joint

from chb.figlib import FULL, figure

H = 2.2
WELL, FILTER, TAP = 1.50, 0.10, 0.45
b = (TAP - FILTER) / (WELL - FILTER)
assert abs(b - 0.25) < 1e-12


@figure("t1-05-check-lever", size=(FULL, H), kind="drawing",
        alt="Well water with 1.50 grams of salt in a litre comes to a branch. One part goes through a fine filter and leaves it with 0.10 grams in a litre. The other part goes past the filter, and its share is a question mark. Both meet, and the water to the tap should have 0.45 grams in a litre.")
def way(c):
    page(c, FULL, H)
    y, a, b_, m = 2.3, 3.5, 9.9, 6.7
    block(c, m, y, "fine filter", 2.6, 1.1)
    joint(c, a, y)
    joint(c, b_, y)
    arrow(c, [(0.4, y), (a - 0.17, y)])
    arrow(c, [(a + 0.17, y), (m - 1.3, y)])
    arrow(c, [(m + 1.3, y), (b_ - 0.17, y)])
    arrow(c, [(b_ + 0.17, y), (13.1, y)])
    arrow(c, [(a, y + 0.17), (a, y + 1.8), (b_, y + 1.8), (b_, y + 0.17)], colour="#B45309", width=1.4)
    words(c, m, y + 2.15, "past the filter: what share?", colour="#B45309")
    words(c, 1.9, y + 0.65, ["well water", f"{WELL:.2f} g/L"], colour=MASS)
    words(c, 8.75, y - 0.4, f"{FILTER:.2f} g/L", colour=MASS)
    words(c, 11.6, y + 0.65, ["to the tap", f"{TAP:.2f} g/L"], colour=MASS)
    arrow(c, [(m, y - 0.55), (m, y - 1.15)], "gone")
    words(c, m, y - 1.5, "the salt that was held back, with a little water", colour="mutedtext")
