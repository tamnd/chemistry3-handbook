"""Shared by the figures of P5 Chapter 6: the springs and the dances of water, of carbon dioxide and of a chain, and small
drawings of these molecules with their arrows.

Masses are in u, springs in N/m, lengths in pm, places in cm-1. A dance comes as its place and as the way of each atom
from its place of rest in the lowest state (the root of the mean square), in pm, so an arrow has a true length.
"""

import math

import numpy as np
from _p5 import GREY, SHAKE, atom

UNIT = 130.2794                          # the place of a spring of 1 N/m with a mass of 1 u
SWING = 410.58                           # the root of h/(8 pi^2 c) for 1 u and 1 cm-1, in pm
H, D, C12, C13, O16 = 1.00782503, 2.01410178, 12.0, 13.00335484, 15.99491462
BOND, ANGLE = 95.8, 104.5                # water (nistgeometry2022)
CO = 116.2                               # carbon dioxide (nistgeometry2022)
WATER = (767.0, -9.43, 70.26)            # from the three lines of light water
HEAVY = (784.3, -12.7, 72.23)            # from the three lines of heavy water
CARBON = (1551.0, 133.0)
FOUND = {"H2O": (1594.59, 3656.65, 3755.79), "D2O": (1178.33, 2671.46, 2788.05), "HDO": (1402.20, 2726.73, 3707.47)}
ENDS = {"H2O": (H, H), "D2O": (D, D), "HDO": (H, D)}
MINUS = "$-$"
CM = " cm$^{-1}$"


def solve(springs, masses, dimensions):
    """The dances of a table of springs: places from low to high and the motions in pm, one row for each dance."""
    m = np.repeat(np.array(masses, float), dimensions)
    squares, shapes = np.linalg.eigh(springs / np.sqrt(np.outer(m, m)))
    places = UNIT * np.sqrt(np.abs(squares))
    keep = [n for n in range(len(places)) if places[n] > 5]
    return [(float(places[n]), (SWING * shapes[:, n] / np.sqrt(m * places[n])).reshape(len(masses), dimensions)) for n in keep]


def water(kind="H2O", springs=WATER):
    """The three dances of a kind of water, from low to high. The atoms are O at the top, then the left end and the right
    end: ((place, ways), ...)."""
    half = math.radians(ANGLE / 2)
    left, right = np.array([-math.sin(half), -math.cos(half)]), np.array([math.sin(half), -math.cos(half)])
    open_left, open_right = np.array([-math.cos(half), math.sin(half)]), np.array([math.cos(half), math.sin(half)])
    ways = np.array([np.concatenate([-left, left, 0 * left]), np.concatenate([-right, 0 * left, right]),
                     np.concatenate([-open_left - open_right, open_left, open_right])])
    k, between, q = springs
    table = ways.T @ np.array([[k, between, 0], [between, k, 0], [0, 0, q]]) @ ways
    a, b = ENDS[kind]
    return solve(table, (O16, a, b), 2)


def water_places():
    """Where the three atoms of water rest, in pm, with the oxygen at (0, 0): O, left, right."""
    half = math.radians(ANGLE / 2)
    return [(0.0, 0.0), (-BOND * math.sin(half), -BOND * math.cos(half)), (BOND * math.sin(half), -BOND * math.cos(half))]


def straight(springs=CARBON, middle=C12):
    """The two stretching dances of carbon dioxide along its row: O, C, O."""
    k, b = springs
    return solve(np.array([[k, b - k, -b], [b - k, 2 * k - 2 * b, b - k], [-b, b - k, k]]), (O16, middle, O16), 1)


def bend_of_co2(place=667.4):
    """The ways of O, C, O across the row in one bend, in pm."""
    shape = np.array([1, -2 * O16 / C12, 1.0])
    mass = np.array([O16, C12, O16])
    return -SWING / math.sqrt(place) * shape / math.sqrt(float((mass * shape**2).sum()))


def chain(bonds, masses):
    """A row of atoms: the dances and, for each, the share of the stretching energy in each bond."""
    n = len(masses)
    ways = np.zeros((n - 1, n))
    for i in range(n - 1):
        ways[i, i], ways[i, i + 1] = -1, 1
    out = []
    for place, motion in solve(ways.T @ np.diag(bonds) @ ways, masses, 1):
        part = np.array(bonds) * (ways @ motion[:, 0]) ** 2
        out.append((place, part / part.sum()))
    return out


for _kind, _most in (("H2O", 0.001), ("D2O", 0.0141), ("HDO", 0.012)):
    for (_place, _), _found in zip(water(_kind), FOUND[_kind], strict=True):
        assert abs(_place / _found - 1) < _most, (_kind, _place, _found)
assert abs(straight()[0][0] - 1337) < 1 and abs(straight()[1][0] - 2349) < 1


# ---------------------------------------------------------------------------------------------- drawings
RIM = {"H": 0.2, "D": 0.2, "O": 0.28, "C": 0.28}


def way(c, x, y, r, dx, dy, colour=SHAKE, width=1.5, least=0.12):
    """The arrow of one atom from its rim. dx and dy are in centimetres on the page. A very short one is left out."""
    long = math.hypot(dx, dy)
    if long < least:
        return
    ux, uy = dx / long, dy / long
    c.arrow((x + (r + 0.03) * ux, y + (r + 0.03) * uy), (x + (r + 0.03) * ux + dx, y + (r + 0.03) * uy + dy), color=colour, width=width)


def bent(c, x, y, ends=("H", "H"), size=1.3, ways=None, times=10.0, light=False):
    """A molecule of water with its oxygen at (x, y). size is the bond in centimetres, ways the motions in pm."""
    scale = size / BOND
    spots = [(x + scale * a, y + scale * b) for a, b in water_places()]
    for p in spots[1:]:
        c.segment(spots[0], p, color="light" if light else GREY, width=2.2)
    for p, name in zip(spots, ("O", *ends), strict=True):
        atom(c, *p, "H" if name in "HD" else name, light=light) if name != "D" else heavy(c, *p)
    if ways is not None:
        for p, name, (dx, dy) in zip(spots, ("O", *ends), ways, strict=True):
            way(c, *p, RIM[name], times * scale * dx, times * scale * dy)
    return spots


def heavy(c, x, y):
    """An atom of heavy hydrogen: the disc of hydrogen with a thick rim and the letter D."""
    c.circle((x, y), 0.2, color="ink", width=1.6, fill="white", layer=3)
    c.text((x, y), "D", size="small")


def row(c, x, y, ways=None, across=None, size=1.3, times=20.0, names=("O", "C", "O")):
    """A molecule of three atoms in a row with its middle at (x, y)."""
    scale = size / CO
    spots = [(x - size, y), (x, y), (x + size, y)]
    for a, b in zip(spots, spots[1:], strict=False):
        for up in (-0.06, 0.06):
            c.segment((a[0], a[1] + up), (b[0], b[1] + up), color=GREY, width=1.4)
    for p, name in zip(spots, names, strict=True):
        atom(c, *p, name)
    for n, p in enumerate(spots):
        dx = times * scale * float(ways[n]) if ways is not None else 0.0
        dy = times * scale * float(across[n]) if across is not None else 0.0
        if ways is not None:
            if abs(dx) > 0.1:                       # along the row the arrows stand over the atoms, so that they do not meet
                c.arrow((p[0], y + 0.44), (p[0] + dx, y + 0.44), color=SHAKE, width=1.5)
        else:
            way(c, *p, RIM[names[n]], dx, dy)
    return spots


def spring(c, a, b, turns=6, height=0.11, colour=GREY, width=1.0, lead=0.12):
    """A coiled spring from a to b, drawn as a zigzag."""
    long = math.dist(a, b)
    ux, uy = (b[0] - a[0]) / long, (b[1] - a[1]) / long
    line = [a, (a[0] + lead * ux, a[1] + lead * uy)]
    step = (long - 2 * lead) / (2 * turns)
    for n in range(2 * turns):
        s, h = lead + (n + 0.5) * step, height * (1 if n % 2 else -1)
        line.append((a[0] + s * ux - h * uy, a[1] + s * uy + h * ux))
    line += [(b[0] - lead * ux, b[1] - lead * uy), b]
    c.path(line, color=colour, width=width)


def ball(c, x, y, r=0.24, fill="#D5D9DE"):
    c.circle((x, y), r, color="ink", width=0.9, fill=fill, layer=3)


class Axis:
    """A scale of wavenumbers from one x on the page to another one. first is the place on the left."""

    def __init__(self, c, left, right, first, last, y):
        self.c, self.left, self.right, self.first, self.last, self.y = c, left, right, first, last, y

    def __call__(self, place):
        return self.left + (self.right - self.left) * (place - self.first) / (self.last - self.first)

    def draw(self, ticks, words="wavenumber in cm$^{-1}$", numbers=True, at=None):
        c, y = self.c, self.y
        c.segment((self.left, y), (self.right, y), width=0.8)
        for t in ticks:
            c.segment((self(t), y), (self(t), y - 0.1), width=0.8)
            if numbers:
                c.text((self(t), y - 0.12), r"\strut " + str(t), pos="below", size="small", gap=0)
        if words:
            c.text(((self.left + self.right) / 2 if at is None else at, y - 0.52), r"\strut " + words, pos="below", size="small", gap=0)


__all__ = ["ANGLE", "BOND", "C12", "C13", "CARBON", "CM", "CO", "D", "ENDS", "FOUND", "H", "HEAVY", "MINUS", "O16", "RIM", "SWING", "UNIT", "WATER", "Axis",
           "ball", "bend_of_co2", "bent", "chain", "heavy", "row", "solve", "spring", "straight", "water", "water_places", "way"]
