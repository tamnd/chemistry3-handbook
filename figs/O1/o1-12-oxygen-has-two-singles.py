"""O1, Chapter 12, fig:rad-oxygen-singles. Oxygen with its two single electrons, and what a carbon radical does with one of them."""

from _o1_12 import RIGHT, WRONG, page, put, ring, skeletal, state, step, way, words

from chb.figlib import FULL, figure

H = 2.45


@figure("o1-12-oxygen-has-two-singles", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Above, a molecule of oxygen drawn with one bond and one single electron on each atom, and rings round the two single electrons. Below, "
            "two hooks: a methyl radical and one oxygen atom each give one electron. The product has a bond from carbon to oxygen, and one single "
            "electron is left on the outer oxygen atom.")
def oxygen_singles(c):
    page(c, FULL, H)
    m = step("oxygen-and-a-methyl-radical")
    state(c, m, 1, 0.9, 1.95, bond=1.25, letters="all", pairs="all")
    x = way(c, 6.4, 1.95, 0.9)
    d, at = state(c, m, 2, x + 0.7, 1.95, bond=1.25, letters="all", pairs="all")
    words(c, 2.9, 0.5, "each gives one electron")
    words(c, (d.box[0] + d.box[2]) / 2, 0.5, "one bond more, and still a radical", WRONG)
    d = put(c, lambda cc, p: skeletal(cc, "oxygen-two-singles", p, bond=1.25, pairs="all", toward={0: 180, 1: 0}), 2.9, 4.85)
    for a, side in zip(d.at, (-1, 1), strict=True):
        ring(c, (a[0] + side * 0.27, a[1]), r=0.13, colour=RIGHT)
    words(c, d.box[2] + 1.0, 5.1, "two single electrons,", RIGHT, pos="right")
    words(c, d.box[2] + 1.0, 4.6, "one on each atom", RIGHT, pos="right")
    c.segment((0.2, 3.45), (13.2, 3.45), color="light", width=0.8)
