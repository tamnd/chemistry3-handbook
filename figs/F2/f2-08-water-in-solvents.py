"""F2, Chapter 8, fig:dis-water-in-solvents. Grams of water in 100 mL of a solvent that has been shaken with water (the table of Fessenden in Nichols)."""

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

WATER = (("ethyl acetate", 2.92), ("diethyl ether", 1.24), ("dichloromethane", 0.32), ("hexanes", 0.007))


@figure("f2-08-water-in-solvents", size=(WIDE, 1.7), kind="graph",
        alt="Four bars: 2.92 grams of water in ethyl acetate, 1.24 in diethyl ether, 0.32 in dichloromethane, and 0.007 in hexanes, too little for a bar.")
def bars(c):
    f = ph.Frame(c, (0, 3.4), (0, 4), box=(0, 0, 6.2, 2.8))
    c.segment(f(0, 0), f(0, 4), color="ink", width=0.9)
    for i, (name, g) in enumerate(WATER):
        y = 3.5 - i
        a, b = f(0, y - 0.3), f(g, y + 0.3)
        c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, fill="series1", color="series1", width=0.4)
        c.text(f(0, y), name, pos="left")
        c.text(f(g, y), f"{g} g", pos="right")
