"""P2, Chapter 13, fig:sea-lab-fizz-setup. All things of the home lab with the sparkling water, on one scale."""

from _p2_08 import CABBAGE
from _p2_08_lab import shade
from _p2_13_lab import REFERENCE, cup

from chb.figlib import BACK, FILL, FULL, figure, glass, tint

COLOURS = "real"   # dark mode of the site keeps the colours of the juice

WATER, CLOUD = "#2F6DB5", "#6B7280"
UP, LOW = 17.4, 3.4                                    # the floors of the two rows in cm: the drawing has one scale
CUP = [(0, 0), (2.4, 0), (3.1, 7.6)]                   # a clear cup, about 180 mL
JAR = [(0, 0), (3.3, 0), (3.3, 9)]


def vessel(c, x, y, outline, liquid=0.0, colour=WATER, strong=False):
    """An open glass with the outline [(radius, height), ...] in cm and its liquid in mL, on the floor y."""
    ring = [(x - r, y + z) for r, z in reversed(outline)] + [(x + r, y + z) for r, z in outline]
    c.path(ring, closed=True, color=None, fill="white", layer=FILL)
    if liquid and strong:                              # the true colour of the juice, not a tint
        top = glass.level(outline, liquid)
        (r0, _), (r1, h) = outline[1], outline[2]
        r = r0 + (r1 - r0) * top / h
        c.path([(x - r0, y), (x + r0, y), (x + r, y + top), (x - r, y + top)], closed=True, color=None, fill=colour)
    elif liquid:
        glass.pour(c, outline, (x, y), glass.level(outline, liquid), colour)
    c.path(ring, width=0.9)


def names(c, x, y, *lines):
    for i, words in enumerate(lines):
        c.text((x, y - 1.6 - 1.9 * i), words, pos="center")


def syringe(c, x, y, r, length, name):
    """A syringe with no needle that lies on the table, its tip on the left, with its letter."""
    c.path([(x - 1.3, y - 0.22), (x, y - 0.22), (x, y + 0.22), (x - 1.3, y + 0.22)], closed=True, width=0.7, fill="white")
    c.path([(x, y - r), (x + length, y - r), (x + length, y + r), (x, y + r)], closed=True, width=0.8, fill="white")
    c.path([(x + 0.9, y - 0.8 * r), (x + 0.9, y + 0.8 * r)], width=2.4, color="muted")
    c.path([(x + 0.9, y), (x + length + 2.4, y)], width=1.3, color="muted")
    c.segment((x + length, y - r - 0.3), (x + length, y + r + 0.3), width=1.2)
    c.segment((x + length + 2.4, y - r), (x + length + 2.4, y + r), width=1.6)
    c.text((x - 1.4, y), name, pos="left", gap=2)


@figure("p2-13-lab-fizz-setup", size=(FULL, 2.95), kind="apparatus",
        alt="A drawing of the things for the lab. Upper row: a jar of purple juice, a cup B with 5 g of baking soda in 100 mL of "
            "water, a pile of salt, two syringes, an open glass of sparkling water with a teaspoon, a kitchen scale with a "
            "blue cup on it. Lower row: six blue cups with the numbers 0, 1, 2, 4, 6 and S, and a cup R that is violet.")
def lab_fizz_setup(c):
    for y in (UP, LOW):
        c.segment((0, y), (70, y), color="muted", width=0.8, layer=BACK)
    vessel(c, 5, UP, JAR, 200, CABBAGE["purple"], strong=True)
    names(c, 5, UP, "cabbage juice", "200 mL")
    vessel(c, 16, UP, CUP, 100, CLOUD)
    c.text((16, UP + 2.4), "B", pos="center")
    names(c, 16, UP, "baking soda", "5 g in 100 mL")
    c.path([(23.4, UP), (24.5, UP + 1.1), (25.6, UP + 1.6), (26.8, UP + 1.0), (28.0, UP)], closed=True, width=0.8, fill=tint(CLOUD, 0.9))
    names(c, 25.7, UP, "salt", "3.5 g")
    for i, name in enumerate(("B", "juice")):
        syringe(c, 35.4, UP + 3.6 - 2.4 * i, 0.75, 7.2, name)
    names(c, 38.5, UP, "syringes", "10 mL")
    vessel(c, 51.5, UP, CUP, 120, WATER)
    for dx, dy in ((-1.2, 1.0), (0.5, 1.9), (-0.5, 3.1), (1.5, 3.7), (-1.6, 4.1), (0.2, 4.6), (1.3, 1.2)):
        c.circle((51.5 + dx, UP + dy), 0.24, n=24, color=WATER, width=0.5, fill="white")
    c.segment((52.3, UP + 1.0), (56.0, UP + 10.4), width=1.6, color="muted")
    names(c, 51.5, UP, "sparkling water", "open, with a spoon")
    c.path([(58.4, UP), (69.0, UP), (68.4, UP + 1.6), (59.0, UP + 1.6)], closed=True, width=0.9, fill=tint(CLOUD, 0.7))
    c.path([(58.0, UP + 1.6), (69.4, UP + 1.6), (69.4, UP + 2.1), (58.0, UP + 2.1)], closed=True, width=0.9, fill="white")
    vessel(c, 63.7, UP + 2.1, CUP, 100, shade(cup(2, 0)), strong=True)
    names(c, 63.7, UP, "kitchen scale")
    c.path([(0.6, LOW), (69.4, LOW), (69.4, LOW + 9.2), (0.6, LOW + 9.2)], closed=True, width=0.6, color="muted", fill="white",
           layer=BACK)
    for i, (name, ml) in enumerate((("0", 0), ("1", 1), ("2", 2), ("4", 4), ("6", 6), ("S", 0))):
        x = 5.4 + 9.2 * i
        vessel(c, x, LOW, CUP, 100, shade(cup(ml, 0)), strong=True)
        names(c, x, LOW, name)
    vessel(c, 64.4, LOW, CUP, 115, shade(REFERENCE), strong=True)
    names(c, 64.4, LOW, "R")
