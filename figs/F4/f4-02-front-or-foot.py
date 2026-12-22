"""F4, Chapter 2, fig:sym-front-or-foot. Two molecules H2, and beside them four hydrogen atoms in one piece, which do not exist."""

from _f4_signs import STRUT, cross, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el


@figure("f4-02-front-or-foot", size=(FULL, 1.85), aspect="auto", kind="particles",
        alt="Two boxes with four hydrogen atoms each. In the left one the atoms stand in two pairs, and the formula is 2 H2. In the "
            "right one all four touch, the formula is H4, and it has a cross: no such molecule is in a bottle of hydrogen.")
def front_or_foot(c):
    page(c, FULL, 1.85)
    ch.box(c, 0.6, 0.9, 5.9, 3.7)
    ch.box(c, 7.56, 0.9, 12.86, 3.7)
    for x, y, t in ((1.95, 2.75, 25), (4.4, 1.85, -35)):
        ch.molecule(c, (x, y), "H2", r=0.75, turn=t, show="symbol")
    for x, y in ((-0.42, 0.42), (0.42, 0.42), (-0.42, -0.42), (0.42, -0.42)):
        el.atom(c, (10.21 + x, 2.3 + y), "H", r=0.42)
    c.label((3.25, 4.2), r"\mathrm{2\,H_2}", pos="center", size="Large")
    c.label((10.21, 4.2), r"\mathrm{H_4}", pos="center", size="Large")
    cross(c, 11.15, 4.2)
    c.text((3.25, 0.4), STRUT + "two molecules of two atoms")
    c.text((10.21, 0.4), STRUT + "one molecule of four atoms: it does not exist")
