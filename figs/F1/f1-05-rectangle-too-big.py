"""F1, Chapter 5, fig:are-rectangle. The rectangle with the last heat capacity, and the area under the curve."""

from _f1_05 import AREA, CURVE, FLAT, GAP, HEAT, WAY

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-rectangle-too-big", size=(WIDE, 2.7), kind="graph",
        alt="The heat capacity of ice from 20 to 273 kelvin. The area under the curve is green, 5.4 kilojoules. A rectangle with the "
            "height of the last point covers it and also a large red area above the curve, 4.2 kilojoules that never went in.")
def rectangle_too_big(c):
    f = ph.Frame(c, (0, 280), (0, 42), box=(0, 0, 12, 6.2))
    end, top = WAY[-1]
    c.polygon([f(20, 0), f(end, 0), f(end, top), f(20, top)], fill=tint(GAP, 0.72), color="none", width=0)
    c.polygon([f(20, 0), *(f(t, h) for t, h in WAY), f(end, 0)], fill=tint(AREA, 0.6), color="none", width=0)
    f.axes("", "", "", "", xticks=(0, 50, 100, 150, 200, 250), yticks=(0, 10, 20, 30, 40), over=0.3)
    c.path([f(20, 0), f(20, top), f(end, top), f(end, 0)], color=GAP, width=1.0)
    c.path([f(t, h) for t, h in WAY], color=CURVE, width=1.6)
    assert round(HEAT / 1000, 1) == 5.4 and round((FLAT - HEAT) / 1000, 1) == 4.2
    c.text(f(185, 9), "5.4 kJ go in", pos="center", color=AREA)
    c.text(f(85, 28), "4.2 kJ too much", pos="center", color=GAP)
    c.text((0.1, 6.8), "heat capacity (J/K)", pos="right", gap=0)
    c.text((12, -1.25), "temperature (K)", pos="left", gap=0)
