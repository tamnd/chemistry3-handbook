"""P7, Chapter 4, fig:lay-measured-against-cloud. One over the measured capacitance against one over that of the cloud."""

from _p7 import STRUT, measured, page
from _p7_04 import HARD, SALT, at_zero, cloud, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DOTS = [(1 / cloud(c), 1 / at_zero(k)) for k, c in SALT.items()]
MX, MY = (sum(p[j] for p in DOTS) / len(DOTS) for j in (0, 1))
SLOPE = sum((x - MX) * (y - MY) for x, y in DOTS) / sum((x - MX)**2 for x, _ in DOTS)
assert round(SLOPE, 2) == 0.03 and round(MY - SLOPE * MX, 3) == 0.005


@figure("p7-04-measured-against-cloud", size=(FULL, 2.9), kind="graph",
        alt="One over the capacitance against one over the capacitance of the cloud. The theory is a steep line from 0.05 upwards to 0.5. Six measured dots lie near a "
            "flat line close to the bottom, between 0.007 and 0.019.")
def against(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (0, 0.5), (0, 0.5), box=(1.5, 1.25, 10.2, 6.4))
    f.axes("", "", "", "", xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), yticks=(0.1, 0.2, 0.3, 0.4, 0.5), over=0.15)
    names(c, f, "1 / cloud, cm²/µF", "1 / measured, cm²/µF")
    f.curve(([0, 0.45], [1 / HARD, 1 / HARD + 0.45]), width=1.4, color="ink", dash="dashed")
    f.curve(([0, 0.5], [MY - SLOPE * MX, MY - SLOPE * MX + 0.5 * SLOPE]), width=1.6)
    measured(c, [f(x, y) for x, y in DOTS])
    c.text(f(0.2, 0.33), STRUT + "theory: slope 1", pos="left", gap=0)
    c.text(f(0.3, 0.07), STRUT + "measured: slope 0.03", color="accent")
