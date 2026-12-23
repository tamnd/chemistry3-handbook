"""S14, Chapter 6, fig:shp-water-with-two-pairs. Water on paper, with its four groups, and with its atoms only."""

from _s14 import page
from _s14_06 import ANGLE, bent, flat, mol, near, shape

from chb.figlib import FULL, figure


@figure("s14-06-water-with-two-pairs", size=(FULL, 1.75), kind="molecule-3d",
        alt="Left, the Lewis structure of water with two single bonds and two lone pairs at O. Middle, the four groups in space: two orange "
            "drops above, one toward the reader and one away, and two H below. Right, the same atoms without the drops: a bent molecule with "
            "104.5 degrees.")
def water(c):
    page(c, FULL, 1.75)
    near(c, mol("water"), (2, 1, 3), ANGLE["H2O"])
    flat(c, (1.9, 2.35), [("O", 0, 0), ("H", -1, 0), ("H", 1, 0)], [(0, 1, 1), (0, 2, 1)], [(0, 90), (0, -90)], bond=1.1)
    way = bent(ANGLE["H2O"])
    shape(c, 4, 2, places=way, turn=32, tilt=8, scale=1.05, at=(6.75, 2.45), centre="O", ends="H", bond=1.3)
    shape(c, 4, 2, places=way, turn=0, tilt=0, scale=1.05, at=(11.4, 2.7), centre="O", ends="H", bond=1.3, hide=True, marks=[(1, 2, r"104.5^\circ", 0.7)])
    for x, t in ((1.9, "count: 4 groups"), (6.75, "4 groups in space"), (11.4, "the atoms: bent")):
        c.text((x, 0.35), t, size="small")
    for x in (4.2, 9.0):
        c.arrow((x - 0.35, 2.3), (x + 0.35, 2.3), width=1.4)
