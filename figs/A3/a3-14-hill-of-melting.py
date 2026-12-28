"""A3, Chapter 14: hill of melting."""

from _a3_14 import (
    ANALYTE,
    DISTURB,
    FACTOR,
    GREY,
    PURE,
    Graph,
    hill,
    leaning,
    model,
    page,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-14-hill-of-melting", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two computed hills of melting against the temperature from 388 to 396.5 kelvin. The hill for 0.2 percent of strangers "
            "is high and narrow and ends at 395.4 kelvin. The hill for 1 percent is low, begins many degrees earlier and ends at "
            "394.8 kelvin. A dashed line marks the melting point of the pure solid, 395.5 kelvin.")
def hill_of_melting(c):
    page(c, FULL, 2.9)
    g = Graph(c, (388, 396.5), (0, 7.2), (1.3, 1.3, 11.8, 4.9), [388, 390, 392, 394, 396], [0, 2, 4, 6], "temperature, K", "share that melts for one degree more, per K")
    for x, colour, dash in ((0.002, ANALYTE, "solid"), (0.01, DISTURB, "dashed")):
        c.path([g(t, v) for t, v in hill(x, 388)], color=colour, width=1.8, dash=dash)
    c.segment(g(PURE, 0), g(PURE, 7.2), color=GREY, width=0.8, dash="dotted")
    words(c, g(PURE, 0)[0], 6.5, "pure: 395.5")
    words(c, g(395.0, 5)[0], g(0, 5.3)[1], "0.2 % strangers", ANALYTE, "left")
    words(c, g(394.0, 1)[0], g(0, 1.5)[1], "1 % strangers", DISTURB, "left")
    words(c, g(388, 1)[0] + 0.5, g(0, 3.7)[1], "half melted:", pos="right")
    words(c, g(388, 1)[0] + 0.5, g(0, 3.1)[1], "395.2 K and 394.1 K", pos="right")
    for x, colour in ((0.002, ANALYTE), (0.01, DISTURB)):
        t = PURE - 2 * FACTOR * x
        c.circle(g(t, leaning(x, t)), 0.11, fill="white", color=colour, width=1.5, layer=4)
    model(c, 13.3, 0.45)
