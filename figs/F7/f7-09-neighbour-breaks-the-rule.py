"""F7, Chapter 9, fig:see-neighbour. A molecule with a centre by itself, and at a place without a centre."""

from _f7 import INVERSION, page
from _f7_08 import square, tint
from _f7_09 import INFRARED, pair, pull

from chb.figlib import FULL, figure


@figure("f7-09-neighbour-breaks-the-rule", size=(FULL, 2.7), kind="drawing",
        alt="Left: a straight molecule with a centre, by itself. In the stretch with both bonds longer the two ends are equal, and there is no dipole arrow. Right: the same molecule between neighbours. A neighbour presses on its right end and there is none at the left. The two ends are not equal any more, and a small dipole arrow appears.")
def places(c):
    page(c, FULL, 2.7)
    c.text((3.3, 6.35), "by itself")
    c.text((10.1, 6.35), "between neighbours")
    c.segment((6.73, 0.4), (6.73, 6.5), color="light", width=1.0)
    pair(c, (3.3, 3.9), "OCO", long=1.15, r=0.3)
    pull(c, (3.3, 2.6), (1, 0), 0)
    square(c, (7.3, 2.95), (12.95, 5.75), color=None, fill=tint("#CBD5E1", 0.75))
    pair(c, (9.6, 3.9), "OCO", long=1.1, r=0.3)
    pair(c, (12.35, 4.15), "OCO", 60, 0.75, 0.24)
    pair(c, (8.5, 5.2), "OCO", 0, 0.75, 0.24)
    c.arrow((11.95, 3.75), (11.15, 3.88), color="ink", width=1.8)
    pull(c, (9.6, 2.3), (1, 0), 0.6, color=INFRARED)
    c.text((3.3, 1.55), "The ends are equal.", size="small")
    c.text((10.1, 1.55), "The ends are not equal.", size="small")
    c.text((3.3, 0.85), "forbidden: zero")
    c.text((10.1, 0.85), "a weak band can come out", color=INFRARED)
