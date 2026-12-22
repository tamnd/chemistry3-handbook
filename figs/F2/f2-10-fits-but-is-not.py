"""F2, Chapter 10, fig:mel-fits. How many substances of an open collection melt where, from data/F2/melting-points/extract/count.csv."""

import csv

from _f2_04 import PUSH, STEEL
from _f2_10 import tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

with open("data/F2/melting-points/extract/count.csv", newline="", encoding="utf-8") as g:
    COUNT = {int(r["from_c"]): int(r["substances"]) for r in csv.DictReader(g)}
WINDOW = sum(COUNT[t] for t in (130, 132, 134))
assert sum(COUNT.values()) == 20016 and WINDOW == 475 and COUNT[132] == 153


@figure("f2-10-fits-but-is-not", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Bars in steps of ten degrees for the number of substances by melting point, from minus 100 to 350 degrees Celsius. The bars grow to about 850 for each ten degrees between "
            "70 and 170 degrees and fall on both sides. A narrow dark part from 130 to 136 degrees holds 475 substances.")
def fits(c):
    f = ph.Frame(c, (-100, 350), (0, 1000))
    for low in range(-100, 350, 10):
        n = sum(COUNT.get(low + k, 0) for k in range(0, 10, 2))
        c.path([tuple(f(low, 0)), tuple(f(low + 10, 0)), tuple(f(low + 10, n)), tuple(f(low, n))], closed=True, fill=tint(STEEL, 0.6), color="white", width=0.4)
        if low == 130:
            c.path([tuple(f(130, 0)), tuple(f(136, 0)), tuple(f(136, n)), tuple(f(130, n))], closed=True, fill=PUSH, color=None)
            top = n
    f.axes(r"\text{melting point / °C}", r"\text{substances}", xticks=[-100, 0, 100, 200, 300], yticks=[0, 250, 500, 750, 1000], over=(3, 3))
    c.segment(f(133, top + 15), f(170, 930), color=PUSH, width=0.8)
    c.text(f(172, 935), "130 to 136 °C: 475 substances", pos="right", gap=0, size="small", color=PUSH)
