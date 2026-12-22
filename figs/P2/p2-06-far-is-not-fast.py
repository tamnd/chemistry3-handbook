"""P2, Chapter 6, fig:fas-far-is-not-fast. How far six reactions go, and how long one half of them takes: no pattern.

Each half-life is ln 2 / k at 25 °C for the way forward. The sources of k: water natzle1985 (as Proc. Natl. Acad. Sci.
115, E4569 gives it), CO2 johnson1982, N2O4 atkinson2004 in nitrogen of 1 bar, glucose hudson1917, N2O5 daniels1921,
sucrose wolfenden2008. The sources of K: glucose from the rotations 113.4, 19 and 52.2 of hudson1917a, CO2 soli2002,
sucrose goldberg1989, N2O4 harris1967 (1.151 kcal/mol at 25 °C, measured with light),
N2O5 and water from the Gibbs energies of formation of wagman1968 (thermo/nbs270.yaml).
"""

import math

from _p2_06 import MARK, N2O5, NO2, R, VITC

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

T = 298.15
YEAR = 365.25 * 24 * 3600


def from_formation(dg):
    return -dg / (R * T * math.log(10))


def n2o4(p):
    """The rate constant (1/s) of N2O4 at 298 K in nitrogen of p bar, between the limits of low and high pressure."""
    low, high, fc = 6.1e-15 * p * 1e5 / (1.380649e-23 * 298) * 1e-6, 4.4e6, 0.4
    n = 0.75 - 1.27 * math.log10(fc)
    return low * high / (low + high) * fc ** (1 / (1 + (math.log10(low / high) / n) ** 2))


BETA = (113.4 - 52.2) / (113.4 - 19)                   # the part of glucose that is the beta form at the end
GLUCOSE = 0.01050 * math.log(10) * BETA / 60           # 1/s, alpha to beta; the table has k1 + k2 in common logarithms
# half-life in s, log K
WATER = (math.log(2) / 2.04e-5, from_formation(-157.24 + 237.13))
CO2 = (math.log(2) / 0.037, -math.log10(848))
N2O4 = (math.log(2) / n2o4(1), from_formation(1.151 * 4.184))
SUGAR = (math.log(2) / GLUCOSE, math.log10(BETA / (1 - BETA)))
PENT = (math.log(2) / 3.383e-5, from_formation(2 * 51.31 - 115.1))
SUCROSE = (440 * YEAR, math.log10(4.44e4))
assert round(WATER[0] / 3600, 1) == 9.4 and round(CO2[0]) == 19 and round(PENT[0] / 3600, 1) == 5.7
assert round(SUGAR[0] / 60) == 44 and round(WATER[1], 1) == -14
assert round(N2O4[1], 1) == -0.8 and round(PENT[1], 1) == 2.2
assert round(N2O4[0] * 1e6) == 7 and round(4.4e6 / n2o4(1)) == 45         # 7 µs; at very high pressure 45 times less


@figure("p2-06-far-is-not-fast", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="A chart of six reactions: the logarithm of the equilibrium constant against the half-life on a log axis, "
            "from a microsecond to a thousand years. The points show no pattern. N2O5 and water have nearly the same "
            "half-life, some hours, but log K is 2 for one and minus 14 for the other. Sucrose with water goes "
            "farthest and takes 440 years.")
def far_is_not_fast(c):
    x = [(1e-6, "1 µs"), (1e-3, "1 ms"), (1, "1 s"), (60, "1 min"), (3600, "1 h"), (YEAR, "1 year"),
         (1000 * YEAR, "1000 years")]
    f = pl.Frame(c, (-7, 12), (-15, 7))
    f.axes("", r"\log K", xticks=[math.log10(v) for v, _ in x], yticks=(-15, -10, -5, 0, 5), xticklabels=[""] * len(x),
           over=(0.4, 1.2))
    for v, words in x:
        c.text((math.log10(v), -15), words, pos="below", tick=True, gap=3)
    c.text((12, -17.2), "half-life at 25 °C", pos="left", gap=0)
    c.path([(-7, 0), (12, 0)], color="muted", width=0.7, dash="dashed")
    c.path([(math.log10(t), k) for t, k in (WATER, PENT)], color=MARK, width=1.0, dash="dotted")
    for (t, k), colour, label, pos in (
            (WATER, MARK, r"\mathrm{H_2O \to H^+ + OH^-}", "left"), (CO2, "ink",
             r"\mathrm{CO_2 + H_2O \to H_2CO_3}", "left"),
            (N2O4, NO2, r"\mathrm{N_2O_4 \to 2\,NO_2}", "right"), (PENT, N2O5,
             r"\mathrm{N_2O_5 \to 2\,NO_2 + \frac{1}{2}\,O_2}", "above")):
        c.point((math.log10(t), k), color=colour, r=2.6)
        c.label((math.log10(t), k), label, pos=pos, color=colour, gap=4)
    for (t, k), words, pos in ((SUGAR, "glucose, α to β", "above left"), (SUCROSE, "sucrose + water", "above")):
        c.point((math.log10(t), k), color=VITC, r=2.6)
        c.text((math.log10(t), k), words, pos=pos, color=VITC, gap=4)
    c.text((-6.8, 5.6), "goes far", pos="right", gap=0, color="muted")
    c.text((-6.8, -13.6), "hardly starts", pos="right", gap=0, color="muted")
