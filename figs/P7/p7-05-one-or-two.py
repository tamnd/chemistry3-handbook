"""P7, Chapter 5, fig:nst-one-or-two. Silver with one charge and copper with two."""

from _p7 import page
from _p7_05 import AG, CU, TEN, graph, powers, say

from chb.figlib import FULL, figure


@figure("p7-05-one-or-two", size=(FULL, 2.7), kind="graph",
        alt="Two rising lines against the activity of the ion from 0.0001 to 1, in powers of ten. Silver goes from 0.56 to 0.80 volts, with a step of 59.2 millivolts for each "
            "power of ten. Copper goes from 0.22 to 0.34 volts, with a step of 29.6.")
def slopes(c):
    page(c, FULL, 2.7)
    ks = (-4, -3, -2, -1, 0)
    f = graph(c, (-4, 0), (0.1, 0.9), (1.5, 1.3, 11.6, 6.0), ks, (0.2, 0.4, 0.6, 0.8), "activity of the ion", "potential, V", xl=powers(ks))
    for name, zero, slope, dash, words in ((r"$\mathrm{Ag^+}$", AG, TEN, "solid", "59.2 mV"), (r"$\mathrm{Cu^{2+}}$", CU, TEN / 2, "dashed", "29.6 mV")):
        f.curve(([-4, 0], [(zero - 4 * slope) / 1000, zero / 1000]), dash=dash, width=1.8)
        c.text(f(0, zero / 1000), name, pos="right", gap=4)
        a, b = f(-2, (zero - 2 * slope) / 1000), f(-1, (zero - slope) / 1000)
        c.path([a, (b[0], a[1]), b], width=0.9)
        say(c, (b[0], (a[1] + b[1]) / 2 if zero == AG else a[1] - 0.2), words, gap=3)
        say(c, ((a[0] + b[0]) / 2, a[1]), "a factor of ten", pos="below", gap=1)
