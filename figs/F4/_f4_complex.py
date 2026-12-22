"""Complexes for the figures of F4: an octahedron and a square with their ligands, the brackets, and small ions in water.

The six places of an octahedron have numbers: 0 is above, 1 below, 2 in front on the left, 3 in front on the right, 4 behind
on the right and 5 behind on the left. The pairs (0, 1), (2, 4) and (3, 5) are across from each other. A square has its four
places from the upper left and with the clock, so (0, 2) and (1, 3) are across.

A ligand has a colour and always its letters too, so that a figure reads in grey.
"""

import math

from _f4_tags import MARK, page, tint

COLOURS = "real"

SIX = [(0.0, 1.0), (0.0, -1.0), (-0.86, -0.42), (0.86, -0.42), (0.86, 0.42), (-0.86, 0.42)]
ACROSS = {0: 1, 1: 0, 2: 4, 4: 2, 3: 5, 5: 3}
FOUR = [(-0.78, 0.78), (0.78, 0.78), (0.78, -0.78), (-0.78, -0.78)]
HUE = {"NH3": "#2563EB", "Cl": "#15803D", "CN": "#334155", "H2O": "#C2410C", "Br": "#9A3412", "A": "#64748B", "B": "#B45309",
       "C": "#7C3AED", "D": "#0E7490", "tu": "#A16207", "NO2": "#7C3AED", "CO": "#44403C", "OH": "#C2410C"}
TEX = {"NH3": r"\mathrm{NH_3}", "H2O": r"\mathrm{H_2O}", "NO2": r"\mathrm{NO_2}"}
METAL = "#CBD5E1"


def tex(kind):
    return TEX.get(kind, rf"\mathrm{{{kind}}}")


def ball(c, p, kind, r=0.34, words=True, size="footnotesize"):
    """One ligand: a tinted ball with its letters."""
    hue = HUE.get(kind, "#64748B")
    c.circle(p, r, fill=tint(hue, 0.74), color=hue, width=1.0)
    if words:
        c.label(p, tex(kind), pos="center", size=size, tick=True)


def centre(c, p, metal, r=0.3, size="footnotesize"):
    c.circle(p, r, fill=METAL, width=1.1)
    if metal:
        c.label(p, rf"\mathrm{{{metal}}}", pos="center", size=size, tick=True)


def _cut(p, q, a, b):
    """The part of the line from p to q that is a away from p and b away from q."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    return (p[0] + a * u[0], p[1] + a * u[1]), (q[0] - b * u[0], q[1] - b * u[1]), u


def plain(c, p, q, a, b, colour="ink"):
    s, e, _ = _cut(p, q, a, b)
    c.segment(s, e, color=colour, width=1.4)


def wedge(c, p, q, a, b, w=0.085, colour="ink"):
    """A bond that comes to the front: thin at the metal and wide at the ligand."""
    s, e, u = _cut(p, q, a, b)
    c.polygon([s, (e[0] - w * u[1], e[1] + w * u[0]), (e[0] + w * u[1], e[1] - w * u[0])], fill=colour, color=colour, width=0.4)


def hashed(c, p, q, a, b, w=0.085, n=6, colour="ink"):
    """A bond that goes to the back: short strokes that grow towards the ligand."""
    s, e, u = _cut(p, q, a, b)
    for k in range(n):
        t = (k + 0.5) / n
        x, y, h = s[0] + t * (e[0] - s[0]), s[1] + t * (e[1] - s[1]), w * (0.25 + 0.75 * t)
        c.segment((x - h * u[1], y + h * u[0]), (x + h * u[1], y - h * u[0]), color=colour, width=0.9)


def places(x, y, s=1.0):
    return [(x + s * u, y + s * v) for u, v in SIX]


def octahedron(c, x, y, metal, ligands, s=1.1, r=0.34, m=0.3, words=True, frame=False, size="footnotesize", numbers=False):
    """A metal at (x, y) with six ligands. frame draws the edges between neighbours in grey. Gives the six places."""
    at = places(x, y, s)
    if frame:
        for i in range(6):
            for j in range(i + 1, 6):
                if ACROSS[i] != j:
                    p, q, _ = _cut(at[i], at[j], r, r)
                    c.segment(p, q, color="light", width=0.9)
    o = (x, y)
    for k in (4, 5):
        hashed(c, o, at[k], m, r)
        ball(c, at[k], ligands[k], r, words, size)
    for k in (0, 1):
        plain(c, o, at[k], m, r)
        ball(c, at[k], ligands[k], r, words, size)
    centre(c, o, metal, m, size)
    for k in (2, 3):
        wedge(c, o, at[k], m, r)
        ball(c, at[k], ligands[k], r, words, size)
    if numbers:
        for k in range(6):
            c.text((at[k][0], at[k][1] + r + 0.16), str(k + 1), color="muted")
    return at


def square(c, x, y, metal, ligands, s=1.1, r=0.34, m=0.3, words=True, frame=False, size="footnotesize"):
    """A metal at (x, y) with four ligands in the plane of the page. Gives the four places."""
    at = [(x + s * u, y + s * v) for u, v in FOUR]
    if frame:
        for i in range(4):
            p, q, _ = _cut(at[i], at[(i + 1) % 4], r, r)
            c.segment(p, q, color="light", width=0.9)
    for k in range(4):
        plain(c, (x, y), at[k], m, r)
        ball(c, at[k], ligands[k], r, words, size)
    centre(c, (x, y), metal, m, size)
    return at


def brackets(c, x, y, charge="", w=1.55, h=1.65, arm=0.18, colour="ink", width=1.3):
    """Square brackets of the half width w and the half height h round (x, y), with the charge at the upper right."""
    for s in (-1, 1):
        c.path([(x + s * (w - arm), y + h), (x + s * w, y + h), (x + s * w, y - h), (x + s * (w - arm), y - h)], color=colour,
               width=width)
    if charge:
        c.label((x + w + 0.12, y + h - 0.05), charge, pos="right", gap=0)


def small(c, x, y, ligands, s=0.5, r=0.2, m=0.17, turn=0.0):
    """A complex in water, small and with no letters, turned in the plane by an angle in degrees."""
    a = math.radians(turn)
    pts = [(x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a))) for u, v in SIX]
    for k in (4, 5, 0, 1):
        plain(c, (x, y), pts[k], m, r)
        ball(c, pts[k], ligands[k], r, False)
    centre(c, (x, y), "", m)
    for k in (2, 3):
        wedge(c, (x, y), pts[k], m, r, w=0.05)
        ball(c, pts[k], ligands[k], r, False)


def free(c, p, kind, charge="", r=0.27, size="footnotesize"):
    """An ion on its own, with its letters and its charge."""
    hue = HUE.get(kind, "#64748B")
    c.circle(p, r, fill=tint(hue, 0.74), color=hue, width=1.0)
    c.label(p, rf"\mathrm{{{kind}}}^{{{charge}}}", pos="center", size=size, tick=True)


def precipitate(c, x0, x1, low, high, colour="#94A3B8", seed=3):
    """White solid at the bottom of a tube, as small grains that fill the box."""
    import random
    rnd = random.Random(seed)
    c.polygon([(x0, low), (x1, low), (x1, high), (x0, high)], fill="#F8FAFC", color=colour, width=0.7)
    for _ in range(int(60 * (x1 - x0) * (high - low))):
        p = (rnd.uniform(x0 + 0.05, x1 - 0.05), rnd.uniform(low + 0.05, high - 0.05))
        c.circle(p, 0.03, n=8, fill="#E2E8F0", color=colour, width=0.3)


__all__ = ["ACROSS", "HUE", "MARK", "METAL", "ball", "brackets", "centre", "free", "hashed", "math", "octahedron", "page",
           "places", "plain", "precipitate", "small", "square", "tex", "tint", "wedge"]
