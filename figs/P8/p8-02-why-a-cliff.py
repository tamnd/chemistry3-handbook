"""The rate of birth of drops: the formula of Becker and Döring, and the same with the factor exp(-27.56 + 6500/T) that Wölk and
Strey fitted to measurements in colder vapour (as quoted by Kim et al. 2004). Vapour pressure of a pond at 20 °C: 2339 Pa."""

import math

from _p8 import EDGE, GREY, REPEL, STRUT, page
from _p8_curve import KB, NA, molar, tension

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T, KT, V, G, M, P = 293.15, KB * 293.15, molar(20) / NA, tension(20), 0.01801528 / NA, 2339.0


def rate(x, better=False):
    """Decimal logarithm of the number of drops in 1 cm³ and 1 s."""
    ln = 0.5 * math.log(2 * G / (math.pi * M)) + math.log(V) + 2 * math.log(x * P / KT) - 16 * math.pi * V ** 2 * G ** 3 / (3 * KT ** 3 * math.log(x) ** 2)
    return (ln + (-27.56 + 6500 / T if better else 0)) / math.log(10) - 6


assert abs(rate(4) - math.log10(3.6e6)) < 0.1 and abs(rate(4, True) - math.log10(1.7e4)) < 0.1
assert abs(rate(2) - math.log10(5.5e-54)) < 0.2


@figure("p8-02-why-a-cliff", size=(FULL, 3.2), kind="graph",
        alt="Number of drops born in one cubic centimetre and one second against the relative pressure from 2 to 6, in steps of ten "
            "to the ten. The line of the formula rises from ten to the minus 53 at 2 to ten to the 7 at 4 and to ten to the 15 at 6. The dashed line with the "
            "correction lies two to three steps of ten lower. A line marks one drop.")
def cliff(c):
    page(c, FULL, 3.2)
    f = ph.Frame(c, (1.9, 6.2), (-60, 20), box=(1.8, 1.35, 12.6, 7.4))
    f.axes("", "", xticks=range(2, 7), yticks=range(-60, 21, 10), yticklabels=[f"$10^{{{n}}}$" if n else "$1$" for n in range(-60, 21, 10)], grid=True)
    for better, ink, dash in ((False, EDGE, None), (True, REPEL, "dashed")):
        run = [1.95 + (6.1 - 1.95) * k / 200 for k in range(201)]
        run = [x for x in run if rate(x, better) > -60]
        f.curve((run, [rate(x, better) for x in run]), color=ink, width=2.2, dash=dash)
    c.segment(f(1.9, 0), f(6.2, 0), color=GREY, width=1.3)
    c.text(f(6.2, 0), STRUT + "one drop in 1 cm³ and 1 s", pos="below left", gap=4, color=GREY)
    c.text(f(3.05, -27), STRUT + "formula: solid line", pos="right", gap=0, color=EDGE)
    c.text(f(3.05, -34), STRUT + "with the correction: dashed", pos="right", gap=0, color=REPEL)
    c.text((7.2, 0.4), STRUT + "relative pressure $x$")
    c.text(f(1.9, 20) + (0, 0.35), STRUT + "drops born in 1 cm³ and 1 s", pos="right", gap=0)
