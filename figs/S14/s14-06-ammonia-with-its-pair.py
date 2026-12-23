"""S14, Chapter 6, fig:shp-ammonia-with-its-pair. Ammonia on paper, with its four groups, and with its atoms only."""

from _s14 import page
from _s14_06 import ANGLE, flat, mol, near, pyramid, shape

from chb.figlib import FULL, figure


@figure("s14-06-ammonia-with-its-pair", size=(FULL, 1.8), kind="molecule-3d",
        alt="Left, the Lewis structure of ammonia with three single bonds and a lone pair at N. Middle, the four groups in space: an orange "
            "drop with two dots on top and three H below. Right, the same atoms without the drop: N on top of three H, a low pyramid with "
            "106.7 degrees between two bonds.")
def ammonia(c):
    page(c, FULL, 1.8)
    near(c, mol("ammonia"), (2, 1, 3), ANGLE["NH3"])
    flat(c, (1.9, 2.55), [("N", 0, 0), ("H", -1, 0), ("H", 1, 0), ("H", 0, -1)], [(0, k, 1) for k in (1, 2, 3)], [(0, 90)], bond=1.1)
    way = pyramid(ANGLE["NH3"], start=20)
    shape(c, 4, 1, places=way, turn=0, tilt=14, scale=1.05, at=(6.75, 2.35), centre="N", ends="H", bond=1.3)
    shape(c, 4, 1, places=way, turn=0, tilt=14, scale=1.05, at=(11.4, 2.35), centre="N", ends="H", bond=1.3, hide=True,
          marks=[(1, 3, "", 0.75)])
    c.label((10.98, 1.42), r"106.7^\circ", pos="center", size="small")
    for x, t in ((1.9, "count: 4 groups"), (6.75, "4 groups in space"), (11.4, "the atoms: a low pyramid")):
        c.text((x, 0.35), t, size="small")
    for x in (4.2, 9.0):
        c.arrow((x - 0.35, 2.3), (x + 0.35, 2.3), width=1.4)
