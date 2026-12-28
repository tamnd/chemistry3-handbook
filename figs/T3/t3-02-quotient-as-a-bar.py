"""T3, Chapter 2, fig:hzx-quotient-as-a-bar. Three rooms with exposure and limit as bars, and the quotient beside them."""

from _t3 import GONE, MASS, WRONG, page, says, words
from _t3_02 import rect
from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("t3-02-quotient-as-a-bar", size=(FULL, 3.0), kind="graph",
        alt="Three pairs of bars on one scale from 0 to 450 milligrams in a cubic metre. Room 1: 10 of 25, quotient 0.4. Room 2: 6 "
            "of 5, quotient 1.2. Room 3: 90 of 450, quotient 0.2. The third room has the longest bars and the lowest quotient.")
def views(c):
    page(c, FULL, 3.0)
    rooms = [("room 1", 10, 25), ("room 2", 6, 5), ("room 3", 90, 450)]
    f = ph.Frame(c, (0, 450), (0, 3), box=(2.1, 1.35, 10.6, 6.0))
    f.axes("", "", xticks=range(0, 451, 100), yticks=(), over=0.2)
    words(c, 6.35, 0.55, "milligrams of vapour in a cubic metre of air")
    words(c, 12.2, 6.75, "HQ")
    for i, (n, e, m) in enumerate(rooms):
        y = 2.5 - i
        a, b = f(0, y + 0.03), f(e, y + 0.3)
        rect(c, a[0], a[1], b[0], b[1], GONE, GONE, 0.45, 0.8)
        a, d = f(0, y - 0.3), f(m, y - 0.03)
        rect(c, a[0], a[1], d[0], d[1], MASS, MASS, 0.75, 0.8)
        words(c, 0.35, f(0, y)[1], n, pos="right")
        words(c, b[0] + 0.12, f(0, y + 0.165)[1], str(e), pos="right", colour=GONE)
        words(c, d[0] - 0.12 if m > 300 else d[0] + 0.12, f(0, y - 0.165)[1], str(m), pos="left" if m > 300 else "right", colour=MASS)
        words(c, 12.2, f(0, y)[1], f"{e / m:.1f}", colour=WRONG if e > m else "ink")
    rect(c, 3.6, 6.6, 3.95, 6.9, GONE, GONE, 0.45, 0.8)
    words(c, 4.1, 6.75, "is there", pos="right", colour=GONE)
    rect(c, 6.6, 6.6, 6.95, 6.9, MASS, MASS, 0.75, 0.8)
    words(c, 7.1, 6.75, "may be there", pos="right", colour=MASS)
    says(c, 13.2, 0.55, "invented")
