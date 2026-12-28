"""T3, Chapter 5, fig:cbr-side-road. Two roads from one start, with and without a catalyst that lowers one hill."""

from _t3 import GONE, GREY, MASS, page, says, words
from _t3_05 import beside, road

from chb.figlib import figure


@figure("t3-05-side-road", size=(5.3, 3.0), kind="energy-profile", aspect="auto",
     alt="Energy, with one start in the middle. To the left a road over a hill leads down to the side product, to the right one leads to the wanted product. Without a catalyst both hills are nearly equally high, dashed. With it the right hill is much lower. A double arrow marks the difference of the two hills.")
def side_road(c):
    page(c, 5.3, 3.0)
    m, y = 6.73, 2.6
    c.segment((m - 0.6, y), (m + 0.6, y), color="ink", width=1.8)
    words(c, m, y - 0.35, "start")
    road(c, [(m - 0.6, y), (m - 2.7, 5.7), (m - 4.8, 1.5)], GONE, 2.0)
    road(c, [(m + 0.6, y), (m + 2.7, 5.9), (m + 4.8, 1.2)], GREY, 1.4, dash="dashed")
    road(c, [(m + 0.6, y), (m + 2.7, 4.0), (m + 4.8, 1.2)], MASS, 2.2)
    c.segment((m - 5.8, 1.5), (m - 4.8, 1.5), color="ink", width=1.8)
    c.segment((m + 4.8, 1.2), (m + 5.8, 1.2), color="ink", width=1.8)
    words(c, m - 5.0, 1.0, "side product", colour=GONE)
    words(c, m + 5.0, 0.7, "wanted product", colour=MASS)
    c.segment((m - 2.7, 5.7), (m + 0.25, 5.7), color="light", width=0.8)
    c.segment((m - 0.25, 4.0), (m + 2.7, 4.0), color="light", width=0.8)
    c.arrow((m, 4.85), (m, 5.68), color="ink", width=1.1)
    c.arrow((m, 4.85), (m, 4.02), color="ink", width=1.1)
    beside(c, (m, 4.85), "difference", "left", 0.12)
    words(c, m + 2.7, 6.25, "without the catalyst", colour=GREY)
    words(c, m + 2.6, 3.2, "with it", colour=MASS)
    says(c, 13.2, 7.2, "invented heights")
