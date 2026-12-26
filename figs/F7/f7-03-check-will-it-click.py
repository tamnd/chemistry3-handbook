"""F7, Chapter 3, fig:fbd-will-it-click. Four crystals and their classes, for the check."""

from _f7 import group
from _f7_02 import ce
from _f7_03 import E3, covered, gem, page, spin

from chb.figlib import FULL, figure

ROW = [("fluorite", ce("CaF2"), "Oh"), ("sphalerite", ce("ZnS"), "Td"), ("zincite", ce("ZnO"), "C6v"), ("epsomite", ce("MgSO4") + r"\cdot 7\," + ce("H2O"), "D2")]


@figure("f7-03-check-will-it-click", size=(FULL, 2.2), kind="crystal",
        alt="Four crystals drawn as bodies with flat faces. 1 fluorite, CaF2, class Oh: a cube with cut corners. 2 sphalerite, ZnS, class Td: a tetrahedron with cut corners. 3 zincite, ZnO, class C6v: a pyramid with six sides and a flat base. 4 epsomite, a hydrate of magnesium sulfate, class D2: a prism with four sides and slanted ends.")
def click(c):
    page(c, FULL, 2.2)
    for k, (name, formula, box) in enumerate(ROW):
        x = 1.75 + 3.33 * k
        assert covered(name, -E3) == (box == "Oh") and covered(name, spin(180)) and covered(name, spin(180, (1, 0, 0))) == (box != "C6v")
        gem(c, name, (24, 20, 0.86, (x, 3.65)))
        c.text((x - 1.35, 5.2), str(k + 1), size="small", color="muted")
        c.text((x, 1.65), name)
        c.label((x, 1.05), formula, pos="center", size="small")
        c.label((x, 0.4), group(box), pos="center")
