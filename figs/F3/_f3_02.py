"""Shared by the figures of F3, Chapter 2: the colours and the numbers of the flight of 1983.

LITRES, FACTOR, NEED and ASKED are from the report of the inquiry (Lockwood 1985, pages 41 and 42). KG_PER_LB is exact
(NIST SP 811, Appendix B.8). Each number that the text gives for the flight is checked here with an `assert`.
"""

from math import cos, pi, sin

from chb.figlib import tint

GOOD = "#4C7391"         # the quantity that is wanted, grey-blue
POINT = "#B3471B"        # the point that a figure is about, red-brown
COUNT = "#5B3E8C"        # a count or a third quantity, violet
LATER = "#8A5A00"        # the fuel and the second case, brown

KG_PER_LB = 0.45359237
LITRES, FACTOR, NEED, ASKED = 3924 + 3758, 1.77, 22300, 5000
POUNDS = LITRES * FACTOR
BELIEVED = (LITRES + ASKED) * FACTOR                      # pounds, taken for kilograms
KG_PER_L = FACTOR * KG_PER_LB
ON_BOARD = LITRES * KG_PER_L
MISSING_L = (NEED - ON_BOARD) / KG_PER_L
REAL = (LITRES + ASKED) * KG_PER_L
assert (LITRES, f"{POUNDS:.0f}", f"{NEED - POUNDS:.0f}", f"{(NEED - POUNDS) / FACTOR:.0f}") == (7682, "13597", "8703", "4917")
assert (f"{KG_PER_L:.4f}", f"{ON_BOARD:.0f}", f"{NEED - ON_BOARD:.0f}", f"{16132 / 0.8029:.0f}") == ("0.8029", "6168", "16132", "20092")
assert (LITRES + ASKED, f"{REAL:.0f}", f"{REAL / NEED:.2f}", f"{BELIEVED:.0f}") == (12682, "10182", "0.46", "22447")
assert f"{13597 / KG_PER_LB:.0f}" == "29976"

SUGAR, WATER = 342.30, 18.015                             # g/mol, C12H22O11 and H2O

# CODATA, in 1e-10 of 12 g: (year, distance of a mole of carbon-12 from 12 g, uncertainty). 2014 is before the change.
CARBON = ((2014, 0.0, 0.0), (2018, (11.9999999958 / 12 - 1) * 1e10, 0.0000000036 / 12 * 1e10),
          (2022, (12.0000000126 / 12 - 1) * 1e10, 0.0000000037 / 12 * 1e10))
assert [f"{d:.1f} {u:.1f}" for _, d, u in CARBON] == ["0.0 0.0", "-3.5 3.0", "10.5 3.1"]


def lock(c, x, y, colour, s=1.0):
    """A small closed lock: this side is exact. (x, y) is the middle of its body."""
    c.curve([(x + 0.13 * s * cos(k * pi / 10), y + 0.14 * s + 0.2 * s * sin(k * pi / 10)) for k in range(11)], color=colour, width=1.1)
    c.polygon([(x - 0.21 * s, y - 0.18 * s), (x + 0.21 * s, y - 0.18 * s), (x + 0.21 * s, y + 0.16 * s), (x - 0.21 * s, y + 0.16 * s)],
              color=colour, width=0.8, fill=colour)


def oval(x, y, a, b, start=0, stop=40):
    """Points of an ellipse with half axes a and b, from start to stop in fortieths of a turn."""
    return [(x + a * cos(k * pi / 20), y + b * sin(k * pi / 20)) for k in range(start, stop + 1)]


__all__ = ["SUGAR", "WATER", "CARBON", "lock", "oval", "ASKED", "BELIEVED", "COUNT", "FACTOR", "GOOD", "KG_PER_L", "KG_PER_LB", "LATER", "LITRES", "MISSING_L", "NEED",
           "ON_BOARD", "POINT", "POUNDS", "REAL", "tint"]
