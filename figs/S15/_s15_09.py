"""Shared by the figures of S15, Chapter 9: glasses and windows with dots, a measuring flask, a row of cups, the numbers of the invented
label, and a place and a road of the map of Chapter 3. All lengths are in centimetres on the page, after page().

A dot is a dissolved particle, and the water is a light blue ground with no molecules in it. The places of the dots are chosen by a
program from a fixed seed, so that they lie apart and the picture is the same each time.
"""

import csv
import math
import random
from pathlib import Path

import yaml
from _s15 import GREY, MARK, STRUT, WATER

from chb.figlib import FILL, tint

ROOT = Path(__file__).resolve().parents[2]
WALL = {"H": 1.008, "C": 12.01, "N": 14.01, "O": 16.00, "F": 19.00, "Na": 22.99, "Mg": 24.31, "S": 32.06, "Cl": 35.45, "K": 39.10, "Ca": 40.08,
        "Cu": 63.55, "As": 74.92, "Cd": 112.4, "Ba": 137.3, "Hg": 200.6, "Pb": 207.2}      # the numbers on the tiles, four digits
_ROWS = {r["symbol"]: r for r in yaml.safe_load((ROOT / "elements.yaml").read_text(encoding="utf-8"))}
for _s, _m in WALL.items():
    assert abs(float(_ROWS[_s]["weight"]["abridged"]) - _m) < 0.0005 * _m, _s
N_A = 6.02e23
DOT = "#B45309"
PLUS, MINUS = "#FDE9C8", "#1F2937"                # a light dot has a plus charge, a dark dot a minus charge


def molar(atoms):
    """The molar mass of a formula, given as {"H": 2, "O": 1}."""
    return sum(WALL[s] * n for s, n in atoms.items())


SALT, SUGAR = molar({"Na": 1, "Cl": 1}), molar({"C": 12, "H": 22, "O": 11})
# The invented label: key, formula, name, milligrams in each litre, atoms, charge
LABEL = [("HCO3", r"\mathrm{HCO_3^-}", "hydrogencarbonate", 244, {"H": 1, "C": 1, "O": 3}, -1), ("Ca", r"\mathrm{Ca^{2+}}", "calcium", 60, {"Ca": 1}, 2),
         ("SO4", r"\mathrm{SO_4^{2-}}", "sulfate", 48, {"S": 1, "O": 4}, -2), ("Na", r"\mathrm{Na^+}", "sodium", 23, {"Na": 1}, 1),
         ("Cl", r"\mathrm{Cl^-}", "chloride", 20, {"Cl": 1}, -1), ("Mg", r"\mathrm{Mg^{2+}}", "magnesium", 18, {"Mg": 1}, 2),
         ("K", r"\mathrm{K^+}", "potassium", 4, {"K": 1}, 1)]
MMOL = {k: mg / molar(a) for k, _, _, mg, a, _ in LABEL}


def rows_of(name):
    """The rows of a table of the repository, such as "P2/sea-water-reference/extract/ions.csv"."""
    with (ROOT / "data" / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def words(c, x, y, lines, step=0.42, **how):
    """Lines of text under each other, the first at the height y."""
    for k, t in enumerate([lines] if isinstance(lines, str) else lines):
        c.text((x, y - step * k), STRUT + t, **how)


# ------------------------------------------------------------------------------------------------------------------ dots
def spread(n, x0, y0, x1, y1, seed=1, out=None, have=()):
    """n places in a rectangle that lie apart from each other. out = (x0, y0, x1, y1) is a rectangle in which no place may lie, have are
    places that are taken already."""
    rnd, pts = random.Random(seed), list(have)
    for _ in range(n):
        best, far = None, -1.0
        for _ in range(60):
            p = (rnd.uniform(x0, x1), rnd.uniform(y0, y1))
            if out and out[0] < p[0] < out[2] and out[1] < p[1] < out[3]:
                continue
            d = min((math.dist(p, q) for q in pts), default=9.0)
            if d > far:
                best, far = p, d
        pts.append(best)
    return pts[len(have):]


def dots(c, pts, r=0.09, fill=DOT):
    for p in pts:
        c.circle(p, r, width=0.5, fill=fill)


def tank(c, x, y, w, h, level):
    """A glass with straight sides, the middle of its foot at (x, y). level is the height of the liquid in cm."""
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level), (x - w / 2, y + level)], closed=True, color=None, fill=tint(WATER, 0.86), layer=FILL)
    c.segment((x - w / 2, y + level), (x + w / 2, y + level), color=WATER, width=0.9)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=1.3)


def tank_dots(c, x, y, w, h, level, n, seed=1, r=0.09):
    """A glass with n dots in its liquid."""
    tank(c, x, y, w, h, level)
    m = r + 0.09
    dots(c, spread(n, x - w / 2 + m, y + m, x + w / 2 - m, y + level - m, seed), r)


def window(c, x, y, a, n, seed=1, r=0.1, name=""):
    """A square window of the edge a with n dots, its lower left corner at (x, y), and a name under it."""
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, width=1.1, fill=tint(WATER, 0.86))
    m = r + 0.1
    dots(c, spread(n, x + m, y + m, x + a - m, y + a - m, seed), r)
    if name:
        c.text((x + a / 2, y - 0.36), STRUT + name)


# --------------------------------------------------------------------------------------------------------------- vessels
def _half(v, h):
    """Half of the width of a measuring flask of the height h, at the height v."""
    r, mid, neck = 0.3 * h, 0.27 * h, 0.07 * h
    ball = math.sqrt(max(0.0, r * r - (v - mid) ** 2))
    return ball if v < mid else max(neck, ball)


RING = 0.8                                        # the place of the ring, as a part of the height


def flask(c, x, y, h, level=RING, stopper=False, colour=WATER):
    """A measuring flask with the middle of its foot at (x, y) and a ring at 0.8 of its height. level is the height of the liquid as a
    part of h, or 0."""
    def side(top):
        v = [top * h * i / 60 for i in range(61)]
        return [(x + _half(t, h), y + t) for t in v] + [(x - _half(t, h), y + t) for t in reversed(v)]

    if level:
        c.path(side(level), closed=True, color=None, fill=tint(colour, 0.8), layer=FILL)
        b = _half(level * h, h)
        c.segment((x - b, y + level * h), (x + b, y + level * h), color=colour, width=0.9)
    pts = side(1.0)
    c.path([*pts[61:], *pts[:61]], width=1.2)
    b = _half(RING * h, h)
    c.segment((x - b - 0.09, y + RING * h), (x + b + 0.09, y + RING * h), color="#1D4ED8", width=1.4)
    if stopper:
        c.path([(x - 0.08 * h, y + h), (x + 0.08 * h, y + h), (x + 0.1 * h, y + 1.09 * h), (x - 0.1 * h, y + 1.09 * h)], closed=True, width=0.9, fill=tint("ink", 0.7))


def tumbler(c, x, y, w, h, level, colour=WATER):
    """A drinking glass with the middle of its foot at (x, y). level is the part of its height."""
    a, b = 0.4 * w, 0.5 * w
    t = a + (b - a) * level
    c.path([(x - a, y), (x + a, y), (x + t, y + level * h), (x - t, y + level * h)], closed=True, color=None, fill=tint(colour, 0.8), layer=FILL)
    c.segment((x - t, y + level * h), (x + t, y + level * h), color=colour, width=0.8)
    c.path([(x - b, y + h), (x - a, y), (x + a, y), (x + b, y + h)], width=1.2)


def cup(c, x, y, w=1.3, h=1.5, words_in="", level=0.6):
    """A white cup with the middle of its foot at (x, y). A thin line shows where the liquid stands."""
    a, b = 0.36 * w, 0.5 * w
    c.path([(x - b, y + h), (x - a, y), (x + a, y), (x + b, y + h)], closed=True, width=1.1, fill="white")
    if level:
        t = a + (b - a) * level
        c.segment((x - t, y + level * h), (x + t, y + level * h), color="muted", width=0.7, dash="dashed")
    if words_in:
        c.text((x, y + 0.3 * h), STRUT + words_in)


def hop(c, x0, x1, y, high=0.55, words_on="", colour=MARK):
    """An arrow in a bow from (x0, y) to (x1, y), with words over it."""
    pts = [(x0 + (x1 - x0) * k / 16, y + high * 4 * (k / 16) * (1 - k / 16)) for k in range(17)]
    c.path(pts, color=colour, width=1.0, arrow="->")
    if words_on:
        c.text(((x0 + x1) / 2, y + high + 0.05), words_on, pos="above", gap=1, color=colour)


def heap(c, x, y, w, h, colour="#9CA3AF", k=0.82):
    """A heap of powder with the middle of its foot at (x, y)."""
    c.path([(x + w / 2 * u, y + h * (1 - abs(u) ** 1.7)) for u in [i / 12 - 1 for i in range(25)]], closed=True, width=0.7, fill=tint(colour, k))
    for u, v in ((-0.5, 0.25), (-0.2, 0.55), (0.1, 0.25), (0.3, 0.5), (0.55, 0.2), (0.02, 0.78), (-0.28, 0.2)):
        c.circle((x + u * w / 2, y + v * h), 0.022, n=8, color=None, fill="muted")


def drop(c, x, y, s=0.2, colour=DOT):
    """A falling drop with its middle at (x, y)."""
    pts = [(x + s * math.cos(math.radians(a)), y + s * math.sin(math.radians(a))) for a in range(150, 391, 12)]
    c.path([(x, y + 2.1 * s), *pts], closed=True, width=0.7, fill=tint(colour, 0.35))


# --------------------------------------------------------------------------------------------------- the map of Chapter 3
def place(c, x, y, w, h, name, sign, colour=GREY, strong=False):
    """A place of the map with its middle at (x, y): its name and its sign. Gives (x, y, w, h)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.16, color=colour, width=1.6 if strong else 0.9, fill=tint(colour, 0.84 if strong else 0.93))
    c.text((x, y), STRUT + f"{name} ${sign}$")
    return x, y, w, h


def road(c, a, b, sign, there, back, colour=MARK):
    """A road between two places of the map, side by side or one above the other (a above b). `there` stands at the arrow from a to b,
    `back` at the arrow from b to a."""
    if abs(a[1] - b[1]) < 0.01:
        x0, x1, y = a[0] + a[2] / 2, b[0] - b[2] / 2, a[1]
        c.path([(x0, y - 0.24), (x1, y - 0.24), (x1, y + 0.24), (x0, y + 0.24)], closed=True, color="muted", width=0.6, fill=tint(GREY, 0.8), layer=FILL)
        m = ((x0 + x1) / 2, y)
        c.arrow((x0 + 0.1, y + 0.46), (x1 - 0.1, y + 0.46), color=colour, width=1.1)
        c.arrow((x1 - 0.1, y - 0.46), (x0 + 0.1, y - 0.46), color=colour, width=1.1)
        c.label((m[0], y + 0.5), there, pos="above", gap=2, color=colour)
        c.label((m[0], y - 0.5), back, pos="below", gap=2, color=colour)
    else:
        x, y1, y0 = a[0], a[1] - a[3] / 2, b[1] + b[3] / 2
        c.path([(x - 0.24, y0), (x + 0.24, y0), (x + 0.24, y1), (x - 0.24, y1)], closed=True, color="muted", width=0.6, fill=tint(GREY, 0.8), layer=FILL)
        m = (x, (y0 + y1) / 2)
        c.arrow((x + 0.46, y1 - 0.1), (x + 0.46, y0 + 0.1), color=colour, width=1.1)
        c.arrow((x - 0.46, y0 + 0.1), (x - 0.46, y1 - 0.1), color=colour, width=1.1)
        c.label((x + 0.5, m[1]), there, pos="right", gap=2, color=colour)
        c.label((x - 0.5, m[1]), back, pos="left", gap=2, color=colour)
    w = 0.36 if len(sign) < 3 else 0.5
    c.rounded_rect(m[0] - w, m[1] - 0.23, m[0] + w, m[1] + 0.23, 0.05, color=colour, width=0.9, fill="white")
    c.label(m, sign, pos="center")


__all__ = ["DOT", "GREY", "LABEL", "MARK", "MINUS", "MMOL", "N_A", "PLUS", "RING", "SALT", "STRUT", "SUGAR", "WALL", "WATER", "cup", "dots", "drop",
           "flask", "heap", "hop", "molar", "place", "road", "rows_of", "spread", "tank", "tank_dots", "tumbler", "window", "words"]
