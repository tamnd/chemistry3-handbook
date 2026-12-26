"""T1, Chapter 6, Section 6, for the check. Three roads on the chart of moist air."""

from _t1 import page
from _t1_06 import at_percent, chart, dew, dot, p_star, words

from chb.figlib import FULL, figure

H = 3.5


@figure("t1-06-check-road", size=(FULL, H), kind="graph",
        alt="The chart of moist air with three roads. Road 1 goes level to the right from 10 to 25 degrees Celsius at 5 grams. Road 2 goes level to the left from 32 degrees at 17 grams, turns at the line of 100 percent and goes down along it to 15 degrees. Road 3 goes straight up at 35 degrees from 6 to 13 grams.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.45, 1.35, 12.3, 7.8), (100, 70, 50, 30, 10), xticks=range(0, 41, 10))
    road = dict(width=2.2, arrow="->", color="ink")
    pw = 17 / 14.7 * p_star(20)
    turn = dew(pw)
    w = at_percent(turn, 100)
    c.path([at(10, 5), at(25, 5)], **road)
    c.path([at(32, w), at(turn, w), *(at(turn - (turn - 15) * k / 30, at_percent(turn - (turn - 15) * k / 30, 100)) for k in range(1, 31))], **road)
    c.path([at(35, 6), at(35, 13)], **road)
    for p in (at(10, 5), at(32, w), at(35, 6)):
        dot(c, p)
    words(c, *at(17.5, 6.1), "1", size="large")
    words(c, *at(27, w + 1.2), "2", size="large")
    words(c, *at(35.9, 9.4), "3", size="large")
