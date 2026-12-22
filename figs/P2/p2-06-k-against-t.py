"""P2, Chapter 6, fig:fas-k-against-t. The rate constants of 1921 on a plain axis: most of them lie near zero."""

import math

from _p2_06 import ARR, K_1921, MARK, N2O5, T_1921, ZERO_C

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

ORDER = T_1921.argsort()
assert round(K_1921.max() / K_1921.min(), -3) == 6000


@figure("p2-06-k-against-t", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="A graph of the rate constant of N2O5 against the temperature from 0 to 65 degrees Celsius. The points at "
            "0, 25 and 35 degrees lie on the axis, then the points climb steeply to 45, 55 and 65 degrees.")
def k_against_t(c):
    pl.plot_frame(c, 0, 70, 0, 5, x=r"\theta", y=r"10^3\,k", xunit="°C", yunit="s^{-1}", xticks=range(0, 71, 10),
                  yticks=range(6))
    c.curve([(0.5 * i, 1000 * math.exp(ARR(1000 / (0.5 * i + ZERO_C)))) for i in range(131)], color=MARK, width=0.8)
    for i in ORDER:
        c.point((T_1921[i] - ZERO_C, 1000 * K_1921[i]), color=N2O5, r=2.4)
    for i, dx, dy in zip(ORDER, (6.5, -4, -5, -6, -7, -7), (0.27, 0.27, 0.5, 0.45, 0.3, 0), strict=True):
        k = K_1921[i]
        n = math.floor(math.log10(k))
        c.label((T_1921[i] - ZERO_C + dx, 1000 * k + dy), rf"{k / 10 ** n:.1f} \times 10^{{{n}}}", pos="center",
                color=N2O5, tick=True)
