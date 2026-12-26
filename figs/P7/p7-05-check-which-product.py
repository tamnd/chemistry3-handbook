"""P7, Chapter 5, fig:nst-check-which-product. Silver nitrate drips into chloride or iodide."""

import math

from _p7 import page
from _p7_05 import TEN, graph, say

from chb.figlib import FULL, figure

START = 799.0


def strip(micromol, power):
    """The potential in V of a silver strip in 1 mL with 10 micromoles of the anion at the start."""
    k, d = 10**power, (micromol - 10) / 1000
    free = (d + math.sqrt(d * d + 4 * k)) / 2 if d >= 0 else k / ((-d + math.sqrt(d * d + 4 * k)) / 2)
    return (START + TEN * math.log10(free)) / 1000


assert round(strip(0, -16.07), 2) == -0.03 and round(strip(0, -9.75), 2) == 0.34 and round(strip(20, -9.75), 3) == round(strip(20, -16.07), 3) == 0.681


@figure("p7-05-check-which-product", size=(FULL, 2.9), kind="graph",
        alt="The potential of a silver strip against the silver nitrate added, from 0 to 20 micromoles. Curve A starts at -0.03 volts and curve B at 0.34. Both rise slowly and jump at 10 "
            "micromoles, A by much more. Behind the jump they are one curve that ends at 0.68 volts.")
def drips(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 20), (-0.1, 0.8), (1.6, 1.3, 12.3, 6.5), (0, 5, 10, 15, 20), (0, 0.2, 0.4, 0.6, 0.8), "silver nitrate added, µmol", "potential of the strip, V")
    xs = [0.05 * k for k in range(196)] + [9.8 + 0.001 * k for k in range(401)] + [10.2 + 0.05 * k for k in range(197)]
    for name, power, dash, ink in (("A", -16.07, "solid", "accent"), ("B", -9.75, "dashed", "ink")):
        f.curve((xs, [strip(x, power) for x in xs]), dash=dash, width=1.7, color=ink)
        say(c, f(2.5, strip(2.5, power)), rf"\textbf{{{name}}}", pos="above", gap=3, color=ink)
