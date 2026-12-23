"""Shared by the figures of S2, Chapter 2: a snowman, a plate, clear plastic cups, a sock round a cup, a hand that reaches, rows of hours."""

import math

import numpy as np
from _s2 import INK, MATERIALS, PEOPLE, WATER, WATER_EDGE, Art, _s1, box, clock, oval, shadow, sock, spline, the_sun, thing, tube
from _s2_ice import block

SNOW, SNOW_LINE = "#F7FBFE", "#A9C4D6"
CUP, CUP_LINE = "#FCEBAE", "#8A6A1E"                          # clear plastic, as in Chapter 1
WOOL, WOOL_LINE = "#E4483C", "#8E241C"                        # the red sock of _s2.sock
HOURS = {"window": 2, "table": 4, "cellar": 8, "refrigerator": 12}


def left_after(place, hours):
    """The part of the ice that is water after these hours of the story. The block gets thinner by the same amount each hour."""
    return 1 - max(0.0, 1 - hours / HOURS[place]) ** 3


# ---------------------------------------------------------------------------------------------- snow
def hat(a):
    """A dark blue hat with its rim on the line y = 0, 1.5 units wide."""
    a.shape(box(-0.45, 0.05, 0.45, 0.8, 0.08), "#34507E", "#1B2C49", 1.3)
    a.shape(box(-0.45, 0.12, 0.45, 0.3, 0.02), "#F6C34C", "#1B2C49", 1.0)
    a.shape(oval((0, 0.05), 0.75, 0.13), "#34507E", "#1B2C49", 1.3)


def carrot(a):
    """A carrot that points to the right from (0, 0), 0.6 units long."""
    a.shape([(0, 0.1), (0.6, -0.02), (0, -0.1)], "#F08A2C", "#9A4E10", 1.0)


def snowman(a, thin=0.0, coat=False):
    """A snowman on the line y = 0, 4.2 units high. thin goes from 0 (new) to 1 (the thin one of Tuesday)."""
    w, h = 1 - 0.38 * thin, 1 - 0.2 * thin
    for x in (-1, 1):                                       # arms of sticks
        s = [(0.6 * w * x, 2.15 * h), (1.25 * x, (2.6 - 0.7 * thin) * h), (1.55 * x, (2.75 - 1.0 * thin) * h)]
        a.stroke(s, "#7A4B22", 2.4)
        a.stroke([(1.25 * x, (2.6 - 0.7 * thin) * h), (1.3 * x, (2.95 - 0.7 * thin) * h)], "#7A4B22", 1.8, soft=False)
    a.shape(oval((0, 0.85 * h), 1.08 * w, 0.88 * h), SNOW, SNOW_LINE, 1.5)
    a.shape(oval((0, 2.1 * h), 0.8 * w, 0.68 * h), SNOW, SNOW_LINE, 1.5)
    if coat:
        a.shape(spline([(-0.62, 2.62), (-0.98, 1.9), (-1.2, 0.9), (-1.18, 0.3), (0, 0.22), (1.18, 0.3), (1.2, 0.9), (0.98, 1.9), (0.62, 2.62), (0, 2.7)]), "#8B6FC9", "#4B3A86", 1.5)
        for x in (-1, 1):
            a.shape(tube([(0.62 * x, 2.4), (1.15 * x, 2.52)], 0.42, 0.4), "#8B6FC9", "#4B3A86", 1.4)
        a.stroke([(0, 2.6), (0, 0.24)], "#4B3A86", 1.4, soft=False)
        for y in (2.05, 1.5, 0.95):
            a.dot((0.18, y), 0.09, "#F6C34C", "#4B3A86", 0.9)
    else:
        for y in (2.4, 2.05, 1.7):
            a.dot((0, y * h), 0.08)
    a.shape(oval((0, 3.1 * h), 0.56 * w, 0.53 * h), SNOW, SNOW_LINE, 1.5)
    a.shape(box(-0.5 * w, 2.58 * h, 0.5 * w, 2.8 * h, 0.1), "#E4483C", "#8E241C", 1.1)
    a.shape(box(0.12, 2.02 * h, 0.4, 2.7 * h, 0.06), "#E4483C", "#8E241C", 1.1)
    for x in (-0.2, 0.2):
        a.dot((x * w, 3.24 * h), 0.07)
    carrot(a.sub((0.0, 3.08 * h), 0.75))
    for x, y in ((-0.2, 2.94), (-0.08, 2.87), (0.08, 2.87), (0.2, 2.94)):
        a.dot((x * w, y * h), 0.035)
    hat(a.sub((0.0, 3.5 * h), 0.9))


# ---------------------------------------------------------------------------------------------- pots and hands
def plate(a, w=1.0):
    """A white plate, seen a little from above, 2 w units wide, with its middle at (0, 0)."""
    shadow(a, 1.02 * w, y=-0.08 * w)
    a.shape(oval((0, 0), w, 0.42 * w), "#FFFFFF", "#5B6472", 1.3)
    a.c.path(a.T(oval((0, 0.01 * w), 0.8 * w, 0.32 * w)), closed=True, color="#C3CCD8", width=1.1, layer=2)


def cup(a, w=0.75, h=1.8, water=0.0, ice=None):
    """A clear plastic cup on the line y = 0, 2 w units wide at the top. `water` is the height of the water; `ice` is the part of the
    round block in it that is water now."""
    b = 0.8 * w
    at = lambda y: b + (w - b) * y / h                       # noqa: E731
    k = 0.2
    a.shape([*[(x, -k * math.sqrt(max(0, b * b - x * x))) for x in np.linspace(-b, b, 20)], (w, h), (-w, h)], CUP, None, opacity=0.4)
    if water:
        q = at(water)
        a.shape([*[(x, -k * math.sqrt(max(0, b * b - x * x)) + 0.03) for x in np.linspace(-b + 0.03, b - 0.03, 20)],
                 *[(x, water + k * math.sqrt(max(0, q * q - x * x))) for x in np.linspace(q - 0.03, -q + 0.03, 20)]], WATER, None)
        a.shape(oval((0, water), q - 0.03, k * q), "#C4E7F7", WATER_EDGE, 1.0)
    if ice is not None:
        block(a.sub((0, 0.02), 0.94 * b), ice, "cup", puddle=0)
    a.stroke([(-w, h), *[(x, -k * math.sqrt(max(0, b * b - x * x))) for x in np.linspace(-b, b, 20)], (w, h)], CUP_LINE, 1.6, soft=False)
    a.c.path(a.T(oval((0, h), w, k * w)), closed=True, color=CUP_LINE, width=1.6, layer=2)


def cup_in_sock(a):
    """The cup of `cup()` with the red sock pulled over it, over the top too. The foot of the sock lies over to the right."""
    s = spline([(-0.78, 0.0), (0.78, 0.0), (0.9, 0.9), (0.88, 1.65), (1.3, 1.75), (1.72, 1.62), (1.95, 1.95), (1.75, 2.35), (1.0, 2.5), (-0.1, 2.45), (-0.75, 2.2), (-0.92, 1.5), (-0.9, 0.8)])
    a.shape(s, WOOL, WOOL_LINE, 1.5)
    a.shape(box(-0.86, -0.1, 0.86, 0.32, 0.1), "#FFFFFF", WOOL_LINE, 1.3)
    for x in np.arange(-0.65, 0.7, 0.26):
        a.stroke([(x, -0.02), (x, 0.24)], WOOL_LINE, 0.9, soft=False)
    a.stroke([(0.72, 2.42), (0.98, 2.1), (0.95, 1.72)], WOOL_LINE, 1.1)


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


# ---------------------------------------------------------------------------------------------- places and hours
def cellar_wall(a, b, y):
    """A wall of grey stones in the box b, down to y."""
    a.shape(box(*b, 0.3), "#D5D8DD", None)
    n = 0
    top = b[3]
    while top > y + 0.05:
        low = max(y, top - 0.62)
        x = b[0] - (0.55 if n % 2 else 0.0)
        while x < b[2]:
            x0, x1 = max(x + 0.04, b[0] + 0.02), min(x + 1.06, b[2] - 0.02)
            if x1 - x0 > 0.15:
                a.shape(box(x0, low + 0.04, x1, top - 0.02, 0.1), "#C2C6CD", "#A3A8B1", 0.8)
            x += 1.1
        top, n = low, n + 1


def icon(a, place):
    """A small sign of a place, about 1.6 units wide and high, with its middle at (0, 0)."""
    if place == "window":
        a.shape(box(-0.75, -0.75, 0.75, 0.75, 0.06), "#C98B4E", "#7A4B22", 1.2)
        a.shape(box(-0.62, -0.62, 0.62, 0.62, 0.03), "#D3EDF9", "#7A4B22", 0.9)
        the_sun(a.sub((0.1, 0.1), 0.45))
        for q in ([(0, -0.62), (0, 0.62)], [(-0.62, 0), (0.62, 0)]):
            a.stroke(q, "#7A4B22", 1.4, soft=False)
    elif place == "table":
        thing(a.sub((0, -0.75), 0.74), "table", "wood")
    elif place == "cellar":
        a.shape(box(-0.75, -0.75, 0.75, 0.75, 0.06), "#C2C6CD", "#6F757F", 1.2)
        for y in (-0.38, 0.0, 0.38):
            a.stroke([(-0.75, y), (0.75, y)], "#8D939C", 1.0, soft=False)
        for x, y in ((-0.3, -0.75), (0.35, -0.75), (0.0, -0.38), (-0.4, 0.0), (0.3, 0.0), (0.05, 0.38), (-0.5, -0.38), (0.55, -0.38), (-0.5, 0.38), (0.55, 0.38)):
            a.stroke([(x, y), (x, y + 0.37)], "#8D939C", 1.0, soft=False)
    else:
        a.shape(box(-0.52, -0.8, 0.52, 0.8, 0.1), "#F4F7FA", "#46505C", 1.4)
        a.stroke([(-0.52, 0.3), (0.52, 0.3)], "#46505C", 1.2, soft=False)
        for y0, y1 in ((0.42, 0.66), (-0.12, 0.18)):
            a.stroke([(0.34, y0), (0.34, y1)], "#46505C", 2.4, soft=False)


def hour(a):
    """A small clock with one hand that is yellow all round: one full hour."""
    a.shape(oval((0, 0), 1.0, 1.0, n=40), "#F6C34C", INK, 1.3)
    for k in range(12):
        t = math.radians(30 * k)
        a.stroke([(0.78 * math.cos(t), 0.78 * math.sin(t)), (0.9 * math.cos(t), 0.9 * math.sin(t))], INK, 0.8)
    a.stroke([(0, 0), (0, 0.62)], INK, 2.2, soft=False)
    a.dot((0, 0), 0.13)


__all__ = ["CUP", "CUP_LINE", "HOURS", "INK", "MATERIALS", "SNOW", "SNOW_LINE", "WOOL", "WOOL_LINE", "Art", "carrot", "cellar_wall", "clock", "cup",
           "cup_in_sock", "hat", "hour", "icon", "left_after", "plate", "reach", "snowman", "sock"]
