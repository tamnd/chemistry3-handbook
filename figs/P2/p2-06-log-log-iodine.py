"""P2, Chapter 6, fig:fas-log-log-iodine. On log axes the fall is a line, and its slope is the order."""

import math

import numpy as np
from _p2_06 import IODIDE, MARK, nine
from _p2_06_fit import panels, residuals

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

M0, C0, TS, U = nine()
X, Y = np.log10(1000 * M0), np.log10(TS / (1000 * C0))          # s for each mmol/L of vitamin C
FIT = pl.linear_fit(X, Y)
REST = 100 * (10 ** (Y - FIT(X)) - 1)                  # percent
assert round(FIT.slope, 2) == -2.30 and round(FIT.slope_err, 2) == 0.14
assert round(2 ** -FIT.slope, 1) == 4.9 and REST.min() > -20 and REST.max() < 25


@figure("p2-06-log-log-iodine", size=(WIDE, 3.5), kind="graph",
        alt="Two graphs with the same log axis, the iodide in the glass from 3 to 15 millimoles per litre. Above, the "
            "switch time for each millimole per litre of vitamin C, also on a log axis: nine points near a straight line "
            "with the slope minus 2.30 plus or minus 0.14. Twice the iodide divides the time by 4.9. Below, the "
            "residuals in percent: they lie between minus 20 and plus 25 with no clear order.")
def log_log_iodine(c):
    xt, yt = (3, 4, 6, 8, 10, 14), (5, 10, 20, 50, 100, 200)
    f, g = panels(c, (math.log10(3), math.log10(15)), (math.log10(5), math.log10(200)), (-30, 30))
    ticks = {"xticks": [math.log10(v) for v in xt], "xticklabels": [str(v) for v in xt]}
    f.axes(x="", y=r"t_\mathrm{s}/c_0", yunit="s\\,L/mmol", over=(0.8, 0.7), xticks=ticks["xticks"],
           xticklabels=[""] * len(xt), yticks=[math.log10(v) for v in yt], yticklabels=[str(v) for v in yt])
    f.fit_line(FIT, math.log10(3.2), math.log10(14.2), color=MARK, width=1.4)
    f.errorbars(X, Y, yerr=U / TS / math.log(10), color=IODIDE, r=2.2)
    c.text(f(math.log10(6.6), math.log10(58)), "slope: −2.30 ± 0.14", pos="above right", color=MARK, gap=3)
    a, b = math.log10(4), math.log10(8)
    c.path([f(a, FIT(a)), f(a, FIT(b)), f(b, FIT(b))], color="muted", width=0.7, dash="dashed")
    c.label(f(a, (FIT(a) + FIT(b)) / 2), r"\div 4.9", pos="left", gap=3)
    c.label(f((a + b) / 2, FIT(b)), r"\times 2", pos="below", gap=3)
    residuals(c, g, X, REST, IODIDE, unit=" (\\%)", yerr=100 * U / TS, x="m_0", xunit="mmol/L", yticks=(-20, 0, 20),
              **ticks)
