"""T3, Chapter 6, fig:nrj-voltage-is-the-price. Energy for one mole of product against the voltage."""

from _t3 import GREY, MARK, MASS, WATER, page, words
from _t3_06 import FARADAY, graph
from chb.figlib import FULL, figure


@figure("t3-06-voltage-is-the-price", size=(FULL, 2.9), kind="graph",
        alt="Three straight lines from zero, for one, two and four electrons. To the right the voltage up to 4 volts, upwards the "
            "energy up to 1600 kilojoules. A point on the line for two electrons stands at 2 volts and 386 kilojoules.")
def views(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.6, 1.35, 10.9, 6.2), (0, 4), (0, 1600), range(5), range(0, 1601, 400), "voltage of the whole cell, V", "kJ for one mole of product")
    for z, ink, dash, t in ((1, GREY, "dotted", "one electron"), (2, WATER, "solid", "two electrons"), (4, MASS, "dashed", "four electrons")):
        top = z * FARADAY * 4 / 1000
        f.curve(((0, 4), (0, top)), color=ink, width=1.9, dash=dash)
        x, y = f(4, top)
        words(c, x + 0.15, y, t, pos="right", colour=ink)
    if round(2 * FARADAY * 2 / 1000) != 386:
        raise ValueError("the point of the text")
    x, y = f(2, 386)
    c.circle((x, y), 0.09, fill=WATER, color=WATER, layer=MARK)
    words(c, x + 0.05, y + 0.35, "386 kJ", pos="left", colour=WATER)
