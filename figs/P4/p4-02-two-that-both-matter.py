"""P4, Chapter 2, fig:fad-two-that-both-matter. A from 0.020 and B from 0.030 mol/L, k = 0.50 L/(mol s): the distance and the quotient."""

import math

from _p4_02 import FULL, HIDDEN, USED, frame, page

from chb.figlib import figure

A0, B0, K = 0.020, 0.030, 0.50
D = B0 - A0
a = lambda t: D / (B0 / A0 * math.exp(K * D * t) - 1)      # noqa: E731


@figure("p4-02-two-that-both-matter", size=(FULL, 2.35), kind="graph",
        alt="Left, B falls from 30 and A from 20 millimoles per litre in 300 seconds. Two arrows of the same length, 10, stand between the curves. Right, the "
            "logarithm of B over A rises on a straight line from 0.41 to 1.91.")
def both(c):
    page(c, FULL, 2.35)
    f = frame(c, (0, 300), (0, 30), (1.05, 0.9, 5.9, 5.3))
    f.axes("t", "c", "s", "mmol/L", xticks=(0, 100, 200, 300), yticks=(0, 10, 20, 30), over=0.2)
    f.curve(lambda t: 1000 * a(t), 0, 300, color=USED, width=1.7)
    f.curve(lambda t: 1000 * (a(t) + D), 0, 300, color=HIDDEN, width=1.7)
    for t in (60, 220):
        c.path([f(t, 1000 * a(t) + 0.3), f(t, 1000 * (a(t) + D) - 0.3)], color="muted", width=0.8, arrow="<->")
        c.text(f(t, 1000 * (a(t) + D / 2)), "10", pos="right", gap=4, tick=True, color="muted")
    c.text(f(135, 1000 * a(135)), "A", pos="below left", gap=3, color=USED)
    c.text(f(135, 1000 * (a(135) + D)), "B", pos="above right", gap=3, color=HIDDEN)
    g = frame(c, (0, 300), (0, 2), (8.0, 0.9, 12.3, 5.3))
    g.axes("t", "\\ln([\\mathrm{B}]/[\\mathrm{A}])", "s", xticks=(0, 100, 200, 300), yticks=(0, 1, 2), over=0.2)
    ts = [50 * i for i in range(7)]
    g.curve(lambda t: math.log((a(t) + D) / a(t)), 0, 300, color="ink", width=1.6)
    c.text(g(150, 1.0), "slope", pos="right", gap=8)
    c.label(g(152, 0.75), "k([\\mathrm{B}]_0 - [\\mathrm{A}]_0)", pos="right", gap=6)
    assert abs(math.log((a(300) + D) / a(300)) - 1.905) < 0.001 and len(ts) == 7
