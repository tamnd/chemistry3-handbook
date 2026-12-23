"""E1, Chapter 1, fig:soa-scum-three-views. The ring in a bath, layers of soap with calcium between the heads, and the equation."""

from _e1 import METAL, ion, surfactant, water
from _e1_01 import SCUM, STRUT, WATER, tint

from chb.figlib import FILL, FULL, figure
from chb.figlib import chem as ch


@figure("e1-01-scum-in-three-views", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of the ring in a bath. What you see: an empty bath with a grey ring at the height where the water stood. What the particles do: "
            "tails in layers, and between the rows of heads a row of calcium ions, one for two heads. What the symbols say: one calcium ion and two soap "
            "ions give one solid.")
def scum_in_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    see.path([(0.9, 6.6), (9.1, 6.6), (8.6, 3.2), (7.6, 2.2), (2.4, 2.2), (1.4, 3.2)], closed=True, color="ink", width=1.3, fill="white", layer=FILL)
    see.path([(1.13, 5.35), (8.87, 5.35), (8.76, 4.75), (1.24, 4.75)], closed=True, color=None, fill=SCUM)
    see.path([(1.36, 3.4), (8.64, 3.4), (8.6, 3.2), (7.6, 2.2), (2.4, 2.2), (1.4, 3.2)], closed=True, color=None, fill=tint(WATER, 0.7), layer=FILL)
    for x in (2.7, 7.3):
        see.segment((x, 2.2), (x, 1.6), color="ink", width=2.0)
    see.text((5, 7.6), STRUT + "a grey ring")
    see.arrow((5, 7.15), (5, 5.5), color="muted", width=0.8)
    water(do, 0, 0, 10, 9, skin=False)
    for j in range(6):
        x = 1.25 + 1.5 * j
        for y, way in ((3.4, 270), (5.6, 90)):
            surfactant(do, (x, y), way, length=2.6, r=0.42, corners=13, swing=0.13, bend=4 * (-1) ** j)
        ion(do, (x, 4.5), r"\mathrm{Ca^{2+}}", 0.7)                 # one calcium ion for the head above it and the head below it
    for y, t, colour in ((7.3, r"\mathrm{Ca^{2+}}", METAL), (6.2, "+", "ink"), (5.1, r"\mathrm{2\,C_{17}H_{35}COO^-}", "#1D4ED8"), (2.3, r"\mathrm{Ca(C_{17}H_{35}COO)_2}", "ink")):
        symbols.label((5, y), t, pos="center", color=colour)
    symbols.arrow((5, 4.4), (5, 3.1), width=1.1)
    symbols.text((5, 1.3), STRUT + "a solid", color="mutedtext")
