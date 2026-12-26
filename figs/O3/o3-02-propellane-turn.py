"""O3, Chapter 2: propellane turn."""

from _o3_02_draw import FULL, page, balls, math, words, figure

COLOURS = "real"
HALF, OFF, LONG, WIDE = 0.80, 1.27, 1.083, math.radians(57.25)      # angstroms; the hydrogen atoms as in cyclopropane
ATOMS, BONDS = [("C", -HALF, 0, 0), ("C", HALF, 0, 0)], []
for k in range(3):
    a, n = 2 * math.pi * k / 3, len(ATOMS)
    r, q = OFF + LONG * math.cos(WIDE), LONG * math.sin(WIDE)
    ATOMS += [("C", 0, OFF * math.cos(a), OFF * math.sin(a))]
    ATOMS += [("H", 0, r * math.cos(a) - s * q * math.sin(a), r * math.sin(a) + s * q * math.cos(a)) for s in (-1, 1)]
    BONDS += [(0, n), (1, n), (n, n + 1), (n, n + 2)]


@figure("o3-02-propellane-turn", size=(FULL, 2.45), aspect="auto", kind="molecule-3d",
        alt="[1.1.1]Propellane as balls and sticks in three positions. The two inside carbon atoms have a ring round them and "
            "a dashed line between them. From the side, turned, and along the axis, where one inside atom hides the other and "
            "the three bridges stand like the blades of a propeller.")
def propellane_turn(c):
    page(c, FULL, 2.45)
    for x, turn, tilt, name in ((2.3, 0, 12, "from the side"), (6.75, 60, 12, "turned"), (11.2, 90, 0, "along the axis")):
        balls(c, ATOMS, BONDS, turn, tilt, 0.95, (x, 3.4), [(0, 1)], (0, 1))
        words(c, x, 0.5, name)
