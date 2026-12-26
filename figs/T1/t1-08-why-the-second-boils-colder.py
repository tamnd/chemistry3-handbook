"""T1, Chapter 8, Section 6. The curve of the boiling water, with the two pans on it."""

from _t1 import ENERGY, page, words
from _t1_08 import GREY, WATER, dot, plot
from _t1_numbers import p_star

from chb.figlib import FULL, figure

H = 2.8
P1, P2 = p_star(100), p_star(60)
assert (f"{P1:.1f}", f"{P2:.1f}") == ("101.4", "19.9")


@figure("t1-08-why-the-second-boils-colder", size=(FULL, H), kind="graph",
        alt="The vapour pressure of water against the temperature from 0 to 110 degrees Celsius. The first pan is the point at 100 degrees and 101.4 kilopascals. The second pan is the point at 60 degrees and 19.9 kilopascals. An arrow of 40 kelvins lies between them, from the hot to the cold one.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.25, 10.6, 5.95), (0, 110), (0, 125), range(0, 101, 20), (0, 25, 50, 75, 100, 125), "Temperature at which water boils, °C", "Pressure, kPa")
    c.path([at(t, p_star(t)) for t in range(1, 106)], color=WATER, width=2.0)
    for t, p, name in ((100, P1, ["first pan", "100 °C, 101.4 kPa"]), (60, P2, ["second pan", "60 °C, 19.9 kPa"])):
        q = at(t, p)
        c.path([at(t, 0), q, at(0, p)], color=GREY, width=0.8, dash="dashed")
        dot(c, q, ENERGY, 0.12)
        words(c, q[0] - 0.25, q[1] + 0.5, name, pos="left")
    a, b = at(100, 9), at(60, 9)
    c.arrow(a, b, color=ENERGY, width=1.6)
    words(c, (a[0] + b[0]) / 2, a[1] + 0.3, "40 K", colour=ENERGY)
    words(c, 10.85, at(0, 9)[1], ["heat goes", "this way", "through the wall"], pos="right", colour=ENERGY)
