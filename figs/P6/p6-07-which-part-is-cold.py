"""P6, Chapter 7, fig:keq-which-part. The logarithms of the parts against 1/T."""

from _p6_07 import ENERGY, FACTOR, FULL, GREY, MANY, MASSES, SMALL, curve, floor, graph, k_hd, log, page, ratio, rot, words

from chb.figlib import figure


@figure("p6-07-which-part-is-cold", size=(FULL, 3.0), kind="graph",
        alt="Across: 1000/T from 0 to 20, with the temperatures 1000, 200, 100, 67 and 50 kelvin on top. Up: the logarithm from -1.6 to 2. The "
            "floor is a straight line from 0 down to -1.58. Mass and turning stay at 1.45 and rise to 1.87 in the cold. Their sum falls "
            "from 1.38 to 0.29.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.35, 10.6, 6.3), (0, 20), (-1.7, 2.1), [0, 5, 10, 15, 20], [-1, 0, 1, 2], r"$1000\,\mathrm{K}/T$", r"$\ln$ of the part",
              high=0.75)
    for t in (500, 200, 100, 50):
        words(c, *g(1000 / t, 2.28), f"{t} K", size=SMALL, color=GREY)
    c.segment(g(0, 0), g(20, 0), width=0.7)
    curve(c, g, lambda x: log(MASSES * ratio(rot, 1000 / x)), 0.5, 20, MANY, "mass, turning", (20.4, 1.87))
    curve(c, g, lambda x: log(floor(1000 / x)), 0.001, 20, ENERGY, "floor", (20.4, -1.58), dash="dashed")
    curve(c, g, lambda x: log(k_hd(1000 / x)), 0.5, 20, FACTOR, r"all: $\ln K$", (20.4, 0.29), width=2.0)
    assert abs(log(k_hd(50)) - 0.29) < 0.005 and abs(log(floor(50)) + 1.576) < 0.005
    words(c, 1.5, 0.35, "hot", pos="right", size=SMALL, color=GREY)
    words(c, 10.6, 0.35, "cold", pos="left", size=SMALL, color=GREY)
