"""S15, Chapter 7, fig:run-made-and-left. The table after the work: sandwiches, slices that are left over, an empty plate."""

from _s15 import MARK, STRUT, page
from _s15_07 import bread, plate, run, sandwich

from chb.figlib import FULL, figure

COLOURS = "real"
FIRST, MADE, LEFT, _ = run({"bread": 2, "cheese": 1}, {"sandwich": 1}, {"bread": 11, "cheese": 4})
assert (FIRST, MADE["sandwich"], LEFT["bread"]) == ("cheese", 4, 3)


@figure("s15-07-made-and-left", size=(FULL, 1.75), kind="drawing",
        alt="Three places on the table. Left: four sandwiches. Middle: three slices of bread that are left over. Right: an empty plate with a dashed border, the cheese has run out.")
def f(c):
    page(c, FULL, 1.75)
    for k in range(4):
        sandwich(c, 1.5 + 1.95 * (k % 2), 3.35 - 1.15 * (k // 2), 1.2)
    for k in range(3):
        bread(c, 6.0 + 1.2 * k, 2.75, 1.1)
    plate(c, 11.5, 2.75, 1.0, empty=True)
    for x, a, b in ((2.5, "made", "4 sandwiches"), (7.2, "left over", "3 slices of bread"), (11.5, "run out", "no cheese")):
        c.text((x, 1.05), STRUT + a, color=MARK)
        c.text((x, 0.5), STRUT + b)
