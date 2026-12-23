"""Shared by the figures of I1, Chapter 11: the bands and the colours of the vapours, the ladders of the halogens, molecules in space.

The bands come from the data set halogen-spectra (data/I1/halogen-spectra). `seen` computes a colour from the light that is
left, with the matching curves of the eye as sums of bell curves. The heats are those of the edition of 1982 that the chapter cites. The numbers
that the text prints are checked here with an `assert`.
"""

import importlib.util
import math
import os

import numpy as np
from _i1_02 import DOWN, MARK, UP, WRONG, level, page, step

from chb.figlib import BACK as UNDER
from chb.figlib import FILL, FULL, WIDE, domains, models, tint
from chb.figlib import elements as el
from chb.figlib import physics as pl

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("halogen_spectra", os.path.join(HERE, "..", "..", "data", "I1", "halogen-spectra", "fetch.py"))
_data = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_data)

SMALL = "footnotesize"
X = ("F", "Cl", "Br", "I")
NAME = {"F": "fluorine", "Cl": "chlorine", "Br": "bromine", "I": "iodine", "At": "astatine"}
HUE = {"F": "#4D7C0F", "Cl": "#0F6868", "Br": "#B3471B", "I": "#6D28D9", "At": "#475569"}      # words and lines on white
BLUE, RED, GREY, GOLD, INK = "#1D4ED8", "#BE123C", "#6B7280", "#B45309", "ink"

# --------------------------------------------------------------------- bands
HC = 1239.84                                               # eV nm
TOP = {"F": 284.5, "Cl": 330.0, "Br": 415.0, "I": 525.0}   # nm
GAP = {x: HC / TOP[x] for x in X}
assert [f"{GAP[x]:.2f}" for x in X] == ["4.36", "3.76", "2.99", "2.36"]
ATOMS = {row["element"]: row for row in _data.read("atoms.csv")}
_curve = {x: _data.bands()[x + "2"] for x in X}


def band(x, w):
    """The cross section of the vapour X2 at the wavelength w (nm), in 1e-20 cm2; zero outside the table."""
    d = _curve[x]
    ws = sorted(d)
    return float(np.interp(w, ws, [d[v] for v in ws], left=0.0, right=0.0))


# --------------------------------------------------------------------- the eye
def _lobe(w, mid, left, right):
    return math.exp(-0.5 * ((w - mid) * (left if w < mid else right)) ** 2)


def _eye(w):
    return (1.056 * _lobe(w, 599.8, 0.0264, 0.0323) + 0.362 * _lobe(w, 442.0, 0.0624, 0.0374) - 0.065 * _lobe(w, 501.1, 0.0490, 0.0382),
            0.821 * _lobe(w, 568.8, 0.0213, 0.0247) + 0.286 * _lobe(w, 530.9, 0.0613, 0.0322),
            1.217 * _lobe(w, 437.0, 0.0845, 0.0278) + 0.681 * _lobe(w, 459.0, 0.0385, 0.0725))


_WAVES = range(380, 781, 5)
_EYE = np.array([_eye(w) for w in _WAVES])
_TO_RGB = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])
_WHITE = np.array([0.9505, 1.0, 1.089])


def _hex(xyz):
    rgb = np.clip(_TO_RGB @ xyz, 0, 1)
    rgb = np.where(rgb <= 0.0031308, 12.92 * rgb, 1.055 * rgb ** (1 / 2.4) - 0.055)
    return "#" + "".join(f"{round(255 * v):02X}" for v in rgb)


def seen(take):
    """The colour that is left of white light when take(w) is the absorbance at the wavelength w."""
    left = np.array([10 ** -take(w) for w in _WAVES])
    return _hex((left[:, None] * _EYE).sum(axis=0) / _EYE.sum(axis=0) * _WHITE)


# The bulbs are drawings. Their colours are set by hand, near to what `seen` gives for the bands: nearly white, a pale yellow green, a red
# brown and a violet. How dark a bulb looks depends on how much is in it.
VAPOUR = {"F": "#FCFCEF", "Cl": "#E3EC9A", "Br": "#B4552A", "I": "#8B4BB8"}


def rainbow(w):
    """A colour for the light of one wavelength, for the strip under a spectrum."""
    v = _TO_RGB @ np.array(_eye(min(max(w, 432), 640)))      # the hue of the two ends stays, only the light goes down
    v = np.clip(v - min(0, v.min()), 0, None)
    v = v / v.max() * min(1, 0.25 + 0.75 * min((w - 375) / 45, (725 - w) / 60, 1)) if v.max() > 0 else v
    return "#" + "".join(f"{round(255 * min(1, max(0, u)) ** 0.6):02X}" for u in v)


def strip(c, f, y0, y1, start=380, end=720, every=4):
    """The light that an eye sees, as a strip from the height y0 to y1 of the page over the wavelengths of the frame f."""
    for w in range(start, end, every):
        a, b = f(w, 0)[0], f(w + every, 0)[0] + 0.02
        c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], color=None, fill=rainbow(w + every / 2))


def bulb(c, x, y, r, gas, neck=0.55, crystals=0, line=1.1):
    """A closed round bulb with its middle at (x, y) and the vapour in the colour `gas`."""
    a0 = 14
    t = [math.radians(a) for a in range(90 + a0, 450 - a0 + 1, 4)]
    w = r * math.sin(math.radians(a0))
    ring = [(x + r * math.cos(a), y + r * math.sin(a)) for a in t]
    c.path([*ring, (x + w, y + r + neck), (x + w / 2, y + r + neck + 0.12), (x - w / 2, y + r + neck + 0.12), (x - w, y + r + neck)],
           closed=True, fill=gas, color="ink", width=line)
    for k in range(crystals):
        u = x + r * 0.13 * (k - (crystals - 1) / 2)
        v = y - math.sqrt(max(r * r - (u - x) ** 2, 0)) + 0.07 * r
        s = 0.055 * r
        c.polygon([(u - s, v), (u, v - s), (u + 1.3 * s, v), (u + 0.2 * s, v + 1.2 * s)], color="ink", width=0.3, fill="#2E2A3A")
    c.path([(x + 0.72 * r * math.cos(math.radians(a)), y + 0.72 * r * math.sin(math.radians(a))) for a in range(125, 171, 5)],
           color="white", width=2.0)


# --------------------------------------------------------------------- ladders and numbers, kJ/mol, edition of 1982
METAL = (107.3, 502.0)                                     # the metal to Na atoms, and to Na+
HALF = {"F": 78.99, "Cl": 121.679, "Br": 111.884, "I": 106.838}
TAKE = {"F": -334.4, "Cl": -354.8, "Br": -331.0, "I": -303.8}
LAST = {"F": -927.6, "Cl": -787.4, "Br": -751.4, "I": -700.1}
SALT = {"F": -573.6, "Cl": -411.2, "Br": -361.1, "I": -287.8}
for _x in X:
    assert abs(609.4 + HALF[_x] + TAKE[_x] + LAST[_x] - SALT[_x]) < 0.35, _x
AFFINITY = {"F": 328, "Cl": 349, "Br": 325, "I": 295, "At": 233}
VOLT = {"F": 2.889, "Cl": 1.360, "Br": 1.077, "I": 0.534}


# --------------------------------------------------------------------- typhoid
# Deaths from typhoid for each 100,000 people and year, 1900 to 1931: the deaths of each year and the population of its middle, from the data
# files of Phillips and others (2020), CC BY 4.0.
PITTSBURGH = (102, 84, 86, 93, 97, 96, 96, 108, 47, 22, 30, 21, 11, 17, 13, 9, 9, 11, 12, 10, 8, 7, 6, 4, 3, 3, 3, 2, 3, 2, 1, 1)
MILWAUKEE = (16, 18, 18, 15, 17, 14, 20, 18, 14, 17, 40, 17, 24, 13, 7, 4, 13, 6, 6, 3, 5, 5, 4, 3, 1, 1, 1, 1, 1, 0, 0, 0)
YEARS = range(1900, 1932)
assert len(PITTSBURGH) == len(MILWAUKEE) == len(YEARS)

# --------------------------------------------------------------------- signs
def text(c, x, y, words, color="ink", pos="center", gap=0, **kw):
    """Words at a point; "$...$" inside them is math."""
    c.text((x, y), words, pos=pos, gap=gap, color=color, **kw)


def label(c, x, y, words, color="ink", pos="right", gap=0, size=SMALL):
    c.text((x, y), words, pos=pos, gap=gap, color=color, size=size)


def lines(c, x, y, *words, step=0.42, pos="right", color="ink", size=SMALL):
    for i, w in enumerate(words):
        c.text((x, y - i * step), w, pos=pos, gap=0, color=color, size=size)


def card(c, x0, y0, x1, y1, color="muted", fill="white", r=0.12, width=0.7):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, layer=UNDER)


def box(c, x0, y0, x1, y1, color="muted", fill=None, width=0.8, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=width, fill=fill, **kw)


def area(c, f, pts, color, k=0.6):
    """A filled piece of a graph, without an edge."""
    c.path([f(*p) for p in pts], closed=True, color=None, fill=tint(color, k), layer=FILL)


def both(c, p, q, words="", color="muted", gap=3, pos="above", **kw):
    """A line with an arrow at each end."""
    c.arrow(p, q, color=color, width=0.7)
    c.arrow(q, p, color=color, width=0.7)
    if words:
        c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), words, pos=pos, gap=gap, color=color, size=SMALL, **kw)


def mix(a, b, k):
    p, q = ([int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in (a, b))
    return "#" + "".join(f"{round(u + k * (v - u)):02X}" for u, v in zip(p, q, strict=True))


def frame(c, xr, yr, where):
    return pl.Frame(c, xr, yr, box=where)


# --------------------------------------------------------------------- molecules in space
TETRA = np.array([(0, 1, 0), (math.sqrt(8 / 9), -1 / 3, 0), (-math.sqrt(2 / 9), -1 / 3, math.sqrt(2 / 3)), (-math.sqrt(2 / 9), -1 / 3, -math.sqrt(2 / 3))])


def molecule(c, atoms, bonds, lone=(), turn=0.0, tilt=0.0, scale=0.6, at=(0.0, 0.0), big=None, electrons=2):
    """Balls and sticks from places in angstroms: atoms [(symbol, place, charge or 0)], bonds [(i, j)], lone pairs [(atom, direction)]."""
    big = big or {}
    view = {"turn": turn, "tilt": tilt, "at": at, "scale": scale}
    c.fixed = 1.0
    parts = []
    r = [big.get(s, models.radius(s)) for s, *_ in atoms]
    p3 = [np.asarray(p, float) for _, p, *_ in atoms]
    spot = [models._place(p, turn, tilt, at, scale) for p in p3]
    for i, j in bonds:
        d = np.linalg.norm(p3[j] - p3[i])
        u, v = (models._place(p3[i] + s * (p3[j] - p3[i]), turn, tilt, at, scale)[0] for s in (0.9 * r[i] / d, 1 - 0.9 * r[j] / d))
        parts.append(((spot[i][1] + spot[j][1]) / 2, lambda u=u, v=v: c.segment(u, v, width=1.3)))
    for i, d in lone:
        parts.append(domains.lobe(c, p3[i], np.asarray(d, float) / np.linalg.norm(d), view, electrons))
    for i, (s, *_) in enumerate(atoms):
        p, z, f = spot[i]
        rr = scale * f * r[i]
        hidden = any(j != i and spot[j][1] > z and np.linalg.norm(spot[j][0] - p) < scale * spot[j][2] * r[j] + 0.4 * rr for j in range(len(atoms)))
        show = "none" if hidden else "symbol" if rr >= 0.2 else "mark" if el.element(s).mark else "none"
        parts.append((z, lambda p=p, rr=rr, s=s, show=show: el.atom(c, p, s, rr, show)))
    models._paint(parts)


def oxoacid(n, centre="Cl", hydrogens=1, bare=1.45, held=1.65, rest=None):
    """The atoms, bonds and lone pairs of an acid with n bare oxygens round `centre`, on the corners of a tetrahedron."""
    lone = 4 - n - hydrogens if rest is None else rest
    way = list(TETRA)
    atoms, bonds, free = [(centre, (0, 0, 0))], [], []
    order = [1, 0, 2, 3]
    for k in range(hydrogens):
        d = way[order[k]]
        atoms.append(("O", held * d))
        bonds.append((0, len(atoms) - 1))
        side = np.array([0, 1, 0]) if k == 0 else np.array([1, 0, 0.2])
        side = side - np.dot(side, d) * d
        h = held * d + 0.97 * (0.26 * d + 0.966 * side / np.linalg.norm(side))
        atoms.append(("H", h))
        bonds.append((len(atoms) - 2, len(atoms) - 1))
    for k in range(hydrogens, hydrogens + n):
        atoms.append(("O", bare * way[order[k]]))
        bonds.append((0, len(atoms) - 1))
    for k in range(hydrogens + n, hydrogens + n + lone):
        free.append((0, way[order[k]]))
    return atoms, bonds, free


__all__ = ["AFFINITY", "ATOMS", "BLUE", "DOWN", "FILL", "FULL", "GAP", "GOLD", "GREY", "HALF", "HC", "HUE", "INK", "LAST", "MARK", "METAL", "MILWAUKEE", "NAME", "PITTSBURGH", "RED", "SALT",
           "SMALL", "TAKE", "TETRA", "TOP", "UNDER", "UP", "VAPOUR", "VOLT", "WIDE", "WRONG", "X", "YEARS", "area", "band", "both", "box", "bulb", "card",
           "domains", "el", "frame", "label", "level", "lines", "math", "mix", "models", "molecule", "np", "oxoacid", "page", "pl", "rainbow", "seen",
           "step", "strip", "text", "tint"]
