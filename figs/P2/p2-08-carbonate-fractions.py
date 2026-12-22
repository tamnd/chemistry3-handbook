"""P2, Chapter 8, fig:pro-carbonate-fractions. The shares of CO2, HCO3- and CO3^2- in water against the pH, at 25 degrees."""

from _p2_08 import ACID, BASE, PKA

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

K1, K2 = 10 ** -PKA["CO2"], 10 ** -PKA["HCO3-"]


def shares(p):
    h = 10 ** -p
    parts = (1.0, K1 / h, K1 * K2 / h ** 2)
    return [x / sum(parts) for x in parts]


assert abs(shares(PKA["CO2"])[0] - 0.5) < 1e-4 and abs(shares(PKA["HCO3-"])[2] - 0.5) < 1e-4
assert round(100 * shares(8.35)[1]) == 98 and round(100 * shares(5.6)[0]) == 85


@figure("p2-08-carbonate-fractions", size=(FULL, 2.7), kind="graph", aspect="auto",
        alt="Three curves against the pH from 3 to 14. Carbon dioxide has nearly all of the carbon up to pH 5 and falls to "
            "zero at 8. Hydrogencarbonate rises as it falls, is almost 98 percent at pH 8.35 and falls again. Carbonate "
            "rises after pH 9. The first two curves cross at 6.37 and the last two at 10.33, each at one half.")
def carbonate_fractions(c):
    pl.plot_frame(c, 3, 14, 0, 100, x="\\mathrm{pH}", y="\\text{share}", yunit="\\%", xticks=range(3, 15), yticks=(0, 25, 50, 75, 100))
    xs = [3 + k / 20 for k in range(221)]
    for i, (col, dash, words, x, y) in enumerate(((ACID, "solid", "CO_2", 4.3, 91), ("accent", "solid", "HCO_3^-", 8.35, 88),
                                                  (BASE, "solid", "CO_3^{2-}", 12.6, 91))):
        c.curve([(x_, 100 * shares(x_)[i]) for x_ in xs], color=col, width=1.8, dash=dash)
        c.label((x, y), f"\\mathrm{{{words}}}", color=col, gap=0)
    for v in (PKA["CO2"], PKA["HCO3-"]):
        c.segment((v, 0), (v, 50), color="muted", width=0.8, dash="dashed")
        c.point((v, 50), color="ink", r=2.6)
        c.label((v, 9), f"{v}", pos="right", gap=3, tick=True)
