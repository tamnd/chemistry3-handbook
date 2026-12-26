"""O3, Chapter 2: twist in the flat ring."""

from _o3_02_draw import FULL, page, balls, words, figure

COLOURS = "real"
ATOMS = [("C", 0, 0.8666, 0), ("C", 0.7505, -0.4333, 0), ("C", -0.7505, -0.4333, 0), ("H", 0, 1.4525, 0.9108), ("H", 0, 1.4525, -0.9108),
         ("H", 1.2579, -0.7262, 0.9108), ("H", 1.2579, -0.7262, -0.9108), ("H", -1.2579, -0.7262, 0.9108), ("H", -1.2579, -0.7262, -0.9108)]
BONDS = [(0, 1), (1, 2), (2, 0), (0, 3), (0, 4), (1, 5), (1, 6), (2, 7), (2, 8)]
PAIRS = [(3, 5), (5, 7), (7, 3), (4, 6), (6, 8), (8, 4)]


@figure("o3-02-twist-in-the-flat-ring", size=(FULL, 2.3), aspect="auto", kind="molecule-3d",
        alt="Cyclopropane as balls and sticks in three positions. From above, the ring is a triangle and each hydrogen atom "
            "hides its partner. Turned, dashed lines join the six pairs of neighbours. Along one side, one carbon atom hides "
            "another, and two hydrogen atoms hide two more.")
def twist_in_the_flat_ring(c):
    page(c, FULL, 2.3)
    for x, turn, tilt, name in ((2.3, 0, 0, "from above"), (6.75, 35, 20, "turned"), (11.2, 90, 0, "along one side")):
        balls(c, ATOMS, BONDS, turn, tilt, 1.05, (x, 2.9), PAIRS)
        words(c, x, 0.5, name)
