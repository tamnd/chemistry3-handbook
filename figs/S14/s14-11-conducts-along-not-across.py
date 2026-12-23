"""S14, Chapter 11, fig:gia-conducts. How well copper, graphite, silicon, diamond and quartz glass conduct, in steps of a thousand."""

import math

from _s14_11 import GIANT, LONE, MARK, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = (("copper", 5.96e7, 5.96e7, "#B45309"), ("graphite, along the layers", 2e5, 3e5, MARK), ("graphite, across", 3.3e2, 3.3e2, MARK), ("silicon", 4.35e-4, 4.35e-4, GIANT),
        ("diamond", 1e-13, 1e-13, GIANT), ("quartz, as glass", 1.3e-18, 1.3e-18, GIANT))
assert round(2e5 / 3.3e2, -2) == 600 and round(3e5 / 3.3e2, -2) == 900 and 190 < 5.96e7 / 3e5 < 5.96e7 / 2e5 < 300


@figure("s14-11-conducts-along-not-across", size=(FULL, 2.45), kind="graph",
        alt="Six rows of points on a scale from 10 to the minus 18 to 10 to the 9 siemens per metre. From right to left: copper 6 times 10 to the 7, graphite along the layers 2 to 3 times 10 to the 5, "
            "graphite across them 330, silicon 4 times 10 to the minus 4, diamond about 10 to the minus 13, quartz glass 10 to the minus 18.")
def conducts(c):
    page(c, FULL, 2.45)
    f = ph.Frame(c, (-19, 9), (0, 7), box=(4.4, 1.35, 13.1, 6.0))
    ten = list(range(-18, 10, 3))
    f.axes("", "", xticks=ten, xticklabels=[rf"10^{{{k}}}" if k else "1" for k in ten], yticks=[], over=(0.2, 0.0))
    for k, (name, lo, hi, colour) in enumerate(ROWS):
        y = 6.3 - k * 1.08
        a, b = f(math.log10(lo), y), f(math.log10(hi), y)
        c.text((4.2, a[1]), STRUT + name, pos="left")
        c.segment((4.4, a[1]), a, color="muted", width=0.6, dash="dashed")
        if hi > lo:
            c.segment(a, b, color=colour, width=5.0)
        for p in (a, b):
            c.circle(p, 0.13, n=36, fill=colour, color="white", width=0.4)
    p, q = f(math.log10(3.3e2), 6.3 - 2 * 1.08), f(math.log10(2e5), 6.3 - 1.08)
    c.path([(p[0], p[1] + 0.2), (p[0], q[1])], color=LONE, width=0.8)
    c.path([(p[0], q[1]), (q[0] - 0.15, q[1])], color=LONE, width=1.2, arrow="<->")
    c.text((p[0] - 0.1, (p[1] + q[1]) / 2), STRUT + "600 to 900 times", pos="left", color=LONE, size="footnotesize")
    c.text((8.7, 0.35), STRUT + "how well it conducts, in S/m")
