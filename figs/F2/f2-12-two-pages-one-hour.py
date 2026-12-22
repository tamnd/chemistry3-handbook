"""F2, Chapter 12, fig:nbk-two-pages. The same hour on two pages."""

from _f2_12 import GOOD, POOR, hand, page

from chb.figlib import FULL, figure

HIGH = 8.1


@figure("f2-12-two-pages-one-hour", size=(FULL, HIGH / 2.54), kind="drawing",
        alt="Two pages side by side. The left one has seven short lines, from Tuesday to Salt: 12.6. The right one has seventeen lines. " + " ".join(s + "." for _, s in GOOD))
def two_pages(c):
    c.view(0, 13.46, 0, HIGH)
    left = page(c, 0.05, 0.1, 4.75, HIGH - 0.05)
    for i, s in enumerate(POOR):
        hand(c, 0.3, left(i), s)
    right = page(c, 5.3, 0.1, 13.35, HIGH - 0.05)
    for i, (_, s) in enumerate(GOOD):
        hand(c, 5.6, right(i), s)
