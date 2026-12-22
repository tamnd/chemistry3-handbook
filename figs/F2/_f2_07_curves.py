"""The solubility tables of F2, Chapter 7: Seidell 1919 (refs/seidell1919.yaml), typed twice from the images of the pages.

Each curve is a list of pairs: the temperature in degrees Celsius and grams of the solid in 100 g of water.
"""


def per_water(rows, of=100.0):
    """Turns grams in `of` grams of solution into grams in 100 g of water."""
    return [(t, 100 * g / (of - g)) for t, g in rows]


SUGAR_COLOUR, SALT_COLOUR, EPSOM_COLOUR, BENZOIC_COLOUR, SALICYLIC_COLOUR = "#8A5A00", "#3E78A8", "#2F7F5F", "#B3472F", "#6B4E8E"

SUGAR = [(0, 179.2), (5, 184.7), (10, 190.5), (15, 197), (20, 203.9), (25, 211.4), (30, 219.5), (35, 228.4), (40, 238.1), (45, 248.7), (50, 260.4), (60, 287.3), (70, 320.4), (80, 362.1),
         (90, 415.7), (100, 487.2)]
SALT = [(0, 35.63), (10, 35.69), (20, 35.82), (25, 35.92), (30, 36.03), (40, 36.32), (50, 36.67), (60, 37.06), (70, 37.51), (80, 38.00), (90, 38.52), (100, 39.12)]
EPSOM_IN_SOLUTION = [(1.8, 21.1), (10, 23.6), (20, 26.2), (25, 26.8), (30, 29), (40, 31.3), (48, 33), (50, 33.5), (55, 34.3), (60, 35.5), (68, 37), (80, 38.6), (83, 40.2), (99.4, 40.6)]
EPSOM = per_water(EPSOM_IN_SOLUTION)
BENZOIC = [(0, 0.170), (10, 0.210), (20, 0.290), (25, 0.345), (30, 0.410), (40, 0.555), (50, 0.775), (60, 1.155), (80, 2.715), (100, 5.875)]
SALICYLIC = per_water([(0, 1.24), (5, 1.29), (10, 1.35), (15, 1.84), (20, 2), (25, 2.48), (30, 2.98), (35, 3.51), (40, 4.16), (45, 4.89), (50, 6.38), (55, 7.44), (60, 9), (65, 10.94), (70, 13.70),
                       (75, 17.55), (80, 22.08), (85, 27.92), (90, 37.35), (95, 50.48), (100, 75.07)], 1000.0)

for _rows in (SUGAR, SALT, EPSOM, BENZOIC, SALICYLIC):
    assert all(a[0] < b[0] and a[1] < b[1] for a, b in zip(_rows, _rows[1:], strict=False))      # each curve goes up


def at(rows, t):
    """The solubility at a temperature, on the straight line between two rows of the table."""
    for (a, y), (b, z) in zip(rows, rows[1:], strict=False):
        if a <= t <= b:
            return y + (z - y) * (t - a) / (b - a)
    raise ValueError(f"{t} is outside the table")


def when(rows, s):
    """The temperature at which the solubility is s."""
    for (a, y), (b, z) in zip(rows, rows[1:], strict=False):
        if y <= s <= z:
            return a + (b - a) * (s - y) / (z - y)
    raise ValueError(f"{s} is outside the table")
