"""Shared by the figures of O1, Chapter 11 "Alkynes and Conjugation": the steps from their records, the clouds of double and
triple bonds in space, the glasses of the carrot lab, and the numbers that come back on several pages.

A wrong arrow is drawn with `bent` of _o1 in the colour of the wrong. No record can hold it.
"""

import math
import random

import numpy as np
from _o1 import RIGHT, STRUT, WRONG, bent, cross, hook, page, put, state, tint
from _o1_numbers import FORMATION, R

from chb.figlib import models, molecules

FIRST, SECOND = "#0F6868", "#BE123C"          # the two clouds of a triple bond
NEAR, FAR = "#1D4ED8", "#B45309"              # the product with bromine near the new hydrogen, and the one with it far away
ORANGE, OIL, OILY, WATER = "#E8710A", "#F4E6A6", "#F2A03D", "#D9ECF5"

# Length in pm (NIST, experimental geometries) and strength in kJ/mol (Blanksby and Ellison 2003) of the bond between two carbon atoms
CARBONS = {"ethane": (154, 377), "ethene": (134, 728), "ethyne": (120, 965)}

# Shares of the near and the far product of buta-1,3-diene with hydrogen bromide, in percent: A from a drawing on Commons, B from the open map of Wade
SHARES_A = {0: (71, 29), 40: (15, 85)}
SHARES_B = {-15: (70, 30), 0: (60, 40), 40: (15, 85), 60: (10, 90)}


def hydrogenation(before, after, n=1):
    """The heat of adding n molecules of hydrogen, from the two heats of formation. That of hydrogen is zero."""
    return FORMATION[after] - FORMATION[before]


def difference(a, b, celsius):
    """The difference of heights in kJ/mol that belongs to the shares a and b."""
    return R * (celsius + 273.15) * math.log(a / b)


def shelf(c, x0, x1, y, text="", pos="above", colour="ink", width=1.8):
    """A level of energy from x0 to x1 at the height y, with its words over or under it."""
    c.segment((x0, y), (x1, y), color=colour, width=width)
    if text:
        words(c, (x0 + x1) / 2, y + (0.27 if pos == "above" else -0.32), text, colour)


def fall(c, x, y0, y1, text, pos="right", colour="accent"):
    """The arrow from the height y0 to the height y1 at x, with its number beside it."""
    c.path([(x, y0), (x, y1)], color=colour, width=1.0, arrow="->")
    words(c, x + (0.12 if pos == "right" else -0.12), (y0 + y1) / 2, text, colour, pos)


def two_hills(c, x, y, levels, names, colours=None, wide=1.0, high=4.0, dash=("solid", "solid")):
    """From one valley in the middle, the way over a hill to the left (near product) and the way to the right (far product).
    levels are the heights of (near valley, near hill, middle, far hill, far valley) in units of the drawing between 0 and 1.
    (x, y) is the point under the middle at height 0. Gives a function from the number of a level to its place."""
    colours = colours or (NEAR, FAR)
    at = [(x + (i - 2) * 1.55 * wide, y + high * v) for i, v in enumerate(levels)]

    def path(points):
        out = []
        for (xa, ya), (xb, yb) in zip(points, points[1:], strict=False):
            for t in np.linspace(0, 1, 31):
                out.append((xa + t * (xb - xa), ya + (yb - ya) * (1 - math.cos(math.pi * t)) / 2))
        return out
    c.path(path([at[2], at[1], at[0]]), color=colours[0], width=1.8, dash=dash[0])
    c.path(path([at[2], at[3], at[4]]), color=colours[1], width=1.8, dash=dash[1])
    for i, colour in ((0, colours[0]), (2, "ink"), (4, colours[1])):
        c.segment((at[i][0] - 0.45, at[i][1]), (at[i][0] + 0.45, at[i][1]), color=colour, width=1.8)
        if names[i]:
            for j, t in enumerate(names[i].split("|")):
                words(c, at[i][0], at[i][1] - 0.34 - 0.42 * j, t, colour)
    return lambda i: at[i]


BACK = 95.0            # kJ/mol, the height of the way back from the near product: assumed, not measured
HILLS, VALLEYS = difference(71, 29, 0), difference(85, 15, 40)
assert (round(HILLS, 2), round(VALLEYS, 2)) == (2.03, 4.52)


def near_share(celsius, seconds):
    """The share of the near product after a time, in percent. The way in is taken as fast; the exchange goes over the cation.
    The ratio of the ways in follows HILLS at each temperature, and the ratio at rest follows VALLEYS."""
    kelvin = celsius + 273.15
    k = 2.083662e10 * kelvin * math.exp(-BACK / (R * kelvin))                   # near product to cation, in 1/s
    first = 1 / (1 + math.exp(-HILLS / (R * kelvin)))                           # share of cations that go to the near place
    rest = 1 / (1 + math.exp(VALLEYS / (R * kelvin)))                           # share of the near product at rest
    back = k * rest * (1 - first) / (first * (1 - rest))                        # far product to cation
    return 100 * (rest + (first - rest) * math.exp(-(k * (1 - first) + back * first) * seconds))


COLOUR_STEPS = [(380, (0.5, 0, 1)), (440, (0, 0, 1)), (490, (0, 1, 1)), (510, (0, 1, 0)), (580, (1, 1, 0)), (645, (1, 0, 0)), (750, (1, 0, 0))]


def light(nm):
    """About the colour of light with this wavelength in nm on a screen: the same short rule as in figs/S13/_s13_lines.py."""
    for (a, p), (b, q) in zip(COLOUR_STEPS, COLOUR_STEPS[1:], strict=False):
        if a <= nm <= b:
            rgb = [u + (nm - a) / (b - a) * (v - u) for u, v in zip(p, q, strict=True)]
            break
    low = 0.35 + 0.65 * (nm - 380) / 40 if nm < 420 else 0.35 + 0.65 * (750 - nm) / 50 if nm > 700 else 1.0
    return "#" + "".join(f"{round(255 * (v * low) ** 0.8):02X}" for v in rgb)


def per_mole(nm):
    """The energy of a mole of photons with this wavelength in nm, in kJ/mol."""
    return 6.62607015e-34 * 2.99792458e8 * 6.02214076e23 / (nm * 1e-9) / 1000


# Wavelength in nm of the strongest uptake by the number of double bonds in the row.
# PLAIN: Section 16.10 of the open map of Wade, and Wikipedia for four double bonds. ENDS: with a methyl group at each end, Christensen and others 2008, Table 1.
PLAIN = {2: 217, 3: 258, 4: 304}
ENDS = {4: 309.7, 5: 341.7, 6: 370.7, 7: 396.9}
CAROTENE = {11: 451}
_x, _y = [1 / n for n in ENDS], [1e7 / v for v in ENDS.values()]
SLOPE = sum((a - sum(_x) / 4) * (b - sum(_y) / 4) for a, b in zip(_x, _y, strict=True)) / sum((a - sum(_x) / 4) ** 2 for a in _x)
FLOOR = sum(_y) / 4 - SLOPE * sum(_x) / 4
assert abs(FLOOR - 15916) < 40 and abs(SLOPE - 65911) < 200


def wave(n):
    """The wavelength in nm that the straight line through ENDS, with 1/n on its axis, gives for n double bonds."""
    return 1e7 / (FLOOR + SLOPE / n)


def step(name):
    return molecules.mechanism(f"mechanisms/{name}.yaml")


def mol(name):
    return molecules.structure(f"structures/{name}.yaml")


def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def under(c, d, text, drop=0.45, colour="mutedtext"):
    x0, y0, x1, _ = d.box
    words(c, (x0 + x1) / 2, y0 - drop, text, colour)


def middle(d):
    x0, y0, x1, y1 = d.box
    return (x0 + x1) / 2, (y0 + y1) / 2


def way(c, x, y, length=0.9, above="", below="", colour="ink"):
    """The arrow of a reaction, with its left end at x."""
    c.path([(x, y), (x + length, y)], color=colour, width=0.8, arrow="->")
    if above:
        words(c, x + length / 2, y + 0.28, above, "mutedtext")
    if below:
        words(c, x + length / 2, y - 0.3, below, "mutedtext")
    return x + length


def draw(c, name, x, y, **kw):
    """The skeletal formula of a record with its left side at x and its middle at y."""
    m = mol(name) if isinstance(name, str) else name
    return put(c, lambda cc, p: molecules.skeletal(cc, m, p, **kw), x, y)


def centred(c, name, x, y, **kw):
    """The same with its middle at (x, y). The drawing is made twice: the first time only its width is taken."""
    m = mol(name) if isinstance(name, str) else name
    pts = np.array(m.xy)
    left = pts[:, 0].min()
    bond = kw.get("bond", molecules.BOND)
    wide = (pts[:, 0].max() - left) * bond
    return draw(c, m, x - wide / 2, y, **kw)


def bones(c, m, middle, bond, width=0.8, gap=0.16, color="ink"):
    """A skeleton of carbon alone, drawn in the units of the canvas: for a field that has a scale of its own."""
    pts = np.array(m.xy, float)
    pts = (pts - (pts.min(0) + pts.max(0)) / 2) * bond + np.array(middle, float)
    for b in m.bonds:
        p, q = pts[b.a], pts[b.b]
        c.segment(p, q, color=color, width=width)
        if b.order == 2:
            u = (q - p) / np.linalg.norm(q - p)
            n = np.array([-u[1], u[0]])
            near = [pts[x] for k in m.bonds for x in (k.a, k.b) if {k.a, k.b} & {b.a, b.b} and x not in (b.a, b.b)]
            side = 1 if sum(float(np.dot(x - (p + q) / 2, n)) for x in near) >= 0 else -1
            c.segment(p + gap * bond * (side * n + 0.7 * u), q + gap * bond * (side * n - 0.7 * u), color=color, width=width)
    return pts


def ring(c, p, r=0.24, colour="accent", width=1.1, dash="solid"):
    c.circle(p, r, color=colour, width=width, dash=dash, n=60)


def table(c, x, y, widths, rows, leading=0.52, colours=None, head=True):
    """A small table with its upper left corner at (x, y). rows are lists of strings; the first one is the head."""
    edges = np.concatenate([[0], np.cumsum(widths)]) + x
    for i, row in enumerate(rows):
        yy = y - (i + 0.5) * leading
        for j, t in enumerate(row):
            colour = (colours or {}).get((i, j), "mutedtext" if head and i == 0 else "ink")
            if j == 0:
                words(c, edges[0] + 0.08, yy, t, colour, "right")
            else:
                words(c, (edges[j] + edges[j + 1]) / 2, yy, t, colour)
        if i == 0 and head:
            c.segment((edges[0], yy - leading / 2), (edges[-1], yy - leading / 2), color="muted", width=0.6)
    return y - len(rows) * leading


def hull(pts):
    """The convex hull of points in the plane, in order."""
    pts = sorted(map(tuple, pts))

    def half(points):
        out = []
        for p in points:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(pts[::-1])


def clouds(c, m, bonds, turn=25.0, tilt=12.0, scale=0.75, at=(0.0, 0.0), high=0.85, opacity=0.42):
    """A molecule with pi clouds. bonds is a list of (atom, atom, direction, colour): the cloud between the two atoms has one
    half on the side of the direction and one on the other side. The shape is a sign and not a measured surface."""
    places = np.array(models.mo.solid(m)[1], float)
    t, p = np.linspace(0, 2 * np.pi, 24, endpoint=False), np.linspace(0, np.pi, 13)
    more = []
    for a, b, up, colour in bonds:
        a, b, up = places[a - 1], places[b - 1], np.array(up, float) / np.linalg.norm(up)
        along = (b - a) / np.linalg.norm(b - a)
        side = np.cross(along, up)
        half = np.linalg.norm(b - a) / 2 + 0.42
        for s in (1, -1):
            mid = (a + b) / 2 + s * high * up
            pts = [mid + half * math.cos(q) * along + math.sin(q) * (0.42 * math.cos(r) * side + 0.44 * math.sin(r) * up)
                   for q in p for r in t]
            flat = [models._place(x, turn, tilt, at, scale)[0] for x in pts]
            z = models._place(mid, turn, tilt, at, scale)[1]
            more.append((z, lambda h=hull(flat), k=colour: c.polygon(h, fill=k, color=None, opacity=opacity)))
    models.molecule(c, m, turn, tilt, scale, at, more=more)


def glass(c, x, y, w, h, fill, level=0.72, shreds=0, seed=1, top=None):
    """A drinking glass with its foot in the middle at (x, y), filled to the part `level`, with grated carrot on the ground."""
    lean = 0.09 * w

    def edge(t):
        return w / 2 - lean * (1 - t)
    base = 0.1
    c.polygon([(x - edge(0) + 0.05, y + base), (x + edge(0) - 0.05, y + base), (x + edge(level) - 0.05, y + level * h),
               (x - edge(level) + 0.05, y + level * h)], fill=fill, color=None)
    pick = random.Random(seed)
    for k in range(shreds):
        hy = y + base + 0.08 + 0.17 * h * pick.random() ** 1.5
        hx = x + (edge(0.1) - 0.3) * pick.uniform(-1, 1)
        a, r = pick.uniform(-0.5, 0.5), pick.uniform(0.12, 0.22)
        c.segment((hx - r * math.cos(a), hy - r * math.sin(a) * 0.5 + 0.03), (hx + r * math.cos(a), hy + r * math.sin(a) * 0.5 + 0.03),
                  color=ORANGE, width=2.2)
    c.segment((x - edge(level) + 0.05, y + level * h), (x + edge(level) - 0.05, y + level * h), color="muted", width=0.7)
    c.path([(x - edge(1), y + h), (x - edge(0), y), (x + edge(0), y), (x + edge(1), y + h)], color="ink", width=1.1)


__all__ = ["BACK", "CARBONS", "CAROTENE", "ENDS", "FAR", "FIRST", "FLOOR", "FORMATION", "HILLS", "NEAR", "OIL", "OILY", "ORANGE", "PLAIN", "R", "RIGHT", "SECOND", "SHARES_A", "SHARES_B", "SLOPE", "STRUT", "VALLEYS", "WATER",
           "WRONG", "bent", "bones", "centred", "clouds", "cross", "difference", "draw", "fall", "glass", "hook", "hull", "hydrogenation", "light", "middle", "mol", "near_share", "page",
           "per_mole", "put", "ring", "shelf", "state", "step", "table", "tint", "two_hills", "under", "wave", "way", "words"]
