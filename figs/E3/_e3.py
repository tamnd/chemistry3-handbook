"""Shared by the figures of E3: the page in centimetres, the colours and the signs of the things on a plate, and the food stability line.

Each thing has one colour and one sign in the whole volume: water a drop in blue, sugar and starch a hexagon in ochre, fat a zigzag in
yellow, protein a coil in red, air a white bubble with a grey line. The sign repeats the colour, so that a figure reads in grey too.
"""

import math

from chb.figlib import tint

WATER, SUGAR, FAT, PROTEIN, AIR = "#0369A1", "#B45309", "#A16207", "#BE123C", "#6B7280"
FAT_LIGHT = "#FDE68A"                    # the fill of fat: the yellow that is seen beside ochre
FOOD = {"water": WATER, "sugar": SUGAR, "fat": FAT, "protein": PROTEIN, "air": AIR}
FILL = {"water": tint(WATER, 0.8), "sugar": tint(SUGAR, 0.75), "fat": FAT_LIGHT, "protein": tint(PROTEIN, 0.8), "air": "white"}
INK, GREY = "#1F2328", "#6B7280"
MEASURED, COMPUTED, INVENTED = "#1F2328", "#0F6868", "#6B7280"          # filled dots, a line, open rings
STRUT = r"\strut "                       # keeps the words of a row on one line


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, text, pos="center", color=INK, **more):
    """Words with their middle, their left end (pos="right") or their right end (pos="left") at (x, y)."""
    c.text((x, y), STRUT + text, pos=pos, color=color, gap=0, **more)


def drop(c, x, y, r=0.2, color=WATER, fill=None, width=1.1):
    """A drop of water with its round middle at (x, y) and the radius r. The tip is above."""
    points = [(x + r * math.cos(t), y + r * math.sin(t)) for t in (math.radians(a) for a in range(150, 391, 10))]
    c.polygon([*points, (x, y + 2 * r)], color=color, fill=fill or FILL["water"], width=width)


def hexagon(c, x, y, r=0.2, color=SUGAR, fill=None, width=1.1):
    """A ring of a sugar, seen from above."""
    c.polygon([(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)], color=color, fill=fill or FILL["sugar"], width=width)


def zigzag(c, x, y, length=0.8, step=0.13, color=FAT, width=1.6):
    """The chain of a fatty acid, with its middle at (x, y)."""
    n = max(2, round(length / step))
    c.path([(x - length / 2 + length * k / n, y + (0.07 if k % 2 else -0.07)) for k in range(n + 1)], color=color, width=width)


def coil(c, x, y, length=0.8, turns=4, r=0.13, color=PROTEIN, width=1.6):
    """A chain of a protein, drawn as a coil with its middle at (x, y)."""
    c.path([(x - length / 2 + length * t / 80 + 0.07 * math.sin(2 * math.pi * turns * t / 80), y + r * math.cos(2 * math.pi * turns * t / 80)) for t in range(81)], color=color, width=width)


def bubble(c, x, y, r=0.2, color=AIR, width=1.1):
    """A bubble of air."""
    c.circle((x, y), r, color=color, fill="white", width=width)


def sign(c, what, x, y, size=1.0):
    """The sign of water, sugar, fat, protein or air with its middle at (x, y)."""
    if what == "water":
        drop(c, x, y - 0.06 * size, 0.17 * size)
    elif what == "sugar":
        hexagon(c, x, y, 0.21 * size)
    elif what == "fat":
        zigzag(c, x, y, 0.62 * size, width=2.0)
    elif what == "protein":
        coil(c, x, y, 0.56 * size, 3, 0.12 * size)
    elif what == "air":
        bubble(c, x, y, 0.18 * size)
    else:
        raise ValueError(f"no thing on the plate has the name {what}")


__all__ = ["AIR", "COMPUTED", "FAT", "FAT_LIGHT", "FILL", "FOOD", "GREY", "INK", "INVENTED", "MEASURED", "PROTEIN", "STRUT", "SUGAR", "WATER",
           "bubble", "coil", "drop", "hexagon", "page", "sign", "tint", "words", "zigzag"]
