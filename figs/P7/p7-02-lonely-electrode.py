"""P7, Chapter 2, fig:sit-lonely-electrode. Three ways to ask one electrode for its voltage."""

from _p7 import COPPER, STRUT, ZINC, liquid, page, plate, vessel
from _p7_02 import dial

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"


@figure("p7-02-lonely-electrode", size=(FULL, 2.6), kind="apparatus",
        alt="Three times a zinc strip in salt water with one wire of a meter on it. Left: the other wire hangs in the air, and the meter "
            "says zero. Middle: the other wire touches the zinc as well, and the meter says zero. Right: the other wire dips into the "
            "water, and the meter says a number.")
def lonely(c):
    page(c, FULL, 2.6)
    for k, (says, words) in enumerate((("0 V", "in the air"), ("0 V", "on the zinc, too"), ("a number", "into the water"))):
        x0 = 0.4 + 4.45 * k
        x1 = x0 + 3.7
        liquid(c, x0, 0.95, x1, 2.7)
        plate(c, x0 + 0.55, 1.2, x0 + 0.95, 3.6, ZINC)
        vessel(c, x0, 0.95, x1, 3.1)
        ym, xm = 4.9, x0 + 1.95
        ph.wire(c, [(x0 + 0.75, 3.6), (x0 + 0.75, ym), (xm - 0.42, ym)])
        end = {0: [(xm + 0.42, ym), (x0 + 3.1, ym), (x0 + 3.1, 3.75)],
               1: [(xm + 0.42, ym), (x0 + 3.1, ym), (x0 + 3.1, 3.4), (x0 + 0.98, 3.4)],
               2: [(xm + 0.42, ym), (x0 + 3.1, ym), (x0 + 3.1, 1.6)]}[k]
        c.path(end, color=COPPER, width=1.8)
        dial(c, xm, ym, says)
        c.text(((x0 + x1) / 2, 0.55), STRUT + words)
        if k == 0:
            c.text((x0 + 1.05, 2.0), STRUT + "zinc", pos="right", gap=1)
            c.text((x0 + 3.0, 3.95), STRUT + "wire", pos="left", gap=1)
        if k == 2:
            c.text((x0 + 3.0, 2.0), STRUT + "copper", pos="left", gap=1)
