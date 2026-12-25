"""F7, Chapter 9, fig:see-how-many. Methane and chloroform with the rows of their vibrations, for the check."""

import math

from _f7 import group, page
from _f7_08 import rows
from _f7_09 import METHANE, ball_and_stick, counted, formula

from chb.figlib import FULL, figure

CHLOROFORM = [(0, 0, 0), (0, 0, 1.09)] + [(1.76 * math.sin(math.radians(107.7)) * math.cos(math.radians(a)), 1.76 * math.sin(math.radians(107.7)) * math.sin(math.radians(a)),
                                          1.76 * math.cos(math.radians(107.7))) for a in (0, 120, 240)]


@figure("f7-09-check-how-many-bands", size=(FULL, 2.3), kind="drawing",
        alt="Left: methane, a carbon atom with four hydrogen atoms at the corners of a tetrahedron, group T d, vibrations A1 plus E plus two T2. Right: chloroform, a carbon atom with one hydrogen atom above and three chlorine atoms below, group C 3v, vibrations three A1 plus three E.")
def ask(c):
    page(c, FULL, 2.3)
    for x, name, g, symbols, places, scale, turn in ((3.2, "CH4", "Td", "CHHHH", METHANE, 1.2, 20), (10.0, "CHCl3", "C3v", ["C", "H", "Cl", "Cl", "Cl"], CHLOROFORM, 0.95, 32)):
        ball_and_stick(c, (turn, 18, scale, (x - 1.2, 3.1)), symbols, places, [(0, k) for k in range(1, 5)], size=1.2)
        c.label((x + 1.5, 4.0), formula(name), pos="center")
        c.label((x + 1.5, 3.1), group(g), pos="center")
        vib = counted(g, places)["rows"][3]
        c.label((x, 0.75), rows(vib), pos="center")
        assert vib == ({"A1": 1, "E": 1, "T2": 2} if g == "Td" else {"A1": 3, "E": 3})
