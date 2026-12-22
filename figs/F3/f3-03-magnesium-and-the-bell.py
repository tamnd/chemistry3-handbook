"""F3, Chapter 3, fig:sca-magnesium-and-the-bell. The results of the rod with the bell of the same mean and s."""

import math

from _f3_03 import COUNTS, MEAN, RESULTS, SPREAD, M, S, bars, bell, percent

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

FAR = (82 - M) / S
assert abs(FAR - 4.7) < 0.05 and 3.6e5 < 1 / math.erfc(FAR / math.sqrt(2)) < 3.75e5
assert sum(abs(v - M) <= 3 * S for v in RESULTS) == 99


@figure("f3-03-magnesium-and-the-bell", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="The histogram of the 100 results with a bell curve of the same mean, width and area. The curve follows the "
            "bars. The bar at 0.082 percent stands alone where the curve is flat on the axis, 4.7 standard deviations "
            "from the mean.")
def magnesium_and_the_bell(c):
    f = ph.Frame(c, (57.5, 83.5), (0, 17))
    ticks = [62, 66, 70, 74, 78, 82]
    f.axes("x", "", r"\%", "", xticks=ticks, xticklabels=[percent(t) for t in ticks], yticks=[0, 5, 10, 15], grid=False,
           over=(0.3, 0.5))
    bars(f, COUNTS)
    f.curve(lambda x: 100 * bell(x, M, S), 57.8, 83.2, color=MEAN, width=1.5)
    c.text(f(57.8, 17.2), "how many", pos="right", gap=0)
    c.arrow(f(M, 4.2), f(82, 4.2), color=SPREAD, width=0.9)
    c.path([f(82, 4.2), f(82, 1.2)], color=SPREAD, width=0.7, dash="dashed")
    c.label(f(77.6, 4.4), r"4.7\,s", pos="above", color=SPREAD, gap=2)
    c.path([f(M, 0), f(M, 100 * bell(M, M, S))], color=MEAN, width=0.8, dash="dashed")
