"""P1, Chapter 6, fig:orb-summary-three-views. The chapter in one picture: a screen full of dots, the cloud of one kind of atom,
and the four numbers."""

import math

from _p1_06 import dots, page, speckle
from _p1_06d import MINUS, PLUS, RING, slice_dots

from chb.figlib import FULL, boxes, figure

S = 1.45 / 620


@figure("p1-06-summary-three-views", size=(FULL, 2.25), kind="three-views",
        alt="Three pictures. A screen on which thousands of electrons have landed in five stripes. One slice through the orbital 2s: "
            "a small inner spot, a dashed empty ring and an outer cloud. The symbols: 2s with n = 2 and l = 0, a box with an "
            "arrow up and an arrow down, and minus 3.4 electronvolts for hydrogen.")
def summary(c):
    page(c, 13.46, 5.7)
    for x, a, b in ((2.35, "what you see", "6235 electrons landed"), (6.73, "one kind of atom", "a cloud with a node"),
                    (11.26, "what the symbols say", "a name and two places")):
        c.text((x, 5.35), a, pos="center", gap=0)
        c.text((x, 0.35), b, pos="center", gap=0)
    c.polygon([(0.5, 1.2), (4.2, 1.2), (4.2, 4.6), (0.5, 4.6)], fill="#F1F5F9", width=0.8)
    speckle(c, ((2.35 + 1.8 * u / 2.6, 2.9 + 1.6 * y) for u, y in dots(6235)), size=0.55)
    for sign, colour in ((1, PLUS), (-1, MINUS)):
        speckle(c, ((6.73 + S * a, 2.9 + S * b) for a, b, q in slice_dots(2, 0, 0, 1500) if q == sign and math.hypot(a, b) < 700),
                colour=colour, size=0.9)
    c.circle((6.73, 2.9), S * 105.8, color=RING, width=0.9, dash="dashed", layer=3)
    c.label((11.26, 4.3), r"2\mathrm{s}\quad (n = 2,\ \ell = 0)", pos="center", gap=0)
    c.polygon([(10.81, 2.55), (11.71, 2.55), (11.71, 3.45), (10.81, 3.45)], fill="white", width=1.0)
    boxes.spin(c, 11.26, 3.0, "ud", 0.9)
    c.label((11.26, 1.65), r"-3.4\ \mathrm{eV}\ \text{in hydrogen}", pos="center", gap=0)
