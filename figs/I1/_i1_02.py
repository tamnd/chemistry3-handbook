"""Shared by the figures of I1, Chapter 2: the ladders of the salts, the sums over a crystal and the drawing of ions.

Every height comes from the data set salt-ladders (data/I1/salt-ladders). The numbers that a figure prints are those of the
chapter, from the edition of 1982 that the chapter cites. `say` stops the drawing when the two are more than 2.6 kJ/mol apart.
"""

import importlib.util
import itertools
import math
import os

import numpy as np

from chb.figlib import elements as el
from chb.figlib import tint

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("salt_ladders", os.path.join(HERE, "..", "..", "data", "I1", "salt-ladders", "fetch.py"))
_data = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_data)

HEAT, ION = _data.heats(), _data.ions()                                         # kJ/mol at 25 °C
CELL = {row["salt"]: _data.estimate(row) for row in _data.read("cells.csv")}    # distance in pm, bare pull, Born and Lande
C, PATTERN = _data.C, _data.PATTERN
UP, DOWN = el.role("heat in"), el.role("heat out")
PULL, PUSH, MARK = "#1D4ED8", "#B3471B", "#0F6868"
WRONG = "#BE123C"
GOLD = "#F5C518"
# Sizes in pm that follow from 133 pm for the fluoride ion, see Section 2.5
SIZE = {"Li": 68.3, "Na": 98.7, "K": 134.4, "Rb": 148.7, "Cs": 176.8, "Mg": 73.7, "Ca": 103.5, "Sr": 118.1, "Ba": 135.5,
        "F": 133.0, "Cl": 180.3, "Br": 195.6, "I": 218.9, "O": 137.0, "Ag": 97.2, "Cu": 80.0}
STRUT = r"\strut "                                       # keeps the words of a row on one line


def lattice(salt):
    """The lattice enthalpy of a salt from its ladder, kJ/mol."""
    return _data.lattice(salt, HEAT, ION)


def say(value, printed, digits=1, slack=2.6):
    """The printed number as TeX. It must be near to the computed one."""
    assert abs(abs(value) - abs(printed)) <= slack, (value, printed)
    return f"{printed:.{digits}f}"


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def level(c, x, y, w, name="", pos="above", width=1.5, color="ink", dash="solid", gap=3, at=0.5, size="footnotesize", **kw):
    """One rung of a ladder from x to x + w, with a name in math."""
    c.segment((x, y), (x + w, y), width=width, color=color, dash=dash)
    if name:
        c.label((x + at * w, y), name, pos=pos, gap=gap, size=size, color=kw.get("ink", "ink"))


def step(c, x, y0, y1, words="", pos="right", width=1.9, at=0.5, gap=4, color=None, size="footnotesize", math=True):
    """An arrow from one height to the next, blue when energy goes in and brown when it comes out."""
    color = color or (UP if y1 > y0 else DOWN)
    c.arrow((x, y0), (x, y1), color=color, width=width)
    if words:
        (c.label if math else c.text)((x, y0 + at * (y1 - y0)), words, pos=pos, gap=gap, color=color, size=size)


def ion(c, x, y, s, r, charge=None, show="symbol", size="footnotesize"):
    """An ion as a ball with its symbol and charge."""
    q = {"F": -1, "Cl": -1, "Br": -1, "I": -1, "O": -2, "Mg": 2, "Ca": 2}.get(s, 1) if charge is None else charge
    el.atom(c, (x, y), s, r=r, show=show, charge=q, size=size)


def cut(c, x, y, r, box, colour, pale=0.35, line="muted"):
    """A disc at (x, y): the part inside the box (x0, y0, x1, y1) in its colour, the rest as a dashed outline."""
    t = np.linspace(0, 2 * math.pi, 181)
    ring = [(x + r * math.cos(a), y + r * math.sin(a)) for a in t]
    x0, y0, x1, y1 = box
    if x - r < x0 or x + r > x1 or y - r < y0 or y + r > y1:
        c.path(ring, color=line, width=0.6, dash="dashed")
    c.polygon([(min(max(u, x0), x1), min(max(v, y0), y1)) for u, v in ring], fill=tint(colour, pale), color="ink", width=0.7)


# ------------------------------------------------------------------------------------------------ sums over a crystal
def points(kind, n):
    """All ions of rock salt or caesium chloride out to n steps on each axis: the squared distances in units of the nearest
    distance, the sign of the pull (+1) or push (-1) on the ion in the middle, and the places."""
    k = np.arange(-n, n + 1)
    x, y, z = (a.ravel() for a in np.meshgrid(k, k, k))
    if kind == "NaCl":
        return x ** 2 + y ** 2 + z ** 2, np.where((x + y + z) % 2, 1, -1), (x, y, z)
    same = (x % 2 == y % 2) & (y % 2 == z % 2)                                 # half edges: all even or all odd
    x, y, z = x[same], y[same], z[same]
    return (x ** 2 + y ** 2 + z ** 2) / 3, np.where(x % 2, 1, -1), (x, y, z)


def cube(kind, n):
    """The sum in a cube of n steps with its border ions cut, in units of one pull at the nearest distance."""
    q, sign, xyz = points(kind, n)
    part = np.prod([np.where(abs(a) == n, 0.5, 1.0) for a in xyz], axis=0)
    ok = q > 0
    return float(np.sum(sign[ok] * part[ok] / np.sqrt(q[ok])))


CUBE = {n: cube("NaCl", n) for n in range(1, 11)}
assert [round(CUBE[n], 4) for n in (1, 2, 3, 4, 5)] == [1.4560, 1.7518, 1.7470, 1.7477, 1.7475]


def shells(reach):
    """Ball by ball: (radius in units of the nearest distance, count, sign, the sum so far) for whole ions of rock salt."""
    q, sign, _ = points("NaCl", reach)
    out, total = [], 0.0
    for k in range(1, reach ** 2 + 1):
        here = q == k
        if here.any():
            s = sign[here].sum()
            total += s / math.sqrt(k)
            out.append((math.sqrt(k), int(here.sum()), int(np.sign(s)), total))
    return out


# --------------------------------------------------------------------------------------------------- balls in space
def seen(p, turn=24, tilt=17):
    """A point in space on the page: (right, up, toward the reader)."""
    a, b = math.radians(turn), math.radians(tilt)
    x, y, z = p
    u, w = x * math.cos(a) + z * math.sin(a), z * math.cos(a) - x * math.sin(a)
    return u, y * math.cos(b) - w * math.sin(b), y * math.sin(b) + w * math.cos(b)


def solid(c, at, k, balls, lines=(), turn=24, tilt=17):
    """Balls [(place, symbol, charge, r, pale, show)] and lines [(place, place, colour, width)] around the point `at`, from
    back to front. k is the length of one unit in cm."""
    parts = []
    for p, s, q, r, pale, show in balls:
        x, y, z = seen(p, turn, tilt)
        parts.append((z, 1, (at[0] + k * x, at[1] + k * y, s, q, r, pale, show)))
    for p, q, colour, width in lines:
        a, b = np.array(seen(p, turn, tilt)), np.array(seen(q, turn, tilt))
        for i, j in itertools.pairwise(np.linspace(0, 1, 5)):
            u, v = a + i * (b - a), a + j * (b - a)
            parts.append(((u[2] + v[2]) / 2 - 1e-3, 0, (np.array(at) + k * u[:2], np.array(at) + k * v[:2], colour, width)))
    for _, what, d in sorted(parts, key=lambda t: t[:2]):
        if what == 0:
            c.segment(d[0], d[1], color=d[2], width=d[3])
        elif d[5]:
            c.circle(d[:2], d[4], fill=tint(el.colour(d[2]), 0.7), color="muted", width=0.5)
        else:
            el.atom(c, d[:2], d[2], r=d[4], show=d[6], charge=d[3])
