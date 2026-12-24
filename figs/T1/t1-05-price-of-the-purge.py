"""T1, Chapter 5, Section 5. What a purge of 10 mol carries: 1 mol of argon and 9 mol of nitrogen and hydrogen."""

from _t1 import GONE, MASS, arrow, page, tint, words
from _t1_05 import NH3

from chb.figlib import FULL, figure

H = 2.3
PURGE, ARGON, EACH = 10, 1, 0.5
rings, dark = round(PURGE / EACH), round(ARGON / EACH)
assert (rings, dark, (PURGE - ARGON) / 2, 99 / 2 - 45) == (20, 2, 4.5, 4.5)


@figure("t1-05-price-of-the-purge", size=(FULL, H), kind="drawing",
        alt="Twenty rings in two rows for ten moles of purge, half a mole each. Two are filled: 1 mol of argon, which has to leave. Eighteen are open: 9 mol of nitrogen and hydrogen, which would have given 4.5 mol of ammonia.")
def way(c):
    page(c, FULL, H)
    for k in range(rings):
        x, y = 0.85 + 0.86 * (k // 2), 4.55 - 0.9 * (k % 2)
        a = k < dark
        c.circle((x, y), 0.33, color=GONE if a else MASS, width=1.5, fill=tint(GONE, 0.35) if a else "white")
    c.path([(0.45, 3.1), (0.45, 2.95), (1.25, 2.95), (1.25, 3.1)], color=GONE, width=1.0)
    words(c, 0.85, 2.2, ["1 mol", "of argon", "has to go"], colour=GONE)
    c.path([(1.4, 3.1), (1.4, 2.95), (9.0, 2.95), (9.0, 3.1)], color=MASS, width=1.0)
    words(c, 5.2, 2.55, "9 mol of nitrogen and hydrogen", colour=MASS)
    words(c, 5.2, 2.1, "go with it, and nobody wanted that", colour="mutedtext")
    arrow(c, [(9.2, 4.1), (10.3, 4.1)], colour=NH3)
    for k in range(9):
        c.circle((10.75 + 0.5 * (k // 2), 4.4 - 0.55 * (k % 2)), 0.2, color=NH3, width=1.2, fill=tint(NH3, 0.7))
    words(c, 11.75, 2.55, "4.5 mol of ammonia", colour=NH3)
    words(c, 11.75, 2.1, "that were not made", colour="mutedtext")
    words(c, 6.73, 0.8, "one ring is half a mole", colour="mutedtext")
