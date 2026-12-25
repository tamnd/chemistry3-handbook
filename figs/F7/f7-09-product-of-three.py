"""F7, Chapter 9, fig:see-product. The product of three rows of water, once with the first row in it and once without."""

from _f7 import HEAD, page, row
from _f7_08 import CLASS, RIGHT, ROWS, WRONG, move, square, tint, whole
from _f7_09 import held

from chb.figlib import FULL, figure


@figure("f7-09-product-of-three", size=(FULL, 2.9), kind="drawing",
        alt="Two tables with the four moves of water. In the first one the start has the row A1, the push along y the row B2 and the end the row B2. All four products are 1, the sum is 4, and the door is open. In the second one the push along x has the row B1. The products are 1, 1, minus 1, minus 1, the sum is 0, and the integral is zero.")
def rows3(c):
    page(c, FULL, 2.9)
    home = held("C2v")
    for x0, push in ((0.25, "y"), (6.95, "x")):
        r = next(k for k, v in home.items() if push in v)
        three = [("start", "A1"), ("push", r), ("end", "B2")]
        xs = [x0 + 2.75 + 0.95 * k for k in range(4)]
        for x, (_, name) in zip(xs, HEAD["C2v"], strict=True):
            c.label((x, 6.75), move(name), pos="center", size="small")
        c.segment((x0, 6.35), (x0 + 6.05, 6.35), width=1.0)
        product = [1.0] * 4
        for k, (words, name) in enumerate(three):
            y = 5.8 - 0.8 * k
            c.text((x0, y), words, pos="right", gap=0, size="small")
            c.label((x0 + 1.75, y), row(name) + (f"\\;({push})" if words == "push" else ""), pos="center")
            for j, (x, v) in enumerate(zip(xs, ROWS["C2v"][name], strict=True)):
                c.label((x, y), whole(v), pos="center")
                product[j] *= v
        c.segment((x0, 3.75), (x0 + 6.05, 3.75), width=1.0)
        total = round(sum(p * len(k) for p, k in zip(product, CLASS["C2v"], strict=True)))
        good = total != 0
        square(c, (x0 + 2.25, 2.85), (x0 + 6.05, 3.6), color=None, fill=tint(RIGHT if good else WRONG, 0.82))
        c.text((x0, 3.22), "product", pos="right", gap=0, size="small")
        for x, v in zip(xs, product, strict=True):
            c.label((x, 3.22), whole(v), pos="center")
        c.text((x0 + 3.0, 2.1), f"sum of the four numbers: {total}")
        c.text((x0 + 3.0, 1.35), "The first row is in it." if good else "The first row is not in it.", size="small")
        c.text((x0 + 3.0, 0.7), "the door is open" if good else "the integral is zero", color=RIGHT if good else WRONG)
        assert total == (4 if push == "y" else 0)
