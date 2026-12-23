"""P4, Chapter 2, fig:fad-initial-rates-on-logs. Two rates with 5 percent of error each, a factor of 2 and of 10 apart."""

import math

from _p4_02 import FULL, PALE, USED, frame, page, tint

from chb.figlib import figure

E = 0.05 / math.log(10)      # 5 percent on an axis of log10


@figure("p4-02-initial-rates-on-logs", size=(FULL, 2.5), kind="graph",
        alt="Two graphs with logarithms on both axes, from 1 to 10. In the left one the two points lie at 1 and 2 and the fan of possible slopes "
            "opens wide. In the right one they lie at 1 and 10 and the fan is narrow. The orders are 1.0 with 0.1, and 1.00 with 0.03.")
def fans(c):
    page(c, FULL, 2.5)
    for i, (far, words) in enumerate(((2, "order 1.0 ± 0.1"), (10, "order 1.00 ± 0.03"))):
        x0 = 1.0 + 6.9 * i
        f = frame(c, (-0.05, 1.05), (-0.1, 1.15), (x0, 0.9, x0 + 4.4, 5.0))
        f.axes("c", "r", xticks=(0, math.log10(2), 1), xticklabels=["1", "2", "10"], yticks=(0, math.log10(2), 1), yticklabels=["1", "2", "10"], over=0.2)
        s, d = math.log10(far), math.sqrt(2) * E / math.log10(far)
        up, down = lambda x, d=d: (1 + d) * x, lambda x, d=d: (1 - d) * x
        c.path([f(0, 0), f(1.05, up(1.05)), f(1.05, down(1.05))], closed=True, color=None, fill=tint(USED, 0.78) if i else PALE)
        c.segment(f(0, 0), f(1.05, 1.05), color=USED, width=1.2)
        for x in (0, s):
            c.path([f(x, x - E), f(x, x + E)], color="ink", width=1.0)
            c.point(f(x, x), color="ink", r=2.0)
        c.text((x0 + 2.2, 5.85), words, pos="center")
    assert round(math.sqrt(2) * 0.05 / math.log(2), 1) == 0.1 and round(math.sqrt(2) * 0.05 / math.log(10), 2) == 0.03
