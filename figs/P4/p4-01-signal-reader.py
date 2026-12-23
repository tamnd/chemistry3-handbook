"""P4, Chapter 1, fig:rat-signal-reader. The still picture of interactive/signal-reader: one reaction, three instruments."""

import math

from _p4_01 import FORMED, FORWARD, FULL, USED, frame, page, tint

from chb.figlib import figure
from chb.figlib import BACK as LOW

K, NOW = 0.1, 7.0                                      # 1/min and min; A -> 2 B, invented
left = lambda t: math.exp(-K * t)                      # noqa: E731
assert abs(left(NOW) - 0.4966) < 1e-4 and abs(59.16 * math.log10(left(NOW)) + 17.98) < 0.01


@figure("p4-01-signal-reader", size=(FULL, 2.6), kind="graph",
        alt="Three graphs of the same reaction, one for each instrument: the absorbance falls from 0.80 to 0.40 at 7 minutes, the "
            "pressure rises from 40 to 60 kilopascals, the voltage falls by 18 millivolts on a straight line. Below them one bar: "
            "50 percent is left, the same for all three.")
def reader(c):
    page(c, FULL, 2.6)
    kinds = (("colour", "A", "", (0, 1), (0, 0.4, 0.8), lambda t: 0.8 * left(t), USED, "0.40"),
             ("pressure", "P", "kPa", (0, 100), (0, 40, 80), lambda t: 40 * (2 - left(t)), FORMED, "60"),
             ("voltage", "\\Delta E", "mV", (-60, 0), (-60, -30, 0), lambda t: 59.16 * math.log10(left(t)), FORWARD, "-18"))
    for i, (name, y, unit, yr, ticks, fn, colour, shown) in enumerate(kinds):
        x0 = 0.95 + 4.5 * i
        f = frame(c, (0, 20), yr, (x0, 2.35, x0 + 2.85, 5.15))
        f.axes("t", y, "min" if i == 2 else "", unit, xticks=(0, 10, 20), yticks=ticks, over=0.22)
        f.curve(fn, 0, 20, color=colour)
        c.path([f(NOW, yr[0]), f(NOW, yr[1])], color="muted", width=0.5, dash="dashed", layer=LOW)
        f.point(NOW, fn(NOW), color=colour, r=2.4)
        c.label(f(NOW, fn(NOW)), shown, pos="above right" if i != 1 else "below right", gap=4, color=colour, tick=True)
        c.text((x0 + 1.4, 6.15), name, pos="center")
    x0, x1, y = 3.2, 11.2, 0.75
    c.path([(x0, y - 0.25), (x1, y - 0.25), (x1, y + 0.25), (x0, y + 0.25)], closed=True, width=0.7, fill="white")
    xm = x0 + left(NOW) * (x1 - x0)
    c.path([(x0, y - 0.25), (xm, y - 0.25), (xm, y + 0.25), (x0, y + 0.25)], closed=True, width=0.7, fill=tint(USED, 0.55))
    c.text((x0, y), "still to come", pos="left", gap=8)
    c.text((x1, y), "50 percent", pos="right", gap=6)
