"""P7, Chapter 7, fig:btv-small-voltage-is-a-resistor. The electrode as an instrument sees it."""

from _p7 import METAL, STRUT, WATER, page, tint
from _p7_07 import BACK

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p7-07-small-voltage-is-a-resistor", size=(FULL, 2.4), kind="drawing",
        alt="A circuit. From the metal on the left two ways go to the liquid: a resistor for the electrons that cross, and a capacitor for the layer that "
            "fills. Where the two ways meet, one more resistor follows: the liquid.")
def small(c):
    page(c, FULL, 2.4)
    c.path([(0.2, 0.4), (1.6, 0.4), (1.6, 5.7), (0.2, 5.7)], closed=True, color=None, fill=tint(METAL, 0.6), layer=BACK)
    c.path([(1.6, 0.4), (13.2, 0.4), (13.2, 5.7), (1.6, 5.7)], closed=True, color=None, fill=tint(WATER, 0.9), layer=BACK)
    c.text((0.9, 5.3), STRUT + "metal", pos="center")
    c.text((12.9, 5.3), STRUT + "liquid", pos="left", gap=0)
    y, up, low = 2.9, 4.1, 1.7
    ph.wire(c, [(0.4, y), (1.3, y)])
    ph.wire(c, [(3.2, up), (1.3, up), (1.3, low), (3.2, low)])
    ph.resistor(c, (3.2, up), (5.4, up), iec=True, size=1.0)
    ph.capacitor(c, (3.2, low), (5.4, low), size=0.2, plate=0.42)
    ph.wire(c, [(5.4, up), (7.6, up), (7.6, low), (5.4, low)])
    ph.junction(c, (1.3, y))
    ph.junction(c, (7.6, y))
    ph.wire(c, [(7.6, y), (8.9, y)])
    ph.resistor(c, (8.9, y), (11.1, y), iec=True, size=1.0)
    ph.wire(c, [(11.1, y), (12.9, y)])
    c.text((4.3, up + 0.35), STRUT + r"$R_\mathrm{ct}$: electrons cross", pos="above", gap=0)
    c.text((4.3, low - 0.5), STRUT + "the layer fills", pos="below", gap=0)
    c.text((10.0, y - 0.35), STRUT + "the way through the liquid", pos="below", gap=0)
