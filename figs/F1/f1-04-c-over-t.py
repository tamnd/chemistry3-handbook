"""F1, Chapter 4, fig:slo-c-over-t. The line from the origin has the slope c/t. The tangent has the slope of the curve."""

import math

from _f1_04 import AIR, OTHER, SLOPE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

AT = 20.0                                              # min
K = 0.07                                               # 1/min
TOP = 4.0 / (1 - math.exp(-K * AT))                    # mmol/L, so that the product has 4.0 at 20 min
START = 10.0                                           # mmol/L, the substance that is used up, with the same K


def product(t):
    return TOP * (1 - math.exp(-K * t))


def used(t):
    return START * math.exp(-K * t)


PANELS = (("(a) a product", product, K * TOP * math.exp(-K * AT), (0, 6), (0, 2, 4, 6)),
          ("(b) a substance that is used up", used, -K * used(AT), (0, 10), (0, 2, 4, 6, 8, 10)))
assert round(product(AT) / AT, 2) == 0.20 and round(PANELS[0][2], 2) == 0.09
assert round(used(AT), 1) == 2.5 and round(used(AT) / AT, 2) == 0.12 and round(PANELS[1][2], 2) == -0.17


@figure("f1-04-c-over-t", size=(FULL, 2.4), kind="graph",
        alt="Two graphs of a concentration against the time. (a) A product rises and gets flatter. At 20 minutes the dashed line "
            "from the origin has the slope 0.20 and the tangent has the slope 0.09. (b) A substance falls. At 20 minutes "
            "the dashed line from the origin goes up with 0.12, and the tangent goes down with 0.17.")
def c_over_t(c):
    for i, (name, fn, slope, yr, ticks) in enumerate(PANELS):
        f = ph.Frame(c, (0, 40), yr, box=(10.9 * i, 0, 10.9 * i + 7.7, 5.6))
        f.axes("t", "c", "min", "mmol/L", xticks=(0, 10, 20, 30, 40), yticks=ticks, over=0.4)
        c.text((10.9 * i, 7.3), name, pos="right", gap=0)
        y = fn(AT)
        c.curve(f.fn(fn), color=AIR, width=1.6)
        far = min(28, 0.98 * yr[1] / (y / AT))
        c.segment(f(0, 0), f(far, y / AT * far), color=SLOPE, width=1.2, dash="dashed")
        c.segment(f(AT - 11, y - 11 * slope), f(AT + 11, y + 11 * slope), color=OTHER, width=1.4)
        c.points([f(AT, y)], color="ink", r=2.8)
        c.label(f(far, y / AT * far), "c/t", pos="right", color=SLOPE)
        c.text(f(6.5, 2.7) if i else f(27, 3.5), "tangent", pos="center" if i else "right", color=OTHER, gap=0)
