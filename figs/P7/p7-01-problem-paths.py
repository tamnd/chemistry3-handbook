"""P7, Chapter 1, fig:mob-problem-paths. Four ions in one field: where they are after each minute."""

from _p7 import STRUT, page
from _p7_01 import names

from chb.figlib import figure
from chb.figlib import physics as ph

IONS = (("A", 6, "+", "#1D4ED8", "solid"), ("B", 4, "+", "#B45309", "dashed"), ("D", -2, "-", "#0D9488", "dash dot"), ("C", -4, "-", "#86198F", "dotted"))
assert sum(abs(v) for _, v, *_ in IONS) == 16


@figure("p7-01-problem-paths", size=(5.05, 2.8), kind="graph",
        alt="The place of four ions in millimetres against the time from 0 to 10 minutes. All start at zero. The plus ions A and B "
            "come to plus 6 and plus 4, the minus ions C and D to minus 4 and minus 2. The lines are straight.")
def paths(c):
    page(c, 5.05, 2.8)
    f = ph.Frame(c, (0, 10), (-6, 7), box=(1.3, 1.1, 9.2, 6.2))
    f.axes("", "", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(-6, -4, -2, 0, 2, 4, 6), over=0.2)
    names(c, f, "time in minutes", "place in mm, to the right is plus", up=0.3)
    c.segment(f(0, 0), f(10, 0), width=0.7)
    for name, v, sign, col, dash in IONS:
        c.segment(f(0, 0), f(10, v), color=col, dash=dash, width=1.4)
        c.text(f(10, v) + (0.3, 0), STRUT + f"{name}, one charge ${sign}$", pos="right", color=col, gap=0)
    c.text((9.5, 1.1), STRUT + "invented", pos="above right", gap=0)
