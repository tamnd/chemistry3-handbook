"""P7, Chapter 9, fig:way-check-hundred-seconds. A falling current with two empty places, for question 1. The answers are not shown."""

from _p7 import STRUT, page
from _p7_09 import names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

A = 60.0                                          # µA after one second
assert A / 9**0.5 == 20 and (A / 12) ** 2 == 25


@figure("p7-09-check-hundred-seconds", size=(FULL, 2.8), kind="graph",
        alt="The current in microamperes against the time from 0 to 40 seconds. The curve falls like one over the root of the time. Three dots: 1 second and 60 microamperes; 9 seconds and a question "
            "mark for the current; a question mark for the time and 12 microamperes. The upright axis has no numbers.")
def check(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 40), (0, 75), box=(1.2, 1.2, 12.7, 5.95))
    f.axes("", "", "", "", xticks=(0, 1, 9), yticks=(), over=0.12)
    names(c, f, "time", "current", down=0.85, up=0.2)
    first = (A / 75) ** 2
    ts = [first * (40 / first) ** (k / 200) for k in range(201)]
    f.curve((ts, [A / t**0.5 for t in ts]), color="accent", width=2.4)
    for t, words, pos in ((1, "1 s, 60 µA", "right"), (9, "9 s, ? µA", 50), (25, "? s, 12 µA", 60)):
        f.point(t, A / t**0.5)
        c.text(f(t, A / t**0.5), STRUT + words, pos=pos, gap=6)
