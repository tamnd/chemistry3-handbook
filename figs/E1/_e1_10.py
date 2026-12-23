"""Shared by the figures of E1, Chapter 10: paint, glue and plastic.

The same things have the same form in all pictures. A polymer is a teal line that winds about, a glue is a yellow ground,
the ground that a glue holds on to is grey with hills, and air is white. A second kind of chain is purple and dashed or is
named, so that no picture needs its colours.
"""

import math
import random

from _e1 import FAT, WATER, page, polar, sign
from _e1_11 import STRUT, box, cross, frame, thousands, tick, words

from chb.figlib import BACK, FILL, MAIN, tint

CHAIN, OTHER = "#0F766E", "#86198F"
GLUE, GLUE_EDGE = "#FDE68A", "#B45309"
GROUND, GROUND_EDGE = "#D4D4D8", "#52525B"
PAPER, WOOD = "#F3E6C4", "#C8A06A"
OXYGEN, NITROGEN = "#B91C1C", "#1D4ED8"
WIDTH = 13.59                       # the width of a full figure in cm
SMALL = "footnotesize"


def smooth(pts, n=6):
    """A soft line through the points, by the rule of Catmull and Rom."""
    out = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(len(pts) - 1, i + 2)]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * b + (q - a) * t + (2 * a - 5 * b + 4 * q - d) * t * t + (3 * b - a - 3 * q + d) * t ** 3)
                             for a, b, q, d in zip(p0, p1, p2, p3, strict=True)))
    return [*out, pts[-1]]


def coil(inside, start, steps=40, step=0.22, seed=0, turn=75.0):
    """A chain that winds about and stays where inside(x, y) holds. Gives its points."""
    rng = random.Random(seed)
    p, a = start, rng.uniform(0, 360)
    pts = [p]
    for _ in range(steps):
        for k in range(60):
            b = a + rng.uniform(-turn, turn) * (1 + 0.1 * k)
            q = polar(p, b, step)
            if inside(*q):
                p, a = q, b
                pts.append(p)
                break
    return pts


def tangle(c, p, r, seed=0, chains=1, steps=26, step=None, colour=CHAIN, width=0.9, layer=MAIN):
    """Chains that wind about in a ball with the middle p and the radius r."""
    for k in range(chains):
        rng = random.Random(100 * seed + k)
        s = polar(p, rng.uniform(0, 360), 0.5 * r)
        pts = coil(lambda x, y: math.dist((x, y), p) < 0.86 * r, s, steps, step or 0.42 * r, 100 * seed + k)
        c.path(smooth(pts), color=colour, width=width, layer=layer)


def felt(c, x0, y0, x1, y1, n=6, seed=0, steps=40, step=0.3, colour=CHAIN, width=0.9, inside=None, turn=60.0, layer=MAIN):
    """n chains that wind about in a box. Gives their points."""
    rng, out = random.Random(seed), []
    ok = inside or (lambda x, y: x0 < x < x1 and y0 < y < y1)
    while len(out) < n:
        s = (rng.uniform(x0, x1), rng.uniform(y0, y1))
        if not ok(*s):
            continue
        pts = smooth(coil(ok, s, steps, step, 1000 * seed + len(out), turn))
        c.path(pts, color=colour, width=width, layer=layer)
        out.append(pts)
    return out


def area(c, pts, fill, color=None, width=0.8, layer=FILL):
    c.path(pts, closed=True, color=color, width=width, fill=fill, layer=layer)


def clipped(pts, x0, y0, x1, y1):
    """The part of a closed shape without holes that is in a box (the rule of Sutherland and Hodgman)."""
    for axis, limit, sign_ in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):
        out = []
        for p, q in zip(pts, [*pts[1:], pts[0]], strict=True):
            a, b = sign_ * (p[axis] - limit), sign_ * (q[axis] - limit)
            if a >= 0:
                out.append(p)
            if (a >= 0) != (b >= 0):
                t = a / (a - b)
                out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
        pts = out
        if not pts:
            return []
    return pts


def arc(p, a, b, a0=0.0, a1=360.0, n=48):
    """The points of an ellipse, or of a part of it."""
    return [(p[0] + a * math.cos(math.radians(a0 + (a1 - a0) * k / n)), p[1] + b * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def hills(x0, x1, y, high=0.18, seed=0, n=90, waves=3.2):
    """The line of a rough ground from x0 to x1: hills and valleys round the height y."""
    rng = random.Random(seed)
    parts = [(k * waves, rng.uniform(0, 6.28), 1 / (1 + 0.7 * i)) for i, k in enumerate((1.0, 1.9, 3.1))]
    most = sum(a for _, _, a in parts)
    out = []
    for i in range(n + 1):
        t = i / n
        out.append((x0 + (x1 - x0) * t, y + high * sum(a * math.sin(k * 2 * math.pi * t + f) for k, f, a in parts) / most))
    return out


def country(x0, x1, y, high=0.42, touch=(0.16, 0.5, 0.83), n=160):
    """Two rough sides that meet at the shares `touch` of the way and nowhere else. Gives the lower and the upper line."""
    low, up = [], []
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        near = 1.0
        for k in touch:
            near *= 1 - math.exp(-((t - k) / 0.055) ** 2)
        tilt = 0.1 * math.sin(7 * t + 0.6)
        low.append((x, y + tilt - high * near * (0.72 + 0.28 * math.sin(41 * t))))
        up.append((x, y + tilt + high * near * (0.72 + 0.28 * math.sin(37 * t + 2.0))))
    return low, up


def ground(c, line, depth_to, words_="", colour=GROUND, edge=GROUND_EDGE, at=None):
    """The solid thing below (or above) a line, down (or up) to the height depth_to."""
    area(c, [*line, (line[-1][0], depth_to), (line[0][0], depth_to)], colour)
    c.path(line, color=edge, width=1.2)
    if words_:
        words(c, at or (line[0][0] + line[-1][0]) / 2, (depth_to + line[0][1]) / 2, words_)


def head(c, x, y, lines, **kw):
    """The title of a part of a figure."""
    words(c, x, y, lines, **kw)


def thermometer(c, x, y0, y1, value, lo, hi, colour="#B91C1C", w=0.13):
    """A thermometer that stands, with its column up to the value. Gives the rule value -> height."""
    def at(v):
        return y0 + 0.45 + (y1 - y0 - 0.45) * (v - lo) / (hi - lo)
    c.rounded_rect(x - w, y0 + 0.1, x + w, y1 + 0.12, w, color="ink", width=0.9, fill="white", layer=FILL)
    c.circle((x, y0 + 0.12), 0.22, color="ink", width=0.9, fill=colour, layer=FILL)
    area(c, [(x - 0.45 * w, y0 + 0.2), (x + 0.45 * w, y0 + 0.2), (x + 0.45 * w, at(value)), (x - 0.45 * w, at(value))], colour)
    return at


def mug(c, x, y, w=1.6, h=1.5, handle=True, fill="white", break_at=None):
    """A cup with the lower left corner at (x, y) and its handle at the right."""
    if handle:
        for r, k, col in ((0.42, 5.2, "ink"), (0.42, 3.4, fill)):
            c.path(arc((x + w, y + 0.55 * h), 0.42 * h * 0.9, r * h * 0.72, -90, 90), color=col, width=k)
    c.rounded_rect(x, y, x + w, y + h, 0.14, color="ink", width=1.0, fill=fill, layer=FILL)
    c.path(arc((x + w / 2, y + h), w / 2, 0.13), closed=True, color="ink", width=0.9, fill="#F5F5F4", layer=FILL)


def zigzag(p, n, bond=0.52, angle=30.0, up=True):
    """The corners of a chain of n carbons drawn as a zigzag, from p to the right."""
    out = [p]
    for k in range(n - 1):
        out.append(polar(out[-1], angle if (k % 2 == 0) == up else -angle, bond))
    return out


def bond2(c, p, q, off=0.07, side=1, short=0.12, color="ink", width=1.1):
    """The second line of a double bond from p to q."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    n = (-u[1] * off * side, u[0] * off * side)
    c.segment((p[0] + u[0] * short * d + n[0], p[1] + u[1] * short * d + n[1]), (q[0] - u[0] * short * d + n[0], q[1] - u[1] * short * d + n[1]),
              color=color, width=width)


def letter(c, p, tex, r=0.17, color="ink"):
    """An atom as its letters on a white ground, in math."""
    c.circle(p, r, color=None, fill="white")
    c.label(p, tex, pos="center", tick=False, color=color)


def unit_ball(c, p, r=0.2, colour=CHAIN, dark=False):
    c.circle(p, r, color=colour, width=0.9, fill=colour if dark else tint(colour, 0.75))


def minus(c, p, r=0.13):
    c.circle(p, r, color="white", width=0.4, fill=NITROGEN)
    sign(c, p, 0.55 * r, -1)


def coin(c, p, r=0.16):
    c.circle(p, r, color="#854D0E", width=0.7, fill="#EAB308")


def bag(c, x, y, w=1.3, h=1.2, coins=5):
    """A small paper bag, seen from the front, with its opening at the height y + h. The coins look out of it."""
    for k in range(coins):
        coin(c, (x - 0.28 * w + 0.56 * w * k / max(1, coins - 1), y + h + 0.03 + 0.05 * (k % 2)), 0.13)
    area(c, [(x - w / 2, y + h), (x + w / 2, y + h), (x + 0.44 * w, y), (x - 0.44 * w, y)], PAPER, "ink", 0.9, MAIN)


__all__ = ["BACK", "CHAIN", "FAT", "FILL", "GLUE", "GLUE_EDGE", "GROUND", "GROUND_EDGE", "MAIN", "NITROGEN", "OTHER", "OXYGEN", "PAPER", "SMALL",
           "STRUT", "WATER", "WIDTH", "WOOD", "arc", "area", "bag", "bond2", "box", "clipped", "coil", "coin", "country", "cross", "felt", "frame", "ground",
           "head", "hills", "letter", "minus", "mug", "page", "polar", "sign", "smooth", "tangle", "thermometer", "thousands", "tick", "tint",
           "unit_ball", "words", "zigzag"]
