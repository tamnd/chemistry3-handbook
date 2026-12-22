"""P1, Chapter 1, fig:ato-brightness. The brightness of photos/graphite-stm along a line through seven spots.

We read the values from the file, from the point (80, 335) to the point (110, 12) of the picture: one value for each five
points of the way, each the mean of a strip nine points wide, smoothed over nine points along the way.
"""

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

BRIGHT = [69, 63, 86, 133, 177, 212, 232, 209, 144, 79, 54, 68, 99, 142, 188, 223, 216, 164, 100, 60, 64, 102, 147, 187, 223,
          225, 181, 119, 69, 59, 94, 150, 202, 235, 230, 182, 110, 55, 44, 79, 140, 191, 216, 215, 186, 128, 68, 50, 85, 143,
          190, 216, 218, 192, 139, 81, 52, 65, 106, 158, 205, 227, 210, 166, 112]
TOPS = (30, 77, 123, 167, 212, 258, 305)
STEP = (TOPS[-1] - TOPS[0]) / 6
assert f"{STEP:.1f}" == "45.8" and f"{STEP * 0.5 / 92:.3f}" == "0.249"


@figure("p1-01-brightness-line", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="A wavy line with seven tops at 30, 77, 123, 167, 212, 258 and 305 picture points. The tops have a brightness of "
            "about 220 and the valleys of about 55. A line over the tops marks six steps, 275 points together.")
def line(c):
    f = ph.Frame(c, (0, 330), (0, 290))
    f.axes(r"\text{way along the line}", r"\text{brightness}", "points", "", xticks=range(0, 301, 50), yticks=(0, 50, 100, 150, 200, 250))
    c.path([(5 * i, b) for i, b in enumerate(BRIGHT)], color=GRAIN, width=1.4)
    for t in TOPS:
        c.segment((t, 238), (t, 262), color=MARK, width=0.8)
    c.segment((TOPS[0], 250), (TOPS[-1], 250), color=MARK, width=0.8)
    c.text(((TOPS[0] + TOPS[-1]) / 2, 276), "six steps: 275 points", color=MARK)
