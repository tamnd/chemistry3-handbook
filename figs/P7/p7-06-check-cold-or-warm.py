"""P7, Chapter 6, fig:ent-check-cold-or-warm. Four invented cells with two marks each."""

from _p7 import STRUT, page
from _p7_06 import graph, say

from chb.figlib import FULL, MARK, figure

FOUR = (("A", 1.20, 1.05), ("B", 0.80, 1.10), ("C", 0.95, 0.95), ("D", 0.60, 0.50))
assert [n for n, e, tn in FOUR if tn < e] == ["A", "D"]


@figure("p7-06-check-cold-or-warm", size=(FULL, 2.7), kind="graph",
        alt="Four cells on a scale in volts. The voltage at rest and the thermoneutral voltage are 1.20 and 1.05 for cell A, 0.80 and 1.10 for B, both 0.95 for C, and 0.60 and 0.50 for D.")
def marks(c):
    page(c, FULL, 2.7)
    f = graph(c, (0, 4), (0.4, 1.4), (1.6, 0.95, 9.4, 5.9), (), (0.4, 0.6, 0.8, 1.0, 1.2, 1.4), "", "voltage, V", yl=["0.4", "0.6", "0.8", "1.0", "1.2", "1.4"])
    for k, (name, e, tn) in enumerate(FOUR):
        x = k + 0.5
        if e != tn:
            c.segment(f(x, e), f(x, tn), width=0.9)
        c.circle(f(x, tn), 0.17, width=1.3, fill="#FFFFFF", color="accent", layer=MARK)
        c.circle(f(x, e), 0.09, fill="ink", layer=MARK)
        c.text((f(x, 0.4)[0], 0.5), STRUT + name)
    c.circle((10.1, 4.6), 0.09, fill="ink", layer=MARK)
    say(c, (10.2, 4.6), "voltage at rest", gap=5)
    c.circle((10.1, 3.8), 0.17, width=1.3, fill="#FFFFFF", color="accent", layer=MARK)
    say(c, (10.2, 3.8), "voltage", gap=5, color="accent")
    say(c, (10.2, 3.35), "without heat", gap=5, color="accent")
