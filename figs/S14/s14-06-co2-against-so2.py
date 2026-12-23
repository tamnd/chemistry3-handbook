"""S14, Chapter 6, fig:shp-co2-against-so2. A straight and a bent molecule with the same pattern."""

from _s14 import page
from _s14_06 import ANGLE, bent, mol, near, shape

from chb.figlib import WIDE, figure


@figure("s14-06-co2-against-so2", size=(WIDE, 1.6), kind="molecule-3d",
        alt="Left, carbon dioxide: C with two O on one line, 180 degrees. Right, sulfur dioxide: S with two O below and an orange drop, its "
            "lone pair, on top, 119.5 degrees.")
def twins(c):
    page(c, WIDE, 1.6)
    near(c, mol("sulfur-dioxide"), (1, 2, 3), ANGLE["SO2"])
    shape(c, 2, 0, turn=0, tilt=0, scale=1.0, at=(2.7, 2.1), centre="C", ends="O", bond=1.5, orders=[2, 2])
    c.arc((2.7, 2.1), 0.62, 180, 360, width=0.8)
    c.label((2.7, 1.45), r"180^\circ", pos="below", gap=1)
    shape(c, 3, 1, places=bent(ANGLE["SO2"], 1), turn=0, tilt=0, scale=1.0, at=(8.1, 2.4), centre="S", ends="O", bond=1.5, orders=[2, 2],
          marks=[(1, 2, r"119.5^\circ", 0.65)])
    c.text((2.7, 0.35), "$\\mathrm{CO_2}$: 2 groups, straight", size="small")
    c.text((8.1, 0.35), "$\\mathrm{SO_2}$: 3 groups, bent", size="small")
    c.segment((5.4, 0.3), (5.4, 3.8), color="light", width=0.8)
