"""F1, Chapter 5, fig:are-area-function. The heat capacity of ice, and the area under it as a curve of its own.

The still picture of interactive/area-grows.
"""

from _f1_05 import AREA, CURVE, GAP, WAY, cp, heat

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

END = 170


@figure("f1-05-area-function", size=(FULL, 2.6), kind="graph",
        alt="Two graphs against the temperature from 20 to 273 kelvin. On the left the heat capacity of ice, with the area from 20 "
            "to 170 kelvin in green and the height 24.5 joules per kelvin at 170. On the right the area for each end temperature. "
            "It starts at zero, gets steeper all the way and reaches 5.4 kilojoules. The point at 170 kelvin is 2.16 kilojoules.")
def area_function(c):
    ticks = (20, 70, 120, 170, 220, 270)
    f = ph.Frame(c, (0, 280), (0, 42), box=(0, 0, 7.0, 5.6))
    c.polygon([f(20, 0), *(f(t, h) for t, h in WAY if t <= END), f(END, 0)], fill=tint(AREA, 0.6), color="none", width=0)
    f.axes("", "", "", "", xticks=ticks, yticks=(0, 10, 20, 30, 40), over=0.3)
    c.path([f(t, h) for t, h in WAY], color=CURVE, width=1.6)
    c.segment(f(END, 0), f(END, cp(END)), color=GAP, width=1.6)
    c.point(f(END, cp(END)), color=GAP, r=2.6)
    c.text(f(END, 11), "24.5 J/K", pos="right", color=GAP, gap=4)
    c.text(f(118, 5), "2.16 kJ", pos="center", color=AREA)
    c.text((0.1, 6.2), "heat capacity (J/K)", pos="right", gap=0)
    g = ph.Frame(c, (0, 280), (0, 6), box=(8.4, 0, 15.4, 5.6))
    g.axes("", "", "", "", xticks=ticks, yticks=(0, 1, 2, 3, 4, 5, 6), over=0.3)
    ts = [20 + 2.5 * i for i in range(101)] + [273.15]
    c.curve([g(t, heat(t) / 1000) for t in ts], color=AREA, width=1.6)
    slope = cp(END) / 1000                             # kJ/K, the height on the left
    c.segment(g(END - 62, heat(END) / 1000 - 62 * slope), g(END + 62, heat(END) / 1000 + 62 * slope), color=GAP, width=1.0)
    c.point(g(END, heat(END) / 1000), color=GAP, r=2.6)
    c.text(g(END + 3, 1.55), "slope 24.5 J/K", pos="right", color=GAP, gap=4)
    c.text((8.5, 6.2), "area from 20 K up to here (kJ)", pos="right", gap=0)
    c.text((15.4, -1.25), "temperature (K)", pos="left", gap=0)
