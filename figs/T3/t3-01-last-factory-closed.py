"""T3, Chapter 1, fig:www-last-factory-closed. What is made and what escapes in each year."""

from _t3 import BACK, GONE, MASS, page, says, tint, words
from _t3_01 import LOST, graph
from chb.figlib import FULL, figure


@figure("t3-01-last-factory-closed", size=(FULL, 2.75), kind="graph",
        alt="A graph over 100 years. The mass that is made is a flat blue-grey line at 1000 tonnes a year that drops to zero after "
            "the year 30. The mass that escapes climbs in ochre to its largest value, 599 tonnes, in the first year after the end, "
            "and then falls slowly. After 23 more years it is still half as large.")
def views(c):
    page(c, FULL, 2.75)
    f = graph(c, (1.4, 1.25, 12.8, 5.6), (0, 100), (0, 1100), range(0, 101, 20), range(0, 1001, 250), "years", "tonnes in one year")
    f.curve(((0, 30, 30, 100), (1000, 1000, 0, 0)), color=MASS, width=1.8)
    xs = list(range(1, 101))
    c.path([f(1, 0), *f.pts(xs, LOST), f(100, 0)], closed=True, color=None, fill=tint(GONE, 0.8), layer=BACK)
    f.curve((xs, LOST), color=GONE, width=1.8)
    f.point(31, LOST[30], color=GONE, r=2.6)
    words(c, *f(31.5, 900), "made: the factory closes in the year 30", pos="right", colour=MASS)
    words(c, *f(34, 660), "largest leak: 600 t in the first year after the end", pos="right", colour=GONE)
    words(c, *f(65, 330), "escapes from what is in use", pos="right", colour=GONE)
    says(c, 13.2, 0.25, "computed")
