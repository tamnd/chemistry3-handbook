"""P2, Chapter 6, fig:fas-one-over-bends. One over what is left in run 26 bends away from each line."""

import numpy as np
from _p2_06 import LEFT26, MARK, N2O5, T26
from _p2_06_fit import panels, residuals

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

Y = 1000 / LEFT26                                      # 1/mmHg, times 1000
FIT = pl.linear_fit(T26, Y)
REST = Y - FIT(T26)
assert [round(v) for v in (REST[0], REST.min(), REST[-1])] == [9, -11, 24]


@figure("p2-06-one-over-bends", size=(WIDE, 3.5), kind="graph",
        alt="Two graphs with the same time axis from 0 to 40 minutes. Above, one over the pressure of N2O5: 16 points on a "
            "curve that turns upward, and the best straight line, which misses it. Below, the residuals in thousandths "
            "of one per mmHg: they fall from plus 9 to minus 11 and climb to plus 24, on a smooth curve.")
def one_over_bends(c):
    f, g = panels(c, (0, 40), (-10, 90), (-20, 30))
    f.axes(x="", y=r"10^3/p", yunit="mmHg^{-1}", over=(0.8, 0.7), xticks=range(0, 41, 10), xticklabels=[""] * 5,
           yticks=range(0, 91, 30))
    f.fit_line(FIT, 1.0, 39.5, color=MARK, width=1.2)
    c.points(list(f.pts(T26, Y)), color=N2O5, r=2.2)
    c.text(f(20, 32), "the best line", pos="above left", color=MARK, gap=4)
    residuals(c, g, T26, REST, N2O5, join=True, x="t", xunit="min", xticks=range(0, 41, 10), yticks=(-10, 0, 10, 20))
