"""Complexes for the figures of I2: an octahedron, a square, a tetrahedron, and the two shapes that Werner ruled out, a flat hexagon
and a prism. With the brackets, the bow of a ligand that holds twice, and small ions in water.

The first part is the helper of F4, figs/F4/_f4_complex.py, with the same numbers for the six places of an octahedron: 0 is above,
1 below, 2 in front on the left, 3 in front on the right, 4 behind on the right and 5 behind on the left. The pairs (0, 1), (2, 4)
and (3, 5) are across from each other. A square has its places from the upper left and with the clock.

A ligand has a colour and always its letters too, so that a figure reads in grey. The shapes are ideal and not measured.
"""

import math

from chb.figlib import tint

SIX = [(0.0, 1.0), (0.0, -1.0), (-0.86, -0.42), (0.86, -0.42), (0.86, 0.42), (-0.86, 0.42)]
ACROSS = {0: 1, 1: 0, 2: 4, 4: 2, 3: 5, 5: 3}
FOUR = [(-0.78, 0.78), (0.78, 0.78), (0.78, -0.78), (-0.78, -0.78)]
TETRA = [(0.0, 1.0), (-0.94, -0.34), (0.35, -0.86), (0.9, -0.1)]
PRISM = [(-1.0, 1.0), (0.4, 0.66), (0.72, 1.32), (-1.0, -1.0), (0.4, -1.32), (0.72, -0.66)]
HUE = {"NH3": "#2563EB", "Cl": "#15803D", "CN": "#334155", "H2O": "#C2410C", "Br": "#9A3412", "A": "#64748B", "B": "#B45309",
       "C": "#7C3AED", "D": "#0E7490", "NO2": "#7C3AED", "CO": "#44403C", "OH": "#C2410C", "N": "#2563EB", "O": "#C2410C",
       "F": "#4D7C0F", "I": "#6B21A8"}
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


def _frame(c, at, pairs, r):
    for i, j in pairs:
        p, q, _ = _cut(at[i], at[j], r, r)
        c.segment(p, q, color="light", width=0.9)


def places(x, y, s=1.0):
    return [(x + s * u, y + s * v) for u, v in SIX]


def octahedron(c, x, y, metal, ligands, s=1.1, r=0.34, m=0.3, words=True, frame=False, size="footnotesize", numbers=False):
    """A metal at (x, y) with six ligands. frame draws the edges between neighbours in grey. Gives the six places."""
    at = places(x, y, s)
    if frame:
        _frame(c, at, [(i, j) for i in range(6) for j in range(i + 1, 6) if ACROSS[i] != j], r)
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
        _frame(c, at, [(i, (i + 1) % 4) for i in range(4)], r)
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


def tetrahedron(c, x, y, metal, ligands, s=1.1, r=0.34, m=0.3, words=True, size="footnotesize"):
    """A metal at (x, y) with four ligands: 0 above, 1 on the lower left, both in the page, 2 in front, 3 behind."""
    at = [(x + s * u, y + s * v) for u, v in TETRA]
    hashed(c, (x, y), at[3], m, r)
    ball(c, at[3], ligands[3], r, words, size)
    for k in (0, 1):
        plain(c, (x, y), at[k], m, r)
        ball(c, at[k], ligands[k], r, words, size)
    centre(c, (x, y), metal, m, size)
    wedge(c, (x, y), at[2], m, r)
    ball(c, at[2], ligands[2], r, words, size)
    return at


def hexagon(c, x, y, metal, ligands, s=1.1, r=0.34, m=0.3, words=True, frame=True, size="footnotesize"):
    """The flat hexagon that Werner ruled out, seen from above. The places go with the clock from the top."""
    at = [(x + s * math.sin(k * math.pi / 3), y + s * math.cos(k * math.pi / 3)) for k in range(6)]
    if frame:
        _frame(c, at, [(k, (k + 1) % 6) for k in range(6)], r)
    for k in range(6):
        plain(c, (x, y), at[k], m, r)
        ball(c, at[k], ligands[k], r, words, size)
    centre(c, (x, y), metal, m, size)
    return at


def prism(c, x, y, metal, ligands, s=1.0, r=0.34, m=0.3, words=True, frame=True, size="footnotesize"):
    """The prism with three sides that Werner ruled out. The places 0, 1, 2 are above: left, in front, behind. 3, 4, 5 are
    below them."""
    at = [(x + s * u, y + s * v) for u, v in PRISM]
    if frame:
        _frame(c, at, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)], r)
    for k in (2, 5):
        hashed(c, (x, y), at[k], m, r)
        ball(c, at[k], ligands[k], r, words, size)
    for k in (0, 3):
        plain(c, (x, y), at[k], m, r)
        ball(c, at[k], ligands[k], r, words, size)
    centre(c, (x, y), metal, m, size)
    for k in (1, 4):
        wedge(c, (x, y), at[k], m, r)
        ball(c, at[k], ligands[k], r, words, size)
    return at


def bridge(c, p, q, about, r=0.34, colour="#1D4ED8", bulge=1.45, width=1.6):
    """The chain of a ligand that holds with two atoms: a bow from the ball at p to the ball at q, on the side away from about."""
    mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    top = (about[0] + bulge * (mid[0] - about[0]), about[1] + bulge * (mid[1] - about[1]))
    a, b = _cut(p, top, r, 0)[0], _cut(q, top, r, 0)[0]
    pts = [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * top[0] + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * top[1] + t * t * b[1])
           for t in (k / 20 for k in range(21))]
    c.path(pts, color=colour, width=width)
    return pts


def check():
    """The count of forms for MA4B2 and MA3B3 on the places of this file: hexagon 3 and 3, prism 3 and 3, octahedron 2 and 2.
    Mirror images count as one here. FORMS in _i2_numbers.py also counts them as two, and the prism then has 4 and 4."""
    from itertools import combinations
    # each frame as points of an ideal shape in space. Two forms are one when all the distances between the marked places agree
    h = [(math.sin(k * math.pi / 3), math.cos(k * math.pi / 3), 0) for k in range(6)]
    t = [(math.cos(a), math.sin(a), z) for z in (0.655, -0.655) for a in (0, 2 * math.pi / 3, 4 * math.pi / 3)]
    o = [(0, 0, 1), (0, 0, -1), (1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0)]
    for i, j in ACROSS.items():
        assert math.isclose(math.dist(o[i], o[j]), 2)
        assert math.isclose(math.dist(SIX[i], (0, 0)), math.dist(SIX[j], (0, 0)))
    for shape, want in ((h, (3, 3)), (t, (3, 3)), (o, (2, 2))):
        for n, w in zip((2, 3), want):
            forms = {tuple(sorted(round(math.dist(shape[i], shape[j]), 3) for i, j in combinations(k, 2))) for k in combinations(range(6), n)}
            assert len(forms) == w, (n, len(forms))
    print("the shapes of I2: checked")


__all__ = ["ACROSS", "FOUR", "HUE", "METAL", "PRISM", "SIX", "TETRA", "ball", "brackets", "bridge", "centre", "free", "hashed", "hexagon",
           "octahedron", "places", "plain", "prism", "small", "square", "tetrahedron", "tex", "wedge"]

if __name__ == "__main__":
    check()
