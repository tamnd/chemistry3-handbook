"""S13, Chapter 12, fig:dec-problem-read-the-curve. A falling curve to read a half-life of 6 hours."""

from _s13 import page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def y(t):
    return 120 * 0.5 ** (t / 6)


assert abs(y(3.51) - 80) < 0.05 and abs(y(9.51) - 40) < 0.05 and y(24) == 7.5


@figure("s13-12-problem-read-the-curve", size=(FULL, 2.8), kind="graph",
        alt="A falling curve of radiation against time in hours on a grid. It starts at 120 and goes through 60 at 6 hours, 30 at 12 "
            "hours and 15 at 18 hours.")
def curve(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 20), (0, 128), box=(1.3, 1.3, 12.6, 6.2))
    f.axes("", r"\text{Radiation}", "", "", xticks=range(0, 21, 2), yticks=range(0, 121, 20))
    c.curve(f.fn(y), color="ink", width=1.4)
    c.text((6.95, 0.45), "Time (h)")
