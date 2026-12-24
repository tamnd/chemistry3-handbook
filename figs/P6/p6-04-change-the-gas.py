"""P6, Chapter 4, fig:mon-change-the-gas. Entropy against temperature for three gases, the still picture of the moving figure."""

from _p6_04 import FACTOR, FULL, GREY, MANY, SMALL, WAY, entropy, graph, page, words

from chb.figlib import figure


@figure("p6-04-change-the-gas", size=(FULL, 2.8), kind="graph",
        alt="Three curves from 100 to 1000 kelvin at 1 bar. They rise together, first fast and then slowly. At 300 kelvin helium "
            "stands at 126, argon at 155 and mercury at 175 joules per kelvin and mole. The curve of mercury is dotted below "
            "630 kelvin, where mercury is a liquid at this pressure.")
def f(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.5, 1.35, 10.6, 5.9), (0, 1000), (100, 210), (0, 200, 400, 600, 800, 1000), (100, 120, 140, 160, 180, 200),
              "temperature / K", "entropy of a mole / (J/(K mol))")
    assert [round(entropy(g, 300)) for g in ("He", "Ar", "Hg")] == [126, 155, 175]
    for g, name, color, dash, a in (("Hg", "mercury", MANY, "solid", 630), ("Ar", "argon", FACTOR, "solid", 100),
                                    ("He", "helium", WAY, "dashed", 100)):
        f.curve(lambda t: entropy(g, t), a, 1000, color=color, width=1.7, dash=dash)
        if a > 100:
            f.curve(lambda t: entropy(g, t), 100, a, color=color, width=1.2, dash="dotted")
        words(c, 10.8, f(0, entropy(g, 1000))[1], name, pos="right", color=color)
    words(c, 9.0, 1.95, "dotted: a liquid at 1 bar", size=SMALL, color=GREY)
