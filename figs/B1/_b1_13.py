"""Shared by the figures of B1, Chapter 13: the soup of six proteins and its game of four sieves, the gel, the peaks of a protein with many
protons, and the drawings of a protein with its properties, of a bead and of a gel.

    protein(c, "T", 2.0, 3.0, 0.5)               # T with its charge, its oily patches and the place for its partner
    x = gel(c, 1.0, 1.0, 0.8, 0.08, {...})       # lanes; a distance of d mm lies at the height top - 0.08 d
"""

import math

import numpy as np
from _b1 import MINUS, PLUS, PROTEIN, STRUT, badge, blob, tint

PROTON = 1.0073                                 # g/mol
# invented for the chapter: mg in the soup, large, plus charge, oily patches, holds the partner, kDa
SOUP = {"T": (30, 0, 1, 1, 1, 30.0), "A": (800, 1, 1, 1, 0, 110.0), "B": (1200, 0, 0, 1, 0, 26.6), "C": (900, 0, 1, 0, 0, 36.0),
        "D": (80, 0, 1, 1, 0, 31.2), "E": (1990, 1, 0, 0, 0, 150.0)}
SIEVES = ("size", "charge", "oil", "partner")
KEEP, LEAK, UNITS = 0.88, 0.02, 10000           # rule 1 of the game, and the units of T in the soup
START, SLOPE = 2.615, 0.035                     # log10 of the mass in kDa at the start line of the gel, and what it loses in 1 mm
LADDER = (250, 150, 100, 75, 50, 37, 25, 20, 15, 10)       # kDa
BLUE, GEL, GREY, PARTNER = "#1E40AF", "#EEF2F7", "#6B7280", "#B8860B"
SEED = {"T": 3, "A": 5, "B": 8, "C": 4, "D": 11, "E": 7, "K": 5, "N": 8, "M": 4, "L": 3}


def after(order):
    """The mg of the six proteins at the start and after each sieve of the order."""
    out = [{p: float(v[0]) for p, v in SOUP.items()}]
    for s in order:
        i = 1 + SIEVES.index(s)
        out.append({p: m * (KEEP if SOUP[p][i] == SOUP["T"][i] else LEAK) for p, m in out[-1].items()})
    return out


ORDER = ("charge", "oil", "partner", "size")
STEPS = after(ORDER)
BOOKS = [(sum(s.values()), UNITS * s["T"] / SOUP["T"][0]) for s in STEPS]        # mg of all protein, units
assert [round(m, 1) for m, _ in BOOKS] == [5000, 1656.6, 742.5, 34.8, 20.0] and round(100 * STEPS[-1]["T"] / BOOKS[-1][0]) == 90


def place(kda):
    """How far a chain runs in the gel, mm."""
    return (START - math.log10(kda)) / SLOPE


def mass(mm):
    return 10 ** (START - SLOPE * mm)


assert [round(place(m), 1) for m in (250, 50, 25, 10)] == [6.2, 26.2, 34.8, 46.1] and round(mass(34.0), 1) == 26.6


def peak(m, z):
    """m/z of a molecule with the mass m and z protons."""
    return (m + z * PROTON) / z


def words(c, p, t, color="mutedtext", pos="right", gap=3, **kw):
    c.text(p, STRUT + t, pos=pos, color=color, gap=gap, **kw)


def bar(c, x, y, w, h, color="ink", fill=None, width=0.7):
    """A rectangle with its lower left corner at (x, y)."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=fill, color=color, width=width)


def lines(c, p, rows, color="mutedtext", pos="right", gap=3, step=0.4):
    """Some rows of words, the middle of all at p."""
    for k, t in enumerate(rows):
        words(c, (p[0], p[1] + step * ((len(rows) - 1) / 2 - k)), t, color, pos, gap)


def radius(kda, s):
    """The radius of a folded protein in cm, when one of 30 kDa has s: the volume goes with the mass."""
    return s * (kda / 30) ** (1 / 3)


def body(c, name, x, y, r, colour=None, letter=True):
    """A folded protein with its letter. Gives the outline."""
    colour = colour or (PROTEIN if name == "T" else GREY)
    pts = blob(c, x, y, r, seed=SEED.get(name, 2), colour=colour, k=0.72, rough=0.08)
    if letter:
        c.text((x, y), STRUT + name, pos="center")
    return pts


def edge(pts, x, y, angle):
    """The point of the outline that lies in the direction of the angle, in degrees."""
    a = np.degrees(np.arctan2(pts[:, 1] - y, pts[:, 0] - x))
    return pts[np.argmin(np.abs((a - angle + 180) % 360 - 180))]


def diamond(c, x, y, r=0.13, colour=PARTNER):
    """The partner of T: a small molecule."""
    c.polygon([(x - r, y), (x, y + r), (x + r, y), (x, y - r)], fill=tint(colour, 0.25), color=colour, width=0.9)


def protein(c, name, x, y, s, turn=0.0, b=0.13, partner=False, letter=True, ground="#FFFFFF"):
    """One of the six with its properties: three charges, two oily patches, and for T a notch for the partner. s is the radius for 30 kDa."""
    _, _, plus, oil, hold, kda = SOUP[name]
    r = radius(kda, s)
    pts = body(c, name, x, y, r, letter=letter)
    for a in (95, 165, 235):
        badge(c, "plus" if plus else "minus", *edge(pts, x, y, a + turn), b)
    if oil:
        for a in (-65, -25) if hold else (-50, 0):
            badge(c, "oily", *edge(pts, x, y, a + turn), b)
    if hold:
        q = edge(pts, x, y, 35 + turn)
        n = (q - np.array([x, y])) / np.linalg.norm(q - np.array([x, y]))
        w = 0.42 * r
        p = q - 0.55 * w * n
        t = np.array([-n[1], n[0]])
        c.polygon([p, p + 0.62 * w * (n + t), p + 1.5 * w * n + 0.3 * w * t, p + 1.5 * w * n - 0.3 * w * t, p + 0.62 * w * (n - t)], fill=ground, color=None)
        c.path([p + 0.62 * w * (n + t), p, p + 0.62 * w * (n - t)], color=PROTEIN, width=0.9)
        if partner:
            diamond(c, *(p + 0.68 * w * n), 0.4 * w)
    return pts


def bead(c, x, y, r, a0=0.0, a1=360.0, fill="#F3EFE6", colour="#A8A29E", width=1.0):
    """A bead, or the piece of its edge from the angle a0 to a1, filled up to the middle."""
    if a1 - a0 >= 360:
        c.circle((x, y), r, fill=fill, color=colour, width=width)
        return
    t = np.radians(np.linspace(a0, a1, 40))
    pts = [(x + r * math.cos(u), y + r * math.sin(u)) for u in t]
    c.polygon([*pts, (x, y)], fill=fill, color=None)
    c.path(pts, color=colour, width=width)


def blue(share):
    """How dark a band is: all of the protein in the lane is 1. A dye goes flat for much protein."""
    return 1 - math.exp(-3.0 * share)


def band(c, x, y, w, share, thick=0.09):
    """A band with its middle at (x, y)."""
    k = 1 - blue(share)
    if k < 0.97:
        shade = "#" + "".join(f"{round(int(BLUE[i:i + 2], 16) * (1 - k) + int(GEL[i:i + 2], 16) * k):02X}" for i in (1, 3, 5))
        c.polygon([(x - w / 2, y - thick / 2), (x + w / 2, y - thick / 2), (x + w / 2, y + thick / 2), (x - w / 2, y + thick / 2)], fill=shade, color=None)


def lane(c, x, top, step, w, bands):
    """The bands of one lane: a list of (kDa, share)."""
    for kda, s in bands:
        band(c, x, top - step * place(kda), w, s)


def slab(c, x0, x1, top, step, length=50):
    """The gel, 50 mm long, with the start line at the height top."""
    c.polygon([(x0, top + 0.18), (x1, top + 0.18), (x1, top - step * length), (x0, top - step * length)], fill=GEL, color="#94A3B8", width=0.8)


def books(c, w, h, rows, names, unit_top, mg_top, ty=0.95):
    """Two rows of bars: the mg of all protein and the units, each with its number on the bar. The first row of names is the start."""
    half = (w - 2.6) / 2
    for k, (title, top, colour) in enumerate((("protein, mg", mg_top, GREY), ("activity, units", unit_top, PROTEIN))):
        x0 = 0.7 + k * (half + 1.2)
        high = h - 1.5 - ty
        words(c, (x0, ty + high + 0.8), title, "ink", gap=0)
        c.segment((x0, ty), (x0 + half, ty), color="ink", width=1.0)
        d = half / len(rows)
        for i, row in enumerate(rows):
            v = row[k]
            x = x0 + (i + 0.5) * d
            bar(c, x - 0.3 * d, ty, 0.6 * d, high * v / top, colour, tint(colour, 0.55 if i else 0.8))
            words(c, (x, ty + high * v / top), f"{v:,.0f}" if v >= 10000 else f"{v:.0f}", "ink", "above", 1)
            words(c, (x, ty), names[i], pos="below", gap=3)


def strokes(c, x0, w, y, h, lo, hi, values, colour, width=1.6):
    """Vertical lines on an axis from lo to hi, which begins at x0 and is w long. Gives the map of the axis."""
    def at(v):
        return x0 + w * (v - lo) / (hi - lo)
    for v in values:
        c.segment((at(v), y), (at(v), y + h), color=colour, width=width)
    return at


def axis(c, x0, w, y, lo, hi, ticks, label):
    """An axis for m/z."""
    c.segment((x0, y), (x0 + w, y), color="ink", width=1.0)
    for t in ticks:
        x = x0 + w * (t - lo) / (hi - lo)
        c.segment((x, y), (x, y - 0.1), color="ink", width=0.8)
        c.text((x, y - 0.08), str(t), pos="below", gap=3)
    words(c, (x0 + w / 2, y - 0.85), label, pos="center", gap=0)


__all__ = ["BLUE", "BOOKS", "GEL", "GREY", "KEEP", "LADDER", "LEAK", "MINUS", "ORDER", "PARTNER", "PLUS", "PROTON", "SIEVES", "SLOPE", "SOUP", "START",
           "STEPS", "UNITS", "after", "axis", "band", "bar", "bead", "blue", "body", "books", "diamond", "edge", "lane", "lines", "mass", "peak", "place",
           "protein", "radius", "slab", "strokes", "words"]
