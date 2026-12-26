"""P7, Chapter 13, fig:pwr-air-does-not-count. The masses for two moles of electrons, with and without the oxygen on board."""

import math

from _p7_13 import STRUT, WATER, box, page, tint

from chb.figlib import FULL, figure

H2, O2 = 2.016, 15.999                                 # g for two moles of electrons
assert round((H2 + O2) / H2, 1) == 8.9
SIDE = 0.62                                            # cm for the root of one gram
OXYGEN = "#DC2626"


@figure("p7-13-air-does-not-count", size=(FULL, 2.5), kind="drawing",
        alt="Two pictures. Left, with the words both on board: a small square of 2 grams of hydrogen beside a large square of 16 grams of oxygen, in one frame. Right, with the words air from "
            "outside: only the small square of hydrogen is in the frame, oxygen comes in with an arrow, and 18 grams of water go out with an arrow.")
def air(c):
    page(c, FULL, 2.5)
    h, o = SIDE * math.sqrt(H2), SIDE * math.sqrt(O2)
    y = 1.5
    box(c, 0.6, 1.1, 5.7, 4.9, width=1.4)
    box(c, 1.1, y, 1.1 + h, y + h, colour="accent", fill=tint("accent", 0.5))
    box(c, 2.6, y, 2.6 + o, y + o, colour=OXYGEN, fill=tint(OXYGEN, 0.7))
    c.text((1.1 + h / 2, y + h), STRUT + "2.0 g", pos="above", gap=2)
    c.text((1.1 + h / 2, y + h / 2), r"$\mathrm{H_2}$")
    c.text((2.6 + o / 2, y + o / 2 + 0.25), r"$\mathrm{O_2}$")
    c.text((2.6 + o / 2, y + o / 2 - 0.3), STRUT + "16.0 g")
    c.text((3.15, 5.35), STRUT + r"\textbf{both on board}")
    c.text((3.15, 0.55), STRUT + "3657 Wh/kg")
    x = 7.5
    box(c, x, 1.1, x + 2.3, 4.9, width=1.4)
    box(c, x + 0.7, y, x + 0.7 + h, y + h, colour="accent", fill=tint("accent", 0.5))
    c.text((x + 0.7 + h / 2, y + h), STRUT + "2.0 g", pos="above", gap=2)
    c.text((x + 0.7 + h / 2, y + h / 2), r"$\mathrm{H_2}$")
    c.arrow((x + 4.0, 4.2), (x + 1.9, 4.2), width=1.6, color=OXYGEN)
    c.text((x + 4.0, 4.2), STRUT + "oxygen", pos="right", gap=3)
    c.arrow((x + 1.9, 2.4), (x + 4.0, 2.4), width=1.6, color=WATER)
    c.text((x + 4.0, 2.4), STRUT + "water", pos="right", gap=3)
    c.text((x + 1.15, 5.35), STRUT + r"\textbf{air from outside}")
    c.text((x + 1.15, 0.55), STRUT + "32,678 Wh/kg")
