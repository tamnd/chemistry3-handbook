"""A1, Chapter 12, fig:elc-addition. The voltage before and after the addition, on the line of the electrode."""

from _a1_12 import ANALYTE, RIGHT, STRUT, TITRANT, W, dot, math, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

E1, E2, SLOPE = 142.0, 102.5, 58.0
K = round(10 ** ((E1 - E2) / SLOPE), 2)
C1 = 0.0100 / (K * 101 - 100)
C2 = K * C1
assert f"{K:.2f} {C1:.2e}" == "4.80 2.60e-05"


@figure("a1-12-one-addition", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A falling line of the voltage against the concentration of fluoride on an axis with powers of ten. The first dot is at 142.0 mV, the second at 102.5 mV. An arrow down shows 39.5 mV, an arrow to "
            "the right the factor 4.80. The first dot stands above 0.000026 mol/L.")
def addition(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (-5.1, -3.5), (70, 180), box=(1.6, 1.1, W - 0.6, 5.7))
    ticks = (1e-5, 2e-5, 5e-5, 1e-4, 2e-4)
    f.axes("", "", xticks=[math.log10(v) for v in ticks], xticklabels=("0.00001", "0.00002", "0.00005", "0.0001", "0.0002"), yticks=range(80, 181, 20))
    c.text((W - 0.6, 0.3), STRUT + "fluoride in mol/L", pos="left", gap=0)
    c.text((1.6, 6.2), "mV", pos="right", gap=0)
    x1, x2 = math.log10(C1), math.log10(C2)
    c.path(f.fn(lambda x: E1 - SLOPE * (x - x1), -5.1, -3.55), color=RIGHT, width=1.6)
    c.arrow(f(x1, E1) + (0, -0.12), f(x1, E2), color=ANALYTE, width=1.4)
    c.arrow(f(x1, E2), f(x2, E2) + (-0.12, 0), color=TITRANT, width=1.4)
    c.text(f(x1, (E1 + E2) / 2), STRUT + "39.5 mV", pos="left", gap=5, color=ANALYTE)
    c.text(f((x1 + x2) / 2, E2), STRUT + "times 4.80", pos="below", gap=5, color=TITRANT)
    dot(c, *f(x1, E1), "ink", 0.13)
    dot(c, *f(x2, E2), "ink", 0.13)
    c.text(f(x1, E1), STRUT + "before: 142.0 mV", pos="above right", gap=5)
    c.text(f(x2, E2), STRUT + "after: 102.5 mV", pos="above right", gap=5)
    c.path([f(x1, E2) + (0, -0.05), f(x1, 70)], color="ink", width=0.9, dash="dashed")
    c.text(f(x1, 76), r"$2.60 \times 10^{-5}$", pos="right", gap=4)
