"""S15, Chapter 7, fig:run-sandwiches-beside-molecules. The recipe of the sandwich above the equation of water."""

from _s15 import MARK, STRUT, page
from _s15_06 import eq, line, write
from _s15_07 import bread, cheese, sandwich

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s15-07-sandwiches-beside-molecules", size=(FULL, 2.6), kind="drawing",
        alt="Two lines. Above: two slices of bread plus one slice of cheese to one sandwich. Below: two molecules of H2 plus one molecule of O2 to two molecules of H2O, with the equation 2 H2 plus O2 to 2 H2O.")
def f(c):
    page(c, FULL, 2.6)
    bread(c, 1.75, 5.4, 1.2)
    bread(c, 3.25, 5.4, 1.2)
    c.text((4.75, 5.4), "+", size="Large")
    cheese(c, 6.15, 5.4, 1.3)
    c.arrow((7.6, 5.4), (9.2, 5.4), color=MARK, width=1.4)
    sandwich(c, 11.1, 5.4, 1.5)
    for x, t in ((2.5, "2 slices"), (6.15, "1 slice"), (11.1, "1 sandwich")):
        c.text((x, 4.25), STRUT + t)
    c.segment((0.4, 3.75), (13.0, 3.75), color="light", width=0.8)
    line(c, 2.5, 2.45, [("H2", 2)], r=0.36, cols=2)
    c.text((4.75, 2.45), "+", size="Large")
    line(c, 6.15, 2.45, [("O2", 1)], r=0.36)
    c.arrow((7.6, 2.45), (9.2, 2.45), color=MARK, width=1.4)
    line(c, 11.1, 2.45, [("H2O", 2)], r=0.36, cols=2)
    write(c, 6.75, 0.85, eq("2 H2 + O2 -> 2 H2O"), "Large")
