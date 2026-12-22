"""P2, Chapter 6, fig:fas-ln-line. The logarithm of what is left in run 26 is a straight line."""

import numpy as np
from _p2_06 import FIT26, K26, LEFT26, MARK, N2O5, T26
from _p2_06_fit import panels, residuals

from chb.figlib import WIDE, figure

Y = np.log(LEFT26)
REST = Y - FIT26(T26)
assert 0.0300 < np.abs(REST).max() < 0.031 and round(K26, 4) == 0.0900 and round(FIT26.slope_err, 4) == 0.0003


@figure("p2-06-ln-line", size=(WIDE, 3.5), kind="graph",
        alt="Two graphs with the same time axis from 0 to 40 minutes. Above, the natural logarithm of the pressure of "
            "N2O5 in mmHg falls from 5.6 to 2.4, and all 16 points lie on a straight line with the slope minus 0.0900 "
            "per minute. Below, the residuals: 15 of them are smaller than 0.015, and the last one is 0.031.")
def ln_line(c):
    assert np.sort(np.abs(REST))[-2] < 0.015
    f, g = panels(c, (0, 40), (2, 6), (-0.04, 0.04))
    f.axes(x="", y=r"\ln(p/\mathrm{mmHg})", over=(0.8, 0.7), xticks=range(0, 41, 10), xticklabels=[""] * 5,
           yticks=range(2, 7))
    f.fit_line(FIT26, 1.5, 39.5, color=MARK, width=1.2)
    c.points(list(f.pts(T26, Y)), color=N2O5, r=2.2)
    c.text(f(11.5, 5.2), "slope: −0.0900 ± 0.0003 per minute", pos="above right", color=MARK, gap=2)
    residuals(c, g, T26, REST, N2O5, x="t", xunit="min", xticks=range(0, 41, 10), yticks=(-0.03, 0, 0.03))
