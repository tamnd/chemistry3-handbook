"""P6, Chapter 2, fig:bol-population-gap. The factor against the gap over kT, with three bonds at 300 K."""

from _p6_02 import FACTOR, FULL, MARK, WAY, exp, log, math, page, pl, words

from chb.figlib import figure


@figure("p6-02-population-against-gap", size=(FULL, 2.9), kind="graph",
        alt="A straight line that falls from 1 at zero to about 0.00001 at 11.5, on an axis in powers of ten. "
            "Marks lie at 0.7 for one half, at 1 for 0.37 and at 4.6 for 0.01. Three bonds are marked at 300 K: "
            "iodine at 1.0, carbon monoxide at 10.3 and nitrogen at 11.2.")
def f(c):
    page(c, FULL, 2.9)
    f = pl.Frame(c, (0, 12), (-5.3, 0), box=(1.6, 1.35, 11.4, 6.2))
    f.axes("", "", xticks=(0, 2, 4, 6, 8, 10, 12), yticks=(-5, -4, -3, -2, -1, 0),
           yticklabels=["0.00001", "0.0001", "0.001", "0.01", "0.1", "1"], over=0.2)
    f.curve(lambda x: -x / log(10), 0, 12, color=FACTOR, width=1.6)
    for x, v, s in ((log(2), 0.5, "one half"), (4.605, 0.01, "one in a hundred")):
        assert abs(exp(-x) - v) < 0.0005
        c.circle(f(x, math.log10(v)), 0.1, color=FACTOR, width=1.0, fill="white", layer=MARK)
        words(c, *(f(x, math.log10(v)) + (0.25, 0.22)), s, pos="right", color=FACTOR)
    for s, theta, n, dx in (("I", 306.9, 1 / exp(-306.9 / 300), 0), ("CO", 3083.4, 29000, -0.15), ("N", 3352, 71000, 0.2)):
        x = theta / 300
        assert abs(exp(x) / n - 1) < 0.02, (s, exp(x))
        c.circle(f(x, -x / log(10)), 0.1, color=WAY, width=0.6, fill=WAY, layer=MARK)
        c.segment(f(x, -5.3), f(x, -x / log(10)), color=WAY, width=0.7, dash="dashed")
    words(c, *(f(1.02, -5.0) + (0.12, 0.1)), "iodine", pos="right", color=WAY)
    words(c, *(f(10.28, -3.65)), "carbon monoxide", color=WAY)
    words(c, *(f(11.17, -4.1) + (0.1, 0)), "nitrogen", pos="right", color=WAY)
    words(c, 6.5, 0.45, "gap / $kT$")
    words(c, 0.4, 6.85, "Boltzmann factor", pos="right")
