"""Shared by the figures of E1 Chapter 12: grains, tablets, a glass, a person, and the curves of a substance in the blood.

The active ingredient is dark red in every figure and has a dot or a pattern of its own. Helpers are pale brown, a coat is violet.
No figure shows a brand, a dose for a person or a tablet that somebody breaks. All curves are computed for a substance with no name.
"""

import csv
import math
import os

from _e1 import SOLID, WATER, polar

from chb.figlib import BACK, FILL, MAIN, tint

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STRUT = r"\strut "

ACTIVE = "#9F1239"       # the active ingredient, and each amount of it
HELPER = "#D9C7A0"       # filler and other helpers
SWELL = "#5E8FA8"        # the helper that swells
COAT = "#5B3E8C"         # a coat
SKIN = "#EADCCB"         # a person
EDGE = "#8A7A5C"         # the edge of a grain
BAND = "#0F6868"         # a band in which a substance helps
GLASS = "#6B7280"


def rows(path):
    """The rows of a data extract. path is written as a whole string in the program, from the root of the repository."""
    with open(os.path.join(ROOT, path)) as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def words(c, x, y, text, pos="center", **kw):
    """Words at (x, y) on a common line, with no gap."""
    c.text((x, y), STRUT + text, pos=pos, gap=kw.pop("gap", 0), **kw)


def block(c, x0, y0, x1, y1, **kw):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, **kw)


def ellipse(p, a, b, a0=0, a1=360, n=72):
    return [(p[0] + a * math.cos(math.radians(a0 + (a1 - a0) * k / n)), p[1] + b * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def rod(p, angle, length, r):
    """A rod with round ends, as a closed line."""
    q = polar(p, angle, length)
    return [polar(q, angle - 90 + 9 * k, r) for k in range(21)] + [polar(p, angle + 90 + 9 * k, r) for k in range(21)]


def union(c, shapes, fill, colour="ink", width=0.8, layer=MAIN):
    """Closed shapes that overlap, drawn as one shape: the outline of all first, then the inside of all."""
    for s in shapes:
        c.path(s, closed=True, color=colour, width=2 * width, fill=colour, layer=layer)
    for s in shapes:
        c.path(s, closed=True, color=None, fill=fill, layer=layer)


def hashed(i, j, k=0):
    """A fixed number between 0 and 1 for a place of a lattice, the same on every machine."""
    v = math.sin(12.9898 * i + 78.233 * j + 37.719 * k) * 43758.5453
    return v - math.floor(v)


def grains(inside, box, step=0.42, shake=0.3, shrink=0.93, seed=0):
    """A mosaic of grains in the box (x0, y0, x1, y1): six-sided cells whose corners are shaken. Only cells that lie inside
    are kept. Gives (middle, corners, number) for each."""
    x0, y0, x1, y1 = box
    a, h = step / math.sqrt(3), step * math.sqrt(3) / 2
    out, n = [], 0
    for j in range(int((y1 - y0) / h) + 2):
        for i in range(int((x1 - x0) / step) + 2):
            p = (x0 + step * (i + 0.5 * (j % 2)), y0 + h * j)
            ring = []
            for k in range(6):
                q = polar(p, 30 + 60 * k, a)
                key = (round(q[0] / 0.05), round(q[1] / 0.05))
                ring.append((q[0] + shake * a * (hashed(*key, seed) - 0.5) * 1.6, q[1] + shake * a * (hashed(*key, seed + 1) - 0.5) * 1.6))
            if all(inside(*q) for q in ring):
                m = (sum(q[0] for q in ring) / 6, sum(q[1] for q in ring) / 6)
                out.append((m, [(m[0] + shrink * (q[0] - m[0]), m[1] + shrink * (q[1] - m[1])) for q in ring], n))
                n += 1
    return out


def grain(c, ring, kind="helper", width=0.4, layer=MAIN):
    """One grain. The active one is dark with a white dot, the one that swells is blue-grey with a bar."""
    m = (sum(q[0] for q in ring) / len(ring), sum(q[1] for q in ring) / len(ring))
    r = min(math.hypot(q[0] - m[0], q[1] - m[1]) for q in ring)
    fill = {"active": ACTIVE, "swell": tint(SWELL, 0.25)}.get(kind, tint(HELPER, 0.35))
    c.path(ring, closed=True, color=EDGE if kind == "helper" else fill, width=width, fill=fill, layer=layer)
    if kind == "active":
        c.circle(m, 0.2 * r, color=None, fill="white", layer=layer, n=16)
    elif kind == "swell":
        c.segment((m[0] - 0.42 * r, m[1]), (m[0] + 0.42 * r, m[1]), color="white", width=1.0, layer=layer)


def moved(ring, dx=0.0, dy=0.0, k=1.0):
    """A grain that is moved, and grown by the factor k."""
    m = (sum(q[0] for q in ring) / len(ring), sum(q[1] for q in ring) / len(ring))
    return [(m[0] + dx + k * (q[0] - m[0]), m[1] + dy + k * (q[1] - m[1])) for q in ring]


def lens(p, w, h, belt=0.42):
    """The outline of a tablet from its side: a belt with two domes. belt is the share of the height that is straight."""
    b = belt * h / 2
    up = [(p[0] + w / 2 * math.cos(math.radians(t)), p[1] + b + (h / 2 - b) * math.sin(math.radians(t)) ** 0.8) for t in range(0, 181, 6)]
    down = [(p[0] - w / 2 * math.cos(math.radians(t)), p[1] - b - (h / 2 - b) * math.sin(math.radians(t)) ** 0.8) for t in range(0, 181, 6)]
    return up + down


def in_lens(p, w, h, belt=0.42, rim=0.04):
    """The test whether a point lies in the tablet `lens`, with a free rim."""
    def test(x, y):
        u = (x - p[0]) / (w / 2 - rim)
        if abs(u) >= 1:
            return False
        b = belt * h / 2
        return abs(y - p[1]) < b + (h / 2 - b) * (1 - u * u) ** 0.4 - rim
    return test


def tablet(c, p, w=1.0, h=0.42, fill="white", colour="ink", width=0.9, layer=MAIN):
    """A plain tablet from its side."""
    c.path(lens(p, w, h), closed=True, color=colour, width=width, fill=fill, layer=layer)
    b = 0.21 * h
    c.path([(p[0] - w / 2, p[1] + b), (p[0] + w / 2, p[1] + b)], color=colour, width=0.4, layer=layer)
    c.path([(p[0] - w / 2, p[1] - b), (p[0] + w / 2, p[1] - b)], color=colour, width=0.4, layer=layer)


def glass(c, x, y, w, h, level, fill=None):
    """A glass with its lower left corner at (x, y), filled to the height `level`."""
    s = 0.08 * w
    k = level / h
    if level:
        c.path([(x + s, y + 0.06), (x + w - s, y + 0.06), (x + w - s * (1 - k), y + level), (x + s * (1 - k), y + level)], closed=True, color=None,
               fill=fill or tint(WATER, 0.85), layer=BACK)
        c.segment((x + s * (1 - k), y + level), (x + w - s * (1 - k), y + level), color=WATER, width=0.9, layer=BACK)
    c.path([(x, y + h), (x + s, y), (x + w - s, y), (x + w, y + h)], color=GLASS, width=1.1)


def person(c, o, s=1.0, fill=SKIN, colour="muted", width=0.7, layer=FILL, dress=None):
    """A person from the front, with the feet at o. At s = 1 it is 8 high. Gives the places of some parts."""
    def t(pts):
        return [(o[0] + s * x, o[1] + s * y) for x, y in pts]
    trunk = [(-0.95, 6.05), (0.95, 6.05), (1.12, 5.8), (0.86, 4.6), (0.92, 3.4), (0.75, 3.05), (-0.75, 3.05), (-0.92, 3.4), (-0.86, 4.6), (-1.12, 5.8)]
    shapes = [ellipse((0, 7.2), 0.62, 0.78), [(-0.28, 6.7), (0.28, 6.7), (0.34, 5.9), (-0.34, 5.9)], trunk]
    for m in (1, -1):
        shapes += [rod((m * 1.0, 5.78), 270 + m * 11, 2.75, 0.24), rod((m * 0.45, 3.3), 270 + m * 2, 2.95, 0.36)]
        shapes.append(ellipse((m * 0.62, 0.14), 0.42, 0.16))
    union(c, [t(q) for q in shapes], fill, colour, width, layer)
    if dress:
        c.path(t([(-0.95, 6.05), (-0.35, 6.05), (0, 5.75), (0.35, 6.05), (0.95, 6.05), (1.2, 5.6), (0.95, 5.0), (1.5, 2.2), (-1.5, 2.2), (-0.95, 5.0), (-1.2, 5.6)]),
               closed=True, color=colour, width=width, fill=dress, layer=layer)
    at = {"head": (0, 7.3), "mouth": (0, 6.8), "stomach": (0.22, 4.95), "gut": (0, 4.0), "knee": (0.5, 1.75), "toe": (0.75, 0.14), "heart": (0.12, 5.5),
          "liver": (-0.35, 5.0), "kidney": (0.4, 4.45), "hand": (1.52, 2.95)}
    return {k: t([v])[0] for k, v in at.items()}


# ------------------------------------------------------------------ amounts in the blood, for a substance with no name
def one_tablet(t, half=4.0, enter=1.2, amount=1.0):
    """The amount in the body after one tablet, as a share of the amount in it. The substance enters with the rate constant
    `enter` in 1/h and leaves with the half-life `half` in hours."""
    ke = math.log(2) / half
    if t <= 0:
        return 0.0
    return amount * enter / (enter - ke) * (math.exp(-ke * t) - math.exp(-enter * t))


def top_of(half=4.0, enter=1.2):
    """The time of the top of the curve one_tablet."""
    ke = math.log(2) / half
    return math.log(enter / ke) / (enter - ke)


def spoons(times, sizes, t, half=1.0):
    """The amount in a bucket at the time t, when `sizes` come in at `times` and half leaves in each `half`."""
    return sum(a * 0.5 ** ((t - s) / half) for s, a in zip(times, sizes, strict=True) if s <= t + 1e-9)


def saw(times, sizes, end, half=1.0, n=24):
    """The points of the level in the bucket, with an upright step at each spoon."""
    out, stops = [], [*times, end]
    for a, b in zip(stops, stops[1:], strict=False):
        before = sum(z * 0.5 ** ((a - s) / half) for s, z in zip(times, sizes, strict=True) if s < a - 1e-9)
        out.append((a, before))
        for k in range(n + 1):
            u = a + (b - a) * k / n
            out.append((u, sum(z * 0.5 ** ((u - s) / half) for s, z in zip(times, sizes, strict=True) if s <= a + 1e-9)))
    return out


def teeth(c, f, pts, **kw):
    """The line of `saw` in the frame f: the falling pieces and the upright steps one by one, so that no corner grows a spike."""
    piece = [pts[0]]
    for a, b in zip(pts, pts[1:], strict=False):
        if a[0] == b[0] and a[1] != b[1]:
            if len(piece) > 1:
                c.path(f.pts(*zip(*piece, strict=True)), **kw)
            c.path(f.pts(*zip(a, b, strict=True)), **kw)
            piece = [b]
        else:
            piece.append(b)
    c.path(f.pts(*zip(*piece, strict=True)), **kw)


# the numbers of the text
assert abs(top_of() - 1.89) < 0.01                                                       # the top of fig:pil-curve
assert [round(spoons(range(k + 1), [1] * (k + 1), k), 4) for k in range(5)] == [1, 1.5, 1.75, 1.875, 1.9375]     # ex:pil-buckets
assert round(spoons(range(11), [1] * 11, 10), 3) == 1.999
assert 0.5 ** 5 < 0.032 and 0.5 ** 7 < 0.01


__all__ = ["ACTIVE", "BAND", "COAT", "EDGE", "GLASS", "HELPER", "SKIN", "SOLID", "STRUT", "SWELL", "WATER", "block", "ellipse", "glass", "grain",
           "grains", "hashed", "in_lens", "lens", "moved", "one_tablet", "person", "polar", "rod", "rows", "saw", "spoons", "tablet", "top_of", "union",
           "words"]
