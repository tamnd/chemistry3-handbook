"""O1, Chapter 3, fig:whe-ethoxide. The ethoxide ion has one drawing: a second bond would give carbon ten electrons."""

from _o1_03 import RICH, cross, molecules, page, paint, put, way, words

from chb.figlib import FULL, figure

COLOURS = "real"
ETHOXIDE = molecules.structure("structures/ethoxide.yaml")


@figure("o1-03-ethoxide-one-place", size=(0.9 * FULL, 1.75), kind="structure",
        alt="On the left the Lewis structure of the ethoxide ion with three lone pairs and a minus on oxygen, on a red spot. An arrow leads to a drawing "
            "with a cross: there carbon has two bonds to oxygen, two to hydrogen and one to the group CH3, five bonds in all.")
def ethoxide(c):
    page(c, 0.9 * FULL, 1.75)
    d = put(c, lambda cc, p: molecules.lewis(cc, ETHOXIDE, p, h=[2]), 0.7, 2.6)
    paint(c, d, {3: -1}, signs=False)
    words(c, 2.0, 0.5, "one home for the charge", "mutedtext")
    way(c, 4.4, 2.6, 1.0)
    x, y, r = 8.0, 2.6, 0.92
    words(c, x, y, "C", RICH)
    words(c, x - r - 0.2, y, r"$\mathrm{CH_3}$")
    words(c, x + r, y, "O")
    c.segment((x - 0.2, y), (x - r + 0.2, y), color="ink", width=1.0)
    for e in (0.06, -0.06):
        c.segment((x + 0.2, y + e), (x + r - 0.2, y + e), color="ink", width=1.0)
    for s in (1, -1):
        words(c, x, y + s * r, "H")
        c.segment((x, y + 0.2 * s), (x, y + s * (r - 0.2)), color="ink", width=1.0)
    cross(c, 10.3, 2.6, 0.28)
    words(c, x, 0.5, "five bonds at carbon: ten electrons", "mutedtext")
