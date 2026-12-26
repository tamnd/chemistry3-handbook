"""P7, Chapter 5, fig:nst-seven-ratios. What the law expects for copper and zinc."""

from _p7 import page
from _p7_05 import TEN, graph, say

from chb.figlib import FULL, MARK, figure

ZERO = 1101.5
POINTS = [(k, (ZERO - TEN / 2 * k) / 1000) for k in range(-3, 4)]
assert [round(v + 1e-6, 3) for _, v in POINTS] == [1.190, 1.161, 1.131, 1.102, 1.072, 1.042, 1.013]


@figure("p7-05-seven-ratios", size=(FULL, 2.6), kind="graph",
        alt="A falling line for the voltage against the logarithm of the ratio of zinc ions to copper ions, from -3 to 3. Seven small crosses on it go from 1.190 to 1.013 volts, with a "
            "step of 29.6 millivolts for each factor of ten.")
def ratios(c):
    page(c, FULL, 2.6)
    f = graph(c, (-3.3, 3.3), (1.0, 1.2), (1.6, 1.25, 11.9, 5.7), range(-3, 4), (1.0, 1.05, 1.1, 1.15, 1.2), r"$\lg Q_\mathrm{r}$", "voltage expected, V",
              yl=["1.00", "1.05", "1.10", "1.15", "1.20"])
    f.curve(([-3.3, 3.3], [(ZERO + 3.3 * TEN / 2) / 1000, (ZERO - 3.3 * TEN / 2) / 1000]), width=1.3)
    for x, y in POINTS:
        p = f(x, y)
        c.segment((p[0] - 0.1, p[1] - 0.1), (p[0] + 0.1, p[1] + 0.1), width=1.3, layer=MARK)
        c.segment((p[0] - 0.1, p[1] + 0.1), (p[0] + 0.1, p[1] - 0.1), width=1.3, layer=MARK)
    a, b = f(1, POINTS[4][1]), f(2, POINTS[5][1])
    c.path([a, (b[0], a[1]), b], width=0.9)
    say(c, (b[0], (a[1] + b[1]) / 2), "29.6 mV", gap=3)
    say(c, f(-2.9, 1.025), "crosses: computed, not measured", gap=0)
