"""P5, Chapter 3, fig:rgd-data-table. The table of the data lab: five kinds of OCS with their constants and first lines."""

from _p5 import STRUT
from _p5_03 import COMMON, FULL, OCS, figure, page, says

from chb.figlib.table import Table

H = 1.75
NAMES = ((COMMON, "¹⁶O ¹²C ³²S", "none"), (("O", "C", "34S"), "¹⁶O ¹²C ³⁴S", "sulfur, +2"), (("O", "C", "33S"), "¹⁶O ¹²C ³³S", "sulfur, +1"),
         (("O", "13C", "S"), "¹⁶O ¹³C ³²S", "carbon, +1"), (("18O", "C", "S"), "¹⁸O ¹²C ³²S", "oxygen, +2"))


@figure("p5-03-data-ocs-table", size=(FULL, H), kind="drawing",
        alt="A table with five rows. Common molecule: B 6081.492 megahertz, first line 12,162.98. With sulfur-34: 5932.838 and 11,865.68. With sulfur-33: 6004.922 and 12,009.84. With carbon-13: 6061.925 and 12,123.85. With oxygen-18: 5704.861 and 11,409.72.")
def draw(c):
    page(c, FULL, H)
    rows = [[STRUT + t for t in (name, change, f"{OCS[k]:.3f}", f"{2 * OCS[k]:,.2f}")] for k, name, change in NAMES]
    Table(c, rows, head=[STRUT + t for t in ("molecule", "exchanged", "$B$, MHz", "first line, MHz")], align=["left", "left", "right", "right"], widths=[3.4, 3.2, 2.9, 3.4], height=0.56, at=(0.25, 4.2))
    says(c, 13.2, 0.35, "measured constants, first lines computed")
