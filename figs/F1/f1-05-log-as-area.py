"""F1, Chapter 5, fig:are-log-as-area. The area under 1/x from 1 to 2 is as large as the one from 2 to 4."""

import math

from _f1_05 import AREA, CURVE, THIRD

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-log-as-area", size=(WIDE, 2.7), kind="graph",
        alt="The curve of 1 over x from 0.7 to 5. The area from 1 to 2 is green and the area from 2 to 4 is violet. Both have the "
            "size 0.693. The second one is twice as wide and half as high.")
def log_as_area(c):
    f = ph.Frame(c, (0, 5.2), (0, 1.5), box=(0, 0, 11.6, 6.0))
    for a, b, hue in ((1, 2, AREA), (2, 4, THIRD)):
        xs = [a + (b - a) * i / 60 for i in range(61)]
        area = sum((1 / p + 1 / q) / 2 * (q - p) for p, q in zip(xs, xs[1:], strict=False))
        assert abs(area - math.log(2)) < 1e-4 and round(area, 3) == 0.693
        c.polygon([f(a, 0), *(f(x, 1 / x) for x in xs), f(b, 0)], fill=tint(hue, 0.65), color=hue, width=0.9)
        c.text(f((a + b) / 2, 0.16 if a == 2 else 0.3), "0.693", pos="center", color=hue)
    f.axes("x", "", "", "", xticks=(0, 1, 2, 3, 4, 5), yticks=(0, 0.5, 1), over=0.3)
    c.curve([f(0.7 + 0.05 * i, 1 / (0.7 + 0.05 * i)) for i in range(91)], color=CURVE, width=1.7)
    c.label(f(1.06, 1.2), "1/x", pos="right", color=CURVE)
