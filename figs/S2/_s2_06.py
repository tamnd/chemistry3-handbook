"""Shared by the figures of S2, Chapter 6: clear cups with a coloured drink, a can that is cut open, a window, a mirror, blades of grass, a balance."""

import math

import numpy as np
from _s2 import INK, MATERIALS, PEOPLE, WATER_EDGE, Art, _s1, box, dense, oval, shadow, spline, tube
from _s2_can import CLEAR, DRINK, DRINK_LINE, METAL, METAL_LINE, SKIN, SKIN_LINE, bead, beads

CUP, CUP_LINE = "#FCEBAE", "#8A6A1E"                          # clear plastic, as in Chapter 1
RED, RED_LINE, BLUE, BLUE_LINE = "#D9433A", "#8E241C", "#4A8FD6", "#1F4F86"
COOL, WARM = "#E4F0F7", "#FDE9C9"                             # the air round a cold thing and round a warm one
SNOW, SNOW_LINE = "#F7FBFE", "#A9C4D6"


# ---------------------------------------------------------------------------------------------- cups and cans
def cup(a, fill=RED, line=RED_LINE, wet=0.0, w=0.8, h=2.1, level=1.6, seed=5):
    """A clear plastic cup on the line y = 0 with a coloured drink. `wet` puts clear drops on its outside."""
    b, k = 0.8 * w, 0.2
    foot = [(x, -k * math.sqrt(max(0, b * b - x * x))) for x in np.linspace(-b, b, 20)]
    q = b + (w - b) * level / h
    a.shape([*foot, (w, h), (-w, h)], CUP, None, opacity=0.4)
    a.shape([*[(0.97 * x, y + 0.04) for x, y in foot], *[(x, level + k * math.sqrt(max(0, q * q - x * x))) for x in np.linspace(q - 0.03, -q + 0.03, 20)]], fill, None)
    a.shape(oval((0, level), q - 0.03, k * q), fill, line, 1.0)
    a.stroke([(-w, h), *foot, (w, h)], CUP_LINE, 1.7, soft=False)
    a.c.path(a.T(oval((0, h), w, k * w)), closed=True, color=CUP_LINE, width=1.7, layer=2)
    if wet:
        beads(a, [*foot, (q, level - 0.12), (-q, level - 0.12)], 0.045 + 0.075 * wet, 0.27 + 0.13 * wet, seed)


def cup_cut(a, fill=RED, line=RED_LINE):
    """The cup cut open and seen from the side, 3 units wide at the top and 3.3 high. Clear drops hang on the outside of its walls."""
    at = lambda y, s: s * (1.05 + 0.4 * y / 3.3)             # noqa: E731
    a.shape([(at(3.2, -1), 3.2), (at(0.1, -1), 0.1), (at(0.1, 1), 0.1), (at(3.2, 1), 3.2)], "#FFFDF3", None)
    a.shape([(at(2.6, -1), 2.6), (at(0.1, -1), 0.1), (at(0.1, 1), 0.1), (at(2.6, 1), 2.6)], fill, line, 1.0)
    for s in (-1, 1):
        for y, r in ((2.4, 0.13), (2.02, 0.17), (1.6, 0.13), (1.2, 0.19), (0.75, 0.15), (0.35, 0.17)):
            x = at(y, s) + 0.1 * s
            a.shape(spline([(x - 0.03 * s, y + 1.3 * r), (x + 0.75 * r * s, y + 0.55 * r), (x + 1.25 * r * s, y - 0.35 * r), (x + 0.7 * r * s, y - 1.0 * r), (x - 0.03 * s, y - 0.95 * r)]), CLEAR, WATER_EDGE, 1.1)
            a.dot((x + 0.55 * r * s, y + 0.02), 0.25 * r, "#FFFFFF")
    a.stroke([(at(3.3, -1), 3.3), (at(0, -1), 0.05), (at(0, 1), 0.05), (at(3.3, 1), 3.3)], CUP_LINE, 4.2, soft=False)
    a.stroke([(at(3.3, -1), 3.3), (at(0, -1), 0.05), (at(0, 1), 0.05), (at(3.3, 1), 3.3)], "#FBE28C", 2.0, soft=False)


def can_cut(a, level=2.3, hole=False):
    """The can of _s2_can.can, cut open: the drink stands in it up to `level`."""
    wall = [(-0.66, 2.75), (-0.85, 2.42), (-0.85, 0.32), (-0.7, 0.1), (0.7, 0.1), (0.85, 0.32), (0.85, 2.42), (0.66, 2.75)]
    a.shape(wall, "#F4F1FA", None)
    a.shape([(-0.82, level), (-0.82, 0.34), (-0.68, 0.14), (0.68, 0.14), (0.82, 0.34), (0.82, level)], DRINK, None)
    a.stroke([(-0.82, level), (0.82, level)], DRINK_LINE, 1.2, soft=False)
    a.stroke([*wall, wall[0]], SKIN_LINE, 4.0, soft=False)
    a.stroke([*wall, wall[0]], SKIN, 2.0, soft=False)
    a.shape(box(-0.68, 2.7, 0.68, 2.86, 0.05), METAL, METAL_LINE, 1.0)
    if hole:
        a.shape(oval((-0.85, 0.75), 0.12, 0.13), DRINK, None)
        a.stroke([(-0.86, 0.75), (-1.05, 0.62), (-1.12, 0.3), (-1.13, 0.0)], DRINK, 3.6)


def paper(a, w=1.15, wet=None, dry=True):
    """A piece of white kitchen paper that lies on the table. `wet` is the colour of a wet spot on it."""
    a.shape([(-w, -0.42 * w), (w, -0.42 * w), (0.86 * w, 0.4 * w), (-0.86 * w, 0.4 * w)], "#FFFFFF", "#9AA3AF", 1.1)
    if wet:
        a.shape(spline([(-0.45 * w, 0.02), (-0.2 * w, 0.2 * w), (0.25 * w, 0.18 * w), (0.5 * w, 0.0), (0.2 * w, -0.2 * w), (-0.25 * w, -0.17 * w)]), wet, WATER_EDGE, 0.8)
    if dry:
        for u in (-0.6, -0.2, 0.2, 0.6):
            for v in (-0.26, 0.24):
                a.dot((u * w, v * w), 0.03, "#CBD2DB")


# ---------------------------------------------------------------------------------------------- cold things
def snowy_yard(a, x0, y0, x1, y1):
    """A winter yard in a rectangle: a pale sky, a hill with snow, a fir tree with snow."""
    a.shape(box(x0, y0, x1, y1, 0.02), "#CFE3F0", None)
    m, w, h = (x0 + x1) / 2, x1 - x0, y1 - y0
    a.shape([(x0, y0), (x1, y0), *[(x, y0 + h * (0.3 + 0.06 * math.sin(5 * (x - x0) / w + 0.6))) for x in np.linspace(x1, x0, 20)]], SNOW, SNOW_LINE, 1.0)
    t = a.sub((m + 0.2 * w, y0 + 0.24 * h), 0.2 * h)
    t.shape(box(-0.12, 0, 0.12, 0.6, 0.02), "#8A5A33", INK, 0.8)
    for k in range(3):
        y, r = 0.5 + 0.7 * k, 1.0 - 0.24 * k
        t.shape([(-r, y), (r, y), (0, y + 1.1)], "#3F7F5B", "#1F4A33", 1.0)
        t.shape([(-0.45 * r, y + 0.6), (0.45 * r, y + 0.6), (0, y + 1.1)], SNOW, SNOW_LINE, 0.8)
    for u, v in ((0.12, 0.8), (0.3, 0.62), (0.2, 0.45), (0.5, 0.85), (0.86, 0.8), (0.42, 0.7), (0.92, 0.55)):
        a.dot((x0 + u * w, y0 + v * h), 0.025 * h, "#FFFFFF")


def winter_window(a, w=4.0, h=3.2, wet=True, seed=2):
    """A window with four panes and a winter yard behind it, w wide and h high from (0, 0). The drops are on the side of the room."""
    a.shape(box(-0.18, -0.18, w + 0.18, h + 0.18, 0.06), "#C98B4E", "#7A4B22", 1.4)
    snowy_yard(a, 0, 0, w, h)
    if wet:
        for i, (x, y) in enumerate(((0, 0), (w / 2, 0), (0, h / 2), (w / 2, h / 2))):
            beads(a, box(x + 0.12, y + 0.1, x + w / 2 - 0.12, y + h / 2 - 0.12, 0.05), 0.075, 0.34, seed + i)
    a.c.path(a.T(box(0, 0, w, h, 0.02)), closed=True, color="#7A4B22", width=1.4, layer=2)
    for q in ([(w / 2, 0), (w / 2, h)], [(0, h / 2), (w, h / 2)]):
        a.stroke(q, "#7A4B22", 5.0 * a.size, soft=False)
        a.stroke(q, "#C98B4E", 3.0 * a.size, soft=False)


def white_mirror(a, w=2.6, h=2.6, smile=True):
    """A mirror that is white with tiny drops, w wide and h high from (0, 0), with a smile that a finger drew."""
    a.shape(box(-0.14, -0.14, w + 0.14, h + 0.14, 0.2), "#8FA3B3", "#46505C", 1.3)
    a.shape(box(0, 0, w, h, 0.12), "#EDF2F5", "#46505C", 0.9)
    rng = np.random.default_rng(4)
    for y in np.arange(0.12, h - 0.06, 0.13):
        for x in np.arange(0.12, w - 0.06, 0.13):
            a.dot((x + 0.03 * rng.random(), y + 0.03 * rng.random()), 0.018 + 0.02 * rng.random(), "#C3D3DD")
    if smile:
        m, y = w / 2, 0.52 * h
        for q in ([(m - 0.62, y - 0.15), (m - 0.35, y - 0.55), (m, y - 0.68), (m + 0.35, y - 0.55), (m + 0.62, y - 0.15)], [(m - 0.35, y + 0.45), (m - 0.35, y + 0.2)], [(m + 0.35, y + 0.45), (m + 0.35, y + 0.2)]):
            a.stroke(q, "#6E98B4", 7.0 * a.size)


def dewy_grass(a, x0, x1, h=2.0, n=11, seed=1):
    """Blades of grass from the line y = 0, with clear drops on them."""
    rng = np.random.default_rng(seed)
    for k, x in enumerate(np.linspace(x0, x1, n)):
        t = h * (0.62 + 0.38 * rng.random())
        d = (0.55 if rng.random() < 0.5 else -0.55) * (0.5 + 0.8 * rng.random())
        mid = lambda u: np.array([x + d * u * u, t * u])     # noqa: E731, B023
        left = [mid(u) + (-0.15 * (1 - u), 0) for u in np.linspace(0, 1, 9)]
        right = [mid(u) + (0.15 * (1 - u), 0) for u in np.linspace(1, 0, 9)]
        a.shape([*left, *right], ("#6DB35B", "#58A04C", "#82C26E")[k % 3], "#2F6B36", 1.0)
        for u in (0.36, 0.62, 0.86):
            bead(a, mid(u) + (0, 0.02), 0.09 + 0.045 * rng.random())


# ---------------------------------------------------------------------------------------------- the balance and hands
def balance(a, tilt=0.0, left=None, right=None, s=0.62):
    """The balance of Chapter 4, 5 units wide on the line y = 0. `tilt` in degrees lets the right side go down."""
    g = math.radians(tilt)
    a.shape(box(-1.0, 0, 1.0, 0.22, 0.08), "#BFC8D2", "#46505C", 1.3)
    a.shape([(-0.16, 0.2), (0.16, 0.2), (0.07, 1.3), (-0.07, 1.3)], "#BFC8D2", "#46505C", 1.3)
    for x, thing in ((-1.75, left), (1.75, right)):
        q = (x * math.cos(g), 1.3 - x * math.sin(g))
        a.stroke([q, (q[0], q[1] + 0.25)], "#46505C", 3.0, soft=False)
        a.shape(box(q[0] - 0.72, q[1] + 0.22, q[0] + 0.72, q[1] + 0.36, 0.07), "#F6D465", "#8A6A1E", 1.3)
        if thing:
            thing(a.sub((q[0], q[1] + 0.36), s))
    d = 1.85
    a.shape(tube([(-d * math.cos(g), 1.3 + d * math.sin(g)), (d * math.cos(g), 1.3 - d * math.sin(g))], 0.16), "#BFC8D2", "#46505C", 1.3)
    a.dot((0, 1.3), 0.13, "#FFFFFF", "#46505C", 1.3)


def stones(a):
    """Three stones for a pan of the balance."""
    fill, line = MATERIALS["stone"][0], MATERIALS["stone"][1]
    for x, y, r in ((-0.5, 0.0, 0.6), (0.55, 0.0, 0.55), (0.05, 0.62, 0.5)):
        a.shape(spline([(x - r, y + 0.1), (x, y), (x + r, y + 0.1), (x + 0.9 * r, y + 0.8 * r), (x, y + 1.25 * r), (x - 0.9 * r, y + 0.85 * r)]), fill, line, 1.2)


def reach(a, who, side, p, finger=None):
    """The arm of a person from the shoulder on this side (-1 left, 1 right) to the point p of the page, and one finger to `finger`."""
    q = ((p[0] - a.at[0]) / a.s, (p[1] - a.at[1]) / a.s)
    d = math.hypot(q[0] - 0.72 * side, q[1] - 3.62)
    if d > 2.3:                                             # as far as the arm can reach
        q = (0.72 * side + (q[0] - 0.72 * side) * 2.3 / d, 3.62 + (q[1] - 3.62) * 2.3 / d)
    if finger:
        f = ((finger[0] - a.at[0]) / a.s, (finger[1] - a.at[1]) / a.s)
        a.shape(tube([q, f], 0.27, 0.22), PEOPLE[who]["skin"], INK, 1.1)
    _s1._arm(a, who, (0.72 * side, 3.62), q, side)


__all__ = ["BLUE", "BLUE_LINE", "COOL", "CUP", "CUP_LINE", "RED", "RED_LINE", "SNOW", "SNOW_LINE", "WARM", "Art", "balance", "can_cut", "cup", "cup_cut", "dense",
           "dewy_grass", "paper", "reach", "shadow", "snowy_yard", "stones", "white_mirror", "winter_window"]
