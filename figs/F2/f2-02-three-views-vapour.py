"""F2, Chapter 2, fig:lbl-three-views-vapour. Acetone in an open dish: what you see, the molecules, the symbols."""

from _f2_label import GLASS, LIQUID, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import chem as ch

_M = [("C", 0, 0), ("O", 0, 0.78), ("C", -0.75, -0.42), ("C", 0.75, -0.42), ("H", -1.05, 0.12), ("H", -0.45, -0.95), ("H", -1.25, -0.72), ("H", 1.05, 0.12),
      ("H", 0.45, -0.95), ("H", 1.25, -0.72)]
SHAPES = {"C3H6O": _M}
ch.conserved({"C3H6O": 1}, {"C3H6O": 1})


@figure("f2-02-three-views-vapour", size=(FULL, 2.45), panels=3, kind="three-views",
        alt="Three panels. What you see: a dish with a clear liquid, and nothing over it. What the particles do: seven molecules of acetone in the liquid, two in the air "
            "among nitrogen and oxygen. What the symbols say: C3H6O liquid to C3H6O gas, both ways; 24 kPa at 20 °C; 24 %.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    see.path([(1.6, 2.1), (8.4, 2.1), (8.75, 3.5), (1.25, 3.5)], closed=True, fill=tint(LIQUID, 0.72), color=None)
    see.path([(1.0, 4.4), (1.6, 2.0), (8.4, 2.0), (9.0, 4.4)], color=GLASS, width=2.0)
    see.segment((0.3, 1.95), (9.7, 1.95), width=1.0)
    for x, y, turn in ((1.5, 1.0, 10), (4.0, 1.25, 75), (6.4, 0.95, 200), (8.7, 1.2, 120), (2.6, 2.95, 150), (5.3, 3.25, 330), (7.9, 3.25, 40)):
        ch.molecule(do, (x, y), "C3H6O", r=0.42, turn=turn, shapes=SHAPES)
    for x, y, kind, turn in ((2.2, 6.35, "C3H6O", 60), (7.0, 8.2, "C3H6O", 190), (5.0, 6.7, "N2", 20), (8.6, 6.0, "N2", 100), (1.2, 8.6, "N2", 150), (4.2, 8.8, "O2", 50)):
        ch.molecule(do, (x, y), kind, r=0.42, turn=turn, shapes=SHAPES)
    do.path([(0, 0), (10, 0), (10, 4.4), (0, 4.4)], closed=True, color=None, fill=tint(LIQUID, 0.8), layer=BACK)
    do.segment((0, 4.4), (10, 4.4), color=LIQUID, width=0.6)
    symbols.label((5, 7.9), ch.tex("C3H6O") + r"\mathrm{(l)}", pos="center")
    symbols.label((5, 6.7), r"\rightleftharpoons", pos="center")
    symbols.label((5, 5.5), ch.tex("C3H6O") + r"\mathrm{(g)}", pos="center")
    symbols.label((5, 3.6), r"p = 24\,\mathrm{kPa}\ \text{at}\ 20\,^\circ\mathrm{C}", pos="center")
    symbols.label((5, 1.9), r"\frac{24}{101.3} = 24\,\%", pos="center")
