"""P6, Chapter 3, fig:prt-why-a-hump. Twenty molecules at three temperatures, and what ten percent more temperature does."""

from _p6_03 import ENERGY, FULL, GREY, levels, mole, page, words

from chb.figlib import figure


@figure("p6-03-why-a-hump", size=(FULL, 2.8), kind="drawing",
        alt="Three ladders with two levels and twenty molecules. At 15 K all are below, and 10 percent more "
            "temperature lifts 0.007 of a molecule. At 50 K 1.66 are above, and 0.36 more go up. At 1000 K 9.40 "
            "are above, and only 0.05 more go up.")
def f(c):
    page(c, FULL, 2.8)
    for i, (t, up, more, name) in enumerate(((15, "0.007", "0.007", "too cold"), (50, "1.66", "0.36", "between"),
                                             (1000, "9.40", "0.05", "too hot"))):
        a, b = 20 * mole(t)[1], 20 * mole(1.1 * t)[1]
        digits = len(up) - 2
        assert abs(a - float(up)) <= 0.51 * 10**-digits and abs(b - a - float(more)) <= 0.51 * 10 ** -(len(more) - 2), (t, a, b - a)
        x, n = 0.7 + 4.35 * i, round(a)
        levels(c, x, x + 3.0, 2.0, 2.2, (0, 1), (20 - n, n), r=0.11, across=10)
        words(c, x + 1.5, 6.5, f"{name}: {t} K")
        words(c, x + 1.5, 5.4, f"{up} up")
        if i == 1:
            c.arrow((x + 1.5, 2.75), (x + 1.5, 4.0), color=ENERGY, width=2.0)
        else:
            c.arrow((x + 1.5, 2.75), (x + 1.5, 4.0), color=ENERGY, width=0.7, dash="dashed")
        words(c, x + 1.5, 1.35, "10 \\% more $T$:", color=GREY)
        words(c, x + 1.5, 0.75, f"{more} more go up", color=ENERGY)
