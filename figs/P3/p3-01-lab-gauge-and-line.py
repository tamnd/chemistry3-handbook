"""P3, Chapter 1, fig:zer-lab-gauge. The four simulated readings with nitrogen, their doubt, and the line to zero density."""

import numpy as np
from _p3 import STRUT
from _p3_01 import ratios, rows

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

R = rows("data/P3/gas-thermometer/extract/gauge-simulated.csv")
D = np.array([r["density_mol_L"] for r in R])
Q = np.array([r["p_505_bar"] / r["p_273_bar"] for r in R])
UQ = Q * np.sqrt((0.0002 / np.array([r["p_273_bar"] for r in R])) ** 2 + (0.0002 / np.array([r["p_505_bar"] for r in R])) ** 2)
FIT = ph.linear_fit(D, 273.16 * Q, 273.16 * UQ)
TABLE = [(d, 273.16 * q) for d, q in ratios("p_505_bar")["nitrogen"]]
assert abs(FIT.intercept - 504.4) < 0.06 and abs(FIT.intercept_err - 0.4) < 0.06
assert [round(float(t), 1) for t in 273.16 * Q] == [504.6, 505.2, 505.4, 505.7]


@figure("p3-01-lab-gauge-and-line", size=(WIDE + 0.2, 3.0), kind="graph", aspect="auto",
        alt="The temperature that each bulb of nitrogen gives, 503.5 to 506.5 kelvin, against its density. The four readings 504.6, 505.2, 505.4 and 505.7 have error bars that get shorter to the "
            "right. A dashed line of the table climbs from 505.08 at density zero. The line through the readings is steeper and meets the edge at 504.4 plus or minus 0.4 kelvin.")
def gauge_line(c):
    ph.plot_frame(c, 0, 0.045, 503.5, 506.5, x=r"\rho", xunit="mol/L", y="T", yunit="K", xticks=(0, 0.01, 0.02, 0.03, 0.04), yticks=(504, 505, 506))
    slope = (TABLE[-1][1] - TABLE[0][1]) / 0.03
    zero = TABLE[0][1] - 0.01 * slope
    assert abs(zero - 505.08) < 0.01
    c.path([(0, zero), (0.044, zero + 0.044 * slope)], color="muted", width=1.1, dash="dashed")
    c.path([(0, FIT(0)), (0.044, FIT(0.044))], color="accent", width=1.3)
    ph.errorbars(c, D, 273.16 * Q, yerr=273.16 * UQ, color="ink", r=2.2)
    ph.errorbars(c, [0], [FIT.intercept], yerr=[FIT.intercept_err], color="accent", r=2.6, hollow=True)
    c.text((0.0012, 505.35), STRUT + "the table", pos="right", color="mutedtext", gap=0)
    c.text((0.0135, 504.2), STRUT + "the line of the gauge:", pos="right", color="accent", gap=0)
    c.text((0.0135, 503.92), STRUT + r"504.4 $\pm$ 0.4 K at the edge", pos="right", color="accent", gap=0)
