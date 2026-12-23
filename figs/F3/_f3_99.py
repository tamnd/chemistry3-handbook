"""F3, the tables at the end. This program computes them, compares them with printed tables, and compares them with the page.

The printed tables: Natrella, NBS Handbook 91, Tables A-1 (the bell) and A-4 (Student), and Grubbs, BRL Report 1713 (1974),
Table I, whose limits for one side with 2.5 percent are our limits for both sides with 5 percent."""

import math
import os
import re

from _f3_08 import limit_of_t
from _f3_10 import limit

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
PAGE = os.path.join(ROOT, "content", "F3-measurement-and-statistics-for-chemists", "99-back", "02-f3-tables.md")


def inside(z):
    """The share of the bell between -z and +z."""
    return math.erf(z / math.sqrt(2))


def z95():
    low, high = 1.0, 3.0
    for _ in range(60):
        m = (low + high) / 2
        low, high = (m, high) if inside(m) < 0.95 else (low, m)
    return low


NUS = [*range(1, 31), 40, 60, 120]
T95 = {nu: limit_of_t(0.05, nu) for nu in NUS}
GS = {n: limit(n) for n in range(3, 31)}
TOP = {n: (n - 1) / math.sqrt(n) for n in GS}
ZS = [0.5, 1.0, 1.5, 1.96, 2.0, 2.5, 3.0, 3.5, 4.0]

# Five and more entries of each table, as they are printed.
NATRELLA_T = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 15: 2.131, 20: 2.086,
              25: 2.060, 30: 2.042, 40: 2.021, 60: 2.000, 120: 1.980}
NATRELLA_BELL = {0.5: 0.6915, 1.0: 0.8413, 1.5: 0.9332, 2.0: 0.9772, 2.5: 0.9938, 3.0: 0.9987}
GRUBBS = {3: 1.155, 4: 1.481, 5: 1.715, 6: 1.887, 7: 2.020, 8: 2.126, 9: 2.215, 10: 2.290, 11: 2.355, 12: 2.412, 13: 2.462, 14: 2.507,
          15: 2.549, 20: 2.709, 24: 2.802, 25: 2.822, 30: 2.908}
assert all(abs(T95[nu] - v) < 0.00051 for nu, v in NATRELLA_T.items()) and abs(z95() - 1.960) < 0.0005
assert all(abs((1 + inside(z)) / 2 - v) < 0.000051 for z, v in NATRELLA_BELL.items())
assert all(abs(GS[n] - v) < 0.0016 for n, v in GRUBBS.items())

# The shapes: a is the half width of the flat one and of the triangle, d the step of a display.
FLAT, STEP, TRIANGLE = 1 / math.sqrt(3), 1 / math.sqrt(12), 1 / math.sqrt(6)
SHARES = {"flat": 100 * FLAT, "triangle": 100 * (1 - (1 - TRIANGLE) ** 2), "bell": 100 * inside(1)}
assert f"{FLAT:.3f} {STEP:.3f} {TRIANGLE:.3f}" == "0.577 0.289 0.408"
assert " ".join(f"{v:.1f}" for v in SHARES.values()) == "57.7 65.0 68.3"


def rows(first, last, cells):
    """The rows of a table with three blocks beside each other."""
    third = (last - first + 1 + 2) // 3
    return ["| " + " | ".join(" | ".join(cells(first + i + third * b)) if first + i + third * b <= last else " | ".join([""] * len(cells(first)))
                              for b in range(3)) + " |" for i in range(third)]


T_ROWS = rows(1, 30, lambda nu: (str(nu), f"{T95[nu]:.2f}" if nu > 1 else f"{T95[nu]:.1f}"))
G_ROWS = rows(3, 30, lambda n: (str(n), f"{GS[n]:.2f}", f"{TOP[n]:.2f}"))
Z_ROWS = [f"| {z:g} | {100 * inside(z):.{d}f} | {100 * (1 - inside(z)):.{d}f} | {1 / (1 - inside(z)):{f}} |"
          for z, d, f in zip(ZS, (1, 1, 1, 1, 2, 2, 2, 3, 4), (".1f", ".1f", ".1f", ".0f", ".0f", ".0f", ".0f", ".0f", ",.0f"), strict=True)]


def check_page():
    """Each row that the program computes stands in the page."""
    if not os.path.isfile(PAGE):
        return
    with open(PAGE, encoding="utf-8") as f:
        have = {re.sub(r"\s+", " ", line.replace("−", "-")).strip() for line in f}
    for row in [*T_ROWS, *G_ROWS, *Z_ROWS]:
        assert re.sub(r"\s+", " ", row).strip() in have, row


if __name__ == "__main__":
    print("\n".join(["t", *T_ROWS, *[f"{nu} {T95[nu]:.2f}" for nu in NUS[30:]], "G", *G_ROWS, "z", *Z_ROWS]))
