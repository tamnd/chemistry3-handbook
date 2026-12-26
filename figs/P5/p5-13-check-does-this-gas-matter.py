"""P5, Chapter 13, fig:sky-check-gas. Four gases without a name."""

from _p5_13 import FULL, STRUT, figure, page, says

from chb.figlib.table import Table

H = 1.75


@figure("p5-13-check-does-this-gas-matter", size=(FULL, H), kind="drawing",
        alt="A table of four gases. W: two equal ends, shakes at 2330, the charge does not swing. X: a ball of seven atoms, 948, swings very strongly. Y: two unlike ends, 2886, swings strongly, and it turns below 300. Z: three atoms in a row, 589 and 1285, swings.")
def draw(c):
    page(c, FULL, H)
    rows = [["W", "two equal atoms", "2330", "does not swing"],
            ["X", "a ball of seven atoms", "948", "swings very strongly"],
            ["Y", "two unlike atoms", "2886, and turning below 300", "swings strongly"],
            ["Z", "three atoms in a row", "589 and 1285", "swings"]]
    Table(c, [[STRUT + w for w in r] for r in rows], head=[STRUT + w for w in ("gas", "the molecule", "dances, cm⁻¹", "the charge")],
          widths=[1.1, 3.7, 4.5, 3.7], height=0.62, at=(0.2, 4.2), align=["center", "left", "left", "left"])
    says(c, 13.2, 0.35, "measured, without the names")
