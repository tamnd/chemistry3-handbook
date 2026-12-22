"""F1, Chapter 12, fig:apx-small-zero. The same small number in two sums: beside a large one, and where the large ones cancel."""

from _f1_12 import EXACT, SHORT

from chb.figlib import FULL, figure, tint

BIG, SMALL = 5.0, 0.02
assert round(100 * SMALL / (BIG + SMALL), 1) == 0.4
UNIT = 1.75


def bar(c, x0, y, a, b, col):
    c.polygon([(x0 + a * UNIT, y - 0.45), (x0 + b * UNIT, y - 0.45), (x0 + b * UNIT, y + 0.45), (x0 + a * UNIT, y + 0.45)], fill=tint(col, 0.6), color=col, width=1.0)


@figure("f1-12-small-means-zero", size=(FULL, 2.15), kind="drawing",
        alt="Left: a long bar for 5 and a sliver for 0.02 at its end. The sum is 5.02, and without the sliver 5.00. Right: a long bar for 5 and the sliver, "
            "and below it a bar for minus 5. Only the sliver is left. It is 0.02, and without it the answer is 0.")
def small_means_zero(c):
    for x, head, words, col in ((0, r"5 + 0.02", "it may go: 0.4 percent", EXACT), (12.3, r"5 + 0.02 - 5", "it is the whole answer", SHORT)):
        c.label((x, 6.4), head, pos="right", gap=0)
        bar(c, x, 4.9, 0, BIG, EXACT)
        bar(c, x, 4.9, BIG, BIG + SMALL, SHORT)
        if x:
            bar(c, x, 3.5, 0, BIG, "#8B9298")
            c.label((x + 2.5 * UNIT, 3.5), "-5", pos="center")
            c.arrow((x + (BIG + SMALL / 2) * UNIT, 4.2), (x + (BIG + SMALL / 2) * UNIT, 2.0), color=SHORT, width=1.1)
            c.label((x + BIG * UNIT, 1.5), "0.02", pos="center", color=SHORT)
        c.label((x + 2.5 * UNIT, 4.9), "5", pos="center")
        c.text((x, 0.2), words, pos="right", gap=0, color=col)
    c.label((0, 1.5), r"5.02 \approx 5", pos="right", gap=0, color=EXACT)
