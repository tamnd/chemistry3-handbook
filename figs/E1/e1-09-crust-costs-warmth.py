"""E1, Chapter 9, fig:scl-warmth. What two millimetres of scale change in eight minutes, by a computer model."""

from _e1 import WATER, page, water
from _e1_09 import RUST, crust, quad

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

HEATER, LIQUID, SECONDS = 44, -5, 480          # pezzin2013: 2 kW, 10 L, 2 mm of scale, against the heater without scale


@figure("e1-09-crust-costs-warmth", size=(FULL, 2.3), kind="graph",
        alt="Left a heater in water with a layer of limescale on it: heat goes from the heater through the layer into the water. Right two bars: "
            "after eight minutes the heater with scale is 44 degrees hotter than the clean one, and the water is 5 degrees cooler.")
def warmth(c):
    page(c, FULL, 2.3)
    water(c, 0.2, 0.2, 5.6, 5.0)
    quad(c, 0.9, 1.0, 4.9, 1.6, color=RUST, width=1.0, fill=tint(RUST, 0.5))
    crust(c, 0.9, 4.9, 1.6, 0.7)
    c.text((2.9, 1.3), "heater")
    c.text((2.9, 1.92), "limescale")
    for x in (1.7, 2.9, 4.1):
        c.arrow((x, 2.55), (x, 3.7), color=RUST, width=1.4)
    c.text((2.9, 4.2), "water")
    f = pl.Frame(c, (0, 2), (-10, 50), box=(8.0, 0.35, 13.0, 5.1))
    f.axes("", "\\text{change}", yunit="\\text{°C}", xticks=(), yticks=(-10, 0, 10, 20, 30, 40, 50))
    for x, v, colour, words in ((0.5, HEATER, RUST, "heater"), (1.5, LIQUID, WATER, "water")):
        a, b = f(x - 0.28, 0), f(x + 0.28, v)
        quad(c, a[0], a[1], b[0], b[1], color=colour, width=0.9, fill=tint(colour, 0.6))
        c.text(f(x, max(v, 0)), f"{words}, {'+' if v > 0 else '−'}{abs(v)} °C", pos="above", gap=3)
    c.segment(f(0, 0), f(2, 0), color="ink", width=1.0)
