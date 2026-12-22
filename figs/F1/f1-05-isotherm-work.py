"""F1, Chapter 5, fig:are-isotherm-work. The work of one mole of gas from 10 L to 20 L at 25 °C as an area."""

from _f1_05 import AREA, CURVE, GAP, isotherm

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-isotherm-work", size=(WIDE, 2.8), kind="graph",
        alt="The pressure of one mole of gas at 25 degrees Celsius against its volume. It falls from 2.48 bar at 10 litres to 1.24 "
            "bar at 20 litres. The area between these volumes is green, 1718 joules. Two dashed lines at 2.48 and 1.24 bar are the "
            "tops of the rectangles that hold it, 2479 and 1239 joules.")
def isotherm_work(c):
    f = ph.Frame(c, (0, 25), (0, 3.2), box=(0, 0, 11.6, 6.2))
    vs = [10 + 0.2 * i for i in range(51)]
    area = sum((isotherm(p) + isotherm(q)) / 2 * (q - p) for p, q in zip(vs, vs[1:], strict=False)) * 100
    assert round(area) == 1718
    c.polygon([f(10, 0), *(f(v, isotherm(v)) for v in vs), f(20, 0)], fill=tint(AREA, 0.6), color=AREA, width=0.9)
    f.axes("", "", "", "", xticks=(0, 5, 10, 15, 20, 25), yticks=(0, 1, 2, 3), over=0.3)
    c.curve([f(8 + 0.2 * i, isotherm(8 + 0.2 * i)) for i in range(86)], color=CURVE, width=1.7)
    c.segment(f(10, isotherm(10)), f(20, isotherm(10)), color=GAP, width=1.1, dash="dashed")
    c.segment(f(10, isotherm(20)), f(20, isotherm(20)), color=GAP, width=1.1, dash="dashed")
    c.text(f(20.3, isotherm(10)), "2479 J", pos="right", color=GAP, gap=2)
    c.text(f(9.7, isotherm(20)), "1239 J", pos="left", color=GAP, gap=2)
    c.text(f(15, 0.5), "1718 J", pos="center", color=AREA)
    c.text((0.1, 6.8), "pressure (bar)", pos="right", gap=0)
    c.text((11.6, -1.25), "volume (L)", pos="left", gap=0)
