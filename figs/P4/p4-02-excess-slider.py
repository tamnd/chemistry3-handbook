"""P4, Chapter 2, fig:fad-excess-slider. The still picture of interactive/excess-slider: five times as much B."""

import math

from _p4_02 import FULL, GREY, HIDDEN, USED, frame, page, scarce, tint

from chb.figlib import figure

M = 5


@figure("p4-02-excess-slider", size=(FULL, 2.3), kind="graph",
        alt="A thick curve of A falls from 1 with five times as much B, and a thin true order one lies a little below it. On the right a bar for B is "
            "filled to 80 percent, and words say that the constant is 10 percent too small.")
def slider(c):
    page(c, FULL, 2.3)
    f = frame(c, (0, 5), (0, 1), (1.0, 0.9, 7.2, 5.15))
    f.axes("k[\\mathrm{B}]_0t", "[\\mathrm{A}]/[\\mathrm{A}]_0", xticks=range(6), yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"], over=0.2)
    f.curve(lambda t: math.exp(-t), 0, 5, color="ink", width=0.8)
    f.curve(lambda t: scarce(M, t), 0, 5, color=USED, width=2.0)
    c.text((11.3, 4.95), "5 B for each A", pos="center")
    c.segment((9.5, 4.35), (13.1, 4.35), color="muted", width=1.6)
    c.circle((9.5 + 3.6 * math.log10(M) / 2, 4.35), 0.16, n=36, color=USED, width=1.0, fill=USED)
    c.text((11.3, 3.1), "left of B at the end", pos="center", color=HIDDEN)
    c.path([(9.5, 2.35), (13.1, 2.35), (13.1, 2.75), (9.5, 2.75)], closed=True, color=GREY, width=0.8)
    c.path([(9.5, 2.35), (9.5 + 3.6 * 0.8, 2.35), (9.5 + 3.6 * 0.8, 2.75), (9.5, 2.75)], closed=True, color=HIDDEN, width=0.8, fill=tint(HIDDEN, 0.6))
    c.text((11.3, 2.0), "80 percent", pos="center", color=HIDDEN)
    c.text((11.3, 1.2), "the constant comes out", pos="center")
    c.text((11.3, 0.8), "10 percent too small", pos="center")
