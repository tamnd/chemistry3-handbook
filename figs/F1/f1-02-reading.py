"""F1, Chapter 2, fig:lgs-reading. Four arrows on an axis with powers of ten, to read."""

from _f1_02 import GREEN, RED, ruler

from chb.figlib import FULL, figure

ARROWS = (("A", 4), ("B", 10), ("C", 200), ("D", 4000))
assert 200 / 10 == 4000 / 200 == 20 and (200 - 10, 4000 - 200) == (190, 3800)


@figure("f1-02-reading", size=(FULL, 1.05), kind="graph",
        alt="An axis with the marks 1, 10, 100, 1,000 and 10,000 at equal distances, and eight short marks between each two of them. "
            "Arrow A points at the third short mark after 1. Arrow B points at 10. Arrow C points at the first short mark after "
            "100. Arrow D points at the third short mark after 1,000.")
def reading(c):
    at = ruler(c, 0, 0, 4.8, 0, 4, color=GREEN, names=("1", "10", "100", "1{,}000", "10{,}000"), length=7)
    for name, value in ARROWS:
        c.arrow((at(value), 1.7), (at(value), 0.35), color=RED, width=1.2)
        c.text((at(value), 1.75), name, pos="above", color=RED, gap=2)
