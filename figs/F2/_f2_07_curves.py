"""The solubility tables of F2, Chapter 7: Seidell 1919, from data/F2/solubility-curves.

Each curve is a list of pairs: the temperature in degrees Celsius and grams of the solid in 100 g of water.
"""

import csv
import os

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F2", "solubility-curves", "extract")


def per_water(rows, of=100.0):
    """Turns grams in `of` grams of solution into grams in 100 g of water."""
    return [(t, 100 * g / (of - g)) for t, g in rows]


SUGAR_COLOUR, SALT_COLOUR, EPSOM_COLOUR, BENZOIC_COLOUR, SALICYLIC_COLOUR = "#8A5A00", "#3E78A8", "#2F7F5F", "#B3472F", "#6B4E8E"


def column(name, key):
    """One column of a table of the data folder, as pairs of temperature and grams."""
    with open(os.path.join(DATA, name + ".csv"), newline="", encoding="utf-8") as f:
        return [(float(r["temperature_c"]), float(r[key])) for r in csv.DictReader(f)]


SUGAR = column("sucrose", "g_per_100g_water")
SALT = column("sodium-chloride", "andrae_g_per_100g_water")
EPSOM = per_water(column("magnesium-sulfate", "g_per_100g_solution"))
BENZOIC = column("benzoic-acid", "g_per_100g_water")
SALICYLIC = per_water(column("salicylic-acid", "g_per_1000g_solution"), 1000.0)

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
