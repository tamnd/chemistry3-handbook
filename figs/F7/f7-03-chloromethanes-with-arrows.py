"""F7, Chapter 3, fig:fbd-chloromethanes. Methane and the four chloromethanes with their dipole moments, drawn to one scale."""

from _f7_02 import box_name, ce, read
from _f7_03 import RED, page, pointing, shown

from chb.figlib import FULL, figure

ROW = [("methane", "CH4", "Td", 0.0), ("chloromethane", "CH3Cl", "C3v", 1.87), ("dichloromethane", "CH2Cl2", "C2v", 1.60),
       ("trichloromethane", "CHCl3", "C3v", 1.01), ("tetrachloromethane", "CCl4", "Td", 0.0)]


@figure("f7-03-chloromethanes-with-arrows", size=(FULL, 2.5), kind="molecule-3d",
        alt="Five molecules in a row. Methane, box Td, no arrow, 0 debye. Chloromethane, C3v, a long arrow up, away from the chlorine atom, 1.87 debye. Dichloromethane, C2v, 1.60 debye. Trichloromethane, C3v, 1.01 debye. Tetrachloromethane, Td, no arrow, 0 debye. The chlorine atoms point down.")
def five(c):
    page(c, FULL, 2.5)
    for k, (name, formula, box, size) in enumerate(ROW):
        x = 1.4 + 2.67 * k
        model = read(name) if size == 0 else pointing(name, "Cl", up=False)
        v = (24, 12, 0.5, (x, 3.4))
        shown(c, model, v)
        if size:
            side = x + 1.12
            c.arrow((side, 3.3 - 0.8 * size), (side, 3.3 + 0.8 * size), color=RED, width=2.4)
        c.label((x, 1.15), ce(formula), pos="center")
        c.label((x, 0.45), box_name(box) + (rf"\quad {size:.2f}\,\mathrm{{D}}" if size else r"\quad 0"), pos="center")
