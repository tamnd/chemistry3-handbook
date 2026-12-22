"""S13, Chapter 7, fig:roo-the-famous-sign. The sign that everybody knows, and 3000 looks at hydrogen beside it. The text of the
chapter corrects the sign."""

from _s13 import page
from _s13_07 import field, looks, ruler, sign, speckle

from chb.figlib import FULL, figure

DOTS = looks(3000, 2148)


@figure("s13-07-the-famous-sign", size=(FULL, 2.55), kind="drawing",
        alt="Two pictures. On the left a sign in grey: a ball in the middle, three long rings that cross, and a small ball on each "
            "ring. On the right a round cloud of small blue dots, thick in the middle and thin outside, with no edge.")
def famous(c):
    page(c, FULL, 2.55)
    field(c, 0.1, 0.35, 6.3, 6.0)
    sign(c, 3.25, 3.35, a=2.75, nucleus=0.42, ball=0.21)
    field(c, 7.05, 0.35, 6.3, 6.0)
    s = 10.5
    speckle(c, ((10.2 + s * y, 3.35 + s * z) for _, y, z in DOTS if max(abs(y), abs(z)) < 0.27), size=1.0)
    ruler(c, 12.4, 0.95, s, 0.1)
