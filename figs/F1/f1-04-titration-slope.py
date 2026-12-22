"""F1, Chapter 4, fig:slo-titration-slope. A computed titration of a weak acid: the pH, and its slope below.

The still picture of interactive/titration-tangent.
"""

from _f1_04 import AIR, OTHER, SLOPE, THIRD

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch
from chb.figlib import physics as ph

RUN = ch.Titration(25.0, 0.0966, 0.100, (4.76,))
END = RUN.equivalence()[0]


def slope(v, h=1e-4):
    return (RUN.ph(v + h) - RUN.ph(v - h)) / (2 * h)


assert round(END, 2) == 24.15 and round(slope(END)) == 83 and max(slope(END - 0.02), slope(END + 0.02)) < 80
assert round(slope(12.06), 2) == 0.07 and round(RUN.ph(END / 2), 2) == 4.76 and slope(8) > slope(12.06) < slope(16)
READ = {v: round(RUN.ph(v), 2) for v in (23.7, 23.9, 24.1, 24.3, 24.5, 24.7)}
assert list(READ.values()) == [6.48, 6.74, 7.44, 10.48, 10.85, 11.04]


@figure("f1-04-titration-slope", size=(WIDE, 3.4), kind="graph",
        alt="Two graphs against the volume of base from 0 to 35 millilitres. Above, the pH rises slowly from 2.9, leaps from "
            "about 7 to 10 at 24.15 millilitres, and rises slowly again. Below, the slope is small, has one tall and thin "
            "peak at 24.15 millilitres that goes out of the picture, and is small again.")
def titration_slope(c):
    f = ph.Frame(c, (0, 35), (2, 13), box=(0, 6.0, 11.5, 10.0))
    g = ph.Frame(c, (0, 35), (0, 4), box=(0, 0, 11.5, 4.1))
    f.axes("", "", "", "", xticks=range(0, 36, 5), yticks=(2, 4, 6, 8, 10, 12), over=0.4)
    g.axes("", "", "", "", xticks=range(0, 36, 5), yticks=(0, 1, 2, 3, 4), over=0.4)
    vs, ps = RUN.curve(35)
    c.path(f.pts(vs, ps), color=AIR, width=1.6)
    low = [v for v in vs if v < END and slope(max(v, 1e-3)) <= 4]
    high = [v for v in vs if v > END and slope(v) <= 4]
    for part in (low, high):
        c.path(g.pts(part, [slope(max(v, 1e-3)) for v in part]), color=SLOPE, width=1.6)
    c.path([g(low[-1], slope(low[-1])), g(low[-1], 4) + (0, 0.25)], color=SLOPE, width=1.6)
    c.path([g(high[0], slope(high[0])), g(high[0], 4) + (0, 0.25)], color=SLOPE, width=1.6)
    c.segment(f(END, 2), f(END, 13), color=THIRD, width=0.8, dash="dashed")
    c.points([f(END, RUN.ph(END)), ], color=THIRD, r=2.8)
    c.points([f(END / 2, 4.76)], color=OTHER, r=2.8)
    c.text(f(END - 0.8, 9.6), "equivalence point", pos="left", color=THIRD, gap=0)
    c.text(f(END / 2, 6.0), "half of the acid", pos="center", color=OTHER, gap=0)
    c.text(g(END / 2, 0.75), "only 0.07", pos="center", color=OTHER, gap=0)
    c.text(g(END + 1.2, 3.4), "up to 83", pos="right", color=SLOPE, gap=0)
    c.text((0.25, 10.75), "pH", pos="right", gap=0)
    c.text((0.25, 4.75), "slope of the pH (1/mL)", pos="right", gap=0)
    c.text((11.5, -1.25), "volume of the base (mL)", pos="left", gap=0)
