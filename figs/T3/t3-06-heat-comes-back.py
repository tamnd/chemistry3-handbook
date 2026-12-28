"""T3, Chapter 6, fig:nrj-heat-comes-back. Two streams on the two sides of a wall."""

from _t3 import BACK, ENERGY, GREY, ROUND, arrow, box, page, words
from _t3_06 import rect
from chb.figlib import FULL, figure


@figure("t3-06-heat-comes-back", size=(FULL, 2.7), kind="apparatus",
        alt="Two long channels with a thick wall between them. In the upper one the hot mixture runs to the left and cools from 150"
            " to 46 °C. In the lower one the cold mixture runs to the right and warms from 20 to 124 °C. Four violet arrows cross "
            "the wall downwards. A red wavy arrow brings the last 26 degrees to the lower stream.")
def views(c):
    page(c, FULL, 2.7)
    hot, cold = 150 - 0.8 * 130, 20 + 0.8 * 130
    if (hot, cold) != (46, 124):
        raise ValueError("the temperatures of the two streams")
    n = 20
    for i in range(n):
        x0, x1, t = 2.3 + 6.6 * i / n, 2.3 + 6.6 * (i + 1) / n, i / (n - 1)
        rect(c, x0, 3.75, x1, 4.75, None, ENERGY, 0.9 - 0.5 * t, 0, layer=BACK)
        rect(c, x0, 2.15, x1, 3.15, None, ENERGY, 0.96 - 0.42 * t, 0, layer=BACK)
    rect(c, 2.3, 3.15, 8.9, 3.75, None, GREY, 0.45, 0, layer=BACK)
    for y in (2.15, 3.15, 3.75, 4.75):
        c.segment((2.3, y), (8.9, y), color="ink", width=1.2)
    arrow(c, [(10.0, 4.25), (1.2, 4.25)])
    arrow(c, [(1.2, 2.65), (10.0, 2.65)])
    for x in (3.4, 4.8, 6.2, 7.6):
        arrow(c, [(x, 4.05), (x, 2.85)], "round", width=1.6)
    words(c, 10.15, 4.25, "150 °C, finished", pos="right")
    words(c, 1.05, 4.25, "46 °C", pos="left")
    words(c, 1.05, 2.65, "20 °C", pos="left")
    words(c, 5.6, 5.3, "the hot mixture leaves")
    words(c, 5.6, 1.65, "the next mixture comes in")
    words(c, 10.35, 3.3, "124 °C", pos="center")
    box(c, 11.45, 2.65, 1.7, 0.9, ["heater"])
    arrow(c, [(12.3, 2.65), (13.2, 2.65)])
    words(c, 12.75, 3.1, "150 °C")
    arrow(c, [(11.45, 0.95), (11.45, 2.18)], "energy", width=1.5)
    words(c, 11.45, 0.55, "bought: 26 degrees", colour=ENERGY)
    words(c, 5.6, 0.55, "goes round: 104 of 130 degrees", colour=ROUND)
