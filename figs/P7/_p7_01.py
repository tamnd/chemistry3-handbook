"""Shared by the figures of P7, Chapter 1: the tables of the chapter, the names of the axes, a box with two strips."""

import csv
import math
import os

from _p7 import COPPER, STRUT, ZINC, liquid, plate, vessel

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def rows(folder, table):
    """The rows of data/P7/<folder>/extract/<table>.csv as dicts of strings."""
    with open(os.path.join(ROOT, "data", "P7", folder, "extract", table + ".csv"), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


def acid():
    """Table 11 of Hamer and DeWane: (mol/L, 1e-4 S m^2/mol) for hydrochloric acid at 25 degrees Celsius."""
    return [(float(r["c_mol_L"]), float(r["Lambda_25C"])) for r in rows("hamer-dewane-1970", "table-11")]


def line_of_three():
    """The straight line of Lambda against the root of c through the three thinnest acids: (height at zero, slope)."""
    pts = [(math.sqrt(c), v) for c, v in acid()[:3]]
    s, v = sum(p[0] for p in pts) / 3, sum(p[1] for p in pts) / 3
    b = sum((p[0] - s) * (p[1] - v) for p in pts) / sum((p[0] - s) ** 2 for p in pts)
    a = v - b * s
    assert round(a, 1) == 426.0 and round(-b, 1) == 152.7
    return a, b


def water_viscosity(celsius):
    """The viscosity of water in Pa s, the short formula of IAPWS 2011 for 1 bar."""
    x = (273.15 + celsius) / 300
    return 1e-6 * sum(a * x**b for a, b in ((280.68, -1.9), (511.45, -7.7), (61.131, -19.6), (0.45903, -40)))


assert round(1e3 * water_viscosity(25), 3) == 0.890


def names(c, f, x="", y="", down=0.75, up=0.32):
    """What the two axes of a frame show: x in the middle below the numbers, y above the upper end."""
    x0, y0, x1, y1 = f.box
    if x:
        c.text(((x0 + x1) / 2, y0 - down), STRUT + x)
    if y:
        c.text((x0 - 0.1, y1 + up), STRUT + y, pos="above right", gap=0)


def cell(c, x0, y0, x1, y1, level, k=0.86, strip=0.22, over=0.45):
    """A box with liquid, a zinc strip at its left wall and a copper strip at its right wall. Gives the upper ends."""
    liquid(c, x0, y0, x1, level, k)
    plate(c, x0 + 0.12, y0 + 0.12, x0 + 0.12 + strip, y1 + over, ZINC)
    plate(c, x1 - 0.12 - strip, y0 + 0.12, x1 - 0.12, y1 + over, COPPER)
    vessel(c, x0, y0, x1, y1)
    return (x0 + 0.12 + strip / 2, y1 + over), (x1 - 0.12 - strip / 2, y1 + over)


__all__ = ["ROOT", "acid", "cell", "line_of_three", "names", "rows", "water_viscosity"]
