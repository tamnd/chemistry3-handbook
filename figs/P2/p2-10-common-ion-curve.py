"""P2, Chapter 10, fig:sto-common-ion-curve. All dissolved silver against chloride, with and without the ions of silver
that hold more than one chloride."""

import math

from _p2_10 import LOGK, MARK, solubility

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

K = 10 ** LOGK["AgCl"]
BETA = (10 ** 3.27, 10 ** 5.27, 10 ** 5.29, 10 ** 5.51)


def silver(x):
    return K * (1 / x + sum(b * x ** k for k, b in enumerate(BETA)))


SEA = 0.55
LOWEST = min((10 ** (-5 + k / 1000) for k in range(5001)), key=silver)
assert round(silver(LOWEST) * 1e7, 1) == 4.8 or round(silver(LOWEST) * 1e7, 1) == 4.9
assert 2e-3 < LOWEST < 2.6e-3 and silver(SEA) > solubility("AgCl") and round(K / SEA * 1e10, 1) == 3.2


@figure("p2-10-common-ion-curve", size=(FULL, 2.9), kind="graph",
        alt="Log axes. Chloride from 10 to the minus 5 to 1 mole in a litre, dissolved silver from 10 to the minus 10 to 10 "
            "to the minus 3. The dashed line of the short formula falls straight. The full curve leaves it near 10 to the "
            "minus 4, is lowest near 2 thousandths, and rises again. In sea water it is above the grey line for pure water.")
def curve(c):
    f = pl.Frame(c, (-5, 0), (-10, -3), box=(0, 0, 18, 7))
    f.axes("\\text{chloride}", "\\text{dissolved silver}", xunit="\\text{mol/L}", yunit="\\text{mol/L}", xticks=[-5, -4, -3, -2, -1, 0],
           yticks=[-10, -8, -6, -4], xticklabels=[f"10^{{{k}}}" for k in range(-5, 0)] + ["1"],
           yticklabels=[f"10^{{{k}}}" for k in (-10, -8, -6, -4)])
    p = math.log10(solubility("AgCl"))
    c.segment(f(-5, p), f(0, p), color="muted", width=0.9)
    c.segment(f(-5, math.log10(K) + 5), f(0, math.log10(K)), color="ink", width=1.2, dash="dashed")
    c.path([f(-5 + k / 20, math.log10(silver(10 ** (-5 + k / 20)))) for k in range(101)], color=MARK, width=2.0)
    q = (math.log10(SEA), math.log10(silver(SEA)))
    c.circle(f(*q), 0.17, color=None, fill=MARK)
    c.text(f(q[0] - 0.05, q[1] + 0.35), "sea water", pos="left", gap=0, color=MARK)
    c.text(f(-3.2, p + 0.4), "as much as in pure water")
    c.text(f(-1.9, -8.6), "short formula", pos="left", gap=0)
