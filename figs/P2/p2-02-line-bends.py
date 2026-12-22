"""P2, Chapter 2, fig:sol-line-bends. The absorbance that the phone finds with one percent of stray light, computed."""

import math

from _p2_02 import MARK, dye_colour, tint
from _p2_02_light import A_STOCK, STRAY, read

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

LIMIT = math.log10((1 + STRAY) / STRAY)
assert round(LIMIT, 2) == 2.00 and round(read(0.12), 2) == 0.58 and round(A_STOCK * 0.12, 2) == 0.59
assert round(read(0.40), 2) == 1.69 and round(A_STOCK * 0.40, 2) == 1.97


@figure("p2-02-line-bends", size=(FULL, 2.7), kind="graph",
        alt="The absorbance against the share of the stock from 0 to 100 percent. The rule gives a straight line that leaves "
            "the picture. The phone, with one percent of stray light, follows it to about 0.6, bends away, and never "
            "passes 2.0. Under the axis, glasses in the computed colours.")
def line_bends(c):
    f = pl.Frame(c, (0, 104), (0, 3), box=(0, 0, 12.4, 4.6))
    a, b = f(0, 0), f(100 / A_STOCK, 1.0)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=None, width=0, fill=tint(MARK, 0.86))
    f.axes("\\text{share of the stock}", "\\text{absorbance}", xunit="\\%", xticks=[0, 20, 40, 60, 80, 100], yticks=[0, 1, 2, 3])
    c.segment(f(0, 0), f(2.95 / A_STOCK * 100, 2.95), color="muted", width=1.0, dash="dashed")
    c.path([f(x, read(x / 100)) for x in range(0, 101)], color=MARK, width=1.5)
    c.segment(f(0, LIMIT), f(104, LIMIT), color="ink", width=0.6, dash="dotted")
    c.text(f(61, 2.72), "the rule", color="muted", pos="right", gap=0)
    c.text(f(62, 1.6), "what the phone finds", color=MARK, pos="right", gap=0)
    c.text(f(22, 0.5), "use this part", pos="right", gap=0)
    c.text(f(1, 2.2), "stray light only", pos="right", gap=0)
    for x in (0, 20, 40, 60, 80, 100):
        p = f(x, 0)
        c.path([(p[0] - 0.45, -1.75), (p[0] + 0.45, -1.75), (p[0] + 0.45, -1.0), (p[0] - 0.45, -1.0)], closed=True, width=0.6,
               fill=dye_colour(x / 100))
