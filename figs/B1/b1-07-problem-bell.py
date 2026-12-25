"""B1, Chapter 7, fig:enz-problem-bell. Eight points of a bell with 5.0 and 8.0, for an enzyme invented for this page."""

from _b1 import page
from _b1_07 import graph
from _b1_numbers import with_proton
from chb.figlib import FULL, figure

LOW, HIGH = 5.0, 8.0
POINTS = {4: 0.09, 5: 0.50, 5.5: 0.76, 6: 0.90, 6.5: 0.94, 7: 0.90, 8: 0.50, 9: 0.09}
for ph, value in POINTS.items():
    assert abs((1 - with_proton(ph, LOW)) * with_proton(ph, HIGH) - value) < 0.006, ph


@figure("b1-07-problem-bell", size=(0.95 * FULL, 2.75), kind="graph",
        alt="Eight points of a bell: the rate as a share of the highest possible one is 0.09 at pH 4, 0.50 at 5, 0.76 at 5.5, 0.90 at 6, 0.94 at 6.5, 0.90 at "
            "7, 0.50 at 8 and 0.09 at 9.")
def draw(c):
    page(c, 0.95 * FULL, 2.75)
    at = graph(c, 1.3, 1.35, 10.8, 4.75, (3, 10), (0, 1), range(3, 11), (0, 0.25, 0.5, 0.75, 1), "pH", "share of the highest possible rate")
    for ph, value in POINTS.items():
        c.circle(at(ph, value), 0.11, fill="ink", color=None)
