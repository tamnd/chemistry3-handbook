"""A1, Chapter 12, fig:elc-percent. The error of the activity against the error of the voltage."""

from _a1_12 import ANALYTE, S, STRUT, TITRANT, W, dot, math, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ERR = lambda mv, z: 100 * (10 ** (z * mv / S) - 1)
assert [f"{ERR(v, 1):.1f}" for v in (0.1, 1, 5)] == ["0.4", "4.0", "21.5"] and [f"{ERR(v, 2):.1f}" for v in (0.1, 1, 5)] == ["0.8", "8.1", "47.6"]


@figure("a1-12-millivolt-to-percent", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two nearly straight rising curves on axes with powers of ten. One charge: 0.4 percent at 0.1 mV, 4.0 at 1 mV, 21.5 at 5 mV. Two charges: 0.8, 8.1 and 47.6 percent.")
def percent(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (-1.3, 1.05), (-0.75, 2.1), box=(1.7, 1.1, W - 0.6, 5.95))
    f.axes("", "", xticks=[math.log10(v) for v in (0.1, 0.2, 0.5, 1, 2, 5, 10)], xticklabels=("0.1", "0.2", "0.5", "1", "2", "5", "10"),
           yticks=[math.log10(v) for v in (0.3, 1, 3, 10, 30, 100)], yticklabels=("0.3", "1", "3", "10", "30", "100"))
    c.text((W - 0.6, 0.3), STRUT + "error of the voltage in mV", pos="left", gap=0)
    c.text((1.7, 6.4), STRUT + "error of the activity in percent", pos="right", gap=0)
    for z, ink, words in ((1, ANALYTE, "one charge"), (2, TITRANT, "two charges")):
        c.path(f.fn(lambda x, z=z: math.log10(ERR(10 ** x, z)), -1.3, 0.95), color=ink, width=1.8)
        for v in (0.1, 1, 5):
            x, y = f(math.log10(v), math.log10(ERR(v, z)))
            dot(c, x, y, ink, 0.11)
            c.text((x, y), f"{ERR(v, z):.1f}", pos="below right" if z == 1 else "above left", gap=3, color=ink)
        c.text(f(-0.42, math.log10(ERR(10 ** -0.42, z))), STRUT + words, pos="below right" if z == 1 else "above left", gap=4, color=ink)
