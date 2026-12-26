"""S15, Chapter 9, fig:mlr-misconception-water-adds-salt. A jug before, and three pictures of it after half a litre of water came."""

from _s15 import MARK, page
from _s15_09 import tank_dots, words

from chb.figlib import FULL, figure

BEFORE, AFTER = 12, [("A", 24), ("B", 12), ("C", 6)]


@figure("s15-09-misconception-water-adds-salt", size=(FULL, 2.2), kind="particles",
        alt="Before: a jug with half a litre and 12 dots. After, three pictures of the jug with one litre. " + " ".join(f"Picture {n} has {d} dots." for n, d in AFTER))
def f(c):
    page(c, FULL, 2.2)
    y, k = 1.1, 3.4
    tank_dots(c, 1.65, y, 2.3, 3.9, 0.5 * k, BEFORE, 2)
    words(c, 1.65, 5.3, "before")
    words(c, 1.65, 0.6, "0.5 L")
    c.arrow((3.1, 3.0), (4.3, 3.0), color=MARK, width=1.3)
    words(c, 3.7, 3.4, "+ 0.5 L", color=MARK)
    for i, (name, n) in enumerate(AFTER):
        x = 5.8 + 2.95 * i
        tank_dots(c, x, y, 2.3, 3.9, k, n, 4 + i)
        words(c, x, 5.3, f"after: {name}?")
        words(c, x, 0.6, "1.0 L")
