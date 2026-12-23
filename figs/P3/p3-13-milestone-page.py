"""P3, Chapter 13, fig:sqz-milestone-page. A sheet with axes and two points."""

from _p3_13 import ATM, GOLD, HOT, PLUM, dot, page, ph, share, words

from chb.figlib import FULL, figure

COLOURS = "real"
def miss(p, y, real):
    return 100 * (100 * share(HOT, p * ATM, real) / y - 1)


FIRST = [miss(10, 2.04, real) for real in (False, True)]


@figure("p3-13-milestone-page", size=(FULL, 3.4), kind="graph",
        alt="An empty sheet for the miss in percent, from minus 4 to 10, against the pressure from 0 to 110 atmospheres. Two "
            "points are drawn at 10 atmospheres: an open one for ideal gases at 8.0 and a full one for real gases at 8.5.")
def milestone_page(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (0, 110), (-4, 10), box=(1.8, 1.05, 10.6, 7.6))
    f.axes("p", "\\text{miss}", "atm", "percent", xticks=range(0, 111, 10), yticks=range(-4, 11), yticklabels=[str(v).replace("-", "−") if v % 2 == 0 else "" for v in range(-4, 11)])
    c.segment(f(0, 0), f(110, 0), width=1.2)
    dot(c, f(10, FIRST[0]), GOLD, r=0.13, open_=True)
    dot(c, f(10, FIRST[1]), PLUM, r=0.13)
    for y, colour, t, o in ((9.0, GOLD, "ideal gases", True), (8.0, PLUM, "real gases", False)):
        dot(c, f(72, y), colour, r=0.13, open_=o)
        words(c, f(72, y), t, pos="right", color=colour, gap=6)
