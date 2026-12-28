import math

from _p8 import EDGE, GREY, STRUT, dot, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LIQUIDS = [("nitrogen, 77 K", 8.9), ("hexane", 17.9), ("methanol", 22.1), ("sodium oleate in water", 25.0), ("benzene", 28.2),
           ("triolein, a fat", 34.6), ("water", 72.0), ("mercury", 485.5)]


@figure("p8-01-ladder-of-tensions", size=(FULL, 3.0), kind="graph",
        alt="Eight rows on an axis in powers of ten from 5 to 1000 millinewtons per metre. Nitrogen has 8.9, hexane 17.9, methanol "
            "22.1, sodium oleate 25.0, benzene 28.2, triolein 34.6, water 72.0 and mercury 485.5.")
def ladder(c):
    page(c, FULL, 3.0)
    lo = math.log10(5)
    t = [5, 10, 20, 50, 100, 200, 500, 1000]
    f = ph.Frame(c, (lo, 3), (0, 8), box=(4.3, 1.25, 12.7, 7.3))
    f.axes("", "", xticks=[math.log10(v) for v in t], xticklabels=[str(v) for v in t], yticks=[], over=(0.15, 0.0))
    for n, (name, value) in enumerate(LIQUIDS):
        y = 7.5 - n
        p = f(math.log10(value), y)
        c.segment(f(lo, y), p, color=GREY, width=0.6, dash="dotted")
        dot(c, p, EDGE, 0.11)
        c.text(p, f"{value:.1f}", pos="right", gap=5)
        c.text(f(lo, y), STRUT + name, pos="left", gap=3)
    c.text(f((lo + 3) / 2, 0) - (0, 0.9), STRUT + "surface tension, mN/m")
