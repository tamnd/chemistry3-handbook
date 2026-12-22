"""P2, Chapter 6, fig:fas-lab-warm-and-cold. The rate of glass 1 at three temperatures, from simulated times."""

import numpy as np
from _p2_06 import IODIDE, MARK, ZERO_C, R
from _p2_06_lab import SCATTER, glasses, own_row

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

G = glasses(10, 1, 11, 9)
X = 1000 / (G["T_C"] + ZERO_C)
Y = {law: np.log(G["r" + law] / 1000) for law in ("2019", "2025")}                    # r in mol/(L s)
FIT = {law: pl.linear_fit(X, y) for law, y in Y.items()}
EA = {law: -1000 * R * f.slope for law, f in FIT.items()}
assert [round(v) for v in EA.values()] == [63, 63]     # kJ/mol, as on the lab page, which gives them ± 4


@figure("p2-06-lab-warm-and-cold", size=(WIDE, 3.4), kind="graph",
        alt="A graph of the natural logarithm of the rate against 1000 divided by the temperature in kelvin, from simulated "
            "times of glasses at 35, 22 and 10 degrees Celsius. The laws of 2019 and 2025 give two parallel lines, the "
            "second one higher. Both slopes give an activation energy of 63 plus or minus 4 kilojoules per mole. Below are "
            "empty boxes for your own times.")
def lab_warm_and_cold(c):
    f = pl.Frame(c, (3.2, 3.6), (-14, -9.5), box=(0, 0, 18, 11))
    f.axes("1000/T", r"\ln r", "K^{-1}", "", xticks=(3.2, 3.3, 3.4, 3.5, 3.6), yticks=range(-14, -9), over=(0.5, 0.7))
    for law, y in Y.items():
        f.fit_line(FIT[law], 3.22, 3.56, color=MARK, width=1.3)
        f.errorbars(X, y, yerr=np.full(4, SCATTER), color=IODIDE, r=2.2, hollow=True)
    c.text(f(3.40, -10.35), "law of 2025", pos="right", color=IODIDE, gap=3)
    c.text(f(3.25, -12.7), "law of 2019", pos="right", color=IODIDE, gap=3)
    c.text(f(3.59, -9.8), "simulated", pos="left", color=IODIDE, gap=0)
    for t in (35, 22, 10):
        x = 1000 / (t + ZERO_C)
        c.segment(f(x, -14), f(x, min(FIT["2019"](x), 0)) - (0, 0.9), color="muted", width=0.6, dash="dashed")
        c.label(f(x, -14) + (0.15, 0.7), rf"{t}\,^\circ\mathrm{{C}}", pos="right", color="muted", gap=2)
    own_row(c, 0, 18, -5.7, 1.4, (10, 1, 11, 9), ("glass", "your $t_\\mathrm{s}$"))
