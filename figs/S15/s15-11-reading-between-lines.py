"""S15, Chapter 11, fig:bur-reading-between-lines. Three readings to half of a small division."""

from _s15 import MARK, page
from _s15_11 import part, words

from chb.figlib import FULL, figure


@figure("s15-11-reading-between-lines", size=(FULL, 2.7), kind="drawing",
        alt="Three parts of a burette with the numbers 12 and 13 and nine small lines between them. The lowest point of the liquid is at the fourth line below 12 in the first, half way to the next line in the second, and at the fifth line in the third. Under them stands 12.40, 12.45 and 12.50 mL.")
def f(c):
    page(c, FULL, 2.7)
    for x, v, where in ((2.4, 12.40, "on a line"), (6.9, 12.45, "between two lines"), (11.4, 12.50, "on a line")):
        at = part(c, x, 1.55, 6.35, 1.3, 11.9, 13.1, v, deep=0.26)
        c.arrow((x + 1.55, at(v)), (x + 0.75, at(v)), color=MARK, width=1.2)
        words(c, x, 0.88, [f"{v:.2f} mL", where])
