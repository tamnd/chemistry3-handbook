"""P6, Chapter 2, fig:bol-share-and-temperature. The factor for gaps of 1, 5 and 10 kJ/mol from 0 to 3000 K."""

from _p6_02 import ENERGY, FACTOR, FULL, GREY, MANY, exp, page, pl, words

from chb.figlib import figure


@figure("p6-02-share-of-ways-and-temperature", size=(FULL, 2.7), kind="graph",
        alt="Three curves against the temperature from 0 to 3000 K. All begin at zero. The curve for 1 kJ/mol "
            "rises at once and reaches 0.96, the one for 5 kJ/mol reaches 0.82, the one for 10 kJ/mol 0.67. A "
            "dashed line at one is never reached.")
def f(c):
    page(c, FULL, 2.7)
    R = 8.314462618
    f = pl.Frame(c, (0, 3000), (0, 1.05), box=(1.2, 1.35, 10.6, 5.7))
    f.axes("", "", xticks=(0, 500, 1000, 1500, 2000, 2500, 3000), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), over=0.2)
    c.segment(f(0, 1), f(3000, 1), color=GREY, dash="dashed", width=1.0)
    for gap, end, dash, color in ((1, 0.961, "solid", FACTOR), (5, 0.818, "dashed", MANY), (10, 0.670, "dotted", ENERGY)):
        f.curve(lambda t, g=gap: exp(-1000 * g / (R * t)) if t > 0 else 0, 0, 3000, color=color, width=1.6, dash=dash, n=300)
        assert abs(exp(-1000 * gap / (R * 3000)) - end) < 0.0006
        words(c, 10.95, f(0, end)[1], f"{gap} kJ/mol", pos="right", color=color)
    words(c, 5.9, 0.4, "$T$ / K")
    words(c, 0.4, 6.35, "Boltzmann factor", pos="right")
