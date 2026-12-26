"""P7, Chapter 5, fig:nst-check-sign. Four electrodes against the logarithm of one activity."""

from _p7 import page
from _p7_05 import AG, AGCL, CU, TEN, graph, powers, say

from chb.figlib import FULL, figure

LINES = (("A", AG, TEN, "solid"), ("B", CU, TEN / 2, "dashed"), ("C", AGCL, -TEN, "dash dot"), ("D", 0.0, -TEN / 2, "dotted"))


@figure("p7-05-check-sign", size=(FULL, 2.9), kind="graph",
        alt="Four straight lines for the potential against the activity from 0.0001 to 1, in powers of ten. A rises from 0.56 to 0.80 volts. B rises half as steeply, from "
            "0.22 to 0.34. C falls from 0.46 to 0.22. D falls half as steeply, from 0.12 to 0.")
def signs(c):
    page(c, FULL, 2.9)
    ks = (-4, -3, -2, -1, 0)
    f = graph(c, (-4, 0), (0, 0.9), (1.5, 1.3, 11.8, 6.5), ks, (0, 0.2, 0.4, 0.6, 0.8), "the activity that changes", "potential, V", xl=powers(ks))
    for name, zero, slope, dash in LINES:
        f.curve(([-4, 0], [(zero - 4 * slope) / 1000, zero / 1000]), dash=dash, width=1.7, color="ink")
        say(c, f(0, zero / 1000), rf"\textbf{{{name}}}", gap=5)
