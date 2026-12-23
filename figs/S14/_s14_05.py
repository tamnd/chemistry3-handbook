"""Shared by the figures of S14, Chapter 5: the numbers of electronegativity, the measured dipole moments, the signs of the two
ends, the arrows of the bonds, water as flat balls, the balloon, the cup and its stream, and the colour maps.

Plus is red and minus is blue, as in the whole volume, and an arrow goes from the minus end to the plus end. Electronegativities
are those of Pauling's scale as read in the element pages of PubChem (refs/pubchem2026), and dipole moments are in debye.
"""

import csv
import math

import numpy as np
from _s14 import MARK, MINUS, PLUS, SHARED, page, pair
from _s14_04 import BAD, words
from chb.figlib import FILL, elements, tint
from chb.figlib import physics as ph

CHI = {"H": 2.20, "Li": 0.98, "Be": 1.57, "B": 2.04, "C": 2.55, "N": 3.04, "O": 3.44, "F": 3.98, "Na": 0.93, "Mg": 1.31, "Al": 1.61, "Si": 1.90,
       "P": 2.19, "S": 2.58, "Cl": 3.16, "K": 0.82, "Ca": 1.00, "Ga": 1.81, "Ge": 2.01, "As": 2.18, "Se": 2.55, "Br": 2.96, "Kr": 3.00, "Cu": 1.90, "I": 2.66,
       "Rb": 0.82, "Sr": 0.95, "In": 1.78, "Sn": 1.96, "Sb": 2.05, "Te": 2.1, "Xe": 2.60}
with open("data/P1/dipoles-1967/extract/dipoles.csv", encoding="utf-8") as _f:
    DIPOLE = {r["formula"]: float(r["dipole_D"]) for r in csv.DictReader(_f)}
WHOLE = 4.80                                       # debye, a whole plus and a whole minus 100 pm apart
WATER, OIL = "#7DB7DE", "#E0B84C"
ARROW = "#6D28D9"                                  # the arrow of a bond
RUBBER = "#C8553D"


def lean(a, b):
    """The difference of the electronegativities of two elements, with the sign plus when b pulls harder."""
    return round(CHI[b] - CHI[a], 2)


def share(d, pm):
    """The share of a whole charge that has moved, from the dipole moment in debye and the distance in pm."""
    return d / (WHOLE * pm / 100)


# ------------------------------------------------------------------------------------------ atoms, signs, arrows
def ball(c, p, symbol, r=0.34, show="symbol"):
    elements.atom(c, p, symbol, r, show)


def stick(c, p, q, order=1, width=1.6, gap=0.14, colour="ink"):
    """A bond from middle to middle. Draw it before the balls."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    v = (q - p) / np.hypot(*(q - p))
    w = np.array([-v[1], v[0]])
    for k in range(order):
        s = gap * (k - (order - 1) / 2) * w
        c.segment(p + s, q + s, color=colour, width=width)


def delta(c, p, sign, size="normalsize"):
    """A little plus or a little minus, in its colour."""
    c.label(p, rf"\delta{sign}", pos="center", color=PLUS if sign == "+" else MINUS, size=size)


def vec(c, p, q, colour=ARROW, width=1.9):
    c.arrow(p, q, color=colour, width=width)


def crossed(c, p, q, colour="#4B5563", width=1.9):
    """The other arrow of many school books: the tip at the minus end, and a small cross near the plus end p."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    v = (q - p) / np.hypot(*(q - p))
    w = np.array([-v[1], v[0]])
    c.arrow(p, q, color=colour, width=width)
    c.segment(p + 0.22 * v - 0.15 * w, p + 0.22 * v + 0.15 * w, color=colour, width=width)


def bond(c, x, y, a, b, order=1, far=1.6, r=0.38, signs=True, up=0.62):
    """Two balls with their signs above them, with the middle at (x, y). The signs come from the table."""
    p, q = (x - far / 2, y), (x + far / 2, y)
    stick(c, p, q, order)
    ball(c, p, a, r)
    ball(c, q, b, r)
    if signs:
        d = lean(a, b)
        assert abs(d) > 0.2, (a, b)
        delta(c, (p[0], y + up), "+" if d > 0 else "-")
        delta(c, (q[0], y + up), "-" if d > 0 else "+")
    return p, q


def water(c, p, turn=270, r=0.3, show="none", signs=False, bond=None, k=1.0):
    """A water molecule as flat balls: O at p, the two H on both sides of the direction `turn` in degrees, 104.5 degrees apart."""
    bond = bond or 1.12 * r
    ends = [np.asarray(p, float) + bond * np.array([math.cos(math.radians(turn + s)), math.sin(math.radians(turn + s))]) for s in (-52.25, 52.25)]
    for q in ends:
        ball(c, q, "H", 0.66 * r, show)
    ball(c, p, "O", r, show)
    if signs:
        out = np.array([math.cos(math.radians(turn)), math.sin(math.radians(turn))])
        delta(c, np.asarray(p, float) - (r + 0.3) * k * out, "-")
        for q in ends:
            v = (q - np.asarray(p, float)) / bond
            delta(c, q + (0.66 * r + 0.3) * k * v, "+")
    return ends


def dots(c, x, y, spread, n, seed, high=0.3, colour=SHARED, r=0.035):
    """n places where the pair is found, thick in the middle at (x, y) and thin outside. A picture, not a calculation."""
    g = np.random.default_rng(seed)
    done = 0
    while done < n:
        u, v = g.normal(0, 1, 2)
        if u * u + v * v > 4.4:
            continue
        c.circle((x + spread * u, y + high * v), r, n=12, color=None, fill=colour)
        done += 1


# ------------------------------------------------------------------------------------------ the stream
def cup(c, x, y, w=1.7, h=1.75, level=0.7, colour=WATER, name=""):
    """A paper cup with a hole in the middle of its bottom, which is at (x, y). level is the filled part of its height."""
    b = 0.36 * w                                   # half of the bottom
    t = 0.5 * w
    m = b + (t - b) * level
    c.polygon([(x - b, y), (x + b, y), (x + m, y + level * h), (x - m, y + level * h)], fill=tint(colour, 0.35), color=None)
    c.path([(x - 0.06, y), (x - b, y), (x - t, y + h), (x + t, y + h), (x + b, y), (x + 0.06, y)], color="ink", width=1.4)
    c.segment((x - t - 0.05, y + h), (x + t + 0.05, y + h), color="ink", width=2.0)
    if name:
        words(c, (x, y + 0.4 * h), name, size="footnotesize")


def stream(c, x, y0, y1, bend=0.0, start=None, w=0.11, colour=WATER, n=60, edge="#4B8DB8"):
    """A stream from (x, y0) down to y1. bend is how far to the right it is at y1, and it leaves its line at the height start.
    It gets thinner as it falls. Gives the place x at a height."""
    start = y0 if start is None else start

    def at(y):
        return x + bend * max(0.0, (start - y) / (start - y1)) ** 2

    ys = np.linspace(y0, y1, n)
    half = [w * (1 - 0.45 * (y0 - y) / (y0 - y1)) for y in ys]
    left = [(at(y) - h, y) for y, h in zip(ys, half, strict=True)]
    right = [(at(y) + h, y) for y, h in zip(ys, half, strict=True)]
    c.polygon(left + right[::-1], fill=tint(colour, 0.25), color=None)
    c.path(left, color=edge, width=0.6)
    c.path(right, color=edge, width=0.6)
    return at


def balloon(c, x, y, r=0.95, knot=-90, signs=0, name="", sign="-"):
    """A balloon with its knot in the direction `knot`, and signs on its side to the left."""
    a = math.radians(knot)
    u, w = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    o = np.array([x, y], float)
    pts = []
    for t in np.linspace(0, 2 * math.pi, 90, endpoint=False):
        k = 1 + 0.16 * max(0.0, math.cos(t)) ** 3
        pts.append(o + r * k * math.cos(t) * u + 0.93 * r * math.sin(t) * w)
    foot = o + 1.16 * r * u
    c.polygon([foot, foot + 0.17 * r * u + 0.12 * r * w, foot + 0.17 * r * u - 0.12 * r * w], fill=tint(RUBBER, 0.2), color="ink", width=0.8)
    c.polygon(pts, fill=tint(RUBBER, 0.35), color="ink", width=1.1)
    c.circle(o + r * np.array([-0.4, 0.45]), 0.13 * r, n=24, fill=tint("#FFFFFF", 0), color=None)
    for i in range(signs):
        t = math.radians(180 + 34 * (i - (signs - 1) / 2))
        q = o + 0.72 * r * np.array([math.cos(t), math.sin(t)])
        sign_at(c, q, sign)
    if name:
        words(c, (x, y), name, size="footnotesize")
    return foot


def sign_at(c, q, sign, s=0.11, colour=None, width=1.6):
    colour = colour or (PLUS if sign == "+" else MINUS)
    c.segment((q[0] - s, q[1]), (q[0] + s, q[1]), color=colour, width=width)
    if sign == "+":
        c.segment((q[0], q[1] - s), (q[0], q[1] + s), color=colour, width=width)


def tub(c, x, y, w=2.6, h=0.75, colour=WATER, level=0.4, edge="#4B8DB8"):
    """A tub from the front, with the middle of its bottom at (x, y)."""
    b, t = 0.42 * w, 0.5 * w
    m = b + (t - b) * level
    c.polygon([(x - b, y), (x + b, y), (x + m, y + level * h), (x - m, y + level * h)], fill=tint(colour, 0.35), color=None)
    c.path([(x - t, y + h), (x - b, y), (x + b, y), (x + t, y + h)], color="ink", width=1.3)


def rule(c, x, y0, y1):
    c.segment((x, y0), (x, y1), color="light", width=0.8)


# ------------------------------------------------------------------------------------------ the ruler of the school rule
def ruler(c, x0, x1, y, top=3.5, step=0.5, names=True, high=0.55):
    """A ruler for the difference from 0 to top with the borders 0.4 and 1.7. Gives the function from a difference to x."""
    def at(d):
        return x0 + (x1 - x0) * d / top

    zones = [(0, 0.4, "#6B7280", "nearly equal"), (0.4, 1.7, SHARED, "shared, polar"), (1.7, top, "#B45309", "ionic")]
    for a, b, ink, name in zones:
        c.path([(at(a), y), (at(b), y), (at(b), y + high), (at(a), y + high)], closed=True, fill=tint(ink, 0.8), color=None, layer=FILL)
        if names and name:
            words(c, ((at(a) + at(b)) / 2, y + high / 2), name if b - a > 0.5 else "equal", size="footnotesize", colour=ink)
    c.path([(at(0), y), (at(top), y), (at(top), y + high), (at(0), y + high)], closed=True, color="ink", width=1.0)
    for d in np.arange(0, top + 0.01, step):
        c.segment((at(d), y), (at(d), y - 0.13), color="ink", width=0.8)
        c.label((at(d), y - 0.13), f"{d:g}", pos="below", size="footnotesize", gap=1.5, tick=True)
    for d in (0.4, 1.7):
        c.segment((at(d), y), (at(d), y + high), color="ink", width=1.6)
    return at


# ------------------------------------------------------------------------------------------ the colour maps
TOP = 1.2                                          # volts: the colour is full from here on, one scale for all maps


def shade(v, top=TOP):
    """The colour of a potential: red for plus, blue for minus, white for zero. More volts, more colour."""
    k = min(1.0, abs(v) / top) ** 0.75
    a, ink = PLUS if v > 0 else MINUS, int
    return "#" + "".join(f"{round(255 + (ink(a[i:i + 2], 16) - 255) * k):02X}" for i in (1, 3, 5))


__all__ = ["ARROW", "BAD", "CHI", "DIPOLE", "MARK", "MINUS", "OIL", "PLUS", "RUBBER", "SHARED", "TOP", "WATER", "WHOLE", "ball", "balloon", "bond", "crossed",
           "cup", "delta", "dots", "lean", "page", "pair", "ph", "rule", "ruler", "shade", "share", "sign_at", "stick", "stream", "tub", "vec", "water", "words"]
