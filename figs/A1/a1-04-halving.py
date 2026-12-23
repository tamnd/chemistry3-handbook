"""A1, Chapter 4, fig:spc-halving. The search for the pH of the lemonade: ten intervals, each half as long as the one before."""

from _a1_04 import CITRIC, PRODUCT, STRUT, WRONG, page, solve, surplus, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LINE = [(CITRIC, 0.050, 0)]
STEPS, lo, hi = [], 0.0, 14.0
for _ in range(10):
    mid = (lo + hi) / 2
    STEPS.append((lo, hi, mid))
    lo, hi = (mid, hi) if surplus(mid, LINE) > 0 else (lo, mid)
assert [round(m, 3) for *_, m in STEPS[:4]] == [7.0, 3.5, 1.75, 2.625] and round(STEPS[9][2], 2) == 2.23
assert round(lo, 3) == 2.229 and round(hi, 3) == 2.242 and lo < solve(LINE) < hi
END = (lo, hi)


@figure("a1-04-halving", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Left, tries 1 to 5 on a pH scale from 0 to 14: the bar shrinks from the whole scale to a piece from 1.75 to 2.625. Right, tries 6 to 10 on a scale from 2.1 to "
            "2.7: the bar shrinks to the piece from 2.229 to 2.242.")
def halve(c):
    page(c, FULL, 2.5)
    for (x0, x1, ax0, ax1, ticks), rows in (((0.75, 6.75, 0, 14, range(0, 15, 2)), STEPS[:5]), ((7.95, 13.2, 2.1, 2.7, (2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7)), STEPS[5:])):
        f = ph.Frame(c, (ax0, ax1), (0, 5.6), box=(x0, 1.05, x1, 5.9))
        f.axes("", "", "", "", xticks=ticks, yticks=(), grid=True)
        for i, (a, b, m) in enumerate(rows):
            y = 5.0 - i
            (xa, ya), (xb, yb) = f(a, y - 0.3), f(b, y + 0.3)
            c.polygon([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], fill=tint("#1D4ED8", 0.6), color="#1D4ED8", width=0.9)
            c.segment(f(m, y - 0.42), f(m, y + 0.42), color=WRONG, width=2.0)
            c.text((x0 - 0.35, f(0, y)[1]), str(i + 1 + (5 if ax0 else 0)), color="mutedtext")
        if ax0:
            (xa, ya), (xb, yb) = f(END[0], 0.12), f(END[1], 0.45)
            c.polygon([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], fill=PRODUCT, color=PRODUCT, width=0.6)
            c.text((xb + 0.15, (ya + yb) / 2 + 0.03), STRUT + "left over: 2.229 to 2.242", pos="right", color=PRODUCT)
        c.text(((x0 + x1) / 2, 0.25), "pH", color="mutedtext")
    c.text((0.05, 6.15), STRUT + "try", pos="right", color="mutedtext")
    c.text((7.25, 6.15), STRUT + "try", pos="right", color="mutedtext")
