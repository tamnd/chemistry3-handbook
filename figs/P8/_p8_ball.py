"""Heads and tails for the figures of P8: one surfactant, a row of them on the surface of water, a ball cut open, and a drop of
oil with its coat.

A head is a red ball with its sign in it, and a tail is a yellow zigzag. The sign and the words of the caption carry the fact, not
the colour. Each function takes the number of molecules, so that a count in the text and the count in the picture are one number.
The bends of the tails follow a fixed row of numbers, so a picture is the same each time. Lengths are in centimetres of the page.
"""

import math
import random

from _p8 import EDGE, GREY, HEAD, OIL, OILEDGE, TAIL, WATER

from chb.figlib import BACK, FILL, LABEL, MAIN, MARK, tint

DRY, WET = TAIL, "#1D4ED8"                   # a tail among tails, and a tail that touches water


def polar(p, angle, r):
    """The point at the distance r from p in the direction `angle`, in degrees."""
    return p[0] + r * math.cos(math.radians(angle)), p[1] + r * math.sin(math.radians(angle))


def bend_of(k, most):
    """The bend of the tail k: a fixed row between -most and most, with no run of equal ones."""
    return most * (2 * ((k * 0.618034 + 0.31) % 1) - 1)


def sign(c, p, s, charge, colour="white"):
    """A plus, a minus or both, drawn with bars, so that it has the size of its ball and not that of a letter."""
    if not charge:
        return
    w = max(0.7, 5.5 * s)
    if charge == "both":
        sign(c, (p[0] - 0.62 * s, p[1] + 0.42 * s), 0.55 * s, 1, colour)
        sign(c, (p[0] + 0.62 * s, p[1] - 0.42 * s), 0.55 * s, -1, colour)
        return
    c.segment((p[0] - s, p[1]), (p[0] + s, p[1]), color=colour, width=w, layer=MARK)
    if charge > 0:
        c.segment((p[0], p[1] - s), (p[0], p[1] + s), color=colour, width=w, layer=MARK)


def chain(p, angle, length=1.1, corners=11, swing=0.055, bend=0.0):
    """The corners of a tail as a zigzag from p in the direction `angle`. A corner is a carbon. bend turns the chain on its way,
    in degrees from its start to its end."""
    pts, step = [p], length / corners
    q, a = p, angle - bend / 2
    for k in range(1, corners + 1):
        q = polar(q, a, step)
        pts.append(polar(q, a + 90, swing if k % 2 else -swing))
        a += bend / corners
    return pts


def tail(c, p, angle, length=1.1, corners=11, swing=0.055, colour=TAIL, width=1.1, bend=0.0, layer=MAIN):
    pts = chain(p, angle, length, corners, swing, bend)
    c.path(pts, color=colour, width=width, layer=layer)
    return pts[-1]


def head(c, p, r=0.15, charge=-1, colour=HEAD, layer=MARK):
    c.circle(p, r, fill=colour, color="white", width=0.5, layer=layer)
    sign(c, p, 0.55 * r, charge)


def soap(c, p, angle=90.0, charge=-1, length=1.1, r=0.15, corners=None, bend=0.0, swing=0.055, width=1.1, colour=TAIL, ink=HEAD):
    """A surfactant with its head at p and its tail in the direction `angle`. With no number of corners, one stands on each
    millimetre of the tail. Gives the end of the tail."""
    end = tail(c, polar(p, angle, 0.9 * r), angle, length, corners or max(3, round(10 * length)), swing, colour, width, bend)
    head(c, p, r, charge, ink)
    return end


def sodium(c, p, r=0.1, colour=GREY):
    """A counter-ion: a small white ball with a dark edge and a plus."""
    c.circle(p, r, fill="white", color=colour, width=0.9, layer=MARK)
    sign(c, p, 0.5 * r, 1, colour)


def surface(c, x0, x1, y, n, charge=-1, length=1.1, r=0.15, bend=25.0, lean=0.0, sink=0.6, width=1.1):
    """n surfactants on the surface of water at the height y, heads in the water and tails in the air, evenly from x0 to x1. lean
    lays the tails over, in degrees, for a surface with few of them. Gives the places of the heads."""
    at = [(x0 + (x1 - x0) * (k + 0.5) / n, y - sink * r) for k in range(n)]
    for k, p in enumerate(at):
        soap(c, p, 90 + bend_of(k, lean) + (lean if k % 2 else -lean) * 0.5, charge, length, r, bend=bend_of(k, bend), width=width)
    return at


def cut(c, p, n, charge=-1, length=1.1, r=0.15, core=0.12, bend=20.0, start=90.0, miss=(), width=0.9, ink=None):
    """A ball of surfactants cut open: n of them in the plane of the cut, heads outside. Every second tail is drawn shorter,
    because the picture has no room for all ends in the middle; a real ball has no hole there. miss names molecules that are not
    there, and ink(k) gives the colour of the tail k. Gives the radius with the heads."""
    q = core + length + 0.9 * r
    if 2 * math.pi * q < 2 * r * n:
        raise ValueError(f"{n} heads of this size do not fit round a ball of radius {q:.2f}")
    for k in range(n):
        if k not in miss:
            a = start + 360 * k / n
            soap(c, polar(p, a, q), a + 180, charge, length * (0.72 if k % 2 else 1), r, bend=bend_of(k, bend), width=width,
                 colour=ink(k) if ink else TAIL)
    return q + r


def oil_drop(c, p, r, words=""):
    """A drop of oil: yellow with a dark edge."""
    c.circle(p, r, fill=tint(OIL, 0.45), color=OILEDGE, width=1.1, layer=FILL)
    if words:
        c.text(p, r"\strut " + words)


def coat(c, p, radius, n, charge=-1, length=0.4, r=0.12, bend=30.0, start=90.0):
    """A drop of oil with its coat: heads in the water, tails in the oil. Gives the radius with the heads."""
    if 2 * math.pi * (radius + 0.6 * r) < 2 * r * n:
        raise ValueError(f"{n} heads of this size do not fit round the drop")
    oil_drop(c, p, radius)
    for k in range(n):
        a = start + 360 * k / n
        soap(c, polar(p, a, radius + 0.6 * r), a + 180, charge, length, r, bend=bend_of(k, bend), width=1.0, colour=OILEDGE)
    return radius + 1.6 * r


def pool(c, x0, y0, x1, y1, skin=True, light=0.84):
    """Water as a pale ground, with its surface as a dark line at y1."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(WATER, light), layer=BACK)
    if skin:
        c.segment((x0, y1), (x1, y1), color=EDGE, width=1.2, layer=BACK)


def glass(c, x0, y0, x1, y1, level, light=0.84):
    """A glass from the side, open at the top at y1, with water up to `level`."""
    pool(c, x0, y0, x1, level, light=light)
    c.path([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], color="#57606B", width=1.6, layer=MAIN)


def wriggle(rnd, p, goal, steps, step, mid, far, noise=0.75):
    """A chain of equal steps from p that turns by chance, drifts towards the point goal and stays nearer to mid than far. Works in
    the plane and in space. Gives steps + 1 points."""
    way, go = [tuple(p)], [0.0] * len(p)
    for k in range(steps):
        q, left = way[-1], (steps - k) * step
        for _ in range(200):
            turn = [(g - a) / left + 0.35 * v + rnd.gauss(0, noise / math.sqrt(len(p))) for a, g, v in zip(q, goal, go, strict=True)]
            d = math.sqrt(sum(v * v for v in turn)) or 1.0
            turn = [v / d for v in turn]
            nxt = tuple(a + step * v for a, v in zip(q, turn, strict=True))
            if math.dist(nxt, mid) < far:
                break
        way.append(nxt)
        go = turn
    return way


def random_ball(n=60, seed=5, inner=1.67, outer=2.05):
    """Heads and tails of a model of a ball in nanometres: the heads evenly round the outside with a little disorder, and each
    tail a chain of 12 steps that turns by chance and stays inside. The ends lie in the whole inside, so that no hole stays in the
    middle. Invented with random numbers, not measured. Gives a list of (head, [the 13 points of the tail])."""
    rnd = random.Random(seed)
    gold = math.pi * (3 - math.sqrt(5))
    out = []
    for k in range(n):
        z = 1 - 2 * (k + 0.5) / n
        s, a = math.sqrt(1 - z * z), gold * k
        u = [v + rnd.gauss(0, 0.07) for v in (s * math.cos(a), s * math.sin(a), z)]
        d = math.sqrt(sum(v * v for v in u))
        u = [v / d for v in u]
        far = outer + rnd.uniform(-0.12, 0.12)
        start = [inner * 0.98 * v for v in u]
        while True:                          # an end on the side of the head; the power 0.6 fills the inside evenly (tried out)
            goal = [rnd.gauss(0, 1) for _ in range(3)]
            size = 0.95 * inner * rnd.random() ** 0.6 / math.hypot(*goal)
            goal = [size * v for v in goal]
            if math.dist(goal, start) < 1.5:
                break
        out.append((tuple(far * v for v in u), wriggle(rnd, start, goal, 12, 0.127, (0, 0, 0), inner, 0.5)))
    return out


__all__ = ["DRY", "LABEL", "WET", "bend_of", "chain", "coat", "cut", "glass", "head", "oil_drop", "polar", "pool", "random_ball", "sign", "soap",
           "sodium", "surface", "tail", "wriggle"]
