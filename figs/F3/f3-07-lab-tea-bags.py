"""F3, Chapter 7, fig:rep-lab-tea-bags. Twenty simulated tea bags, the range that ten of them foretell, and the range for the mean."""

from _f3_07 import RANGE, READ, SPREAD, ruler
from _f3_07_lab import BAGS, M10, M20, MEAN20, NEXT10

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f3-07-lab-tea-bags", size=(WIDE, 2.8), aspect="auto", kind="graph",
        alt="An axis from 2.2 to 2.6 grams. In the lower row are ten hollow dots, the first ten bags, and above them a long bar from 2.21 to "
            "2.49 grams, the range for one more bag. In the next row are ten filled dots; nine lie under the same range, and one at 2.56 lies "
            "outside. At the top is a short bar from 2.33 to 2.40 grams, the range for the mean of twenty.")
def lab_tea_bags(c):
    f = ph.Frame(c, (2.14, 2.78), (0, 9))
    ruler(c, f, [2.2, 2.3, 2.4, 2.5, 2.6], ["2.2", "2.3", "2.4", "2.5", "2.6"])
    c.text(f(2.66, -0.75), "mass, g", pos="right", gap=0)
    for x in (M10 - NEXT10, M10 + NEXT10):
        c.path([f(x, 0.2), f(x, 6.3)], color=SPREAD, width=0.7, dash="dashed")

    def row(values, y, hollow):
        seen = {}
        for x in values:
            k = seen[x] = seen.get(x, 0) + 1
            c.point(f(x, y + 0.75 * (k - 1)), color=READ, r=2.6, hollow=hollow)

    row(BAGS[:10], 1.1, True)
    c.segment(tuple(f(M10 - NEXT10, 3.2)), tuple(f(M10 + NEXT10, 3.2)), color=SPREAD, width=2.4)
    row(BAGS[10:], 4.8, False)
    c.segment(tuple(f(M20 - MEAN20, 8.2)), tuple(f(M20 + MEAN20, 8.2)), color=RANGE, width=2.4)
    c.point(f(M20, 8.2), color=RANGE, r=2.6)
    for y, words, colour in ((1.3, "bags 1 to 10", READ), (3.2, "for one more bag", SPREAD), (5.9, "bags 11 to 20", READ),
                             (8.2, "for the mean of 20", RANGE)):
        c.text(f(2.59, y), words, pos="right", gap=0, color=colour)
