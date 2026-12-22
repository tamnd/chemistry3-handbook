"""P2, Chapter 6, fig:fas-orders-overlaid. Three whole orders beside the points of 2019: order 2 comes nearest."""

import math

import numpy as np
from _p2_06 import IODIDE, KERR, MARK, nine

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

_two = KERR["part"] == 2
M0, TS, U = 1000 * KERR["m0_mol_per_L"][_two], KERR["mean_s"][_two], KERR["u_mean_s"][_two]
X, Y = np.log10(M0), np.log10(TS)
_m, _c, _t, _ = nine()                                 # the wait goes with the first power of vitamin C
FIT = pl.linear_fit(np.log(_m), np.log(_t / _c))
assert round(FIT.slope, 1) == -2.3 and round(FIT.slope_err, 1) == 0.1


@figure("p2-06-orders-overlaid", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="A graph with two log axes: the switch time against the iodide in the glass. Five points fall steeply. Of "
            "three lines with the slopes for order 1, 2 and 3, the line of order 2 passes nearest, but the "
            "points fall more steeply than it: a line through them has a slope of minus 2.3.")
def orders_overlaid(c):
    x0, x1, y0, y1 = 0.5, 1.2, 1.0, 3.0
    xt, yt = (4, 6, 8, 10, 14), (10, 30, 100, 300, 1000)
    pl.plot_frame(c, x0, x1, y0, y1, x=r"m_0", y=r"t_\mathrm{s}", xunit="mmol/L", yunit="s",
                  xticks=[math.log10(v) for v in xt], yticks=[math.log10(v) for v in yt],
                  xticklabels=[str(v) for v in xt], yticklabels=[str(v) for v in yt])
    mx, my = X.mean(), Y.mean()
    for order, colour, dash, end, pos in ((1, "#8A5A00", "dashed", 1.155, "above"), (2, MARK, "solid", 1.155, "right"),
                                          (3, "#7B2D8B", "dash dot", 1.115, "below left")):
        c.curve([(x, my - order * (x - mx)) for x in (0.53, end)], color=colour, dash=dash, width=1.4)
        c.text((end, my - order * (end - mx)), f"order {order}", pos=pos, color=colour, gap=3)
    pl.errorbars(c, X, Y, yerr=U / TS / math.log(10), color=IODIDE, r=2.2)
