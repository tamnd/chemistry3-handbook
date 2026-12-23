"""O1, Chapter 2, fig:drw-lab-glasses. The home lab: three small glasses with paper lids, then one glass at an angle."""

import numpy as np
from _o1_02 import STRUT, page
from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.2
LEAN = 55
FATS = (("butter", "#F3DF8B", 0.75), ("olive oil", "#C9B43A", 0.6), ("sunflower oil", "#F2D35E", 0.6))


def turned(points, p, deg):
    """Points turned about p."""
    a = np.radians(deg)
    return [(p[0] + np.cos(a) * (x - p[0]) - np.sin(a) * (y - p[1]), p[1] + np.sin(a) * (x - p[0]) + np.cos(a) * (y - p[1])) for x, y in points]


def _below(shape, level):
    """The part of a shape under a level."""
    out = []
    for (x, y), (u, v) in zip(shape, shape[1:] + shape[:1], strict=True):
        if y <= level:
            out.append((x, y))
        if (y <= level) != (v <= level):
            out.append((x + (u - x) * (level - y) / (v - y), level))
    return out


@figure("o1-02-lab-three-glasses", size=(FULL, H), aspect="auto", kind="apparatus",
        alt="Left, three small glasses with a little butter, olive oil and sunflower oil. Each has a lid and the words LAB, NOT FOOD. Right, one glass "
            "lies against a book on a tray, so that each glass leans at the same angle, and a clock shows 60 seconds.")
def lab_glasses(c):
    page(c, FULL, H)
    for k, (name, colour, high) in enumerate(FATS):
        x = 1.5 + 2.35 * k
        c.polygon([(x - 0.62, 1.35), (x + 0.62, 1.35), (x + 0.65, 1.35 + high), (x - 0.65, 1.35 + high)], fill=colour, color=None)
        c.path([(x - 0.75, 3.6), (x - 0.62, 1.3), (x + 0.62, 1.3), (x + 0.75, 3.6)], color="#64748B", width=1.2)
        c.polygon([(x - 0.95, 3.6), (x + 0.95, 3.6), (x + 0.95, 3.72), (x - 0.95, 3.72)], fill="#F1F5F9", color="#64748B", width=0.7)
        for y, word in ((3.22, "LAB,"), (2.83, "NOT"), (2.44, "FOOD")):
            c.text((x, y), STRUT + word, size="small")
        c.text((x, 0.75), STRUT + name)
    c.text((3.85, 4.6), STRUT + "in the cold")
    c.path([(7.7, 1.62), (7.9, 1.3), (12.95, 1.3), (13.15, 1.62)], color="ink", width=1.4)
    c.text((10.7, 0.75), STRUT + "tray")
    c.polygon([(8.3, 1.3), (9.9, 1.3), (9.9, 2.3), (8.3, 2.3)], fill="#94A3B8", color="#475569", width=0.8)
    c.text((9.1, 1.8), STRUT + "book", color="white")
    # the glass leans by 60 degrees: its foot on the table, its upper part on the edge of the book
    lean = turned([(-1.24, 0), (0, 0), (0.13, 2.3), (-1.37, 2.3)], (0, 0), LEAN)
    low = min(y for _, y in lean)
    lean = [(x + 12.2, y - low + 1.34) for x, y in lean]
    oil = _below(lean, 1.34 + 0.62)
    c.polygon(oil, fill=FATS[2][1], color=None)
    c.path([lean[3], lean[0], lean[1], lean[2]], color="#64748B", width=1.2)
    c.text((10.7, 4.6), STRUT + "on the table: 60 seconds each")
