"""P5, Chapter 11, fig:pes-summary. The way from the counts to the price, the order, the job and the element."""

from _p5 import JUMP, LOST, SHAKE, TURN, page
from _p5_ideas import box, link

from chb.figlib import FULL, figure


@figure("p5-11-summary-map", size=(FULL, 2.8), kind="drawing",
        alt="A map of boxes. The motion of the electrons leads to the price. The price leads to the order of the outer electrons, and the row of lines leads to the job in the bond. "
            "With an X-ray photon the price of a deep electron leads to the element and its neighbours.")
def summary(c):
    page(c, FULL, 2.8)
    a = box(c, 2.0, 5.9, 3.5, 1.1, ["motion of the", "electron, measured"], LOST)
    b = box(c, 8.6, 5.9, 2.8, 1.1, ["its price"], SHAKE, strong=True)
    link(c, a, b, "photon less motion")
    d = box(c, 2.0, 3.2, 3.5, 1.1, ["first line", "of each band"], LOST)
    e = box(c, 6.7, 3.2, 3.5, 1.1, ["the row of lines", "after it"], LOST)
    f = box(c, 11.4, 3.2, 3.5, 1.1, ["deep electron,", "X-ray photon"], LOST)
    for x in (d, e, f):
        link(c, b, x)
    g = box(c, 2.0, 0.7, 3.5, 1.1, ["order of the", "outer electrons"], JUMP)
    h = box(c, 6.7, 0.7, 3.5, 1.1, ["job of the electron", "in the bond"], JUMP)
    i = box(c, 11.4, 0.7, 3.5, 1.1, ["element and", "its neighbours"], TURN)
    link(c, d, g, "which is cheaper")
    link(c, e, h, "how long, how wide")
    link(c, f, i, "where")
