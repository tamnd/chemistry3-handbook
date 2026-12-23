"""A1, Chapter 1, fig:qst-against-count. The relative scatter against the number of grains for three shares, both by tens."""

import math

from _a1 import STRUT, page
from _a1_01 import ANALYTE, METH

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SHARES = ((1 / 2, "1 in 2", "#0F6868"), (1 / 10, "1 in 10", METH), (1 / 100, "1 in 100", ANALYTE))


def scatter(n, p):
    return 100 * math.sqrt((1 - p) / (n * p))


DOTS = [round((1 - p) / (p * 0.05 ** 2)) for p, _, _ in SHARES]
assert DOTS == [400, 3600, 39600]


@figure("a1-01-scatter-against-count", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Three straight falling lines on scales by tens, for shares of 1 in 2, 1 in 10 and 1 in 100. They cross the dashed line of 5 percent at 400, 3600 "
            "and 39,600 grains. Each line falls by a factor of ten when the number of grains goes up by a hundred.")
def lines(c):
    page(c, FULL, 2.75)
    f = ph.Frame(c, (1, 6), (-0.5, 2), box=(1.35, 1.1, 13.0, 6.2))
    c.text((1.55, 6.55), STRUT + "scatter $R$, \\%", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=(1, 2, 3, 4, 5, 6), xticklabels=("10", "100", r"1{,}000", r"10{,}000", r"100{,}000", r"1{,}000{,}000"),
           yticks=(0, 1, 2), yticklabels=("1", "10", "100"), grid=True)
    c.segment(f(1, math.log10(5)), f(6, math.log10(5)), color="muted", width=1.0, dash="dashed")
    c.text(f(1.05, math.log10(5)), STRUT + "5 \\%", pos="above right", color="mutedtext")
    for (p, name, colour), n in zip(SHARES, DOTS, strict=True):
        def y(x, p=p):
            return math.log10(scatter(10 ** x, p))

        a = max(1.0, 1 + 0.0)
        while y(a) > 2:
            a += 0.001
        b = 6.0
        while y(b) < -0.5:
            b -= 0.001
        c.segment(f(a, y(a)), f(b, y(b)), color=colour, width=2.0)
        x = math.log10(n)
        c.circle(f(x, y(x)), 0.12, n=24, fill=colour, color="white", width=0.7)
        q = f(x, y(x))
        c.text((q[0] + 0.1, q[1] + 0.05), STRUT + (f"{n:,}" if n > 9999 else str(n)), pos="above right", color=colour)
        t = {1 / 2: 1.55, 1 / 10: 2.35, 1 / 100: 3.35}[p]
        q = f(t, y(t))
        c.text((q[0] + 0.05, q[1] + 0.05), STRUT + name, pos="above right", color=colour)
    c.text((7.2, 0.3), STRUT + "number of grains in the sample", color="mutedtext")
