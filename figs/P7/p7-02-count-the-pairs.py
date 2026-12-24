"""P7, Chapter 2, fig:sit-count-the-pairs. The voltage of a pile against the number of pairs."""

from _p7 import STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ONE = 0.76
assert [round(ONE * n) for n in (30, 40, 60)] == [23, 30, 46]


@figure("p7-02-count-the-pairs", size=(FULL, 2.6), kind="graph",
        alt="A straight line from zero: 23 volts at 30 pairs, 30 volts at 40 pairs and 46 volts at 60 pairs. A small box at the "
            "lower left corner, up to four pairs and about 3 volts, is named our lab.")
def count(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 70), (0, 50), box=(1.3, 1.15, 12.4, 5.6))
    f.axes("", "", "", "", xticks=range(0, 71, 10), yticks=range(0, 51, 10), over=0.2)
    c.text((6.9, 0.45), STRUT + "number of pairs")
    c.text((1.2, 5.95), STRUT + "voltage at rest, V", pos="above right", gap=0)
    f.curve(lambda n: ONE * n, 0, 65)
    for n in (30, 40, 60):
        c.helper(f(n, 0), f(n, ONE * n))
        c.circle(f(n, ONE * n), 0.09, color="accent", width=1.0, fill="white")
        c.text(f(n, ONE * n), f"{n} pairs, {ONE * n:.0f} V", pos="above left", gap=4)
    p, q = f(0, 0), f(4, 3.04)
    c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, width=1.4)
    c.arrow(f(12.5, 3.2), (q[0] + 0.08, f(0, 1.9)[1]), width=0.8)
    c.text(f(12.8, 3.4), STRUT + "our lab: four pairs", pos="right", gap=0)
