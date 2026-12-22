"""F1, Chapter 7, fig:req-trial. The time of the top for each guess of the fast half-life, with the slow one at 660 minutes."""

import math

from _f1_07 import B, C, FIELD, top

from chb.figlib import figure, tint
from chb.figlib import physics as ph


def peak(h):
    return top(math.log(2) / 660, math.log(2) / h)


def back(minutes):
    """The half-life that puts the top at this time."""
    low, high = 30.0, 100.0
    while high - low > 1e-6:
        mid = (low + high) / 2
        low, high = (mid, high) if peak(mid) < minutes else (low, mid)
    return low


assert [round(peak(h)) for h in (50, 55, 57, 60)] == [201, 215, 220, 228]
assert 3.4 < back(230) - back(220) < 4.0 and 3.4 < back(220) - back(210) < 4.0


@figure("f1-07-trial", size=(4.55, 2.9), kind="graph",
        alt="A rising curve of the time of the top against the fast half-life from 40 to 70 minutes. Four guesses are marked: 50, 55, 57 and 60 minutes. "
            "A line at 220 minutes meets the curve at 57. A band from 210 to 230 minutes covers half-lives from 53 to 61 minutes.")
def trial(c):
    f = ph.Frame(c, (40, 70), (170, 260), box=(0, 0, 12.4, 7.2))
    a, b = back(210), back(230)
    c.polygon([f(40, 210), f(a, 210), f(b, 230), f(40, 230)], fill=tint(C, 0.86), color="none", width=0)
    c.polygon([f(a, 170), f(b, 170), f(b, 230), f(a, 210)], fill=tint(C, 0.86), color="none", width=0)
    f.axes("", "", "", "", xticks=(40, 45, 50, 55, 60, 65, 70), yticks=(180, 200, 220, 240, 260), over=0.3)
    c.curve(f.fn(peak), color=FIELD, width=1.7)
    c.path([f(40, 220), f(back(220), 220), f(back(220), 170)], color=C, width=1.3, dash="dashed")
    c.points([f(h, peak(h)) for h in (50, 55, 57, 60)], color=B, r=3.2)
    c.text(f(50.5, peak(50) - 5), "first guess", pos="right", gap=0, color=B)
    c.text(f(57.2, 178), "57 min", pos="right", gap=0, color=C)
    c.text((0.1, 7.95), "time of the top (min)", pos="right", gap=0)
    c.text((6.2, -1.15), "fast half-life (min)", pos="center")
    c.view(-1.1, 13.2, -1.6, 8.3)
