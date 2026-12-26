"""F7, Chapter 7, fig:apt-products. All products of the rows of ammonia."""

from _f7_07 import AMMONIA, DARK, RIGHT, SAME, fall, page, row, square, tint
from _f7_groups import product

from chb.figlib import WIDE, figure


@figure("f7-07-table-of-products", size=(WIDE, 1.9), kind="drawing",
        alt="A square table of products for A1, A2 and E. A1 times a row is the row. A2 times A2 is A1, A2 times E is E. E times E is A1 plus A2 plus E. The three boxes on the diagonal, and only they, have A1 in them and are green.")
def products(c):
    page(c, WIDE, 1.9)
    left, top, h, wide = 1.7, 3.85, 1.05, (2.2, 2.2, 4.1)
    for i, a in enumerate(AMMONIA):
        y = top - (i + 0.5) * h
        c.label((left - 0.75, y), row(a), pos="center", color=SAME, size="large")
        x = left
        for b, w in zip(AMMONIA, wide, strict=True):
            parts = fall("C3v", [float(v) for v in product("C3v", a, b)])
            assert ("A1" in parts) == (a == b)
            square(c, (x, y - h / 2), (x + w, y + h / 2), color=DARK, fill=tint(RIGHT, 0.82) if "A1" in parts else "white", width=0.7)
            c.label((x + w / 2, y), " + ".join(row(r) for r in parts), pos="center", size="large")
            if i == 0:
                c.label((x + w / 2, top + 0.42), row(b), pos="center", color=SAME, size="large")
            x += w
    c.label((left - 0.75, top + 0.42), r"\times", pos="center", color=SAME)
