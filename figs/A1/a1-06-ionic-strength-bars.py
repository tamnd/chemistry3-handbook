"""A1, Chapter 6, fig:act-bars. The ionic strength of five waters on an axis with factors of ten."""

import math

from _a1_06 import MINUS, STRUT, W, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WATERS = (("the Amazon", 0.00060, "0.0006"), ("the Mississippi", 0.0055, "0.0055"), ("salt solution for blood", 0.154, "0.154"), ("sea water", 0.72, "0.72"),
          ("full brine of table salt", 6.14, "6.14"))


@figure("a1-06-ionic-strength-bars", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Bars for the ionic strength of five waters on an axis with factors of ten: the Amazon 0.0006, the Mississippi 0.0055, the salt solution for blood 0.154, sea water 0.72 and a full "
            "brine 6.14.")
def bars(c):
    page(c, FULL, 2.4)
    f = ph.Frame(c, (-4, 1), (0, 5), box=(4.1, 1.05, W - 0.75, 5.75))
    f.axes("", "", xticks=range(-4, 2), xticklabels=("0.0001", "0.001", "0.01", "0.1", "1", "10"), yticks=(), grid=True, over=(0.25, 0.0))
    for k, (name, i, words) in enumerate(WATERS):
        y = 4.5 - k
        (x0, a), (x1, b) = f(-4, y - 0.3), f(math.log10(i), y + 0.3)
        c.polygon([(x0, a), (x1, a), (x1, b), (x0, b)], fill=tint(MINUS, 0.55), color=MINUS, width=0.9)
        c.text((x1, (a + b) / 2), words, pos="right", color=MINUS)
        c.text((x0, (a + b) / 2), STRUT + name, pos="left")
    c.text((8.4, 0.28), STRUT + "ionic strength in mol/L or mol/kg", color="mutedtext")
