"""Shared drawing for the figures of Chapter 12 of O3: people from above, flasks, curves against the pH, and the map of a proton and a bond.
Words, axes, levels and bars come from Chapter 2.

    at = axes(c, (1.2, 8, 1, 5), (0, 14), (-8, 0), [0, 7, 14], [-8, -4, 0], "pH", "lg k")
    curve(c, at, x, y, (-8, 0), BLUE)                    # the part of a curve that lies in the room of the axes
"""

import math

import numpy as np
from _o3 import CENTRE, GREY, IN, LINES, MODELS, OUT, POINT, POOR, RICH, STRUT, computed, cross, hook, kill, leave, measured, model, page, put, state, tag, tint, two
from _o3_02_draw import axes, balls, bar, bond_letters, frame, level, lines, rise, words
from _o3_ideas import box, card, link, point

from chb.figlib import BACK, FILL, FULL, elements, figure, molecules

ACID, BASE, WATER, FREE = "#B45309", "#6B4E8A", "#0F6868", "#1D4ED8"        # the acid HA, a base, water, and the free proton
A0, B0 = 60.0, 75.0                      # the round pass of the map: down along the road and up across it, kJ/mol (model)


def curve(c, at, xs, ys, room, colour="ink", width=1.6, dash="solid", layer=3):
    """A curve through the points, cut at the lower and the upper end of the room."""
    run = []
    for x, y in zip(xs, ys, strict=True):
        if room[0] - 1e-9 <= y <= room[1] + 1e-9:
            run.append(at(x, y))
            continue
        if len(run) > 1:
            c.path(run, color=colour, width=width, dash=dash, layer=layer)
        run = []
    if len(run) > 1:
        c.path(run, color=colour, width=width, dash=dash, layer=layer)


def person(c, x, y, turn, colour, r=0.42):
    """A person from above: the shoulders, the head and two arms. turn is the way the person looks, in degrees."""
    a = math.radians(turn)
    u, n = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    o = np.array([x, y])
    t = np.linspace(0, 2 * math.pi, 49)
    for s in (-1, 1):
        p = o + s * 0.85 * r * n
        c.segment(p, p + 0.95 * r * u - 0.25 * s * r * n, color=colour, width=max(1.0, 5.5 * r), layer=4)
    c.polygon(o + (0.42 * r * np.cos(t))[:, None] * u + (r * np.sin(t))[:, None] * n, fill=tint(colour, 0.45), color=colour, width=0.9, layer=5)
    c.circle(o + 0.06 * r * u, 0.42 * r, fill=tint(colour, 0.15), color=colour, width=0.8, layer=6)


def flask(c, x, y, w, h, full=0.62, liquid="#DCEAF7", neck=0.3):
    """A flask with a flat bottom, its middle at x and its bottom at y. Gives the height of the liquid and half its width there."""
    top, side = y + 0.72 * h, neck * w / 2
    level_y = y + full * 0.72 * h
    half = w / 2 - (w / 2 - side) * (level_y - y) / (top - y)
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + half, level_y), (x - half, level_y)], fill=liquid, color=None, layer=1)
    c.path([(x - side, y + h), (x - side, top), (x - w / 2, y), (x + w / 2, y), (x + side, top), (x + side, y + h)], color=GREY, width=1.2, layer=2)
    c.segment((x - side - 0.08, y + h), (x + side + 0.08, y + h), color=GREY, width=1.2)
    return level_y, half


def pass_at(pull):
    """The place of the pass on the map when the acid gets stronger by pull kJ/mol: the proton over, and the bond broken."""
    s, t = -pull / 4 / A0, pull / 4 / B0
    return (1 + s + t) / 2, (1 + s - t) / 2


def height(x, y, pull=0.0):
    """The energy of the map in kJ/mol, with the start at 0."""
    s, t = x + y - 1, x - y
    return A0 - A0 * s * s + B0 * t * t - pull * x


def contours(pull, levels):
    """The lines of equal height on the map, as lists of points. They are the branches of a hyperbola."""
    out, u = [], np.linspace(-3.2, 3.2, 321)
    s0, t0 = -pull / 4 / A0, pull / 4 / B0
    top = height(*pass_at(pull), pull)
    for e in levels:
        g = top - e
        for sign in (-1, 1):
            if g >= 0:
                s, t = s0 + sign * math.sqrt(g / A0) * np.cosh(u), t0 + math.sqrt(g / B0) * np.sinh(u)
            else:
                s, t = s0 + math.sqrt(-g / A0) * np.sinh(u), t0 + sign * math.sqrt(-g / B0) * np.cosh(u)
            x, y = (1 + s + t) / 2, (1 + s - t) / 2
            run = []
            for a, b in zip(x, y, strict=True):
                if 0 <= a <= 1 and 0 <= b <= 1:
                    run.append((a, b))
                elif run:
                    out.append(run)
                    run = []
            if len(run) > 1:
                out.append(run)
    return [r for r in out if len(r) > 1]


def the_map(c, x, y, size, pull=0.0, step=15, colour=GREY, names=True, small=False):
    """The map as a square with its lower left corner at (x, y). Gives the function from a place on the map to the page."""
    at = lambda a, b: (x + size * a, y + size * b)
    c.polygon([at(0, 0), at(1, 0), at(1, 1), at(0, 1)], fill="white", color="ink", width=0.8, layer=1)
    for r in contours(pull, np.arange(-90, 150, step)):
        c.path([at(*p) for p in r], color=tint(colour, 0.35), width=0.6, layer=1)
    px, py = pass_at(pull)
    t = np.linspace(0, 1, 40)
    qx, qy = 2 * px - 0.5, 2 * py - 0.5
    road = [at(2 * k * (1 - k) * qx + k * k, 2 * k * (1 - k) * qy + k * k) for k in t]
    c.path(road, color=CENTRE, width=1.8, layer=2)
    if names:
        words(c, x + size / 2, y - 0.62, "the proton goes over: 0 to 1")
        c.arrow((x + 0.1, y - 0.28), (x + size - 0.1, y - 0.28), color="ink", width=0.8)
        c.arrow((x - 0.28, y + 0.1), (x - 0.28, y + size - 0.1), color="ink", width=0.8)
    return at


__all__ = ["ACID", "BACK", "BASE", "CENTRE", "FILL", "FREE", "FULL", "GREY", "IN", "LINES", "MODELS", "OUT", "POINT", "POOR", "RICH", "STRUT", "WATER", "axes", "balls", "bar",
           "bond_letters", "box", "card", "computed", "cross", "curve", "elements", "figure", "flask", "frame", "height", "hook", "kill", "leave", "level", "lines", "link", "math",
           "measured", "model", "molecules", "np", "page", "pass_at", "person", "point", "put", "rise", "state", "tag", "the_map", "tint", "two", "words"]
