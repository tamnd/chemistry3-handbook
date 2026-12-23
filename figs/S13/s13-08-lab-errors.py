"""S13, Chapter 8, fig:men-lab-errors. The errors of seven forecasts of 1871 in percent, from data/S13/mendeleev-1871."""

import csv

from _s13 import page
from _s13_08 import ROOT
from _s13_cards import card

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

with open(ROOT / "data/S13/mendeleev-1871/extract/forecasts.csv", encoding="utf-8", newline="") as _f:
    ROWS = [r for r in csv.DictReader(_f) if "boiling" not in r["property"]]
NAME = {"Ge": "germanium", "Ga": "gallium", "Sc": "scandium"}
SHORT = {"atomic weight": "mass", "density of the element": "density", "density of the oxide GeO2": "oxide", "density of the chloride GeCl4": "chloride"}
OLD, NEW = "#0F6868", "#BE123C"


def percent(a, b):
    return 100 * (float(a) / float(b) - 1)


THEN = [percent(r["forecast"], r["found"]) for r in ROWS]
NOW = [percent(r["forecast"], card(r["symbol"]).mass) if r["property"] == "atomic weight" else None for r in ROWS]


def _say(v):
    return f"{v:+.1f}".replace("-", "−").replace("−0.0", "0.0").replace("+0.0", "0.0")


@figure("s13-08-lab-errors", size=(FULL, 2.9), kind="graph",
        alt="Bars of errors in percent. " + "; ".join(f"{NAME[r['symbol']]}, {SHORT[r['property']]}: {_say(a)}" + (f", today {_say(b)}" if b is not None else "")
                                                       for r, a, b in zip(ROWS, THEN, NOW, strict=True)) + ".")
def errors(c):
    page(c, FULL, 2.9)
    g = ph.Frame(c, (-2.9, 1.5), (0, 7), box=(4.2, 1.2, 13.1, 7.1))
    g.axes(r"\text{Error, percent}", "", "", "", xticks=(-2, -1, 0, 1), yticks=())
    c.segment(g(0, 0), g(0, 7), color="ink", width=1.0)
    for k, (r, a, b) in enumerate(zip(ROWS, THEN, NOW, strict=True)):
        y = 6.5 - k
        c.text((0.2, g(0, y)[1]), f"{NAME[r['symbol']]}, {SHORT[r['property']]}", pos="right", gap=0)
        for v, dy, hollow in ((a, 0.2 if b is not None else 0, False), (b, -0.2, True)):
            if v is None:
                continue
            p, q = g(0, y + dy - 0.16), g(v, y + dy + 0.16)
            colour = NEW if hollow else OLD
            c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, color=colour, width=1.0, fill="white" if hollow else colour)
            c.label((q[0], (p[1] + q[1]) / 2), _say(v).replace("−", "-"), pos="left" if v < 0 else "right", size="footnotesize", color=colour, gap=4)
