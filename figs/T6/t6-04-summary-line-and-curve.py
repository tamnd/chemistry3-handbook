"""T6, Chapter 4, summary. Line, curve, cooler, line."""

# names
from _t6 import LINE, MADE, MARK, REMOVED, page, root, words
from _t6_04 import cool

from chb.figlib import FULL, figure
# end

H = 3.3


@figure("t6-04-summary-line-and-curve", size=(FULL, H), kind="drawing",
        alt="A sketch of the map without numbers. One: a red line climbs. Two: it stops at the falling curve. Three: a wavy blue arrow goes back to the left. Four: a second red line climbs to a higher point of the curve.")
def way(c):
    page(c, FULL, H)
    c.path([(1.0, 0.9), (9.3, 0.9)], arrow="->", width=1.2)
    c.path([(1.0, 0.9), (1.0, 7.9)], arrow="->", width=1.2)
    words(c, 5.0, 0.45, "warmer", colour="mutedtext")
    words(c, 1.25, 7.9, "further", pos="right", colour="mutedtext")
    f = lambda x: 7.3 - 0.055 * (x - 1.0) ** 1.95
    c.path([(1.1 + 0.1 * i, f(1.1 + 0.1 * i)) for i in range(81)], color=LINE, width=2.4)
    line = lambda y0, x0: root(lambda x: y0 + 1.35 * (x - x0) - f(x), x0, 9.2)
    a = line(0.9, 3.6)
    c.arrow((3.6, 0.9), (a, f(a)), color=MADE, width=2.8)
    b = line(f(a), 2.1)
    cool(c, (a - 0.12, f(a)), (2.1, f(a)), width=2.0)
    c.arrow((2.1, f(a)), (b, f(b)), color=MADE, width=2.8)
    for k, (x, y, col) in enumerate(((5.75, 2.9, MADE), (a + 0.42, f(a) + 0.35, LINE), (4.6, f(a) - 0.5, REMOVED), (b - 0.95, f(b) - 0.55, MADE))):
        c.circle((x, y), 0.25, fill="#ffffff", color=col, width=1.3, layer=MARK)
        words(c, x, y, str(k + 1), colour=col)
    for k, (t, col) in enumerate((("The reaction warms itself.", MADE), ("The curve stops it.", LINE), ("Cold makes room.", REMOVED), ("It goes on, further.", MADE))):
        words(c, 9.3, 6.9 - 0.75 * k, f"{k + 1}  {t}", pos="right", colour=col)
