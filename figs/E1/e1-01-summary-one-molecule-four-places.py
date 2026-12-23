"""E1, Chapter 1, fig:soa-summary. One molecule in the middle, and the four places where the chapter found it."""

from _e1 import ion, page, surfactant, water
from _e1_01 import STRUT, TAIL
from _e1_tails import ball, coat, surface

from chb.figlib import FULL, figure


@figure("e1-01-summary-one-molecule-four-places", size=(FULL, 3.4), kind="map",
        alt="In the middle a molecule with a head and a tail. Arrows lead to four pictures: molecules at the surface of water with their tails in the air; a ball "
            "of tails in water; a drop of fat with a coat of soap; and scum, in which a calcium ion holds two heads.")
def four_places(c):
    page(c, FULL, 3.4)
    w, h = 4.5, 3.1
    places = ((0.1, 5.15), (8.86, 5.15), (0.1, 0.55), (8.86, 0.55))
    for (x, y), one in zip(places, ("at the surface", "in a ball", "round a drop of fat", "in scum with calcium"), strict=True):
        water(c, x, y, x + w, y + (1.75 if one == "at the surface" else h), skin=one == "at the surface")
        c.rounded_rect(x, y, x + w, y + h, 0.02, color="light", width=0.7)
        c.text((x + w / 2, y - 0.28), STRUT + one)
    surface(c, 0.25, 4.45, 6.9, 8, length=0.95, r=0.15, bend=16)
    surfactant(c, (1.2, 5.9), 20, length=0.8, r=0.15, bend=20)
    ball(c, (11.11, 6.7), 12, length=0.95, r=0.16, core=0.12, bend=16)
    coat(c, (2.35, 2.1), 0.95, 14, length=0.55, r=0.15, bend=12)
    for y in (2.75, 1.45):
        ion(c, (11.11, y), r"\mathrm{Ca^{2+}}", 0.33)
        for s in (1, -1):
            surfactant(c, (11.11 + 0.5 * s, y), 90 - 90 * s, length=1.35, r=0.16, bend=8 * s)
    surfactant(c, (6.1, 4.4), 0, length=1.4, r=0.22)
    c.text((6.1, 4.88), STRUT + "head")
    c.text((7.1, 4.88), STRUT + "tail", color=TAIL)
    for a, b in (((5.6, 5.0), (4.75, 5.85)), ((7.86, 5.0), (8.71, 5.85)), ((5.6, 3.8), (4.75, 2.95)), ((7.86, 3.8), (8.71, 2.95))):
        c.arrow(a, b, width=1.2)
