"""P2, Chapter 6, fig:fas-collide-against-theory. The simulated crowd keeps to the line of the theory."""

import math
import os

from _p2_06 import MARK, ROOT

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

_t = pl.read_table(os.path.join(ROOT, "sims", "P2", "collide", "out", "arrhenius.csv"))
T, K, U, EXACT = _t["T_K"], _t["k_nm2_ps"], _t["k_error_nm2_ps"], _t["k_theory_nm2_ps"]
BARRIER = 10 / 8.31446261815324e-3                     # K, 10 kJ/mol
SCALE = EXACT[0] / math.sqrt(T[0]) * math.exp(BARRIER / T[0])
RED = "#B3471B"


def theory(t):
    """The rate constant of discs that meet by chance, sqrt(T) exp(-Ea/RT), with the factor of the simulation."""
    return SCALE * math.sqrt(t) * math.exp(-BARRIER / t)


assert all(abs(theory(t) / k - 1) < 1e-3 for t, k in zip(T, EXACT, strict=True))
assert max(abs(K / EXACT - 1) / (U / EXACT)) < 2


@figure("p2-06-collide-against-theory", size=(FULL, 2.6), panels=2, ratios=(3, 2), aspect="auto", share=False, kind="graph",
        alt="Left, the logarithm of the rate constant against one over the temperature: six points of the simulation "
            "on the line of the theory. Right, how far each point is from the line in percent: all within 3 percent, "
            "with error bars of 1.8 percent.")
def collide_against_theory(a, b):
    x = 1000 / T
    pl.plot_frame(a, 1.5, 4.2, -6.5, -2, x="1000/T", y=r"\ln k", xunit=r"K^{-1}", xticks=(2, 3, 4),
                  yticks=(-6, -5, -4, -3, -2))
    a.curve([(1.55 + 0.05 * i, math.log(theory(1000 / (1.55 + 0.05 * i)))) for i in range(52)], color=MARK, width=1.0)
    a.points(list(zip(x, [math.log(k) for k in K], strict=True)), color=RED, r=2.4)
    a.text((2.05, math.log(theory(1000 / 2.05))), "theory", pos="above right", color=MARK, gap=3)
    a.text((float(x[2]), math.log(K[2])), "simulation", pos="below left", color=RED, gap=7)
    pl.plot_frame(b, 1.5, 4.2, -5, 5, x="1000/T", y="", xunit=r"K^{-1}", xticks=(2, 3, 4), yticks=(-4, -2, 0, 2, 4))
    b.segment((1.5, 0), (4.2, 0), color=MARK, width=1.0)
    pl.errorbars(b, x, 100 * (K / EXACT - 1), yerr=100 * U / EXACT, color=RED, r=2.2)
    a.caption, b.caption = "$k$ in nm$^2$/ps", "distance from the line, in percent"
