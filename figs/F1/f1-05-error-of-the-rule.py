"""F1, Chapter 5, fig:are-error-of-the-rule. The error against the number of strips for three kinds of tops, on logarithmic axes."""

import math

from _f1_05 import AREA, CURVE, GAS, THIRD, push, simpson, steps_of_work, trapezoids

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-05-error-of-the-rule", size=(WIDE, 3.2), kind="graph",
        alt="The error of the work of a gas in joules against the number of strips, both axes logarithmic. Flat tops: a line that falls "
            "from 479 joules at 1 strip to 10 joules at 64 strips. Slanted tops: from 141 joules at 1 strip to 0.04 at 64, twice as "
            "steep. Parabolas: from 3.2 joules at 2 strips to 0.02 at 8, four times as steep.")
def error_of_the_rule(c):
    rules = (("flat tops", [(n, GAS - steps_of_work(n)) for n in (1, 2, 4, 8, 16, 32, 64)], CURVE),
             ("slanted tops", [(n, trapezoids(push, n, 10, 20) - GAS) for n in (1, 2, 4, 8, 16, 32, 64)], AREA),
             ("parabolas", [(n, simpson(push, n, 10, 20) - GAS) for n in (2, 4, 8)], THIRD))
    for (_, points, _), power in zip(rules, (1, 2, 4), strict=True):
        (n0, e0), (n1, e1) = points[-2:]
        assert abs(math.log(e0 / e1) / math.log(n1 / n0) - power) < 0.2
    f = ph.Frame(c, (0, 2), (-2.2, 3.2), box=(0, 0, 10.6, 7.2))
    f.axes("", "", "", "", xticks=(0, math.log10(2), math.log10(4), math.log10(8), math.log10(16), math.log10(32), math.log10(64)),
           xticklabels=("1", "2", "4", "8", "16", "32", "64"), yticks=(-2, -1, 0, 1, 2, 3),
           yticklabels=("0.01", "0.1", "1", "10", "100", "1000"), over=0.3)
    for name, points, hue in rules:
        ps = [f(math.log10(n), math.log10(e)) for n, e in points]
        c.path(ps, color=hue, width=1.4)
        for p in ps:
            c.point(p, color=hue, r=2.6)
    c.text(f(0.95, 2.35), "flat tops", pos="right", color=CURVE, gap=0)
    c.text(f(1.18, 0.35), "slanted tops", pos="right", color=AREA, gap=0)
    c.text(f(0.55, -1.75), "parabolas", pos="left", color=THIRD, gap=0)
    c.text((0.1, 7.8), "error (J)", pos="right", gap=0)
    c.text((10.6, -1.25), "number of strips", pos="left", gap=0)
