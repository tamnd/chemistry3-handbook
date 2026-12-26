"""Shared by the figures of O3, Chapter 11: the eight liquids, the pair of ions in numbers, small water molecules that turn round a
charge, and the drawings of a pass with two charged ends.

The constants of tert-butyl chloride come from `_o3_numbers` (Table I). The bromides are the rows of data/O1/solvent-1948. The three
salts, the two fading curves and the two substrates are invented. The numbers of the text are checked here with an `assert`.
"""

import csv
from itertools import pairwise
from pathlib import Path

from _o3 import (
    GREY,
    LEFT_OVER,
    MODELS,
    OUT,
    POINT,
    POOR,
    RICH,
    STRUT,
    bent,
    model,
    page,
    pair_of_ions,
    tag,
    tint,
)
from _o3_05 import DASH, INKS, disc, dots, graph, lg, math, np, person, pl, spread
from _o3_numbers import SOLVENT, fit, half_life, height, ionising_power, ratio
from chb.figlib import BACK as UNDER

# ------------------------------------------------------------------------------- the liquids
ORDER = (100, 90, 80, 70, 60, 50, 40, 0)                 # percent of ethanol by volume, before mixing
Y = {p: ionising_power(p) for p in ORDER}
LGK = {p: lg(SOLVENT[p][0]) for p in ORDER}
HALF = {p: half_life(SOLVENT[p][0]) for p in ORDER}      # s
TIMES = ("83 days", "4.6 days", "21 hours", "4.7 hours", "91 min", "31 min", "9.0 min", "21 s")
assert [round(Y[p], 2) for p in ORDER] == [-1.98, -0.73, 0, 0.64, 1.14, 1.60, 2.14, 3.55]
assert [round(HALF[p] / u, 1) for p, u in zip(ORDER, (86400, 86400, 3600, 3600, 60, 60, 60, 1), strict=True)] == [82.7, 4.6, 20.8, 4.7, 91.0, 31.5, 9.0, 21.0]
assert [round(height(SOLVENT[p][0]), 1) for p in (100, 0)] == [113.1, 81.5]

# Permittivities at 25 °C, as in the table of the text, with the Y of 1956
LIQUIDS = {"acetic acid": (6.25, -1.64), "ethanol": (24.3, -2.03), "methanol": (32.7, -1.09), "water": (78.4, 3.49)}


def _rows(halide, partner, way, celsius):
    path = Path(__file__).resolve().parents[2] / "data/O1/solvent-1948/extract/rates.csv"
    with path.open(encoding="utf-8") as f:
        return {100 - int(r["water_percent"]): float(r["value"]) for r in csv.DictReader(f)
                if (r["halide"], r["partner"], r["way"], r["celsius"]) == (halide, partner, way, str(celsius))}


TERT_25 = _rows("2-bromo-2-methylpropane", "solvent", "SN1+E1", 25)       # 1e-5/s
TERT_55 = _rows("2-bromo-2-methylpropane", "solvent", "SN1+E1", 55)       # 1e-5/s
ISO_55 = _rows("2-bromopropane", "solvent", "SN2", 55)                    # 1e-5/s
ISO_OH = _rows("2-bromopropane", "hydroxide", "SN2", 55)                  # 1e-4 L/(mol s)


def line(rows):
    """The points (Y, lg k/k0) of one substance, k0 in 80 % ethanol."""
    return [(Y[p], lg(k / rows[80])) for p, k in rows.items()]


def slope(rows, a, b):
    return (lg(rows[b]) - lg(rows[a])) / (Y[b] - Y[a])


assert [round(slope(r, 100, 80), 2) for r in (TERT_25, TERT_55, ISO_55)] == [0.97, 0.92, 0.57]
assert round(slope(ISO_55, 80, 60), 2) == 0.40 and list(ISO_OH.values()) == [0.60, 0.49, 0.30]

# ------------------------------------------------------------------------------- the pair and the salts
PULL, RT = 1389.35, 2.479                                 # kJ/mol for r in ångström; kJ/mol at 25 °C


def cost(eps, r):
    return PULL / (eps * r)


assert [round(cost(e, 5), 1) for e in (1, 24.3, 78.4)] == [277.9, 11.4, 3.5]
assert [round(PULL / (e * RT), 1) for e in (24.3, 78.4)] == [23.1, 7.1]

P_ON, H_HALF, GENTLE, BRAKE = 0.5, 0.004, 6.0, 0.02       # the trap; the gentle rise in L/mol; the common ion, mol/L


def plain(s, b=GENTLE):
    return 1 + b * s


def common(s, half=BRAKE, b=GENTLE):
    return (1 + b * s) / (1 + s / half)


def trap(s, p=P_ON, h=H_HALF, b=GENTLE):
    """The rate with a salt that catches the separated pair, divided by the rate without salt."""
    return (1 + b * s) * (p * h + s) / (h + s) / p


# ------------------------------------------------------------------------------- small water molecules
def water(c, x, y, turn, r=0.17):
    """A water molecule with its oxygen at (x, y). turn is the direction of its plus side in degrees."""
    for s in (-52, 52):
        a = math.radians(turn + s)
        c.circle((x + 1.05 * r * math.cos(a), y + 1.05 * r * math.sin(a)), 0.6 * r, fill="white", color=POOR, width=0.7)
    c.circle((x, y), r, fill=tint(RICH, 0.72), color=RICH, width=0.8)


def shell(c, x, y, far, n, sign, start=0.0, wide=360.0, r=0.17):
    """n water molecules round an ion at (x, y): the minus side to a cation, one plus side to an anion."""
    step = wide / n if wide >= 360 else wide / max(1, n - 1)
    for k in range(n):
        a = start + k * step
        q = math.radians(a)
        water(c, x + far * math.cos(q), y + far * math.sin(q), a if sign > 0 else a + 180 + 52, r)


def ion(c, x, y, words, sign, r=0.4):
    ink = POOR if sign > 0 else RICH if sign < 0 else GREY
    disc(c, x, y, "$\\mathrm{" + words + "}$", ink, r)


def whole(c, x, y, r=0.4, left="R", right="Cl"):
    """The molecule with the middle of its bond at (x, y)."""
    d = r + 0.1
    c.segment((x - d, y), (x + d, y), color="ink", width=1.8, layer=UNDER)
    ion(c, x - d, y, left, 0, r)
    ion(c, x + d, y, right, 0, r)


def stretched(c, x, y, half=0.85, r=0.4, left="R", right="Cl", signs=(r"\delta+", r"\delta-"), inside=False):
    """The pass: a long bond with a sign over each end, or over the bond when a crowd stands round the ends."""
    c.segment((x - half, y), (x + half, y), color="ink", width=1.3, dash="dashed", layer=UNDER)
    for s, name, sign in ((-1, left, signs[0]), (1, right, signs[1])):
        ink = POOR if "+" in sign else RICH
        disc(c, x + s * half, y, "$\\mathrm{" + name + "}$", ink, r)
        c.text((x + s * (0.36 * half if inside else half), y + (0.24 if inside else r + 0.22)), "$" + sign + "$", color=ink)


def frame(c, x0, y0, x1, y1, title="", colour=GREY):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=colour, width=0.8)
    if title:
        c.text(((x0 + x1) / 2, y1 + 0.33), STRUT + title)


def cup(c, x, y, w, h, level, fill, width=1.0):
    """A straight glass with its lower left corner at (x, y), full up to level."""
    c.path([(x, y), (x + w, y), (x + w, y + level), (x, y + level)], closed=True, color=None, fill=fill, layer=UNDER)
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], color="ink", width=width)
    c.segment((x, y + level), (x + w, y + level), color=POOR, width=0.7)


def words(c, x, y, t, colour="ink", size="normalsize"):
    """Words that begin at (x, y)."""
    c.text((x, y), STRUT + t, pos="right", gap=0, color=colour, size=size)


def hills(c, f, marks, colour="ink", width=1.6, dash="solid"):
    """A smooth way through the points in marks, level at each of them."""
    out = []
    for (x0, y0), (x1, y1) in pairwise(marks):
        out += [tuple(f(x0 + s * (x1 - x0), y0 + (y1 - y0) * (1 - math.cos(math.pi * s)) / 2)) for s in np.linspace(0, 1, 41)]
    c.path(out, color=colour, width=width, dash=dash)


__all__ = ["DASH", "GENTLE", "GREY", "HALF", "INKS", "ISO_55", "ISO_OH", "LEFT_OVER", "LGK", "LIQUIDS", "MODELS", "ORDER", "OUT", "POINT", "POOR", "PULL",
           "RICH", "RT", "SOLVENT", "STRUT", "TERT_25", "TERT_55", "TIMES", "UNDER", "Y", "bent", "common", "cost", "cup", "disc", "dots", "fit", "frame",
           "graph", "height", "hills", "ion", "lg", "line", "math", "model", "np", "page", "pair_of_ions", "person", "pl", "plain", "ratio", "shell",
           "slope", "spread", "stretched", "tag", "tint", "trap", "water", "whole", "words"]
