"""E1, Chapter 12, fig:pil-problem-read-the-curve. The curve of a substance with a half-life of three hours, to read."""

import numpy as np
from _e1 import page
from _e1_12 import ACTIVE, one_tablet, top_of, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

XS = np.linspace(0, 14, 421)
YS = [100 * one_tablet(x, 3.0, 1.5) for x in XS]
AT = {t: 100 * one_tablet(t, 3.0, 1.5) for t in (5, 7, 8, 10, 13)}
assert abs(top_of(3.0, 1.5) - 1.474) < 0.001 and round(max(YS)) == 71
assert abs(AT[8] / AT[5] - 0.5) < 0.003 and abs(AT[10] / AT[7] - 0.5) < 0.001 and AT[13] < 6
assert [round(AT[t], 1) for t in (5, 7, 8, 10)] == [37.2, 23.5, 18.6, 11.7]


@figure("e1-12-problem-read-the-curve", size=(FULL, 2.7), kind="graph",
        alt="The amount in the blood in percent against the hours from 0 to 14, with a grid. The curve climbs to 71 percent at one and a half hours and then falls: 37 at 5 hours, 19 at 8 hours, 12 at 10 hours and "
            "6 at 13 hours.")
def curve(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 14), (0, 80), box=(1.0, 1.0, 12.8, 5.9))
    f.axes("", "", "", "", xticks=range(15), yticks=range(0, 81, 10), over=(0.25, 0.25))
    c.path(f.pts(XS, YS), color=ACTIVE, width=1.8)
    words(c, 0.1, 6.45, "percent of the tablet", pos="right")
    words(c, 13.1, 0.4, "hours", pos="left")
