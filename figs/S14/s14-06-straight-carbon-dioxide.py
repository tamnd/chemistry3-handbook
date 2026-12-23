"""S14, Chapter 6, fig:shp-straight-carbon-dioxide. Carbon dioxide on paper, with a band for each group, and as a model."""

from _s14 import page
from _s14_06 import band, flat, mol, near, shape

from chb.figlib import WIDE, figure


@figure("s14-06-straight-carbon-dioxide", size=(WIDE, 1.2), kind="molecule-3d",
        alt="Left, the Lewis structure of carbon dioxide: two double bonds at C, each in a pale band, and two lone pairs at each O. Right, the "
            "model: O, C and O on one line, with two sticks for each double bond, and 180 degrees.")
def co2(c):
    page(c, WIDE, 1.2)
    near(c, mol("carbon-dioxide"), (1, 2, 3), 180)
    x, y, b = 2.5, 1.75, 1.2
    band(c, (x + 0.22, y), (x + b - 0.18, y), r=0.24)
    band(c, (x - 0.22, y), (x - b + 0.18, y), r=0.24)
    flat(c, (x, y), [("C", 0, 0), ("O", -1, 0), ("O", 1, 0)], [(0, 1, 2), (0, 2, 2)], [(1, 120), (1, 240), (2, 60), (2, -60)], bond=b)
    shape(c, 2, 0, turn=0, tilt=0, scale=1.0, at=(8.1, 1.6), centre="C", ends="O", bond=1.5, orders=[2, 2])
    c.arc((8.1, 1.6), 0.62, 0, 180, width=0.8)
    c.label((8.1, 2.25), r"180^\circ", pos="above", gap=1)
    c.text((x, 0.35), "two groups at C", size="small")
    c.text((8.1, 0.35), "straight", size="small")
