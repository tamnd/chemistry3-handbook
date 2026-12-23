"""P3, Chapter 1, fig:zer-check-ice. Two equal ice cubes, one on a board of metal and one on a board of wood."""

from _p3 import STRUT, page, tint
from _p3_01 import ICE, STEEL, WOOD, slab

from chb.figlib import WIDE, figure

W, H = WIDE, 1.55


@figure("p3-01-check-ice-on-two-boards", size=(W, H), kind="drawing",
        alt="Two equal cubes of ice in one room of 20 degrees Celsius. One lies on a metal board, the other on a wooden board of the same size.")
def ice(c):
    page(c, W, H)
    for x, colour, name in ((2.7, STEEL, "metal board"), (8.1, WOOD, "wooden board")):
        slab(c, x - 2.0, 0.95, 4.0, 0.55, colour, grain=colour == WOOD)
        c.polygon([(x - 0.6, 1.53), (x + 0.6, 1.53), (x + 0.6, 2.73), (x - 0.6, 2.73)], fill=tint(ICE, 0.6), color=ICE, width=1.0)
        c.path([(x - 0.35, 2.4), (x - 0.35, 1.95)], color="white", width=1.6)
        c.text((x, 0.45), STRUT + name)
        c.text((x + 0.75, 2.2), STRUT + "ice", pos="right", gap=0, color="mutedtext")
    c.text((5.4, 3.5), STRUT + "the room has 20 °C, and both boards have been in it since yesterday", color="mutedtext")
