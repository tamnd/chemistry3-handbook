"""F2, Chapter 8, fig:dis-what-helps. How high the band stands after the shaking, in three cases. A sketch: no values."""

import math

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f2-08-what-helps", size=(WIDE, 2.2), kind="graph",
        alt="Three curves that start at the same height and fall with time. The one that is left alone falls slowly. The one that is turned slowly falls faster. The one with salt falls fastest.")
def helps(c):
    f = ph.Frame(c, (0, 10), (0, 1.12), box=(0, 0, 7.4, 3.8))
    c.arrow(f(0, 0), f(10, 0), color="ink")
    c.arrow(f(0, 0), f(0, 1.12), color="ink")
    c.text(f(0, 1.12) + (0.2, 0.1), "height of the band", pos="right")
    c.text(f(10, 0) + (0, -0.1), "time", pos="below left")
    for k, col, words in ((0.07, "series1", "left alone"), (0.2, "series2", "turned slowly"), (0.65, "series3", "with salt")):
        c.curve([f(9.4 * i / 60, math.exp(-k * 9.4 * i / 60)) for i in range(61)], color=col, width=1.4)
        t = 2.6 if words == "with salt" else 9.4
        c.text(f(t, math.exp(-k * t)) + ((-0.1, -0.15) if t < 9 else (0, 0)), words, pos="below left" if t < 9 else "right", color=col)
