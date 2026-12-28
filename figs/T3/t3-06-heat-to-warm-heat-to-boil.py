"""T3, Chapter 6, fig:nrj-heat-to-warm-heat-to-boil. The temperature of one kilogram of water in a kettle of 2000 W."""

from _t3 import ENERGY, GREY, page, words
from _t3_06 import graph
from chb.figlib import FULL, figure


@figure("t3-06-heat-to-warm-heat-to-boil", size=(FULL, 2.8), kind="graph",
        alt="A graph with minutes to the right and the temperature upwards. The line climbs from 20 to 100 °C in 2.8 minutes, then "
            "it is flat until 21.6 minutes. The steep part is marked 334 kilojoules, the flat part 2257 kilojoules.")
def views(c):
    page(c, FULL, 2.8)
    t1, t2 = 80 * 4.18 / 120, 2257 / 120
    if round(t1, 1) != 2.8 or round(t2, 1) != 18.8:
        raise ValueError("the times of the kettle")
    f = graph(c, (1.5, 1.35, 13.0, 5.9), (0, 24), (0, 120), range(0, 25, 4), range(0, 121, 20), "minutes", "temperature, °C")
    f.curve(((0, t1), (20, 100)), color=ENERGY, width=2.0)
    f.curve(((t1, t1 + t2), (100, 100)), color=ENERGY, width=2.0)
    f.curve(((t1, t1), (0, 100)), color=GREY, width=0.8, dash="dashed")
    f.curve(((t1 + t2, t1 + t2), (0, 100)), color=GREY, width=0.8, dash="dashed")
    x, y = f(t1 + t2 / 2, 78)
    words(c, x, y, ["the water becomes steam:", "2257 kJ, 18.8 minutes"])
    x, y = f(t1 + 0.35, 28)
    words(c, x, y, ["it gets warm:", "334 kJ, 2.8 minutes"], pos="right")
