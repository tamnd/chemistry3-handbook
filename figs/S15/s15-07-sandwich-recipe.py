"""S15, Chapter 7, fig:run-sandwich-recipe. The recipe of a sandwich, written like an equation."""

from _s15 import COUNTS, MARK, page
from _s15_07 import bread, cheese, sandwich

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s15-07-sandwich-recipe", size=(FULL, 1.35), kind="drawing",
        alt="Two slices of bread plus one slice of cheese, an arrow, one sandwich. Under it: 2 bread plus 1 cheese to 1 sandwich. The 2 is orange.")
def f(c):
    page(c, FULL, 1.35)
    bread(c, 1.6, 2.2, 1.5)
    bread(c, 3.4, 2.2, 1.5)
    c.text((4.9, 2.2), "+", size="Large")
    cheese(c, 6.2, 2.2, 1.6)
    c.arrow((7.5, 2.2), (9.2, 2.2), color=MARK, width=1.5)
    sandwich(c, 11.1, 2.2, 1.7)
    c.text((2.5, 0.75), r"\textcolor[HTML]{" + COUNTS[1:] + "}{2} bread")
    c.text((4.9, 0.75), "+")
    c.text((6.2, 0.75), "1 cheese")
    c.text((11.1, 0.75), "1 sandwich")
