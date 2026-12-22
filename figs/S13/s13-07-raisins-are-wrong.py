"""S13, Chapter 7, fig:roo-raisins-are-wrong. Wrong: little balls sit in a cloud. Right: the cloud is the map of the electron."""

import math

from _s13 import ELECTRON, electron, page
from _s13_07 import cross, field, looks, speckle, spot

from chb.figlib import FULL, figure, tint

DOTS = looks(1400, 31)


@figure("s13-07-raisins-are-wrong", size=(FULL, 2.4), kind="drawing",
        alt="Left, with a red cross: a pale round cloud with five blue balls in it, like raisins in a cake. Right: a cloud that is made of "
            "dots only, with the words: one dot is one look at one electron.")
def raisins(c):
    page(c, FULL, 2.4)
    for x in (0.1, 6.95):
        field(c, x, 1.0, 6.4, 4.95)
    for r, light in ((2.1, 0.9), (1.6, 0.82), (1.0, 0.72)):
        c.circle((3.3, 3.45), r, color=None, fill=tint(ELECTRON, light), layer=1)
    for k, r in enumerate((0.75, 1.3, 1.05, 1.6, 1.45)):
        a = math.radians(20 + 137.5 * k)
        electron(c, 3.3 + r * math.cos(a), 3.45 + r * math.sin(a), 0.19)
    spot(c, 3.3, 3.45, 0.09)
    cross(c, 5.95, 5.4, 0.28)
    s = 9.0
    speckle(c, ((10.15 + s * y, 3.45 + s * z) for _, y, z in DOTS if max(abs(y), abs(z)) < 0.26), size=1.1)
    spot(c, 10.15, 3.45, 0.08)
    c.text((3.3, 0.68), "Wrong: electrons sit in the cloud.", pos="center", size="small")
    c.text((10.15, 0.68), "One dot is one look at one electron.", pos="center", size="small")
    c.text((10.15, 0.22), "The dots together are the cloud.", pos="center", size="small")
