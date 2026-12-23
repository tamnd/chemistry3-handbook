"""Shared by the figures of E1 Chapter 3, Teeth: the outline of a tooth, the ions of its mineral, the cell of apatite from
measured crystals, and the drawn curve of the pH after sugar.

The curve goes through three points that a study gives in words (mankar2024): 7.0 at the start, 5.1 after 7 minutes, 5.5 crossed at minute 12. The form
between them is ours: a half parabola down, and then a slow way back.
"""

import csv
import math
from pathlib import Path

from _e1 import tint

from chb.figlib import FILL

STRUT = r"\strut "
ENAMEL, DENTINE, PULP, GUM, FILM = "#64748B", "#B7791F", "#BE123C", "#DB6B7A", "#15803D"
CALCIUM, PHOSPHATE, HYDROXIDE, FLUORIDE, ACID = "#86198F", "#B45309", "#1D4ED8", "#15803D", "#BE123C"
WATER = "#0284C7"

# ---- the measured table of 1977
TABLE = [(float(r["ph"]), float(r["calcium_mmol_l"]), float(r["phosphorus_mmol_l"]))
         for r in csv.DictReader(open(Path(__file__).parents[2] / "data/E1/apatite-solubility-1977/extract/table8.csv", encoding="utf-8"))]
assert len(TABLE) == 9 and TABLE[2][:2] == (5.411, 0.718)

# ---- the curve after sugar


def dip(t):
    """How far the pH is below 7.0, t minutes after the sugar."""
    if t <= 0:
        return 0.0
    if t < 7:
        return 1.9 * (1 - (1 - t / 7) ** 2)
    return 1.9 / (1 + ((t - 7) / 12.07) ** 1.5)


def film_ph(t, sugar=(0.0,)):
    """The pH in the film at the time t, with sugar at the times given. The falls do not add: the deepest one counts."""
    return 7.0 - max(dip(t - s) for s in sugar)


BELOW = 12 - 7 * (1 - math.sqrt(1 - 1.5 / 1.9))             # minutes under pH 5.5 after one sugar
assert round(BELOW, 1) == 8.2 and round(film_ph(12), 1) == 5.5


def minutes_below(times):
    """Minutes under pH 5.5 for sugar at the times given, in minutes."""
    times = sorted(times)
    return sum(min(b - a, BELOW) for a, b in zip(times, times[1:])) + BELOW


assert (round(minutes_below([0] * 10), 1), round(minutes_below([15 * k for k in range(10)])), round(minutes_below(list(range(10))))) == (8.2, 82, 17)


# ---- shapes
def smooth(pts, closed=False, n=8):
    """A smooth line through the points (Catmull and Rom)."""
    m = len(pts)
    out = []
    for i in range(m if closed else m - 1):
        p = [pts[(i + k) % m] if closed else pts[min(max(i + k, 0), m - 1)] for k in (-1, 0, 1, 2)]
        for j in range(n):
            t = j / n
            out.append(tuple(0.5 * (2 * p[1][d] + (p[2][d] - p[0][d]) * t + (2 * p[0][d] - 5 * p[1][d] + 4 * p[2][d] - p[3][d]) * t * t
                                    + (3 * p[1][d] - p[0][d] - 3 * p[2][d] + p[3][d]) * t ** 3) for d in (0, 1)))
    return out if closed else [*out, pts[-1]]


CROWN = [(-1.0, 0.0), (-1.25, 0.8), (-1.2, 1.7), (-0.95, 2.35), (-0.6, 2.55), (-0.25, 2.3), (0.0, 2.15), (0.25, 2.3), (0.6, 2.55), (0.95, 2.35), (1.2, 1.7),
         (1.25, 0.8), (1.0, 0.0)]
CORE = [(-1.0, 0.0), (-0.98, 0.8), (-0.86, 1.5), (-0.62, 1.95), (-0.3, 1.8), (0.0, 1.65), (0.3, 1.8), (0.62, 1.95), (0.86, 1.5), (0.98, 0.8), (1.0, 0.0)]
ROOTS = [(1.0, 0.0), (1.0, -1.0), (0.85, -2.1), (0.66, -2.65), (0.48, -2.1), (0.28, -1.15), (0.0, -0.8), (-0.28, -1.15), (-0.48, -2.1), (-0.66, -2.65),
         (-0.85, -2.1), (-1.0, -1.0), (-1.0, 0.0)]
PULPS = [(-0.42, 1.05), (0.0, 0.85), (0.42, 1.05), (0.52, 0.5), (0.45, -0.1), (0.62, -1.1), (0.66, -2.4), (0.5, -1.2), (0.2, -0.45), (0.0, -0.35),
         (-0.2, -0.45), (-0.5, -1.2), (-0.66, -2.4), (-0.62, -1.1), (-0.45, -0.1), (-0.52, 0.5)]


def tooth(c, x, y, s=1.0, inside=True, roots=True, gum=False):
    """A molar with the middle of its neck at (x, y): the crown is 2.55 s high and the roots go 2.65 s down."""
    at = lambda pts: [(x + s * u, y + s * v) for u, v in pts]
    if gum:
        for k in (-1, 1):
            top = smooth([(1.0, 0.05), (1.22, 0.24), (1.55, 0.12), (1.9, -0.35), (2.05, -1.5)])
            c.path([(x + k * s * u, y + s * v) for u, v in [*top, (1.0, -1.5)]], closed=True, color=GUM, width=0.8, fill=tint(GUM, 0.6), layer=FILL)
    crown, core = smooth(CROWN), smooth(CORE)
    if roots:
        c.path(at(core + smooth(ROOTS)[1:]), closed=True, color=DENTINE if inside else "muted", width=0.9, fill=tint(DENTINE, 0.62 if inside else 0.85), layer=FILL)
    c.path(at(crown + core[::-1]) if inside else at(crown + [(0.5, -0.12), (0, -0.16), (-0.5, -0.12)]), closed=True, color=ENAMEL, width=1.0,
           fill=tint(ENAMEL, 0.72 if inside else 0.93), layer=FILL)
    if inside:
        c.path(at(smooth(PULPS, closed=True)), closed=True, color=PULP, width=0.7, fill=tint(PULP, 0.6), layer=FILL)


def block(c, x0, y0, x1, y1, words="", colour=ENAMEL, pale=0.75):
    """A piece of enamel or another layer, as a coloured field."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=0.8, fill=tint(colour, pale), layer=FILL)
    if words:
        c.text(((x0 + x1) / 2, (y0 + y1) / 2), STRUT + words, pos="center")


IONS = {"Ca": (r"\mathrm{Ca^{2+}}", CALCIUM, 0.35), "PO4": (r"\mathrm{PO_4^{3-}}", PHOSPHATE, 0.41), "OH": (r"\mathrm{OH^-}", HYDROXIDE, 0.32),
        "F": (r"\mathrm{F^-}", FLUORIDE, 0.26), "H": (r"\mathrm{H^+}", ACID, 0.26), "HPO4": (r"\mathrm{HPO_4^{2-}}", PHOSPHATE, 0.46),
        "H2PO4": (r"\mathrm{H_2PO_4^-}", PHOSPHATE, 0.5), "H2O": (r"\mathrm{H_2O}", WATER, 0.3)}


def ion(c, p, kind, label=True, r=None):
    """An ion of the chapter as a ball with its formula."""
    words, colour, size = IONS[kind]
    c.circle(p, r or size, fill=tint(colour, 0.78), color=colour, width=0.8)
    if label:
        c.label(p, words, pos="center", size="footnotesize", tick=True)


# ---- the crystal, from the measured cells (P 63/m)
CELLS = {"OH": (9.4166, 6.8745, {"Ca1": (0.66667, 0.33333, 0.00144), "Ca2": (-0.00657, 0.24706, 0.25), "P": (0.3686, 0.39866, 0.25), "O1": (0.485, 0.3289, 0.25),
                                 "O2": (0.4649, 0.5871, 0.25), "O3": (0.258, 0.3435, 0.0703), "X": (0.0, 0.0, 0.1979)}),
         "F": (9.3973, 6.8782, {"X": (0.0, 0.0, 0.25)})}


def orbit(p):
    """All places in one cell that the symmetry makes from one."""
    x, y, z = p
    first = [(x, y, z), (-y, x - y, z), (-x + y, -x, z), (-x, -y, z + 0.5), (y, -x + y, z + 0.5), (x - y, x, z + 0.5)]
    out = []
    for q in first + [(-a, -b, -d) for a, b, d in first]:
        q = tuple(round(v % 1.0, 5) % 1.0 for v in q)
        if not any(all(min(abs(a - b), 1 - abs(a - b)) < 2e-3 for a, b in zip(q, o)) for o in out):
            out.append(q)
    return out


APATITE = [(name, q) for name, p in CELLS["OH"][2].items() if name != "X" for q in orbit(p)]
assert {k: sum(n == k for n, _ in APATITE) for k in ("Ca1", "Ca2", "P", "O1", "O2", "O3")} == {"Ca1": 4, "Ca2": 6, "P": 6, "O1": 6, "O2": 6, "O3": 12}


def place(q, a=9.4166, h=6.8745):
    """The position of a point of the cell in angstrom."""
    x, y, z = q
    return a * (x - y / 2), a * y * math.sqrt(3) / 2, h * z


VOLUME = 9.4166 ** 2 * math.sqrt(3) / 2 * 6.8745
assert round(VOLUME, 1) == 527.9 and round(2 * 502.3 / (VOLUME * 0.602214), 2) == 3.16


# ---- the balance of the pure mineral at 37 degrees C, with the constants of mcdowell1977 and activities by Davies
def balance(calcium, phosphate, strength=0.05):
    """The pH at which water with these amounts (mmol/L) neither takes mineral nor gives it."""
    root = math.sqrt(strength)
    act = lambda z: 10 ** (-0.5237 * z * z * (root / (1 + root) - 0.3 * strength))
    k1, k2, k3, kw = 10 ** -2.196, 10 ** -7.185, 10 ** -12.19, 10 ** -13.62
    lo, hi = 3.0, 9.0
    for _ in range(60):
        ph = (lo + hi) / 2
        h = 10 ** -ph
        x = phosphate / 1000 / (h / k1 + 1 / act(1) + k2 / h / act(2) + k2 * k3 / h / h / act(3))
        product = 5 * math.log10(calcium / 1000 * act(2)) + 3 * math.log10(x * k2 * k3 / h / h) + math.log10(kw / h)
        lo, hi = (lo, ph) if product > math.log10(2.35e-59) else (ph, hi)
    return lo


assert [round(balance(x, 4 * x), 1) for x in (0.5, 1, 2)] == [5.7, 5.3, 5.0]
