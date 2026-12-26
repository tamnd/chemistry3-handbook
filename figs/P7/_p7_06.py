"""Shared by the figures of P7, Chapter 6: the thirteen voltages of 1954 with their curves of least squares, and the energies of four cells
from the tables NBS 270. Voltages in mV, energies in kJ/mol, entropies in J/(K mol)."""

import csv
import os

from _p7_01 import ROOT
from _p7_05 import ZERO, graph, say
from _p7_numbers import F, T

CAL = 4.184
ROOM = 25


# ------------------------------------------------------------------------------------------ curves of least squares
def _solve(a, b):
    """The numbers x with a x = b, for a small square table a."""
    n = len(b)
    m = [list(row) + [v] for row, v in zip(a, b, strict=True)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(m[k][i]))
        m[i], m[p] = m[p], m[i]
        for k in range(n):
            if k != i:
                q = m[k][i] / m[i][i]
                m[k] = [u - q * v for u, v in zip(m[k], m[i], strict=True)]
    return [m[i][n] / m[i][i] for i in range(n)]


def fit(points, degree=2):
    """The coefficients of a curve in x = t - 25 with the least sum of squares; points is {t in degrees Celsius: mV}."""
    n = range(degree + 1)
    a = [[sum((t - ROOM) ** (i + j) for t in points) for j in n] for i in n]
    return _solve(a, [sum(v * (t - ROOM) ** i for t, v in points.items()) for i in n])


def at(curve, t):
    """The voltage in mV on the curve at t degrees Celsius."""
    return sum(k * (t - ROOM) ** i for i, k in enumerate(curve))


def entropy(slope, z=1):
    """J/(K mol) from a slope in mV/K."""
    return z * F * slope / 1000


def four(curve):
    """(Gibbs energy, entropy, heat, heat capacity) at 25 degrees Celsius for one electron."""
    g, s = -F * curve[0] / 1e6, entropy(curve[1])
    return g, s, g + T * s / 1000, T * entropy(2 * curve[2])


POINTS = {t: v for t, v in ZERO.items() if t <= 60}
LINE, CURVE = fit(POINTS, 1), fit(POINTS)
FOUR = four(CURVE)
assert len(POINTS) == 13 and [round(v, 1) for v in FOUR] == [-21.5, -62.0, -39.9, -162.4] and round(entropy(LINE[1]), 1) == -64.7


# ------------------------------------------------------------------------------------------ four cells of the tables
def _values():
    with open(os.path.join(ROOT, "data", "P2", "nbs-270", "extract", "values.csv"), newline="", encoding="utf-8") as fh:
        return {r["species"]: r for r in csv.DictReader(line for line in fh if not line.startswith("#"))}


NBS = _values()


def table(species, column):
    """A number of the tables in kJ/mol or J/(K mol); column is dfH, dfG, S or Cp."""
    name = {"dfH": "dfH_kcal", "dfG": "dfG_kcal", "S": "S_cal", "Cp": "Cp_cal"}[column]
    return CAL * float(NBS[species][name])


def change(after, before, column):
    """After minus before for a reaction; each side is {species: number of moles}."""
    return sum(n * table(s, column) for s, n in after.items()) - sum(n * table(s, column) for s, n in before.items())


_CELLS = {
    "silver": (1, {"Ag(cr)": 1, "H+(aq)": 1, "Cl-(aq)": 1}, {"H2(g)": 0.5, "AgCl(cr)": 1}),
    "copper": (2, {"Zn^2+(aq)": 1, "Cu(cr)": 1}, {"Zn(cr)": 1, "Cu^2+(aq)": 1}),
    "hydrogen": (2, {"H2O(l)": 1}, {"H2(g)": 1, "O2(g)": 0.5}),
    "lead": (2, {"PbSO4(cr)": 2, "H2O(l)": 2}, {"Pb(cr)": 1, "PbO2(cr)": 1, "H+(aq)": 2, "HSO4-(aq)": 2}),
}


class Cell:
    """z, h, g (kJ/mol), s (J/(K mol)), e and tn (V), slope (mV/K) of one cell of the tables."""

    def __init__(self, z, after, before):
        self.z = z
        self.h, self.g, self.s = (change(after, before, k) for k in ("dfH", "dfG", "S"))
        self.e, self.tn = -1000 * self.g / z / F, -1000 * self.h / z / F
        self.slope = 1000 * self.s / z / F


CELLS = {k: Cell(*v) for k, v in _CELLS.items()}
assert [round(c.e, 3) for c in CELLS.values()] == [0.222, 1.101, 1.229, 1.925]
assert [round(c.tn, 3) for c in CELLS.values()] == [0.416, 1.133, 1.481, 1.863]
assert [round(c.slope, 3) for c in CELLS.values()] == [-0.648, -0.109, -0.846, 0.207]


def bar(c, x0, y0, x1, y1, ink, fill):
    """A bar with a thin frame."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, width=0.7, color=ink, fill=fill)


def minus(number, form=".1f"):
    """A number in words with the long minus sign."""
    return f"{number:{form}}".replace("-", "−")


__all__ = ["CELLS", "CURVE", "F", "FOUR", "LINE", "NBS", "POINTS", "ROOM", "T", "ZERO", "at", "bar", "change", "entropy", "fit", "four", "graph", "minus", "say", "table"]
