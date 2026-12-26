"""Shared by the figures of Chapter 10 of O2: a ring of six carbon atoms with a corner up, its guests, and the ion with one place that has four bonds.

The canvas is in centimetres (_o2.page). Place 1 is the upper corner, where the guest sits, and the places go round clockwise. So 2 and 6 are ortho, 3 and 5
are meta, and 4 is para. A ring is always drawn with sticks, and an ion with its five other carbon atoms in one of three arrangements."""

import math
import re

import numpy as np
from _o2 import CENTRE, IN, OUT, POOR, RICH, STRUT, tint
from _o2 import bent as _bent

from chb.figlib import elements
from chb.figlib.molecules import _write
from chb.figlib.tikz import FILL

GREY = "#6B7280"
SECOND = "#B45309"                                         # the second guest of a ring; always with other words or another mark
KEKULE = ((1, 2), (3, 4), (5, 6))
FACTOR = {                                                 # data/O2/ring-shares: ortho, meta, para, for the exchange of hydrogen at 70 degrees C
    "toluene": (219.0, 6.1, 450.0), "anisole": (73000.0, 3.32, 190000.0), "chlorobenzene": (0.035, 0.001, 0.161)}
WIDE = {"C": 6.5, "H": 6.75, "O": 7.0, "N": 6.75, "S": 5.0, "R": 6.6, "E": 6.1, "B": 6.37, "r": 3.53, "l": 2.5, "I": 3.25, "D": 6.87, "T": 6.5, "F": 5.9, "e": 4.0, "X": 6.75, "Z": 5.5, "=": 7.0}
CM = 2.54 / 72.27


def speed(ortho, meta, para):
    """The speed of a whole ring, with benzene as 1."""
    return (2 * ortho + 2 * meta + para) / 6


def shares(ortho, meta, para):
    """The shares of the three products, in percent."""
    whole = 2 * ortho + 2 * meta + para
    return 200 * ortho / whole, 200 * meta / whole, 100 * para / whole


def ion(place):
    """The three arrangements of the ion with the newcomer at a place: (the atom with the plus, the two double bonds)."""
    a = [(place + k - 1) % 6 + 1 for k in range(1, 6)]
    return [(a[0], ((a[1], a[2]), (a[3], a[4]))), (a[2], ((a[0], a[1]), (a[3], a[4]))), (a[4], ((a[0], a[1]), (a[2], a[3])))]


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


def pair(c, p, toward, colour="ink", gap=0.2):
    """A lone pair beside the letter at p, in the direction toward (degrees)."""
    u = np.array([math.cos(math.radians(toward)), math.sin(math.radians(toward))])
    n = np.array([-u[1], u[0]])
    for s in (-0.055, 0.055):
        c.circle(np.asarray(p, float) + gap * u + s * n, 0.027, color=None, fill=colour)


class Ring:
    """A ring of six carbon atoms with its middle at (x, y) and the bond length b."""

    def __init__(self, c, x, y, b=0.62, double=KEKULE, colour="ink", width=0.9):
        self.c, self.o, self.b, self.colour, self.width = c, np.array([x, y], float), b, colour, width
        for k in range(1, 7):
            c.segment(self[k], self[k % 6 + 1], color=colour, width=width)
        for k, m in double:
            p, q = self[k] + 0.16 * (self.o - self[k]), self[m] + 0.16 * (self.o - self[m])
            u = q - p
            c.segment(p + 0.04 * u, q - 0.04 * u, color=colour, width=width)

    def unit(self, k):
        t = math.radians(90 - 60 * (k - 1))
        return np.array([math.cos(t), math.sin(t)])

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
        group(self.c, q, letters, side or ("left" if k in (5, 6) else "right"), colour)
        return q

    def two(self, k, first="E", second="H", colours=(IN, None), spread=30, far=0.95, thick=True):
        """The atom k with four bonds: the newcomer and the H that will leave. Gives the two places."""
        t0 = 90 - 60 * (k - 1)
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

    def spot(self, k, colour, r=0.2, k_tint=0.75):
        self.c.circle(self[k], r, color=None, fill=tint(colour, k_tint), layer=FILL)


def arenium(c, x, y, place, k, guest=None, b=0.62, newcomer="E", at=1, colour=None, far=1.0, inside=False, plus_far=0.36):
    """One drawing (k = 0, 1, 2) of the ion with a newcomer at a place and a guest at the place `at`. k = 3 is the fourth one, where a pair of the guest
    makes a double bond with the ring, and the place must be ortho or para. inside puts the plus of the atom `at` into the ring."""
    if k < 3:
        spot, double = ion(place)[k]
    else:
        spot, double = next(e for e in ion(place) if e[0] == at)
    r = Ring(c, x, y, b, double)
    r.two(place, newcomer)
    if guest:
        r.head = r.guest(at, guest, colour, far, double=k == 3)
    if k < 3 and spot == at and (guest or inside):
        r.plus_in(spot)
    elif k < 3:
        r.plus(spot, plus_far)
    return r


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


def to_letter(c, p, q, letters, colour="ink", ink=None, side="right", double=False, width=0.9):
    """A bond from the corner p to the letters at q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = 0.04 * np.array([-u[1], u[0]]) if double else np.zeros(2)
    for s in (1, -1) if double else (1,):
        c.segment(p + s * n, q - 0.17 * u + s * n, color=colour, width=width)
    group(c, q, letters, side, ink)


def umbrella(c, r, k, colour="ink", width=0.9):
    """The tert-butyl group as sticks at the atom k of a ring. Gives its middle atom."""
    q = r.out(k)
    line(c, r[k], q, colour=colour, width=width)
    t = math.atan2(r.unit(k)[1], r.unit(k)[0])
    for d in (-75, 0, 75):
        a = t + math.radians(d)
        line(c, q, q + 0.8 * r.b * np.array([math.cos(a), math.sin(a)]), colour=colour, width=width)
    return q


def chain(c, r, k, turn=1, ketone=False, colour="ink", width=0.9):
    """The chain C-CH(CH3)2 at the atom k of a ring, with C=O (ketone) or CH2 at the ring."""
    q = r.out(k)
    m = q + r.b * r.unit(k + turn)
    line(c, r[k], q, m, m + r.b * r.unit(k), colour=colour, width=width)
    line(c, m, m + r.b * r.unit(k + 2 * turn), colour=colour, width=width)
    if ketone:
        to_letter(c, q, q + r.b * r.unit(k - turn), "O", colour, double=True, width=width)
    return q


def benzoyl(c, r, k, turn=1, ketone=True, colour="ink", width=0.9):
    """A second ring at the atom k of a ring, behind C=O (ketone) or behind CH2. Gives the atom between the rings and the second ring."""
    q = r.out(k)
    u = r.unit(k + turn)
    line(c, r[k], q, q + r.b * u, colour=colour, width=width)
    o = q + 2 * r.b * u
    second = Ring(c, *o, r.b, colour=colour, width=width)
    if ketone:
        to_letter(c, q, q + r.b * r.unit(k - turn), "O", colour, double=True, width=width)
    return q, second


def wavy(c, p, q, waves=2, high=0.06, colour=GREY):
    """A chain that goes on from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = q - p
    n = np.array([-u[1], u[0]]) / np.linalg.norm(u)
    c.path([p + s * u + high * math.sin(2 * math.pi * waves * s) * n for s in np.linspace(0, 1, 16 * waves + 1)], color=colour, width=1.0)


def bent(c, p, q, rise=0.4, colour="accent", width=0.9):
    """A curved arrow drawn by hand, for the sign of a pull or a push. The arrows of a step come from mechanisms/."""
    _bent(c, p, q, rise, colour, False, width)


__all__ = ["CENTRE", "CM", "FACTOR", "GREY", "IN", "KEKULE", "OUT", "POOR", "RICH", "Ring", "SECOND", "arenium", "arrow", "axes", "bent", "benzoyl", "block",
           "chain", "group", "heading", "ion", "line", "pair", "panel", "plus", "same", "say", "shares", "smooth", "speed", "tag", "tint", "to_letter", "umbrella", "wavy"]
