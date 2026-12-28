"""Shared by the figures of M3, Chapter 1: a phone with its star of cracks, the four corners, nets of silicon and oxygen, balls in space, tables of cards."""

import math
import random

from _m3 import CERAMIC, COMPOSITE, GREY, LINE, METAL, POLYMER, arrow, page, plot, powers, rect, says, words
from _micro import cells, starts

from chb.figlib import BACK, FILL, FULL, LABEL, MAIN, MARK, tint

G = 9.81
MASS, HEIGHT = 0.190, 1.0                                 # the phone of the chapter, our own choice
ENERGY = MASS * G * HEIGHT                                # J
SCREEN = "#DCE9F5"


def force(d):
    """The mean force in newtons if the phone stops within d millimetres."""
    return 1000 * ENERGY / d


# ------------------------------------------------------------------------------------------ a phone
def turned(x0, y0, angle):
    """A function that turns a point round the origin and puts it at (x0, y0)."""
    a = math.radians(angle)
    return lambda x, y: (x0 + x * math.cos(a) - y * math.sin(a), y0 + x * math.sin(a) + y * math.cos(a))


def slab(w, h, r, n=8):
    """The outline of a rectangle with round corners, from the corner (0, 0)."""
    out = []
    for cx, cy, a0 in ((w - r, r, -90), (w - r, h - r, 0), (r, h - r, 90), (r, r, 180)):
        out += [(cx + r * math.cos(math.radians(a0 + 90 * k / n)), cy + r * math.sin(math.radians(a0 + 90 * k / n))) for k in range(n + 1)]
    return out


def star(x, y, size, seed=4, rays=9, a0=-10, a1=100):
    """The pieces of a star of cracks that begins at (x, y): rays between two angles, and short pieces from ray to ray."""
    r, legs, out = random.Random(seed), [], []
    for k in range(rays):
        a = a0 + (a1 - a0) * (k + 0.25 + 0.5 * r.random()) / rays
        length, pts, p = size * r.uniform(0.55, 1.0), [(x, y)], (x, y)
        for _ in range(4):
            b = math.radians(a + r.uniform(-9, 9))
            p = (p[0] + length / 4 * math.cos(b), p[1] + length / 4 * math.sin(b))
            pts.append(p)
        legs.append(pts)
        out.append(pts)
    for m in (1, 2):
        out += [[a[m], b[m]] for a, b in zip(legs, legs[1:]) if r.random() < 0.75]
    return out


# ------------------------------------------------------------------------------------------ the four corners
NAMES = {"process": (0, -1), "structure": (-1, 0), "property": (1, 0), "performance": (0, 1)}


def corners(c, x, y, a, b, lines, w=3.0, h=1.0, colour=GREY, share=0.92, width=1.0):
    """The four corners round (x, y), a wide and b high, each as a card with its name and the given lines. Gives the places."""
    at = {k: (x + a * u, y + b * v) for k, (u, v) in NAMES.items()}
    for i, p in enumerate(at.values()):
        for q in list(at.values())[i + 1:]:
            c.segment(p, q, color="light", width=1.0, layer=BACK)
    for k, (u, v) in at.items():
        c.rounded_rect(u - w / 2, v - h / 2, u + w / 2, v + h / 2, 0.14, color=colour, width=width, fill=tint(colour, share), layer=MAIN)
        words(c, u, v, [rf"\textbf{{{k}}}", *lines.get(k, ())], line=0.4)
    return at


# ------------------------------------------------------------------------------------------ nets of silicon and oxygen, drawn flat
def net(polys, w, h, keep=lambda x, y: True, edge=0.02):
    """The corners and the sides of the cells that lie in the box: (places of silicon, pairs of numbers)."""
    spots, pairs = {}, set()
    for p in polys:
        q = [(round(x, 3), round(y, 3)) for x, y in p]
        for u, v in zip(q, q[1:] + q[:1]):
            for t in (u, v):
                if edge < t[0] < w - edge and edge < t[1] < h - edge and keep(*t):
                    spots.setdefault(t, len(spots))
            if u in spots and v in spots and u != v:
                pairs.add(tuple(sorted((spots[u], spots[v]))))
    for p in polys:                                       # sides whose second end came later
        q = [(round(x, 3), round(y, 3)) for x, y in p]
        for u, v in zip(q, q[1:] + q[:1]):
            if u in spots and v in spots and u != v:
                pairs.add(tuple(sorted((spots[u], spots[v]))))
    return list(spots), sorted(pairs)


def relaxed(spots, pairs, d, w, h, steps=400):
    """The same net after its corners have moved like balls on springs: each side goes to the length d, and corners with no side between them stay apart."""
    p, tied = [list(q) for q in spots], set(pairs)
    near = [(i, j) for i in range(len(p)) for j in range(i + 1, len(p)) if (i, j) not in tied and math.dist(p[i], p[j]) < 2.6 * d]
    for _ in range(steps):
        move = [[0.0, 0.0] for _ in p]
        for group, want in ((pairs, d), (near, 1.7 * d)):
            for i, j in group:
                u, v = p[j][0] - p[i][0], p[j][1] - p[i][1]
                r = math.hypot(u, v) + 1e-9
                if want > d and r > want:
                    continue
                f = (0.18 if want == d else 0.06) * (r - want) / r
                move[i][0], move[i][1], move[j][0], move[j][1] = move[i][0] + f * u, move[i][1] + f * v, move[j][0] - f * u, move[j][1] - f * v
        for q, m in zip(p, move):
            q[0], q[1] = min(max(q[0] + m[0], 0.09), w - 0.09), min(max(q[1] + m[1], 0.09), h - 0.09)
    return [tuple(q) for q in p], pairs


def comb(d, w, h):
    """The starts of a net of equal hexagons, with the distance d from silicon to silicon."""
    a = math.sqrt(3) * d
    return [(a * (i + 0.5 * (j % 2)), 1.5 * d * j) for j in range(-2, int(h / 1.5 / d) + 3) for i in range(-2, int(w / a) + 3)]


def loose(d, w, h, seed=3):
    """The starts of a net without order that has as many cells for its area as the one of comb."""
    n = round((w + 2 * d) * (h + 2 * d) / (1.5 * math.sqrt(3) * d * d))
    return [(x - d, y - d) for x, y in starts(n, w + 2 * d, h + 2 * d, seed=seed, near=0.82)]


def draw_net(c, x0, y0, spots, pairs, oxygen=0.05, silicon=0.07, width=0.8):
    for i, j in pairs:
        p, q = spots[i], spots[j]
        c.segment((x0 + p[0], y0 + p[1]), (x0 + q[0], y0 + q[1]), color=GREY, width=width, layer=FILL)
        if oxygen:
            c.circle((x0 + (p[0] + q[0]) / 2, y0 + (p[1] + q[1]) / 2), oxygen, n=16, fill="#ffffff", color="#B91C1C", width=0.7, layer=MAIN)
    if silicon:
        for p in spots:
            c.circle((x0 + p[0], y0 + p[1]), silicon, n=16, fill=CERAMIC, color=CERAMIC, width=0.4, layer=MARK)


# ------------------------------------------------------------------------------------------ balls in space
def seen(p, turn, tip):
    """A point in space from the front: (to the right, up, towards the eye)."""
    a, b = math.radians(turn), math.radians(tip)
    x, y, z = p
    u, v = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
    return u, z * math.cos(b) + v * math.sin(b), z * math.sin(b) - v * math.cos(b)


def balls(c, x0, y0, points, reach, scale, turn=20, tip=12, r=0.1, colour="#374151", bonds=1.2):
    """Balls and sticks: a stick between two points that are not further apart than reach."""
    q = [seen(p, turn, tip) for p in points]
    lo, hi = min(p[2] for p in q), max(p[2] for p in q)
    things = [("ball", p[2], p) for p in q]
    for i, a in enumerate(points):
        for j in range(i):
            if math.dist(a, points[j]) < reach:
                things.append(("stick", (q[i][2] + q[j][2]) / 2 - 0.01, (q[i], q[j])))
    for what, z, p in sorted(things, key=lambda t: t[1]):
        far = 0.6 * (hi - z) / (hi - lo + 1e-9)
        shade = tint(colour, far)
        if what == "ball":
            c.circle((x0 + scale * p[0], y0 + scale * p[1]), r * (1.1 - 0.3 * far), n=24, fill=shade, color="#ffffff", width=0.5, layer=MAIN)
        else:
            c.segment((x0 + scale * p[0][0], y0 + scale * p[0][1]), (x0 + scale * p[1][0], y0 + scale * p[1][1]), color=shade, width=bonds, layer=MAIN)


def diamond(n=2):
    """The atoms of a small piece of diamond, in parts of the edge of the cube; the bond is 0.433 long."""
    out = []
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            for k in range(-n, n + 1):
                for a in ((0, 0, 0), (0.5, 0.5, 0), (0.5, 0, 0.5), (0, 0.5, 0.5)):
                    for s in (0, 0.25):
                        p = (i + a[0] + s, j + a[1] + s, k + a[2] + s)
                        if math.dist(p, (0.125, 0.125, 0.125)) < 1.02:
                            out.append(p)
    return out


def sheet(rx, ry, z=0.0, shift=0.0):
    """The atoms of a sheet of graphite with the bond 1, in a box of 2 rx by 2 ry, at the height z."""
    out = []
    for i in range(-12, 13):
        for j in range(-12, 13):
            for s in (0, 1):
                p = (math.sqrt(3) * (i + 0.5 * j), 1.5 * j + s + shift, z)
                if abs(p[0]) <= rx and abs(p[1]) <= ry:
                    out.append(p)
    return out


# ------------------------------------------------------------------------------------------ tables
def table(c, xs, ys, rows, colour="light", heads=None):
    """Words in fields. xs are the left ends of the columns and the right end, ys the heights of the lines between the rows."""
    for y in ys:
        c.segment((xs[0], y), (xs[-1], y), color=colour, width=0.8, layer=BACK)
    for r, row in enumerate(rows):
        for k, cell in enumerate(row):
            if cell:
                lines = [cell] if isinstance(cell, str) else cell
                words(c, xs[k] + 0.08, (ys[r] + ys[r + 1]) / 2, lines, pos="right", gap=0, line=0.38)


__all__ = ["BACK", "CERAMIC", "COMPOSITE", "ENERGY", "FILL", "FULL", "G", "GREY", "LABEL", "LINE", "MAIN", "MARK", "MASS", "METAL", "POLYMER", "SCREEN", "arrow", "balls",
           "cells", "comb", "corners", "diamond", "draw_net", "force", "loose", "net", "page", "plot", "powers", "rect", "relaxed", "says", "seen", "sheet", "slab",
           "star", "starts", "table", "tint", "turned", "words"]
