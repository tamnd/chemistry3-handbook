"""E1, Chapter 4, fig:sun-day. The UV index over a clear day in June at a latitude of 45 degrees, by the formula of Madronich."""

from _e1_04 import AMBER, UVB, dose, index, lines, page, quad, say, sun, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

assert round(index(12), 1) == 10.5 and round(index(8), 1) == 3.7
SHARE = dose(10, 14) / dose(4, 20)
assert round(SHARE, 2) == 0.55
assert index(7.65) < 3 < index(7.75)


@figure("e1-04-day-of-uv", size=(FULL, 2.6), kind="graph",
        alt="The UV index against the hour of a clear day in June. It is below 1 at six, 3.7 at eight, 10.5 at noon and falls the same way in the afternoon. The four hours round noon are marked, "
            "and they have 55 percent of the whole day. A dashed line stands at an index of 3.")
def day(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (5, 19), (0, 12), box=(1.1, 0.95, 9.7, 5.6))
    c.path([f(10, 0), *[f(10 + 0.1 * k, index(10 + 0.1 * k)) for k in range(41)], f(14, 0)], closed=True, color=None, fill=tint(UVB, 0.72), layer=BACK)
    f.axes("", "", xticks=(6, 8, 10, 12, 14, 16, 18), yticks=(0, 3, 6, 9, 12))
    say(c, 5.4, 0.25, "hour of the day, by the sun")
    say(c, 0.4, 6.15, "UV index", pos="right")
    c.path([f(5 + 0.1 * k, index(5 + 0.1 * k)) for k in range(141)], color=UVB, width=2.0)
    c.segment(f(5, 3), f(19, 3), color=AMBER, width=1.2, dash="dashed")
    lines(c, f(12, 0)[0], f(0, 5.4)[1], ("55 percent", "of the day"))
    sun(c, (11.6, 5.1), 0.36)
    lines(c, 10.1, 3.6, ("Between 10 and 14", "more than half of", "all of it arrives."), pos="right")
    lines(c, 10.1, f(0, 3)[1] - 0.1, ("index 3",), colour=AMBER, pos="right")
