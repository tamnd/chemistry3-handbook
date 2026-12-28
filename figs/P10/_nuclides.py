"""The map of the nuclides for the figures of P10: the ground states of data/P10/ground-states, the masses of data/P10/masses-2020, the whole map, a piece
of it with names, and the small map that shows where the piece belongs.

Protons go upward and neutrons go to the right. The colour of a square is the way that the table names first: black lasts, blue is beta minus, violet is
electron capture or a positron, yellow is alpha. The letter stands in the square or in the legend beside the colour.
"""

import csv
import os

from chb.figlib import BACK, FILL, LABEL

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "P10")
INK, GREY, PALE = "#1F2328", "#6B7280", "#D1D5DB"
# the squares of the map: lighter than the lines of the same way, so that black words can stand in them
SQUARE = {"stable": "#1F2328", "beta": "#7FA8F5", "capture": "#C4A3F2", "alpha": "#F3C73C", "rare": "#8FBF9F", "none": "#D9DCE1"}
LETTER = {"stable": "", "beta": r"$\beta^-$", "capture": r"$\varepsilon$", "alpha": r"$\alpha$", "rare": "", "none": ""}
SYMBOL = {}


def _read(folder, name):
    with open(os.path.join(DATA, folder, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def kind(row):
    """The way of a nuclide: stable, beta, capture, alpha, rare or none."""
    if row["half_life"] == "STABLE":
        return "stable"
    w = row["way_1"]
    if w.startswith("B-") or w == "2B-":
        return "beta"
    if w.startswith(("EC", "B+")) or w in ("2EC", "2B+"):
        return "capture"
    if w == "A":
        return "alpha"
    return "rare" if w.strip() else "none"


GROUND = {(int(r["z"]), int(r["n"])): r for r in _read("ground-states", "ground-states.csv")}
KIND = {k: kind(r) for k, r in GROUND.items()}
for (_z, _n), _r in GROUND.items():
    SYMBOL[_z] = _r["symbol"].capitalize()
MASS = {(int(r["z"]), int(r["n"])): r for r in _read("masses-2020", "masses.csv")}
STABLE = sorted(k for k, v in KIND.items() if v == "stable")
COUNT = {w: sum(v == w for v in KIND.values()) for w in SQUARE}
assert COUNT == {"stable": 244, "beta": 1372, "capture": 1093, "alpha": 479, "rare": 154, "none": 44}      # the numbers of the text


def excess(z, m):
    """The mass excess in MeV of the nuclide with z protons and the mass number m."""
    return float(MASS[(z, m - z)]["mass_excess_keV"]) / 1000


def binding(z, m):
    """The binding energy for each particle in MeV, computed from the mass excesses."""
    h, n = float(MASS[(1, 0)]["mass_excess_keV"]), float(MASS[(0, 1)]["mass_excess_keV"])
    return (z * h + (m - z) * n) / 1000 / m - excess(z, m) / m


def name(z, m):
    """The symbol with its mass number."""
    return f"$^{{{m}}}${SYMBOL[z]}"


def box(c, x0, y0, x1, y1, fill, color=None, width=0.6, layer=FILL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=fill, width=width, layer=layer)


def runs(keys):
    """The squares row by row as runs (z, first n, last n)."""
    out = []
    for z, n in sorted(keys):
        if out and out[-1][0] == z and out[-1][2] == n - 1:
            out[-1][2] = n
        else:
            out.append([z, n, n])
    return out


def whole(c, x0, y0, s, fills, grid=True):
    """All nuclides with squares of the side s. (x0, y0) is the lower left corner of the square Z = 0, N = 0. fills: way -> colour."""
    for colour in dict.fromkeys(fills.values()):
        keys = [k for k, v in KIND.items() if fills[v] == colour]
        for z, a, b in runs(keys):
            box(c, x0 + s * a, y0 + s * z, x0 + s * (b + 1), y0 + s * (z + 1), colour)
    if grid:
        for n in range(1, 178):
            zs = [z for z, m in GROUND if m in (n - 1, n)]
            c.segment((x0 + s * n, y0 + s * min(zs)), (x0 + s * n, y0 + s * (max(zs) + 1)), color="white", width=0.25, layer=FILL)
        for z in range(1, 119):
            ns = [n for y, n in GROUND if y in (z - 1, z)]
            c.segment((x0 + s * min(ns), y0 + s * z), (x0 + s * (max(ns) + 1), y0 + s * z), color="white", width=0.25, layer=FILL)


def small(c, x0, y0, width, window, colour="#C2410C"):
    """The whole map in small, with the band in black and a frame round the piece window = (z from, z to, n from, n to)."""
    s = width / 178
    for z, a, b in runs(GROUND):
        box(c, x0 + s * a, y0 + s * z, x0 + s * (b + 1), y0 + s * (z + 1.05), PALE)
    for z, a, b in runs(STABLE):
        box(c, x0 + s * a, y0 + s * z, x0 + s * (b + 1), y0 + s * (z + 1.05), INK)
    z0, z1, n0, n1 = window
    g = 0.03
    box(c, x0 + s * n0 - g, y0 + s * z0 - g, x0 + s * (n1 + 1) + g, y0 + s * (z1 + 1) + g, None, color=colour, width=1.6, layer=LABEL)


def piece(c, x0, y0, s, window, names=True, colours=True, ticks=True, size="small", fill=None, letters=False):
    """The piece window = (z from, z to, n from, n to) with squares of the side s, their names, and the counts along the axes.
    fill(z, n) can give a colour of its own. Returns the function that gives the middle of a square."""
    z0, z1, n0, n1 = window

    def at(z, n):
        return x0 + s * (n - n0 + 0.5), y0 + s * (z - z0 + 0.5)

    for (z, n), k in KIND.items():
        if not (z0 <= z <= z1 and n0 <= n <= n1):
            continue
        x, y = at(z, n)
        colour = (fill(z, n) if fill else None) or (SQUARE[k] if colours else ("#1F2328" if k == "stable" else "#E5E7EB"))
        box(c, x - s / 2, y - s / 2, x + s / 2, y + s / 2, colour, color="white", width=1.2)
        if names:
            c.text((x, y + (0.14 * s if letters and LETTER[k] else 0)), name(z, z + n), color="white" if colour == SQUARE["stable"] else INK, size=size, gap=0)
            if letters and LETTER[k]:
                c.text((x, y - 0.26 * s), LETTER[k], color=INK, size="footnotesize", gap=0)
    if ticks:
        for z in range(z0, z1 + 1):
            c.text((x0 - 0.12, at(z, n0)[1]), str(z), pos="left", gap=0, size="footnotesize", tick=True)
        for n in range(n0, n1 + 1):
            c.text((at(z0, n)[0], y0 - 0.26), r"\strut " + str(n), size="footnotesize", tick=True)
    return at


__all__ = ["BACK", "COUNT", "GREY", "GROUND", "INK", "KIND", "LETTER", "MASS", "PALE", "SQUARE", "STABLE", "SYMBOL", "binding", "box", "excess", "name", "piece", "runs", "small", "whole"]
