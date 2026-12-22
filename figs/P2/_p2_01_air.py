"""The air on Mauna Loa for the figures of the data lab of P2, Chapter 1: the table, the change of unit and the line."""

import os

import numpy as np

from chb.figlib import physics as ph

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FOLDER = os.path.join(ROOT, "data", "P2", "scripps-o2-mlo", "extract")
X_O2 = 0.2095                                          # mol of O2 in a mole of air (Scripps O2 Program)
PETROL = 12.5 / 8                                      # C8H18 + 12.5 O2 -> 8 CO2 + 9 H2O

YEARS = ph.read_table(os.path.join(FOLDER, "yearly.csv"))
MONTHS = ph.read_table(os.path.join(FOLDER, "monthly.csv"))


def since(table, column, factor=1.0):
    """A column as ppm of the air, counted from the mean of the year 2000."""
    zero = float(YEARS[column][YEARS["year"] == 2000][0])
    return factor * (table[column] - zero)


YEAR = YEARS["year"]
O2, CO2 = since(YEARS, "o2_per_meg", X_O2), since(YEARS, "co2_ppm")
EVEN = (YEAR >= 2000) & (YEAR <= 2024) & (YEAR % 2 == 0)                                       # the 13 rows of the table of the lab


def line(x, y):
    """Slope, its standard error, and the residuals of the line of least squares."""
    b, a = np.polyfit(x, y, 1)
    d = y - a - b * x
    return float(b), float(np.sqrt((d @ d) / (len(x) - 2) / ((x - x.mean()) ** 2).sum())), d


# The numbers that the page of the data lab gives.
SLOPE, ERROR, OFF = line(CO2[EVEN], O2[EVEN])
assert EVEN.sum() == 13 and (round(SLOPE, 2), round(ERROR, 2)) == (-2.18, 0.01)
LAST = YEAR == 2024
assert (round(float(CO2[LAST][0]), 1), round(float(O2[LAST][0]))) == (54.7, -118)
assert YEAR[EVEN][np.argmin(OFF)] == 2018 and round(float(OFF.min()), 1) == -1.7
