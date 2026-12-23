"""P3, Chapter 1, fig:zer-lab-ice. The places of the things in the home lab with two cubes of ice."""

from _p3 import STRUT, page, tint
from _p3_01 import ICE, STEEL, WOOD, display, slab

from chb.figlib import FULL, figure

W, H = FULL, 2.7


def cube(c, x, y, s=0.62):
    c.polygon([(x - s / 2, y), (x + s / 2, y), (x + s / 2, y + s), (x - s / 2, y + s)], fill=tint(ICE, 0.75), color=ICE, width=1.3)
    c.polygon([(x - s / 2, y + s), (x + s / 2, y + s), (x + s / 2 + 0.18, y + s + 0.16), (x - s / 2 + 0.18, y + s + 0.16)], fill="white", color=ICE, width=1.0)
    c.polygon([(x + s / 2, y), (x + s / 2 + 0.18, y + 0.16), (x + s / 2 + 0.18, y + s + 0.16), (x + s / 2, y + s)], fill=tint(ICE, 0.6), color=ICE, width=1.0)


@figure("p3-01-lab-ice-on-two-things", size=(W, H), kind="apparatus",
        alt="A tray on a table. On it stand a steel pot upside down and a wooden board. In the middle of the bottom of the pot lies a cube of ice, and another lies in the middle of the board. Both "
            "cubes weigh 20 grams. A thermometer has shown 20.0 degrees Celsius on both things before the ice came.")
def lab(c):
    page(c, W, H)
    c.path([(0.3, 1.45), (0.55, 0.95), (12.9, 0.95), (13.15, 1.45)], color="ink", width=1.6)
    c.text((6.73, 0.5), STRUT + "tray that catches the water")
    # the pot, upside down
    x0, x1, y0, y1 = 1.2, 5.2, 1.0, 3.3
    c.path([(x0, y0), (x0, y1 - 0.2), (x0 + 0.2, y1), (x1 - 0.2, y1), (x1, y1 - 0.2), (x1, y0)], color=STEEL, width=2.2, fill=tint(STEEL, 0.65))
    for s, x in ((-1, x0), (1, x1)):
        c.path([(x, y0 + 0.85), (x + s * 0.5, y0 + 0.85), (x + s * 0.5, y0 + 0.5), (x, y0 + 0.5)], color=STEEL, width=1.6)
    c.text(((x0 + x1) / 2, 2.1), STRUT + "steel pot,")
    c.text(((x0 + x1) / 2, 1.65), STRUT + "upside down")
    slab(c, 7.4, 1.0, 5.0, 0.75, WOOD, k=0.55, grain=False)
    c.text((9.9, 1.37), STRUT + "wooden board")
    for x, y in ((3.2, y1 + 0.03), (9.9, 1.78)):
        cube(c, x, y)
        c.text((x + 0.65, y + 0.45), STRUT + "20 g of ice", pos="right", gap=0)
    display(c, 1.35, 5.4, "20.0 °C")
    c.text((2.35, 5.4), STRUT + "before the ice", pos="right", gap=0, color="mutedtext")
    c.arrow((1.35, 5.02), (1.6, 3.5), color="muted", width=0.8)
    display(c, 8.05, 4.0, "20.0 °C")
    c.text((9.05, 4.0), STRUT + "before the ice", pos="right", gap=0, color="mutedtext")
    c.arrow((8.05, 3.62), (8.15, 1.9), color="muted", width=0.8)
