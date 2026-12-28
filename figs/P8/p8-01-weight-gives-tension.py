import math

from _p8 import ATTRACT, REPEL, SEAT, STRUT, page
from _p8_drop import G, share

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def weight(radius, gamma):
    """The mass in mg of a slow drop from a tube of the radius in mm, for a tension in mN/m and the density of water."""
    square = gamma / (997 * G) * 1000                       # the capillary length squared, mm2
    return 2 * math.pi * radius * gamma * share(square / radius ** 2) / G


assert abs(weight(2.0, 71.97) - 59.5) < 1.5


@figure("p8-01-weight-gives-tension", size=(FULL, 2.7), kind="graph",
        alt="The mass of a drop in milligrams against the surface tension from 0 to 80 millinewtons per metre, for tubes with a "
            "radius of 1.8, 2.5 and 3.5 millimetres. Three nearly straight lines rise from the direction of zero. The widest tube "
            "is highest.")
def weight_gives(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 80), (0, 120), box=(1.4, 1.25, 10.7, 6.2))
    f.axes("", "", xticks=range(0, 81, 20), yticks=range(0, 121, 40), over=0.15)
    for radius, colour, dash, first in ((3.5, REPEL, "dash dot", 21), (2.5, SEAT, "dashed", 11), (1.8, ATTRACT, "solid", 6)):
        xs = [first + (80 - first) * n / 60 for n in range(61)]
        ys = [weight(radius, g) for g in xs]
        f.curve((xs, ys), color=colour, dash=dash, width=1.6)
        c.text(f(80, ys[-1]), STRUT + f"$r = {radius}$ mm", pos="right", color=colour, gap=4)
        f.curve(([0, first], [0, ys[0]]), color="muted", dash="dotted", width=0.8)
    c.text(f(40, 0) - (0, 0.85), STRUT + "surface tension, mN/m")
    c.text((1.6, 6.45), STRUT + "mass of a drop, mg", pos="right", gap=0)
