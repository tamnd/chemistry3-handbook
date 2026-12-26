"""P7, Chapter 4, fig:lay-surface-counter. Farads for each gram against the surface of a gram."""

from _p7 import STRUT, page
from _p7_04 import names

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph


def farads(m2, micro):
    return m2 * 1e4 * micro * 1e-6


assert round(farads(1000, 10)) == 100
LINES = ((5, "dash dot"), (10, "solid"), (20, "dashed"))


@figure("p7-04-surface-counter", size=(FULL, 2.6), kind="graph",
        alt="Three straight lines from zero: farads for each gram against the surface of a gram up to 2000 square metres, for 5, 10 and 20 microfarads for each square "
            "centimetre. A dot on the middle line marks 1000 square metres and 100 farads.")
def counter(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 2000), (0, 320), box=(1.5, 1.25, 10.6, 5.7))
    f.axes("", "", "", "", xticks=(0, 500, 1000, 1500, 2000), yticks=(0, 100, 200, 300), over=0.15)
    names(c, f, "surface of one gram, m²", "farads for each gram")
    for micro, dash in LINES:
        end = min(2000, 320 / farads(1, micro))
        f.curve(([0, end], [0, farads(end, micro)]), dash=dash, width=1.6 if micro == 10 else 1.2, color="accent" if micro == 10 else "ink")
        c.text(f(end, farads(end, micro)), STRUT + f"{micro} µF/cm²", pos="right", gap=3, color="accent" if micro == 10 else "ink")
    c.circle(f(1000, 100), 0.1, color="accent", fill="accent", layer=MARK)
    c.text(f(1060, 88), STRUT + "the example", pos="right", gap=0)
