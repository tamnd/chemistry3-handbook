"""S15, Chapter 3, fig:tbl-tile-in-three-ways. The number on the tile of oxygen, read in three ways."""

from _s15 import MARK, page
from _s15_03 import pyramid, tile

from chb.figlib import FULL, elements, figure, tint


@figure("s15-03-tile-in-three-ways", size=(FULL, 2.0), kind="drawing",
        alt="In the left the tile of oxygen with the number 16.00. Three arrows go to three lines. 16.00 with no unit: compared with one twelfth of an atom of carbon-12. 16.00 u: one atom. 16.00 g/mol: one mole of atoms.")
def f(c):
    page(c, FULL, 2.0)
    tile(c, 0.4, 1.5, "O", w=1.9, h=2.3)
    for y, num, line in ((4.1, r"16.00", "compared with one twelfth of a C-12 atom"), (2.6, r"16.00\ \mathrm{u}", "the mass of one atom"),
                         (1.0, r"16.00\ \mathrm{g/mol}", "the mass of one mole of atoms")):
        c.arrow((2.5, 2.65 + 0.25 * (y - 2.6)), (3.9, y), color=MARK, width=1.0)
        c.rounded_rect(4.0, y - 0.36, 6.5, y + 0.36, 0.08, width=0.9, color=MARK, fill=tint(MARK, 0.9))
        c.label((5.25, y), num, pos="center")
        c.text((6.7, y), line, pos="right", gap=0)
    elements.atom(c, (10.9, 2.6), "O", r=0.4)
    pyramid(c, 12.6, 0.55, "O", n=3, r=0.2)
