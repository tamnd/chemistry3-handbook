"""F3, Chapter 7, fig:rep-close-to-nothing. The result 0.3 ± 0.4 mg/L on an axis that goes below zero."""

from _f3_07 import MEAN, RANGE, READ, ruler, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

V, D = 0.3, 0.4
assert (round(V - 2 * D, 1), round(V + 2 * D, 1)) == (-0.5, 1.1) and round(0.28 * 2 ** 0.5, 1) == 0.4


@figure("f3-07-close-to-nothing", size=(WIDE, 1.75), aspect="auto", kind="graph",
        alt="An axis of iron content from minus 0.8 to 1.6 milligrams per litre. A point stands at 0.3. Its thick bar goes from minus 0.1 to "
            "0.7 and its thin bar from minus 0.5 to 1.1. The part of the picture below zero is shaded.")
def close_to_nothing(c):
    f = ph.Frame(c, (-0.8, 1.6), (0, 4))
    c.polygon([f(-0.8, 0), f(0, 0), f(0, 4), f(-0.8, 4)], fill=tint(READ, 0.8), color=None, width=0)
    ruler(c, f, [-0.5, 0, 0.5, 1.0, 1.5], ["−0.5", "0", "0.5", "1.0", "1.5"])
    c.segment(tuple(f(0, 0)), tuple(f(0, 4)), width=0.8)
    c.text(f(-0.77, 3.4), "no water is here", pos="right", gap=0, size="footnotesize", color=READ)
    c.segment(tuple(f(V - 2 * D, 1.7)), tuple(f(V + 2 * D, 1.7)), color=RANGE, width=1.2)
    for x in (V - 2 * D, V + 2 * D):
        c.segment(tuple(f(x, 1.3)), tuple(f(x, 2.1)), color=RANGE, width=1.2)
    c.segment(tuple(f(V - D, 1.7)), tuple(f(V + D, 1.7)), color=MEAN, width=4)
    c.point(f(V, 1.7), color=MEAN, r=3.4)
    c.text(f(V, 2.7), "0.3 ± 0.4", pos="center", color=MEAN)
    c.text(f(1.13, 1.7), "0.3 ± 0.8", pos="right", gap=2, color=RANGE)
    c.text(f(1.6, -1.5), "iron, mg/L", pos="left", gap=0)
