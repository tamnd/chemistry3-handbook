"""P7, Chapter 5, fig:nst-check-how-steep. Four cells against the logarithm of one concentration."""

from _p7 import page
from _p7_05 import TEN, graph, powers, say

from chb.figlib import FULL, figure

LINES = (("A", 0.90, -2 * TEN, "solid"), ("B", 0.79, TEN / 2, "dashed"), ("C", 0.58, 0.0, "dotted"), ("D", 0.28, -TEN, "dash dot"))


@figure("p7-05-check-how-steep", size=(FULL, 2.9), kind="graph",
        alt="Four straight lines against a concentration from 0.001 to 1, in powers of ten. A falls by 118 millivolts for each power. B rises by 30. C is level. D falls by 59.")
def steep(c):
    page(c, FULL, 2.9)
    ks = (-3, -2, -1, 0)
    f = graph(c, (-3, 0), (0.2, 1.3), (1.5, 1.3, 11.8, 6.5), ks, (0.2, 0.4, 0.6, 0.8, 1.0, 1.2), "concentration, mol/L", "voltage and a shift, V", xl=powers(ks))
    for name, end, slope, dash in LINES:
        f.curve(([-3, 0], [end - 3 * slope / 1000, end]), dash=dash, width=1.7, color="ink")
        say(c, f(0, end), rf"\textbf{{{name}}}", gap=5)
