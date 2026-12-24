"""T1, Chapter 8, Section 1. Look here first: the box, its line, and two labels at each stream."""

from _t1 import ENERGY, MASS, arrow, page, words
from _t1_08 import two
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 1.95
KG, IN, WALL = 100, 8.4, 16.7                             # water from 20 to 60 degrees Celsius: 4.18 kJ for a kilogram and a kelvin
assert abs(KG * 4.18 * 20 / 1000 - IN) < 0.05 and abs(KG * 4.18 * 40 / 1000 - WALL) < 0.05


@figure("t1-08-look-here-first", size=(FULL, H), kind="drawing",
        alt="A box with a dotted line round it. A stream comes in from the left with two labels, 100 kilograms and 8.4 megajoules. It leaves on the right with 100 kilograms and 25.1 megajoules. A red wavy arrow crosses the line from below with 16.7 megajoules and no kilograms.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    x, y = 6.73, 3.05
    s.unit("box", x, y, ["warm", "up"], w=2.2, h=1.3, colour=MASS)
    s.go(None, (3.0, y), "box")
    s.go(None, "box", (10.45, y))
    s.around("box", pad=0.5)
    arrow(c, [(x, 0.75), (x, y - 0.65)], "energy")
    two(c, 2.85, y, f"{KG} kg", f"{IN} MJ", pos="left")
    two(c, 10.6, y, f"{KG} kg", f"{IN + WALL:.1f} MJ", pos="right")
    words(c, x + 0.25, 1.15, f"{WALL} MJ, and no kilograms", pos="right", colour=ENERGY)
    words(c, x, 0.42, "water from 20 °C to 60 °C", colour="mutedtext")
