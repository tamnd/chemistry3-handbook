"""P6, Chapter 13, fig:nei-island. The edge of an island grows with it, the two ends of a piece in a row do not."""

from _p6_13 import ENERGY, FULL, GREY, MARK, break_mark, cell, page, sheet, words
from chb.figlib import figure


@figure("p6-13-island-in-a-sheet", size=(FULL, 2.7), kind="drawing",
        alt="Upper part: three dark sheets with a light island of 2, 4 and 6 squares on a side. Red lines on the edge count 8, 16 "
            "and 24 breaks. Lower part: three rows with a light piece of 2, 4 and 6 squares. Each has two breaks.")
def f(c):
    page(c, FULL, 2.7)
    a = 0.39
    for i, n in enumerate((2, 4, 6)):
        x0, y0, lo = 0.5 + 4.45 * i, 2.75, (8 - n) // 2
        s = [-1 if lo <= r < lo + n and lo <= k < lo + n else 1 for r in range(8) for k in range(8)]
        sheet(c, x0, y0, a, s, n=8, width=0.4)
        p, q = x0 + a * lo, y0 + a * lo
        c.path([(p, q), (p + a * n, q), (p + a * n, q + a * n), (p, q + a * n)], closed=True, color=ENERGY, width=2.4, layer=MARK)
        words(c, x0 + 4 * a, 6.25, f"{4 * n} breaks", color=ENERGY)
        y1, first = 1.25, 5 - n // 2
        for k in range(10):
            cell(c, x0 - a + a * k, y1, a, not first <= k < first + n, width=0.4)
        for k in (first, first + n):
            break_mark(c, x0 - a + a * k, y1 + a / 2, h=0.62)
        words(c, x0 + 4 * a, 0.6, "2 breaks", color=ENERGY)
    c.segment((0.1, 2.2), (13.3, 2.2), color=GREY, width=0.4)
