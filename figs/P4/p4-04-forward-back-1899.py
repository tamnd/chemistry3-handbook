"""P4, Chapter 4, fig:ste-1899. The nine pairs of constants of 1899 and the way back times K."""

from _p4_04 import BACK, BWD, FORMED, FORWARD, FULL, FWD, K99, T99, np, page, pl

from chb.figlib import figure

X = 1000 / T99
LF, LB, LC = np.log10(FWD), np.log10(BWD), np.log10(BWD * K99)
assert max(abs(LC - LF)) < 0.19                        # no cross is further from its dot than a factor of 1.5


@figure("p4-04-forward-back-1899", size=(FULL, 2.9), kind="graph",
        alt="The constants on a scale of powers of ten against 1000 divided by the temperature. The forward constants fall along a straight line from 3.6 at 781 kelvin to 0.00012 at 556 kelvin. The constants of the way back "
            "lie about fifty to a hundred times lower on a slightly steeper line. The crosses, the way back times K, lie on the forward dots, and at the cold end a little under them.")
def constants(c):
    page(c, FULL, 2.9)
    f = pl.Frame(c, (1.25, 1.82), (-6.4, 1), box=(1.6, 0.95, 9.6, 6.75))
    f.axes("1000/T", "k", "1/K", r"units\ of\ 1899", xticks=(1.3, 1.4, 1.5, 1.6, 1.7, 1.8), yticks=(-6, -4, -2, 0), yticklabels=("$10^{-6}$", "$10^{-4}$", "0.01", "1"), over=0.25)
    for ys, color in ((LF, FORWARD), (LB, BACK)):
        fit = pl.linear_fit(X, ys)
        c.segment(f(1.26, fit.intercept + 1.26 * fit.slope), f(1.81, fit.intercept + 1.81 * fit.slope), color=color, width=0.6)
    for x, a, b, k in zip(X, LF, LB, LC, strict=True):
        c.point(f(x, a), color=FORWARD, r=2.4)
        u, v = f(x, b)
        c.path([(u - 0.07, v - 0.07), (u + 0.07, v - 0.07), (u + 0.07, v + 0.07), (u - 0.07, v + 0.07)], closed=True, color=BACK, fill=BACK, width=0.4)
        u, v = f(x, k)
        c.segment((u - 0.13, v - 0.13), (u + 0.13, v + 0.13), color=FORMED, width=1.1)
        c.segment((u - 0.13, v + 0.13), (u + 0.13, v - 0.13), color=FORMED, width=1.1)
    y = 5.9
    c.point((10.3, y), color=FORWARD, r=2.4)
    c.label((10.6, y), r"k_1\ \text{forward}", pos="right", gap=0, color=FORWARD)
    c.path([(10.23, y - 0.77), (10.37, y - 0.77), (10.37, y - 0.63), (10.23, y - 0.63)], closed=True, color=BACK, fill=BACK, width=0.4)
    c.label((10.6, y - 0.7), r"k_{-1}\ \text{back}", pos="right", gap=0, color=BACK)
    c.segment((10.17, y - 1.53), (10.43, y - 1.27), color=FORMED, width=1.1)
    c.segment((10.17, y - 1.27), (10.43, y - 1.53), color=FORMED, width=1.1)
    c.label((10.6, y - 1.4), r"k_{-1} \times K", pos="right", gap=0, color=FORMED)
    c.text((10.1, 3.4), "hot: 781 K at the left", pos="right", gap=0, color="muted")
    c.text((10.1, 2.95), "cold: 556 K", pos="right", gap=0, color="muted")
