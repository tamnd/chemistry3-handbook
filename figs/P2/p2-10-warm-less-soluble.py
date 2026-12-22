"""P2, Chapter 10, fig:sto-warm. Calcite and carbon dioxide in cold and in hot water, with the formulas of WATEQ4F."""

import math

from _p2_10 import MARK, cave

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

# log10 K = A + B T + C/T + E/T^2 + F log10 T, Ball and Nordstrom 1991, Table 2
FIT = {"ksp": (-171.9065, -0.07799300, 2839.3190, 0.0, 71.59500), "k1": (-356.3094, -0.06091964, 21834.37, -1684915.0, 126.8339),
       "k2": (-107.8871, -0.03252849, 5151.79, -0.563714e6, 38.92561), "kh": (108.3865, 0.01985076, -6919.53, 0.669365e6, -40.45154),
       "kw": (-283.9710, -0.05069842, 13323.0, -0.111967e7, 102.24447)}


def constants(t):
    k = t + 273.15
    return {n: 10 ** (a + b * k + c / k + e / k ** 2 + f * math.log10(k)) for n, (a, b, c, e, f) in FIT.items()}


def held(p, t):
    return cave(p, **constants(t))["ca"] * 100090


AT25 = {n: round(math.log10(v), 2) for n, v in constants(25).items()}
assert AT25 == {"ksp": -8.48, "k1": -6.35, "k2": -10.33, "kh": -1.47, "kw": -14.0}
assert 4.3 < constants(25)["ksp"] / constants(90)["ksp"] < 4.5
assert round(held(4.2e-4, 90)) == 20 and round(held(0.010, 25)) == 139


@figure("p2-10-warm-less-soluble", size=(FULL, 2.8), kind="graph",
        alt="Left the solubility product of calcite against the temperature. It falls from 4.2 billionths at 0 degrees to 3.3 "
            "at 25 and 0.8 at 90. Right the limestone in a litre. With the gas of a soil it falls from 209 mg at 0 degrees "
            "to 50 at 90, with outside air from 73 to 20.")
def warm(c):
    ts = list(range(0, 91, 3))
    f = pl.Frame(c, (0, 90), (0, 5), box=(0, 0, 9.4, 6.8))
    f.axes("t", "K_\\mathrm{sp}/10^{-9}", xunit="\\text{°C}", xticks=[0, 25, 50, 75], yticks=[0, 1, 2, 3, 4, 5])
    c.path([f(t, constants(t)["ksp"] * 1e9) for t in ts], color=MARK, width=2.0)
    g = pl.Frame(c, (0, 90), (0, 250), box=(14.0, 0, 23.6, 6.8))
    g.axes("t", "\\text{limestone}", xunit="\\text{°C}", yunit="\\text{mg for a litre}", xticks=[0, 25, 50, 75], yticks=[0, 50, 100, 150, 200, 250])
    for p, words, colour, y in ((0.010, "with the gas of a soil", MARK, 165), (4.2e-4, "with outside air", "ink", 62)):
        c.path([g(t, held(p, t)) for t in ts], color=colour, width=2.0)
        c.text(g(24 if p > 0.001 else 28, y), words, pos="right", gap=0, color=colour)
