"""P6, Chapter 8, fig:qui-twelve-points. The twelve heats of diamond and one step of 1300 K."""

from _p6_08 import FACTOR, FULL, GREY, MANY, SMALL, STONE, THREE_R, curve, dots, einstein, graph, page, words

from chb.figlib import figure


@figure("p6-08-twelve-points-one-number", size=(FULL, 3.1), kind="graph",
        alt="Temperature from 0 to 1400 kelvin, heat from 0 to 26. The computed line leaves zero near 100 kelvin and rises steeply through "
        "6.6 at 306 and 15.2 at 520 to 23 at 1258. The twelve dots lie near it. The coldest one, 3.2 at 222 kelvin, lies above the line.")
def f(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.3, 1.35, 12.9, 7.0), (0, 1400), (0, 27), range(0, 1401, 200), range(0, 26, 5), "$T$ / K", "heat in J/(K mol)")
    c.segment(g(0, THREE_R), g(1400, THREE_R), color=GREY, width=1.2, dash="dashed")
    words(c, *g(30, THREE_R - 1.3), "$3R$", pos="right", color=GREY)
    curve(c, g, lambda t: einstein(1300, t), 20, 1400, FACTOR, "one step of 1300 K", (660, 16.4), width=1.8)
    dots(c, g, STONE, r=0.085)
    words(c, *g(230, 11), "measured", pos="left")
    words(c, *g(430, 2.0), "the line is too low here", pos="right", size=SMALL, color=MANY)
    c.path([g(420, 2.0), g(245, 2.9)], color=MANY, width=1.0, arrow="->")
    assert STONE[0][1] - einstein(1300, 222.4) > 0.65
