"""P6, Chapter 1, fig:thr-needle-stands-still. One divided by the root of the mean number of molecules, against the edge of a small open cube."""

from _p6_01 import FACTOR, FULL, log, page, pl, sqrt, words

from chb.figlib import figure


@figure("p6-01-needle-that-stands-still", size=(FULL, 2.7), kind="graph",
        alt="A straight line that falls, on two axes with powers of ten. The spread of the number of molecules is "
            "20 percent for a cube of 10 nanometres with 24 molecules, 0.64 percent for 0.1 micrometre, 0.02 "
            "percent for 1 micrometre and 2 in 10 to the 10 for a cube of 1 centimetre.")
def f(c):
    page(c, FULL, 2.7)
    dens = 1e5 / (1.380649e-23 * 298.15)                   # 1/m^3 at 25 C and 1 bar


    def spread(edge):
        return 1 / sqrt(dens * edge**3)


    assert round(dens * 1e-24) == 24 and round(100 * spread(1e-7), 2) == 0.64 and f"{spread(1e-2):.1e}" == "2.0e-10"
    f = pl.Frame(c, (-8.3, -1.6), (-10.6, 0), box=(1.7, 1.3, 10.4, 6.1))
    f.axes("", "", xticks=(-8, -7, -6, -5, -4, -3, -2), yticks=(-10, -8, -6, -4, -2, 0),
           xticklabels=[r"10\,\mathrm{nm}", "", r"1\,\text{µm}", "", "", r"1\,\mathrm{mm}", r"1\,\mathrm{cm}"],
           yticklabels=["10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"], over=0.2)
    words(c, 6.05, 0.35, "edge of the cube")
    words(c, 1.7, 6.55, "relative spread of the number", pos="right")
    f.curve(lambda x: log(spread(10**x)) / log(10), -8.3, -1.8, color=FACTOR)
    for e, s in ((-8, "24 molecules: 20 \\%"), (-7, "24 000 molecules: 0.6 \\%"), (-6, "24 million: 0.02 \\%")):
        y = log(spread(10.0**e)) / log(10)
        c.point(f(e, y), color=FACTOR, r=2.2)
        words(c, *(f(e, y) + (0.15, 0.12)), s, pos="right")
    y = log(spread(1e-2)) / log(10)
    c.point(f(-2, y), color=FACTOR, r=2.2)
    c.label(f(-2, y) + (0.1, 0.2), r"2.4\times10^{19}\text{: }2\times10^{-10}", pos="right")
