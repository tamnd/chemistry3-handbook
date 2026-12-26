"""Shared by the figures of Chapter 11 of O2: a ring that gives, takes or stays, its guests, the bridge of two nitrogen atoms, and the row of a dye.

The canvas is in centimetres (_o2.page). A ring is always drawn with sticks. Place 1 is the upper corner and the places go round clockwise; turn moves the
whole ring by an angle against the clock. A plus stands in a blue circle and a minus in a red one.
"""

import math
import re

import numpy as np
from _o2 import CENTRE, IN, OUT, POOR, RICH, STRUT, tint
from _o2 import bent as _bent

from chb.figlib import elements
from chb.figlib.molecules import _write
from chb.figlib.tikz import FILL

GREY = "#6B7280"
ORANGE, YELLOW, RED, PURPLE = "#EA7A1A", "#F2C230", "#D3342E", "#7E3A93"     # the colours of the dyes; the words beside them always say the colour too
KEKULE = ((1, 2), (3, 4), (5, 6))
WIDE = {"C": 6.5, "H": 6.75, "O": 7.0, "N": 6.75, "S": 5.0, "R": 6.6, "E": 6.1, "B": 6.37, "r": 3.53, "l": 2.5, "I": 3.25, "F": 5.9, "e": 4.0, "u": 5.0, "X": 6.75, "=": 7.0}
CM = 2.54 / 72.27


def tokens(group):
    """The atoms and signs of a group with their widths: "CO2CH3" gives C, O2, C, H3."""
    out = []
    for symbol, number, sign in re.findall(r"([A-Z][a-z]?|[()=])(\d*)([+-]?)", group):
        w = (sum(WIDE.get(ch, 3.5) for ch in symbol) + (4.7 * len(number) if number else 0)) * CM
        tex = (f"\\mathrm{{{symbol}}}" if symbol.isalpha() else symbol) + (f"_{{{number}}}" if number else "") + (f"^{{{sign}}}" if sign else "")
        out.append((symbol, tex, w + (4.5 * CM if sign else 0)))
    return out


def turned(group):
    """The same group for the left side of a ring, with the atom of the bond at the right end: OCH3 becomes H3CO."""
    parts = re.findall(r"\([^)]*\)\d*|[A-Z][a-z]?\d*[+-]?", group)
    out, k = [], 0
    while k < len(parts):
        h = [parts[k]]
        while k + 1 < len(parts) and parts[k + 1][0] == "H":
            k += 1
            h.insert(0, parts[k])
        out.insert(0, "".join(h))
        k += 1
    return "".join(out)


def group(c, p, letters, side="right", colour=None):
    """A group with the atom of its bond at p. side is where the rest goes. Gives the width of the letters behind p."""
    p = np.asarray(p, float)
    if letters == "+":
        c.label(p, "+", pos="center")
        return 0.25
    row = tokens(letters if side == "right" else turned(letters))
    ink = lambda s: colour or (elements.word_colour(s) if s.isalpha() and s not in ("E", "R", "C") else "ink")
    whole = sum(w for *_, w in row)
    x = p[0] - row[0][2] / 2 if side == "right" else p[0] + row[-1][2] / 2 - whole
    if side == "right" and row[0][1].count("_"):
        x = p[0] - 0.115
    for symbol, tex, w in row:
        _write(c, (x + w / 2, p[1]), tex, w, ink(symbol))
        x += w
    return whole


def plus(c, p, colour=POOR, r=0.115):
    """A plus in a small circle."""
    c.circle(p, r, color=colour, width=0.7, fill="white")
    c.segment((p[0] - 0.6 * r, p[1]), (p[0] + 0.6 * r, p[1]), color=colour, width=0.8)
    c.segment((p[0], p[1] - 0.6 * r), (p[0], p[1] + 0.6 * r), color=colour, width=0.8)


def minus(c, p, colour=RICH, r=0.115):
    """A minus in a small circle."""
    c.circle(p, r, color=colour, width=0.7, fill="white")
    c.segment((p[0] - 0.6 * r, p[1]), (p[0] + 0.6 * r, p[1]), color=colour, width=0.9)


def one(c, p, colour="ink", r=0.05):
    """A single electron."""
    c.circle(p, r, color=None, fill=colour)


def pair(c, p, toward, colour="ink", gap=0.2):
    """A lone pair beside the letter at p, in the direction toward (degrees)."""
    u = np.array([math.cos(math.radians(toward)), math.sin(math.radians(toward))])
    n = np.array([-u[1], u[0]])
    for s in (-0.055, 0.055):
        c.circle(np.asarray(p, float) + gap * u + s * n, 0.027, color=None, fill=colour)


def at_angle(degrees):
    t = math.radians(degrees)
    return np.array([math.cos(t), math.sin(t)])


class Ring:
    """A ring of six carbon atoms with its middle at (x, y) and the bond length b."""

    def __init__(self, c, x, y, b=0.55, double=KEKULE, colour="ink", width=0.9, turn=0.0):
        self.c, self.o, self.b, self.colour, self.width, self.turn = c, np.array([x, y], float), b, colour, width, turn
        for k in range(1, 7):
            c.segment(self[k], self[k % 6 + 1], color=colour, width=width)
        for k, m in double:
            p, q = self[k] + 0.16 * (self.o - self[k]), self[m] + 0.16 * (self.o - self[m])
            u = q - p
            c.segment(p + 0.04 * u, q - 0.04 * u, color=colour, width=width)

    def unit(self, k):
        return at_angle(90 - 60 * (k - 1) + self.turn)

    def __getitem__(self, k):
        return self.o + self.b * self.unit(k)

    def out(self, k, far=1.0):
        """The place that is far bond lengths outside of the atom k."""
        return self[k] + far * self.b * self.unit(k)

    def guest(self, k, letters, colour=None, far=1.0, side=None, double=False):
        """A group at the place k. Gives the place of its first atom."""
        p, q = self[k], self.out(k, far)
        stop = q - 0.17 * self.unit(k)
        if double:
            n = 0.04 * np.array([-self.unit(k)[1], self.unit(k)[0]])
            self.c.segment(p + n, stop + n, color=self.colour, width=self.width)
            self.c.segment(p - n, stop - n, color=self.colour, width=self.width)
        else:
            self.c.segment(p, stop, color=self.colour, width=self.width)
        group(self.c, q, letters, side or ("left" if self.unit(k)[0] < -0.3 else "right"), colour)
        return q

    def two(self, k, first="E", second="H", colours=(IN, None), spread=30, far=0.95, thick=True):
        """The atom k with four bonds: the newcomer and the H that will leave. Gives the two places."""
        t0 = 90 - 60 * (k - 1) + self.turn
        out = []
        order = (1, -1) if k in (1, 2, 3) else (-1, 1)
        for s, letters, colour in zip(order, (first, second), colours, strict=True):
            t = math.radians(t0 + s * spread)
            u = np.array([math.cos(t), math.sin(t)])
            q = self[k] + far * self.b * u
            self.c.segment(self[k], q - 0.16 * u, color=(colour or self.colour) if thick else self.colour, width=1.5 if thick and s == order[0] else self.width)
            side = "left" if u[0] < -0.3 else "right"
            group(self.c, q, letters, side, colour)
            out.append(q)
        return out

    def plus(self, k, far=0.36, colour=POOR):
        """The plus at the atom k: outside of a free corner, else inside of the ring."""
        plus(self.c, self[k] + far * self.unit(k), colour)

    def plus_in(self, k, colour=POOR):
        """The plus beside the atom k, inside of the ring, for a corner with a group."""
        plus(self.c, self[k] - 0.29 * self.unit(k), colour)

    def minus(self, k, far=0.36, colour=RICH):
        """The minus at the atom k, outside of a free corner."""
        minus(self.c, self[k] + far * self.unit(k), colour)

    def minus_in(self, k, colour=RICH):
        """The minus beside the atom k, inside of the ring, for a corner with a group."""
        minus(self.c, self[k] - 0.29 * self.unit(k), colour)


def ion(place):
    """The three arrangements of a ring with a fourth bond at a place: (the atom with the charge, the two double bonds)."""
    a = [(place + k - 1) % 6 + 1 for k in range(1, 6)]
    return [(a[0], ((a[1], a[2]), (a[3], a[4]))), (a[2], ((a[0], a[1]), (a[3], a[4]))), (a[4], ((a[0], a[1]), (a[2], a[3])))]


def say(c, x, y, words, colour="ink", pos="center"):
    c.text((x, y), STRUT + words, color=colour, pos=pos, gap=0)


def heading(c, x, y, words, colour="ink", pos="center"):
    c.text((x, y), STRUT + r"\textbf{" + words + "}", color=colour, pos=pos, gap=0)


def tag(c, letter, x, y):
    """The letter of a molecule in a problem."""
    c.text((x, y), r"\textbf{" + letter + "}", color="ink")


def panel(c, x0, y0, x1, y1, colour="light", fill="white", width=0.8):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=colour, width=width, fill=fill, layer=FILL)


def same(c, x, y, length=0.5):
    """The arrow between two drawings of one thing."""
    c.path([(x - length / 2, y), (x + length / 2, y)], color="ink", width=0.7, arrow="<->")


def smooth(points, n=40):
    """A line through the points that is level at each of them: a hill, a valley, a pass."""
    points = np.asarray(points, float)
    xs, ys = [], []
    for (x0, y0), (x1, y1) in zip(points[:-1], points[1:], strict=True):
        t = np.linspace(0, 1, n)
        xs.append(x0 + (x1 - x0) * t)
        ys.append(y0 + (y1 - y0) * (3 * t ** 2 - 2 * t ** 3))
    return np.column_stack([np.concatenate(xs), np.concatenate(ys)])


def axes(c, x0, y0, x1, y1, across="progress", up="energy"):
    """The two axes of an energy picture."""
    c.path([(x0, y0), (x0, y1)], color="ink", width=0.8, arrow="->")
    c.path([(x0, y0), (x1, y0)], color="ink", width=0.8, arrow="->")
    if across:
        c.text((x1, y0 - 0.28), STRUT + across, pos="left", gap=0)
    if up:
        c.text((x0 + 0.12, y1 - 0.05), STRUT + up, pos="right", gap=0)


def block(c, p, q, width, colour, head=2.6, fill=None):
    """An arrow with a body of a given width in cm, from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]])
    h = max(0.16, 0.5 * width * head * 0.75)
    w = max(0.12, 0.5 * width * head / 1.4)
    m = q - h * u
    c.polygon([p + width / 2 * n, m + width / 2 * n, m + w * n, q, m - w * n, m - width / 2 * n, p - width / 2 * n], color=colour, width=0.5, fill=fill or colour)


def arrow(c, p, q, top="", low="", colour="ink", width=0.8, dash="solid"):
    """The arrow of a reaction, with words above and below its middle."""
    c.path([p, q], color=colour, width=width, arrow="->", dash=dash)
    x, y = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    if top:
        say(c, x, y + 0.26, top)
    if low:
        say(c, x, y - 0.28, low)


def line(c, *places, colour="ink", width=0.9):
    for p, q in zip(places[:-1], places[1:], strict=True):
        c.segment(p, q, color=colour, width=width)


def bond(c, p, q, order=1, first=0.17, last=0.17, colour="ink", width=0.9, side=0):
    """A bond between two places, with a gap of first and last for letters. side = 1 or -1 lays the second line of a double bond to the left or to the right."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]])
    p, q = p + first * u, q - last * u
    if order == 1:
        c.segment(p, q, color=colour, width=width)
    elif order == 3:
        for s in (-0.075, 0.0, 0.075):
            c.segment(p + s * n, q + s * n, color=colour, width=width)
    elif side:
        c.segment(p, q, color=colour, width=width)
        c.segment(p + 0.09 * side * n + 0.06 * u, q + 0.09 * side * n - 0.06 * u, color=colour, width=width)
    else:
        for s in (-0.042, 0.042):
            c.segment(p + s * n, q + s * n, color=colour, width=width)


def nitro(c, r, k, form="plain", colour=None):
    """The nitro group at the place k with all its bonds. form: "plain" has N=O and N-O(-), "taken" has the pair of the ring (C=N and two O with a minus),
    "wrong" is the drawing of a student with five bonds at N. Gives the places of N and of the two O."""
    b, u = r.b, r.unit(k)
    n = r.out(k)
    t = math.degrees(math.atan2(u[1], u[0]))
    o = [n + 1.02 * b * at_angle(t + s) for s in (60, -60)]
    bond(c, r[k], n, 2 if form in ("taken", "wrong") else 1, first=0, colour=r.colour, width=r.width)
    bond(c, n, o[0], 2 if form in ("plain", "wrong") else 1, colour=r.colour, width=r.width)
    bond(c, n, o[1], 1, colour=r.colour, width=r.width)
    group(c, n, "N", colour=colour)
    for p in o:
        group(c, p, "O", colour=colour)
    plus(c, n + 0.27 * at_angle(t + (118 if u[0] >= -0.3 else -118)))
    if form in ("taken",):
        minus(c, o[0] + 0.27 * at_angle(t + 60))
    minus(c, o[1] + 0.27 * at_angle(t - 60))
    return n, o


def bridge(c, x, y, b=0.55, up=1, quinone=False, proton=False, colour="ink", width=0.9, second=KEKULE):
    """Two rings with the bridge N=N. The first ring has its middle at (x, y), and the way through both rings climbs (up = 1) or falls (up = -1). The free
    ends are the place 5 of the first ring and 2 of the second one (6 and 3 when it falls). quinone draws the form with N-N and a double bond from the
    first ring. proton puts H on the second N. Gives the two rings and the two N."""
    a, z = (2, 5) if up > 0 else (3, 6)
    r = Ring(c, x, y, b, (((1, 6), (3, 4)) if up > 0 else ((1, 2), (4, 5))) if quinone else KEKULE, colour, width)
    n = r.out(a)
    m = n + b * at_angle(-30 * up)
    q = m + b * at_angle(30 * up)
    s = Ring(c, *(q + b * at_angle(30 * up)), b, second, colour, width)
    bond(c, r[a], n, 2 if quinone else 1, first=0, colour=colour, width=width)
    bond(c, n, m, 1 if quinone else 2, first=0.15, last=0.15, colour=colour, width=width)
    bond(c, m, s[z], 1, last=0, colour=colour, width=width)
    group(c, n, "N", colour=None if colour == "ink" else colour)
    group(c, m, "N", colour=None if colour == "ink" else colour)
    if proton:
        h = m + 0.86 * b * at_angle(-90 * up)
        bond(c, m, h, 1, colour=colour, width=width)
        group(c, h, "H")
    return r, s, n, m


def row(c, pairs, colour=ORANGE, r=0.25, k=0.78, fills=()):
    """The line around a row of double and single bonds. pairs are bonds as pairs of places, and fills are rings whose inside belongs to it."""
    def capsule(p, q, h):
        p, q = np.asarray(p, float), np.asarray(q, float)
        t = math.degrees(math.atan2(*(q - p)[::-1]))
        turn = np.linspace(90, 270, 19)
        return [p + h * at_angle(t + a) for a in turn] + [q + h * at_angle(t + a - 180) for a in turn]
    for h, ink in ((r, colour), (r - 0.035, tint(colour, k))):
        for p, q in pairs:
            c.polygon(capsule(p, q, h), color=None, fill=ink, layer=FILL)
        for g in fills:
            c.polygon([g[i] for i in range(1, 7)], color=None, fill=ink, layer=FILL)


def sides(r):
    """The six bonds of a ring, for row()."""
    return [(r[k], r[k % 6 + 1]) for k in range(1, 7)]


def beaker(c, x, y, wide, high, fill=None, level=0.6, colour=GREY):
    """A glass with a flat bottom. (x, y) is the middle of the bottom."""
    w = wide / 2
    if fill:
        c.polygon([(x - w + 0.03, y + 0.03), (x + w - 0.03, y + 0.03), (x + w - 0.03, y + level * high), (x - w + 0.03, y + level * high)], color=None, fill=fill)
    c.path([(x - w - 0.08, y + high), (x - w, y + high - 0.1), (x - w, y), (x + w, y), (x + w, y + high)], color=colour, width=1.2)


def light(nm):
    """A colour for the light of one wavelength, for the eye only."""
    stops = ((380, (90, 0, 120)), (420, (95, 20, 200)), (455, (30, 60, 255)), (490, (0, 190, 235)), (520, (0, 200, 60)), (560, (150, 220, 0)), (580, (255, 220, 0)),
             (605, (255, 130, 0)), (640, (235, 20, 10)), (720, (140, 0, 0)))
    nm = min(max(nm, 380), 720)
    for (a, p), (b, q) in zip(stops[:-1], stops[1:], strict=True):
        if nm <= b:
            s = (nm - a) / (b - a)
            return "#" + "".join(f"{round(u + s * (v - u)):02X}" for u, v in zip(p, q, strict=True))
    return "#8C0000"


def hill(nm, top, wide=48.0):
    """One band with its peak at top. The form is for the eye."""
    return math.exp(-0.5 * ((nm - top) / wide) ** 2)


def bent(c, p, q, rise=0.4, colour="accent", width=0.9):
    """A curved arrow drawn by hand, for a sign. The arrows of a step come from mechanisms/."""
    _bent(c, p, q, rise, colour, False, width)


__all__ = [
    "CENTRE", "GREY", "IN", "KEKULE", "ORANGE", "OUT", "POOR", "PURPLE", "RED", "RICH", "Ring", "YELLOW", "arrow", "at_angle", "axes", "beaker", "bent",
    "block", "bond", "bridge", "group", "heading", "hill", "ion", "light", "line", "minus", "nitro", "one", "pair", "panel", "plus", "row", "same", "say",
    "sides", "smooth", "tag", "tint", "tokens",
]
