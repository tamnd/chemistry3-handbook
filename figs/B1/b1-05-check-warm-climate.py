"""B1, Chapter 5, fig:fld-check-climate. The melting curves of two proteins, with invented numbers."""

import numpy as np
from _b1 import STRUT, page
from _b1_03 import graph
from _b1_05 import share
from chb.figlib import FULL, figure

A, B = (300, 323.15), (400, 358.15)                       # heat in kJ/mol and middle in K: 50 °C and 85 °C, invented


@figure("b1-05-check-warm-climate", size=(FULL, 2.9), kind="graph",
        alt="Two melting curves against the temperature from 20 to 110 degrees Celsius. Curve a passes 50 percent at 50 degrees and has 97 percent at 60 degrees. Curve b passes 50 percent at 85 degrees and lies at zero at 60 degrees.")
def draw(c):
    page(c, FULL, 2.9)
    at = graph(c, 1.4, 1.35, 11.3, 5.1, (20, 110), (0, 100), range(20, 111, 10), range(0, 101, 25), "temperature in °C", "open chains, in percent")
    t = np.linspace(20, 110, 361)
    assert round(100 * share(333.15, *A)) == 97 and share(333.15, *B) < 1e-3
    for (heat, middle), colour, dash, name, x in ((A, "#1D4ED8", "solid", "a", 47), (B, "#C2410C", "dashed", "b", 82)):
        c.path([at(v, 100 * share(v + 273.15, heat, middle)) for v in t], color=colour, width=2.2, dash=dash)
        c.text(at(x, 58), STRUT + rf"\emph{{{name}}}", pos="left", color=colour, gap=6)
