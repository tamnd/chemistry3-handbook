"""P2, Chapter 6, fig:fas-arrhenius-1921. The six rate constants of 1921 on one line, over a factor of 6000."""

import math

import numpy as np
from _p2_06 import ARR, EA, EA_ERR, K_1921, MARK, N2O5, T_1921, ZERO_C

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

X, Y = 1000 / T_1921, np.log10(K_1921)
FACTOR = K_1921.max() / K_1921.min()
assert round(FACTOR, -3) == 6000 and round(EA, 1) == 103.1 and round(EA_ERR, 1) == 0.5


@figure("p2-06-arrhenius-1921", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="A graph of the rate constant of N2O5 on a log axis against 1000 divided by the temperature in kelvin. The six "
            "points, from 65 degrees Celsius at the upper left to 0 degrees at the lower right, lie on a straight "
            "line. From the last to the first the rate constant grows 6000 times. The slope gives an activation energy "
            "of 103.1 plus or minus 0.5 kilojoules per mole.")
def arrhenius_1921(c):
    yt = range(-7, -1)
    pl.plot_frame(c, 2.9, 3.7, -7, -2, x="1000/T", y="k", xunit="K^{-1}", yunit="s^{-1}",
                  xticks=[2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7], yticks=yt, yticklabels=[f"10^{{{n}}}" for n in yt])
    c.segment(*((x, ARR(x) / math.log(10)) for x in (2.925, 3.69)), color=MARK, width=1.3)
    c.points(list(zip(X, Y, strict=True)), color=N2O5, r=2.6)
    for x, y, t in zip(X, Y, T_1921, strict=True):
        c.label((x, y), rf"{t - ZERO_C:.0f}\,^\circ\mathrm{{C}}", pos="above right", color=N2O5, gap=4)
    c.label((3.02, -6.2), rf"E_\mathrm{{a}} = {EA:.1f} \pm {EA_ERR:.1f}\ \mathrm{{kJ/mol}}", pos="right", color=MARK)
