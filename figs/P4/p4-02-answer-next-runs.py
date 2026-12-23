"""P4, Chapter 2, fig:fad-answer-next-runs. The two constants at 6 °C, the line and the power, and the region that is too fast."""

import math

from _p4_02 import FORMED, FORWARD, FULL, PALE, UNDER, dots, frame, page

from chb.figlib import figure

X, K = (0.016, 0.024), (0.147, 0.189)
SL = (K[1] - K[0]) / (X[1] - X[0])
FT = K[0] - SL * X[0]
M = math.log(K[1] / K[0]) / math.log(1.5)
C = K[0] / X[0] ** M
FAST = (math.log(2) / 2.5 - FT) / SL
assert abs(SL - 5.25) < 1e-6 and round(FT, 3) == 0.063 and round(M, 2) == 0.62


@figure("p4-02-answer-next-runs", size=(FULL, 2.4), kind="graph",
        alt="The constant at 6 °C against the hydroxide on axes with logarithms, from 0.0015 to 0.1 mol/L. Two filled points at 0.016 and 0.024 lie on both "
            "laws. At 0.002 and 0.004 rings mark what the line and the power say; there the laws are far apart. A grey region begins at 0.041.")
def runs(c):
    page(c, FULL, 2.4)
    lg = math.log10
    f = frame(c, (lg(0.0015), -1), (lg(0.03), lg(0.7)), (1.2, 0.9, 10.8, 5.3))
    a, b = f(lg(FAST), lg(0.03)), f(-1, lg(0.7))
    c.path([(a[0], a[1]), (b[0], a[1]), (b[0], b[1]), (a[0], b[1])], closed=True, color=None, fill=PALE, layer=UNDER)
    f.axes("[\\mathrm{OH^-}]_0", "k'", "mol/L", "1/min", xticks=[lg(v) for v in (0.002, 0.004, 0.008, 0.016, 0.024, 0.048, 0.08)],
           xticklabels=["0.002", "0.004", "0.008", "0.016", "0.024", "0.048", "0.08"], yticks=[lg(v) for v in (0.03, 0.05, 0.1, 0.2, 0.5)],
           yticklabels=["0.03", "0.05", "0.1", "0.2", "0.5"], over=0.2)
    line, power = lambda x: FT + SL * x, lambda x: C * x ** M
    f.curve(lambda x: lg(line(10 ** x)), lg(0.0015), -1, color=FORWARD, width=1.4)
    f.curve(lambda x: lg(power(10 ** x)), lg(0.0015), -1, color=FORMED, width=1.4, dash="dashed")
    dots(c, f, [lg(v) for v in X], [lg(v) for v in K], color="ink", r=2.5)
    for law, col in ((line, FORWARD), (power, FORMED)):
        for x in (0.002, 0.004):
            c.point(f(lg(x), lg(law(x))), color=col, hollow=True, r=2.5)
    c.text(f(lg(0.0029), lg(line(0.0029))), "line", pos="above", gap=4, color=FORWARD)
    c.text(f(lg(0.003), lg(power(0.003))), "power", pos="below right", gap=4, color=FORMED)
    c.text(((a[0] + b[0]) / 2, 1.35), "too fast", pos="center", color="muted")
