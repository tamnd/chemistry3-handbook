"""A1, Chapter 3, fig:std-old-iodine-answer. The straight line through the six points, and the day of one percent."""

import numpy as np

from _a1_03 import BASE, STRUT, WRONG, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WEEKS = (50.12, 49.96, 49.83, 49.62, 49.49, 49.30)
SLOPE, START = np.polyfit(range(6), WEEKS, 1)
DAY = -0.01 * START / SLOPE
assert round(START, 2) == 50.13 and round(-SLOPE, 3) == 0.163 and round(DAY, 1) == 3.1


@figure("a1-03-answer-old-iodine", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="The six points with a straight line that starts at 50.13 and falls by 0.163 each week. A level line lies 1 percent below the start, at 49.63. The two lines meet at 3.1 weeks.")
def line(c):
    page(c, FULL, 2.2)
    f = ph.Frame(c, (0, 5.4), (49.2, 50.2), box=(1.9, 1.05, 12.6, 4.85))
    f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5), yticks=(49.2, 49.4, 49.6, 49.8, 50.0, 50.2), yticklabels=("49.2", "49.4", "49.6", "49.8", "50.0", "50.2"), grid=True)
    low = 0.99 * START
    c.segment(f(0, low), f(5.4, low), color=WRONG, width=1.3, dash="dashed")
    c.text(f(0.12, low) + (0, -0.27), STRUT + "1 \\% below the first number", pos="right", color=WRONG)
    c.segment(f(0, START), f(5.4, START + 5.4 * SLOPE), color=BASE, width=2.2)
    for k, y in enumerate(WEEKS):
        c.circle(f(k, y), 0.11, n=26, fill="ink", color="ink")
    c.segment(f(DAY, low), f(DAY, 49.2), color="ink", width=1.1, dash="dashed")
    c.text(f(DAY, 49.3) + (0.12, 0), STRUT + "3.1 weeks", pos="right")
    c.text((2.05, 5.15), STRUT + "iodine, mmol/L", pos="right", color="mutedtext")
    c.text((12.6, 0.3), STRUT + "weeks", pos="left", color="mutedtext")
