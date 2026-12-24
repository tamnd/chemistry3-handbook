"""F7, Chapter 7, fig:apt-row-row. Two products of rows of ammonia, column by column."""

from _f7_07 import AMMONIA, RIGHT, ROWS, apart, page, row, three

from chb.figlib import FULL, figure


@figure("f7-07-row-times-row", size=(FULL, 2.0), kind="drawing",
        alt="Two sums under each other. At the left the row A2, 1, 1, minus 1, times itself gives 1, 1, 1, the row A1. At the right E times E gives 4, 1, 0, which is one A1, one A2 and one E.")
def product(c):
    page(c, FULL, 2.0)
    for k, (a, b) in enumerate((("A2", "A2"), ("E", "E"))):
        x = 1.7 + 6.9 * k
        p, q = ROWS["C3v"][a], ROWS["C3v"][b]
        out = tuple(u * v for u, v in zip(p, q, strict=True))
        three(c, x, 4.1, p, cell=(1.05, 0.72), side=row(a), size="large")
        three(c, x, 3.38, q, heads=False, cell=(1.05, 0.72), side=r"\times\;" + row(b), size="large")
        c.segment((x - 1.35, 2.52), (x + 3.2, 2.52), width=0.9)
        three(c, x, 2.4, out, heads=False, cell=(1.05, 0.72), side=row(a) + r"\times" + row(b), size="large", color=RIGHT)
        parts = [(str(n) if n > 1 else "") + row(r) for r, n in zip(AMMONIA, apart("C3v", out), strict=True) if n]
        assert parts == ([row("A1")] if k == 0 else [row(r) for r in AMMONIA])
        c.label((x + 1.55, 0.75), "= " + " + ".join(parts), pos="center", size="large")
