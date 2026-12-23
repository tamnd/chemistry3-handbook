"""P4, Chapter 2, fig:fad-data-lab-three-points. The three constants with both laws, on plain axes and on axes with logarithms."""

import math

from _p4_02 import FORMED, FORWARD, FULL, K21, OH, dots, frame, line21, page, power21

from chb.figlib import figure


@figure("p4-02-data-lab-three-points", size=(FULL, 2.4), kind="graph",
        alt="Left, plain axes: three points, a straight line with a foot at 0.063 and a curve from zero. Right, axes with logarithms from 0.002 to 0.1: the "
            "power is straight there, and the line bends away from it above at both ends.")
def two(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 0.03), (0, 0.4), (1.1, 0.9, 5.5, 5.3))
    f.axes("[\\mathrm{OH^-}]_0", "k'", "", "1/min", xticks=(0, 0.008, 0.016, 0.024), yticks=(0, 0.1, 0.2, 0.3, 0.4), over=0.2)
    f.curve(line21, 0, 0.03, color=FORWARD, width=1.4)
    c.path([f(0.03 * (k / 80) ** 2, power21(0.03 * (k / 80) ** 2) if k else 0) for k in range(81)], color=FORMED, width=1.4, dash="dashed")
    dots(c, f, OH, K21, color="ink", r=2.4)
    lg = math.log10
    g = frame(c, (lg(0.002), -1), (-1.35, 0.05), (8.3, 0.9, 12.2, 5.3))
    g.axes("[\\mathrm{OH^-}]_0", "k'", "", "1/min", xticks=[lg(v) for v in (0.002, 0.008, 0.024, 0.1)], xticklabels=["0.002", "0.008", "0.024", "0.1"],
           yticks=[lg(v) for v in (0.05, 0.1, 0.2, 0.5, 1)], yticklabels=["0.05", "0.1", "0.2", "0.5", "1"], over=0.2)
    g.curve(lambda x: lg(line21(10 ** x)), lg(0.002), -1, color=FORWARD, width=1.4)
    g.curve(lambda x: lg(power21(10 ** x)), lg(0.002), -1, color=FORMED, width=1.4, dash="dashed")
    dots(c, g, [lg(v) for v in OH], [lg(v) for v in K21], color="ink", r=2.4)
    c.text(g(lg(0.0028), lg(line21(0.0028))), "line", pos="above", gap=4, color=FORWARD)
    c.text(g(lg(0.0042), lg(power21(0.0042))), "power", pos="below right", gap=3, color=FORMED)
