"""Shared by the figures of S15, Chapter 3: the map from grams to moles to particles, a tile of the wall table, a cube, a glass, a heap, a jar.

The map starts here, and Chapters 6, 9, 10 and 11 draw on it:

    from _s15_03 import mole_map

    at = mole_map(c, 0.2, 2.6)                                  # the three places and the two roads, with their signs
    at = mole_map(c, 0.2, 2.6, values={"m": "4.0 g"})           # a number stands under the name of a place
    at["n"]                                                     # (x, y, w, h) of the place in the middle, for link()

The number of moles n is always in the middle, and no road goes past it.
"""

import math
from pathlib import Path

import yaml
from _s15 import GREY, MARK, STRUT, pocket_scale

from chb.figlib import FILL, elements, tint

N_A = 6.02214076e23                                # for each mole, exact since 2019
WALL = {"H": 1.008, "C": 12.01, "N": 14.01, "O": 16.00, "Na": 22.99, "Mg": 24.31, "Al": 26.98, "S": 32.06, "Cl": 35.45, "Ca": 40.08,
        "Fe": 55.85, "Cu": 63.55, "Au": 197.0}      # the numbers on the tiles, four digits
_ROWS = {r["symbol"]: r for r in yaml.safe_load((Path(__file__).resolve().parents[2] / "elements.yaml").read_text(encoding="utf-8"))}
for _s, _m in WALL.items():
    assert abs(float(_ROWS[_s]["weight"]["abridged"]) - _m) < 0.0005 * _m, _s

# One mole of ten substances: grams, and grams in 1 mL at 25 degrees Celsius, as in the table of @lab:tbl-ten-substances
TEN = {"water": (18.02, 0.997), "salt": (58.44, 2.16), "baking soda": (84.01, 2.21), "chalk": (100.1, 2.71), "sugar": (342.3, 1.58),
       "sulfur": (32.06, 2.07), "aluminium": (26.98, 2.70), "iron": (55.85, 7.87), "copper": (63.55, 8.93), "gold": (197.0, 19.3)}
LOOK = {"water": tint("#1D6FB8", 0.72), "salt": "white", "sugar": tint("#B45309", 0.9), "baking soda": tint("ink", 0.93),
        "chalk": tint("ink", 0.87), "sulfur": tint("#EAB308", 0.4), "aluminium": tint("ink", 0.72), "iron": tint("ink", 0.55),
        "copper": tint("#B45309", 0.45), "gold": tint("#D4A017", 0.3)}


def molar(atoms):
    """The molar mass of a formula, given as {"H": 2, "O": 1}."""
    return sum(WALL[s] * n for s, n in atoms.items())


def edge(name):
    """The edge in cm of one mole of a substance as a cube with no air in it."""
    m, d = TEN[name]
    return (m / d) ** (1 / 3)


def sci(x, digits=3):
    """A number as a times a power of ten with so many digits, for c.label: sci(6.022e23) is 6.02 x 10^23."""
    a, n = f"{x:.{digits - 1}e}".split("e")
    return rf"{a} \times 10^{{{int(n)}}}"


# ------------------------------------------------------------------------------------------------------------------ things
def tile(c, x, y, symbol, w=1.7, h=2.1, name=True):
    """A tile of the wall table with its lower left corner at (x, y): the number of protons, the sign, and the mass."""
    e = _ROWS[symbol]
    c.rounded_rect(x, y, x + w, y + h, 0.1, width=1.0, fill=LOOK["gold"] if symbol == "Au" else tint("#" + elements.element(symbol).fill, 0.55))
    c.text((x + 0.1, y + h - 0.27), str(e["number"]), pos="right", gap=1)
    c.label((x + w / 2, y + 0.55 * h + (0.05 if name else 0)), rf"\mathrm{{{symbol}}}", pos="center", size="Large")
    m = WALL[symbol]
    c.text((x + w / 2, y + 0.3), STRUT + (f"{m:.3f}" if m < 10 else f"{m:.2f}" if m < 100 else f"{m:.1f}"), pos="center")


def cube(c, x, y, a, fill, k=0.32, front=None):
    """A cube with the lower left corner of its front at (x, y) and the edge a. Gives the width of the whole picture."""
    d = k * a
    for q in ([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], [(x, y + a), (x + a, y + a), (x + a + d, y + a + d), (x + d, y + a + d)],
              [(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d), (x + a, y + a)]):
        c.path(q, closed=True, width=0.8, fill=fill)
    return a + d


def tumbler(c, x, y, w, h, level, colour="#0369A1"):
    """A glass with water, with the middle of its foot at (x, y). level is the part of its height."""
    a, b = 0.4 * w, 0.5 * w
    t = a + (b - a) * level
    c.path([(x - a, y), (x + a, y), (x + t, y + level * h), (x - t, y + level * h)], closed=True, color=None, fill=tint(colour, 0.68), layer=FILL)
    c.segment((x - t, y + level * h), (x + t, y + level * h), color=colour, width=0.8)
    c.path([(x - b, y + h), (x - a, y), (x + a, y), (x + b, y + h)], width=1.2)


def heap(c, x, y, w, h, colour="#9CA3AF", k=0.75, grain=True):
    """A heap of powder with the middle of its foot at (x, y)."""
    pts = [(x + w / 2 * u, y + h * (1 - abs(u) ** 1.7) ** 1.0) for u in [i / 12 - 1 for i in range(25)]]
    c.path(pts, closed=True, width=0.7, fill=tint(colour, k))
    if grain:
        for i, (u, v) in enumerate([(-0.5, 0.25), (-0.2, 0.55), (0.1, 0.25), (0.3, 0.5), (0.55, 0.2), (0.02, 0.78), (-0.28, 0.2)]):
            c.circle((x + u * w / 2, y + v * h), 0.02 + 0.004 * (i % 3), n=8, color=None, fill="muted")


def atoms_on(c, x, y, rows, r=0.27):
    """Balls in rows on each other, the lowest row first, each row a list of signs. (x, y) is the middle of the foot."""
    for k, row in enumerate(rows):
        for i, s in enumerate(row):
            elements.atom(c, (x + (i - (len(row) - 1) / 2) * 2 * r, y + r + k * 1.8 * r), s, r=r * (0.86 if s == "H" else 1))


def pyramid(c, x, y, symbol, n=4, r=0.22):
    """A pile of n rows of the same atom, with the marks of the book."""
    for k in range(n):
        for i in range(n - k):
            elements.atom(c, (x + (i - (n - k - 1) / 2) * 2 * r, y + r + k * 1.73 * r), symbol, r=r, show="mark")
    return y + 2 * r + (n - 1) * 1.73 * r


def weigh(c, x, y, words, name="", w=2.6):
    """A pocket scale with a name under it. Gives the height of its pan."""
    if name:
        c.text((x, y - 0.3), STRUT + name)
    return pocket_scale(c, x, y, words, w)


def jar(c, x, y, w, h, colour, level, k=0.6):
    """A closed jar with the middle of its foot at (x, y), filled to a part `level` of its height."""
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level * h), (x - w / 2, y + level * h)], closed=True, color=None, fill=tint(colour, k), layer=FILL)
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.12, width=1.1)
    c.rounded_rect(x - 0.42 * w, y + h, x + 0.42 * w, y + h + 0.3, 0.05, width=0.9, fill=tint("ink", 0.7))


# ----------------------------------------------------------------------------------------------------------------- the map
NAMES = {"m": ("mass", "m"), "n": ("moles", "n"), "N": ("particles", "N")}


def place(c, x, y, w, h, name, sign, value="", colour=GREY, strong=False, dash="solid"):
    """A place of the map with its middle at (x, y): its name, its sign, and a value under them. value="?" is an empty place. Gives
    (x, y, w, h)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.16, color=colour, width=1.6 if strong else 0.9, dash=dash,
                   fill=tint(colour, 0.84 if strong else 0.93))
    up = 0.32 if value else 0.0
    head = f"{name} ${sign}$" if sign else name
    c.text((x, y + up), STRUT + head)
    if value == "?":
        c.rounded_rect(x - 0.4 * w, y - 0.62, x + 0.4 * w, y - 0.06, 0.05, color="muted", width=0.8, dash="dashed", fill="white")
    elif value:
        c.label((x, y - 0.32), value, pos="center")
    return x, y, w, h


def road(c, a, b, sign, there="", back="", colour=MARK):
    """A road between two places of the map, side by side, with a sign on it. `there` stands over the arrow from a to b, `back` under the
    arrow from b to a. An empty word leaves its arrow out; sign=None is a road that has lost its sign."""
    x0, x1, y = a[0] + a[2] / 2, b[0] - b[2] / 2, a[1]
    c.path([(x0, y - 0.24), (x1, y - 0.24), (x1, y + 0.24), (x0, y + 0.24)], closed=True, color=None, fill=tint(GREY, 0.8), layer=FILL)
    for v in (y - 0.24, y + 0.24):
        c.segment((x0, v), (x1, v), color="muted", width=0.7)
    m, w = (x0 + x1) / 2, 0.36
    if sign is None:
        c.rounded_rect(m - 0.62, y - 0.2, m + 0.62, y + 0.2, 0.05, color="muted", width=0.8, dash="dashed", fill="white")
    elif sign:
        w = max(0.36, 0.115 * len(sign.replace("\\", "").replace("mathrm", "").replace("_", "").replace("{", "").replace("}", "")) + 0.18)
        c.rounded_rect(m - w, y - 0.21, m + w, y + 0.21, 0.05, color=colour, width=0.9, fill="white")
        c.label((m, y), sign, pos="center")
    if there:
        c.arrow((x0 + 0.1, y + 0.46), (x1 - 0.1, y + 0.46), color=colour, width=1.1)
        c.label((m, y + 0.5), there, pos="above", gap=2, color=colour)
    if back:
        c.arrow((x1 - 0.1, y - 0.46), (x0 + 0.1, y - 0.46), color=colour, width=1.1)
        c.label((m, y - 0.5), back, pos="below", gap=2, color=colour)


def mole_map(c, x, y, wide=13.0, w=2.7, h=1.5, values=None, signs=("M", r"N_\mathrm{A}"), there=(r"{\div}\,M", r"{\times}\,N_\mathrm{A}"),
             back=(r"{\times}\,M", r"{\div}\,N_\mathrm{A}"), names=None):
    """The map: grams on the left, moles in the middle, particles on the right. (x, y) is the left end of the map at its middle height,
    wide its whole width, w and h the size of a place. values gives {"m": ..., "n": ..., "N": ...} for the lower line of a place, as
    math. there and back are the words at the two arrows of the two roads; put "" for an arrow that is not walked. Gives the places."""
    values, names = values or {}, names or NAMES
    at = {}
    for s, u in zip("mnN", (x + w / 2, x + wide / 2, x + wide - w / 2), strict=True):
        at[s] = place(c, u, y, w, h, *names[s], values.get(s, ""), colour=MARK if s == "n" else GREY, strong=s == "n")
    road(c, at["m"], at["n"], signs[0], there[0], back[0])
    road(c, at["n"], at["N"], signs[1], there[1], back[1])
    return at


def words(c, x, y, lines, step=0.42, **how):
    """Lines of text under each other, the first at the height y."""
    for k, t in enumerate([lines] if isinstance(lines, str) else lines):
        c.text((x, y - step * k), STRUT + t, **how)


def turn_of(k):
    """A fixed turn for the k-th drawn molecule, in degrees."""
    return math.fmod(k * 137.5, 360)
