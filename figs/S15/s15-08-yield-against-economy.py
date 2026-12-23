"""S15, Chapter 8, fig:yld-yield-against-economy. Four invented routes with both numbers."""

from _s15 import MARK, page
from _s15_08 import MADE

from chb.figlib import FULL, figure, tint

ROUTES = (("A", 90, 88), ("B", 92, 25), ("C", 25, 90), ("D", 55, 50))
X, Y = lambda p: 2.6 + 0.082 * p, lambda p: 1.15 + 0.044 * p      # cm on the page


@figure("s15-08-yield-against-economy", size=(FULL, 2.4), kind="graph",
        alt="A graph. To the right the yield from 0 to 100 percent, up the atom economy from 0 to 100 percent. Four points: A at the upper right, a good route. B at the lower right, a high yield and much waste. "
            "C at the upper left, a good plan and a large loss. D in the middle.")
def f(c):
    page(c, FULL, 2.4)
    c.path([(X(50), Y(50)), (X(100), Y(50)), (X(100), Y(100)), (X(50), Y(100))], closed=True, color=None, fill=tint(MADE, 0.9))
    for p in range(0, 101, 20):
        c.segment((X(p), Y(0)), (X(p), Y(100)), color="light", width=0.5)
        c.segment((X(0), Y(p)), (X(100), Y(p)), color="light", width=0.5)
        c.text((X(p), Y(0) - 0.05), str(p), pos="below", gap=1)
        c.text((X(0) - 0.05, Y(p)), str(p), pos="left", gap=1)
    c.segment((X(0), Y(0)), (X(100), Y(0)), width=1.0)
    c.segment((X(0), Y(0)), (X(0), Y(100)), width=1.0)
    for name, x, y in ROUTES:
        c.circle((X(x), Y(y)), 0.1, n=20, width=0.8, color=MARK, fill=MARK)
        c.text((X(x) + 0.14, Y(y) + 0.02), name, pos="right", size="large", color=MARK)
    c.text((X(88), Y(74)), "good at both")
    c.text((X(80), Y(12)), "much arrives, and much waste")
    c.text((X(26), Y(76)), "good plan, large loss")
    c.text((X(50), 0.3), r"yield in \%")
    c.text((1.05, Y(56)), "atom")
    c.text((1.05, Y(46)), "economy")
    c.text((1.05, Y(36)), r"in \%")
