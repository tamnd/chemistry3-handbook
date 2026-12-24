"""F7, Chapter 2, fig:knd-which-cube. Four molecules for the check, three of them with the moves of a cube or of methane."""

from _f7 import page
from _f7_02 import ce, read, sf5cl, show

from chb.figlib import FULL, figure


@figure("f7-02-check-which-cube", size=(FULL, 2.0), kind="molecule-3d",
        alt="Four molecules without axes: tetrachloromethane, adamantane, which is a small cage of ten carbon atoms, sulfur hexafluoride, and sulfur chloride pentafluoride.")
def four(c):
    page(c, FULL, 2.0)
    row = [(ce("CCl4"), read("tetrachloromethane"), (24, 18), 0.72), (None, read("adamantane"), (28, 24), 0.5), (ce("SF6"), read("sulfur-hexafluoride"), (26, 18), 0.72), (ce("SF5Cl"), sf5cl(), (26, 18), 0.72)]
    for k, (words, model, view, scale) in enumerate(row):
        x = 1.68 + 3.365 * k
        show(c, model, (*view, scale, (x, 2.95)))
        if words:
            c.label((x, 0.45), words, pos="center")
        else:
            c.text((x, 0.45), "adamantane")
