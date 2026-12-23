"""Shared by the figures of P3, Chapter 7: the numbers of the text, the table of 1913, and the glasses and levels.

Water is blue and alcohol is brown on each page, the chemical potential has the colour of the Gibbs energy, and an arrow of
matter has the colour of matter. The canvas is in centimetres (_p3.page).
"""

import csv
import math
from pathlib import Path

import numpy as np
from _p3 import GIBBS, GREY, MATTER, STOCK, STRUT, tint
from _p3_border import _broad as broad
from _p3_numbers import R

from chb.figlib import BACK, MARK

WATER, ALCOHOL, SALT, SUGAR = "#1F6FB8", "#A8601C", "#6B7280", "#9A7B4F"
RT = R * 298.15 / 1000                                      # kJ/mol at 25 °C
RT37 = R * 310.15 / 1000
FAR = 96485.33212                                           # C/mol
assert round(RT, 3) == 2.479 and round(RT37, 3) == 2.579

# ------------------------------------------------------------------------------- water and alcohol at 20 °C, 1913
M_A, M_B = 18.015, 46.069                                   # g/mol, water and ethanol
TABLE = Path(__file__).parents[2] / "data" / "P3" / "ethanol-water-1913" / "extract" / "table-49.csv"
with open(TABLE, encoding="utf-8") as _f:
    _rows = list(csv.DictReader(_f))
PERCENT = np.array([int(r["percent_by_weight"]) for r in _rows], float)
RHO = np.array([float(r["density_20C"]) for r in _rows])
N_B, N_A = PERCENT / M_B, (100 - PERCENT) / M_A             # mol in 100 g
X = N_B / (N_A + N_B)
VM = 100 / RHO / (N_A + N_B)                                # cm3 for one mole of mixture
PURE_A, PURE_B = VM[0], VM[-1]
SAG = VM - (1 - X) * PURE_A - X * PURE_B
assert len(PERCENT) == 101 and round(PURE_A, 2) == 18.05 and round(PURE_B, 2) == 58.36
assert round(SAG.min(), 3) == -1.105 and round(X[SAG.argmin()], 2) == 0.41


def rooms(i, half=2):
    """(V_A, V_B, V_m) at the row i: the tangent on a parabola through the rows beside it."""
    j = max(half, min(100 - half, i))
    s = slice(j - half, j + half + 1)
    b, a, v = np.polyfit(X[s] - X[i], VM[s], 2)
    return v - X[i] * a, v + (1 - X[i]) * a, v


# the glass of the opening page: 500 mL of each
MASS_A, MASS_B = 500 * RHO[0], 500 * RHO[-1]
MIXED = (MASS_A + MASS_B) / float(np.interp(100 * MASS_B / (MASS_A + MASS_B), PERCENT, RHO))
assert (round(MASS_A, 1), round(MASS_B, 1), round(MASS_A + MASS_B, 1), round(MIXED, 1)) == (499.1, 394.7, 893.8, 964.7)


# ------------------------------------------------------------------------------- drawing
def words(c, p, t, **kw):
    """A line of words that keeps its height."""
    c.text(p, STRUT + t, **kw)


def lines(c, p, rows, step=0.42, **kw):
    """Lines of words under each other; the first one at p. A line that starts with $ is math."""
    for k, t in enumerate(rows):
        c.text((p[0], p[1] - k * step), t if t.startswith("$") else STRUT + t, **kw)


def fluid(c, x0, y0, x1, y1, colour=WATER, k=0.72):
    """A liquid with its surface."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(colour, k), layer=BACK)
    c.segment((x0, y1), (x1, y1), color=colour, width=0.8)


def cup(c, x0, y0, x1, y1, slope=0.0, width=1.1):
    """An open glass, seen from the side."""
    c.path([(x0 - slope, y1), (x0, y0), (x1, y0), (x1 + slope, y1)], width=width)


def cylinder(c, x, y, w, h, parts, marks=(), unit="mL", full=1000):
    """A measuring cylinder with its foot at (x, y). parts are (volume, colour) from the bottom up; marks are the volumes
    with a number."""
    c.path([(x - 0.75 * w, y - 0.1), (x + 0.75 * w, y - 0.1), (x + 0.75 * w, y), (x - 0.75 * w, y)], closed=True, width=0.9,
           fill="white")
    level = 0.0
    for v, colour in parts:
        fluid(c, x - w / 2, y + level * h / full, x + w / 2, y + (level + v) * h / full, colour)
        level += v
    c.path([(x - w / 2 - 0.08, y + 1.1 * h), (x - w / 2, y + 1.07 * h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 1.1 * h)],
           width=1.0)
    for v in range(100, full + 1, 100):
        c.segment((x + w / 2 - (0.3 if v % 500 == 0 else 0.18), y + v * h / full), (x + w / 2, y + v * h / full), width=0.5)
    for v in marks:
        c.text((x + w / 2, y + v * h / full), f"{v}", pos="right", size="footnotesize", gap=2)
    return y + level * h / full


def shelf(c, x0, x1, y, t="", colour=GIBBS, side="right", width=2.0, **kw):
    """A level of energy, with its words."""
    c.segment((x0, y), (x1, y), color=colour, width=width)
    if t:
        p = {"right": (x1, y), "left": (x0, y), "above": ((x0 + x1) / 2, y), "below": ((x0 + x1) / 2, y)}[side]
        c.text(p, t if t.startswith("$") else STRUT + t, pos=side, gap=3, **kw)


def scale(c, x, y0, y1, t=r"$\mu$", colour=GIBBS, pos="above", **kw):
    """An axis of energy that points up."""
    c.arrow((x, y0), (x, y1), color=colour, width=0.9)
    c.text((x, y1), t, pos=pos, color=colour, gap=2, **kw)


def minus(v, digits=1):
    """A number with a true minus sign."""
    return f"{v:.{digits}f}".replace("-", "−")


def log_mu(ratio, rt=RT):
    """The rise of the chemical potential for this ratio of pressures or concentrations, in kJ/mol."""
    return rt * math.log(ratio)


__all__ = ["ALCOHOL", "BACK", "FAR", "GIBBS", "GREY", "MARK", "MASS_A", "MASS_B", "MATTER", "MIXED", "M_A", "M_B", "N_A", "N_B",
           "PERCENT", "PURE_A", "PURE_B", "R", "RHO", "RT", "RT37", "SAG", "SALT", "STOCK", "STRUT", "SUGAR", "VM", "WATER", "X",
           "broad", "cup", "cylinder", "fluid", "lines", "log_mu", "minus", "rooms", "scale", "shelf", "tint", "words"]
