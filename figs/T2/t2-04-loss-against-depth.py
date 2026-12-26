"""T2, Chapter 4, fig:mfx-loss-against-depth. What a glass of 35 cm² loses in a day at 20 °C against the depth of the water, for three moistures."""

from _t2 import BACK, GREY, HEAT, MOLECULES, WATER, page, says, tint, words
from _t2_04 import graph, lost

from chb.figlib import FULL, figure


@figure("t2-04-loss-against-depth", size=(FULL, 3.1), kind="graph",
        alt="Three curves that fall like one over the depth. At a depth of 2 centimetres the glass loses 4.5, 3.2 and 1.9 grams in "
            "a day at 30, 50 and 70 percent. At 8 centimetres all are below 1.2 grams.")
def views(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.6, 1.5, 9.8, 6.8), (0, 8), (0, 10), list(range(9)), [0, 2, 4, 6, 8, 10], "depth below the rim in cm", "loss in grams in a day")
    for k in range(1, 9):
        c.segment(g(k, 0), g(k, 10), color=tint(GREY, 0.75), width=0.5, layer=BACK)
    for k in range(1, 11):
        c.segment(g(0, k), g(8, k), color=tint(GREY, 0.75), width=0.5, layer=BACK)
    for m, colour, y in ((0.3, HEAT, 5.9), (0.5, MOLECULES, 5.2), (0.7, WATER, 4.5)):
        xs = [k / 40 for k in range(1, 321) if lost(k / 40, m) <= 10]
        c.path([g(x, lost(x, m)) for x in xs], color=colour, width=2.0)
        c.segment((10.2, y), (10.9, y), color=colour, width=2.0)
        words(c, 11.1, y, f"{round(100 * m)} percent", pos="right", colour=colour)
    words(c, 10.2, 6.55, "the room has", pos="right")
    says(c, 13.2, 0.4, "computed")
