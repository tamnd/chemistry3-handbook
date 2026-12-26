"""T1, Chapter 5, Section 2. The share of a portion that has reacted after 1, 2, 3 and more rounds, with one fifth in each pass."""

from _t1 import GREY, page, tint, words
from _t1_05 import NH3, plot

from chb.figlib import FULL, figure

H, X = 2.9, 0.2
used = [1 - (1 - X) ** n for n in range(16)]
assert round(100 * used[5], 1) == 67.2 and round(100 * used[10], 1) == 89.3


@figure("t1-05-rounds-add-up", size=(FULL, H), kind="graph",
        alt="Columns for 0 to 15 rounds. Each column has a dark part, which is what had reacted before, and a light part on top of it, which is new in this round. The heights are 20, 36, 49, 59 and 67.2 percent for the first five rounds, 89.3 percent after ten and 96 percent after fifteen. A dashed line at 100 percent is never reached.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.35, 1.1, 12.9, 6.1), (0, 15.8), (0, 100), range(1, 16), (0, 20, 40, 60, 80, 100), "rounds", "percent of the portion that has reacted", grid=True)
    base = at(0, 0)[1]
    for n in range(1, 16):
        x, old, new = at(n, 0)[0], at(0, 100 * used[n - 1])[1], at(0, 100 * used[n])[1]
        w = 0.27
        if n > 1:
            c.path([(x - w, base), (x + w, base), (x + w, old), (x - w, old)], closed=True, color=None, fill=tint(NH3, 0.45), layer=1)
        c.path([(x - w, old), (x + w, old), (x + w, new), (x - w, new)], closed=True, color=None, fill=tint("#D9480F", 0.45), layer=1)
        c.path([(x - w, base), (x + w, base), (x + w, new), (x - w, new)], closed=True, width=0.8)
    y = at(0, 100)[1]
    c.path([(1.35, y), (13.0, y)], color=GREY, width=1.2, dash="dashed")
    words(c, at(1, 0)[0] + 0.02, at(0, 100 * used[1])[1] + 0.25, "20")
    words(c, at(5, 0)[0], at(0, 100 * used[5])[1] + 0.25, "67.2")
    words(c, at(10, 0)[0], at(0, 100 * used[10])[1] + 0.24, "89.3")
    c.path([(3.0, 5.0), (3.3, 5.0), (3.3, 5.3), (3.0, 5.3)], closed=True, width=0.8, fill=tint("#D9480F", 0.45))
    c.path([(3.0, 4.45), (3.3, 4.45), (3.3, 4.75), (3.0, 4.75)], closed=True, width=0.8, fill=tint(NH3, 0.45))
    for y, t in ((5.15, "new in this round"), (4.6, "before")):
        c.rounded_rect(3.42, y - 0.2, 3.42 + (2.5 if y > 5 else 1.05), y + 0.2, 0.05, color=None, fill="white", layer=1)
        words(c, 3.4, y, t, pos="right")
