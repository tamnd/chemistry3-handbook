"""F1, Chapter 5, fig:are-heat-capacity. The heat capacity of one mole of ice from 0 K to the melting point."""

from _f1_05 import CURVE, GAP, ICE, cp

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-05-heat-capacity", size=(WIDE, 2.7), kind="graph",
        alt="The heat capacity of one mole of ice in joules per kelvin against the temperature from 0 to 273 kelvin. It starts at "
            "zero, is 2.0 at 20 kelvin, bends a little, and rises to 37.8 at the melting point. Two points are marked: 20 and 273 "
            "kelvin.")
def heat_capacity(c):
    f = ph.Frame(c, (0, 280), (0, 42), box=(0, 0, 12, 6.2))
    f.axes("", "", "", "", xticks=(0, 50, 100, 150, 200, 250), yticks=(0, 10, 20, 30, 40), over=0.3)
    c.path([f(t, h) for t, h in ICE], color=CURVE, width=1.3)
    c.points([f(t, h) for t, h in ICE], color=CURVE, r=1.7)
    for t, words, pos in ((20, "2.0 J/K at 20 K", "right"), (273.15, "37.8 J/K at 273 K", "left")):
        c.point(f(t, cp(t)), color=GAP, r=3.0)
        c.text(f(t, cp(t)), words, pos=pos, color=GAP, gap=7)
    c.text((0.1, 6.8), "heat capacity (J/K)", pos="right", gap=0)
    c.text((12, -1.25), "temperature (K)", pos="left", gap=0)
