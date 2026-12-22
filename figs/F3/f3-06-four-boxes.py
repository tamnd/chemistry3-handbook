"""F3, Chapter 6, fig:prp-four-boxes. Two errors of size 1 with all four pairs of signs: their sum and their difference."""

from math import sqrt

from _f3_06 import MEAN, READ, SPREAD

from chb.figlib import FULL, figure, tint

CASES = ((1, 1), (1, -1), (-1, 1), (-1, -1))
for _s in (1, -1):
    assert sqrt(sum((a + _s * b) ** 2 for a, b in CASES) / 4) == sqrt(2)


def sign(k):
    return "+1" if k > 0 else "−1" if k < 0 else "0"


@figure("f3-06-four-boxes", size=(FULL * 0.9, 2.7), panels=2, cols=2, kind="graph",
        alt="Two squares of four boxes each. The columns are the first error, plus 1 or minus 1, the rows the second. In the sum the boxes hold 2 and 0 "
            "in the upper row, 0 and minus 2 in the lower. In the difference they hold 0 and minus 2, then 2 and 0. The boxes that are not zero are "
            "coloured: two in each square.")
def four_boxes(cs):
    for c, s, words in zip(cs, (1, -1), ("the sum", "the difference"), strict=True):
        for i, a in enumerate((1, -1)):
            c.text((1 + 2 * i, 4.4), sign(a), color=READ)
            c.text((-0.45, 3 - 2 * i), sign(a), color=MEAN)
            for j, b in enumerate((1, -1)):
                v = a + s * b
                x, y = 2 * i, 2 - 2 * j
                c.polygon([(x, y), (x + 2, y), (x + 2, y + 2), (x, y + 2)], width=0.9, fill=tint(SPREAD, 0.6) if v else "white")
                c.text((x + 1, y + 1), str(v).replace("-", "−") if v <= 0 else f"+{v}")
        c.text((2, 5.05), "first error", color=READ)
        c.text((-1.05, 2), "second", pos="left", gap=0, color=MEAN)
        c.caption = words
