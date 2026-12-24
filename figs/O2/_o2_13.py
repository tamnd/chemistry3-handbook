"""Shared by the figures of Chapter 13 of O2: a sugar as a flat ring, as a chair, as a ladder and as a skeleton with wedges.

A sugar is a short record: the atoms round its ring and, for each of them, the group above the ring and the group below it, for the view with the numbers going
round clockwise. SUGARS has them, and each was compared with the hands of its record in structures/. All four drawings take the groups from the same record, so they
cannot differ. The canvas is in centimetres (_o2.page). α is brown and β is blue, and the carbon atom with two oxygen atoms has a green disc."""

import csv
import math
import re
from pathlib import Path

import numpy as np
from _o2 import CENTRE, IN, OUT, STRUT, TRAFFIC, WRONG, page, tint
from _o2 import bent as _bent

from chb import molecule as mo
from chb.figlib import elements, models
from chb.figlib.molecules import _write
from chb.figlib.tikz import FILL

DIAL = Path(__file__).resolve().parents[2] / "data/O2/glucose-dial/extract"
GREY = TRAFFIC
ALPHA, BETA = OUT, IN
HONEY, SYRUP = "#D9A441", "#F3DFA6"
CM = 2.54 / 72.27
WIDE = {"C": 6.5, "H": 6.75, "O": 7.0, "N": 6.75, "R": 6.6, "=": 7.0, "u": 5.0}

RING6, RING5 = ("O", 1, 2, 3, 4, 5), ("O", 2, 3, 4, 5)
SUGARS = {                                                 # number: (above, below)
    "glc": (RING6, {2: ("", "OH"), 3: ("OH", ""), 4: ("", "OH"), 5: ("CH2OH", "")}),
    "man": (RING6, {2: ("OH", ""), 3: ("OH", ""), 4: ("", "OH"), 5: ("CH2OH", "")}),
    "gal": (RING6, {2: ("", "OH"), 3: ("OH", ""), 4: ("OH", ""), 5: ("CH2OH", "")}),
    "tal": (RING6, {2: ("OH", ""), 3: ("OH", ""), 4: ("OH", ""), 5: ("CH2OH", "")}),
    "nag": (RING6, {2: ("", "NHCOCH3"), 3: ("OH", ""), 4: ("", "OH"), 5: ("CH2OH", "")}),
    "frf": (RING5, {3: ("OH", ""), 4: ("", "OH"), 5: ("CH2OH", "")}),
    "frp": (("O", 2, 3, 4, 5, 6), {3: ("OH", ""), 4: ("", "OH"), 5: ("", "OH")}),
}
SIX = ((0.5, 0.56), (1.0, 0.0), (0.5, -0.56), (-0.5, -0.56), (-1.0, 0.0), (-0.5, 0.56))
FIVE = ((0.0, 0.6), (0.92, 0.14), (0.52, -0.54), (-0.52, -0.54), (-0.92, 0.14))
VIEWS = {"": (1, 1, 1), "round": (-1, -1, 1), "over": (1, -1, -1), "aside": (-1, 1, -1)}     # turned about the upright line, about the level line, and in the page


def groups_of(sugar, form):
    """The groups of a sugar in the form "a" or "b"."""
    ring, two = SUGARS[sugar]
    two = dict(two)
    first = ring[1]
    rest = "CH2OH" if first == 2 else ""
    two[first] = ("OH", rest) if form == "b" else (rest, "OH")
    return ring, two


# ---------------------------------------------------------------------------------------------------------------- words and letters
def say(c, x, y, words, colour="ink", pos="center"):
    c.text((x, y), STRUT + words, color=colour, pos=pos, gap=0)


def heading(c, x, y, words, colour="ink", pos="center"):
    c.text((x, y), STRUT + r"\textbf{" + words + "}", color=colour, pos=pos, gap=0)


def tag(c, letter, x, y):
    c.text((x, y), r"\textbf{" + letter + "}", color="ink")


def tokens(letters):
    out = []
    for symbol, number in re.findall(r"([A-Z][a-z]?|=)(\d*)", letters):
        w = (sum(WIDE.get(ch, 3.5) for ch in symbol) + (4.7 * len(number) if number else 0)) * CM
        out.append((symbol, (rf"\mathrm{{{symbol}}}" if symbol != "=" else "=") + (f"_{{{number}}}" if number else ""), w))
    return out


def turned(letters):
    """The group for the left side of a ring, with the atom of the bond at the right end: CH2OH becomes HOH2C."""
    parts, out, k = re.findall(r"[A-Z][a-z]?\d*", letters), [], 0
    while k < len(parts):
        h = [parts[k]]
        while k + 1 < len(parts) and parts[k + 1][0] == "H":
            k += 1
            h.append(parts[k])
        out.insert(0, "".join([*h[1:], h[0]]))
        k += 1
    return "".join(out)


def group(c, p, letters, side="right", colour=None):
    """A group with the atom of its bond at p. side is where the rest goes."""
    p = np.asarray(p, float)
    row = tokens(letters if side == "right" else turned(letters))
    whole = sum(w for *_, w in row)
    own = WIDE.get((row[0] if side == "right" else row[-1])[0], 6.5) * CM
    x = p[0] - own / 2 if side == "right" else p[0] + own / 2 - whole
    for symbol, tex, w in row:
        _write(c, (x + w / 2, p[1]), tex, w, colour or (elements.word_colour(symbol) if symbol in ("O", "N") else "ink"))
        x += w
    return whole


def stop(p, q, room=0.17):
    """The place on the way from p to q that is `room` before q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    return q - room * (q - p) / np.linalg.norm(q - p)


def tie(c, p, q, colour="ink", width=1.0, dash="solid", room=0.17):
    """A bond from the corner p to a letter at q."""
    c.segment(p, stop(p, q, room), color=colour, width=width, dash=dash)


def disc(c, p, colour=CENTRE, r=0.2, pale=0.72):
    c.circle(p, r, color=None, fill=tint(colour, pale), layer=FILL)


def number(c, p, n, colour="mutedtext"):
    c.text(p, r"\footnotesize " + str(n), color=colour)


def wedge(c, p, q, kind, colour="ink", wide=0.075):
    """A full wedge "w" or a broken one "h" from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = q - p
    n = np.array([-u[1], u[0]]) / np.linalg.norm(u)
    if kind == "w":
        c.polygon([p, q + wide * n, q - wide * n], color=colour, width=0.2, fill=colour)
    else:
        m = max(4, round(np.linalg.norm(u) / 0.085))
        for k in range(m):
            t = (k + 0.7) / m
            c.segment(p + t * u - wide * (0.25 + 0.75 * t) * n, p + t * u + wide * (0.25 + 0.75 * t) * n, color=colour, width=0.8)


# ---------------------------------------------------------------------------------------------------------------- the four drawings
class Sugar:
    """What the drawings share: `self[k]` is the place of an atom of the ring ("O" or its number) and `self.tip[k, "up"]` that of a group."""

    def __getitem__(self, k):
        return self.at[k]

    def _begin(self, c, sugar, form, change, leave, colours):
        self.c, (self.ring, self.two) = c, groups_of(sugar, form)
        self.two.update(change or {})
        for k, way in leave:
            up, low = self.two[k]
            self.two[k] = ("", low) if way == "up" else (up, "")
        self.first, self.colours, self.tip = self.ring[1], colours or {}, {}
        self.form = form

    def _six(self):
        """The number 6 beside the carbon atom outside the ring, and in fructose also the number 1."""
        for k, n in ((5, 6), *(((2, 1),) if self.first == 2 else ())):
            for way, name in zip(("up", "down"), self.two.get(k, ("", "")), strict=True):
                if name == "CH2OH":
                    q = self.tip[k, way]
                    number(self.c, q + (0, 0.27 if q[1] > self[k][1] else -0.27), n)


class Flat(Sugar):
    """The flat ring of Haworth. view turns the molecule ("round", "over", "aside"), and paper=True turns the drawing by half a turn."""

    def __init__(self, c, x, y, sugar="glc", form="b", size=1.0, view="", paper=False, numbers=False, mark=True, change=None, leave=(), colours=None, reach=0.62,
                 letters=True, short=False):
        self._begin(c, sugar, form, change, leave, colours)
        shape, n = SIX if len(self.ring) == 6 else FIVE, len(self.ring)
        sx, sy, su = VIEWS[view]
        s = -1 if paper else 1
        self.o = np.array([x, y], float)
        flat = [np.array([sx * a, sy * b]) for a, b in shape]
        self.at = {k: self.o + s * size * q for k, q in zip(self.ring, flat, strict=True)}
        self.s, self.su = s, su
        if mark:
            disc(c, self[self.first])
        front = {k for k, q in zip(self.ring, flat, strict=True) if q[1] < -0.3}
        for j in range(n):
            a, b = self.ring[j], self.ring[(j + 1) % n]
            p, q = self[a], self[b]
            if a in front and b in front:
                c.segment(stop(q, p) if a == "O" else p, stop(p, q) if b == "O" else q, color="ink", width=3.0)
            elif a in front or b in front:
                near, far = (p, q) if a in front else (q, p)
                if "O" in (a, b):
                    near, far = (stop(far, near), far) if "O" in front else (near, stop(near, far))
                u = (far - near) / np.linalg.norm(far - near)
                m = 1.5 * CM * np.array([-u[1], u[0]])
                c.path([far, near + m, near - m], color="ink", width=0.2, closed=True, fill="ink")
            else:
                c.segment(stop(q, p) if a == "O" else p, stop(p, q) if b == "O" else q, color="ink", width=1.0)
        group(c, self["O"], "O")
        for k, (up, low) in self.two.items():
            q0 = flat[self.ring.index(k)]
            for way, name, sign in (("up", up, 1), ("down", low, -1)):
                d = s * su * sign                                                   # +1: up on the page
                inner = d * s * q0[1] < -0.3 * 1 and abs(q0[1]) > 0.3
                far = (0.37 if inner else reach) * size
                q = self[k] + np.array([0, d * far])
                self.tip[k, way] = q
                if not name:
                    continue
                colour = self.colours.get((k, way)) or (self.colours.get(k) if name != "" else None)
                if letters:
                    side = "left" if s * q0[0] < -0.8 or (inner and s * q0[0] > 0) else "right"
                    if short and name == "CH2OH":
                        c.segment(self[k], q, color=colour or "ink", width=1.0)
                        continue
                    group(c, q, name, side, colour)
                    tie(c, self[k], q, colour or "ink")
                else:
                    c.segment(self[k], q, color=colour or "ink", width=1.0)
        if numbers:
            self.put_numbers({k: k for k in self.ring[1:]})
            self._six()

    def put_numbers(self, names):
        """names gives for a corner the number that is written there."""
        for k, n in names.items():
            q0 = self[k] - self.o
            side, level = np.sign(q0[0]), np.sign(q0[1])
            inner = self.two[k][0 if q0[1] < 0 else 1] if self.s * self.su > 0 else self.two[k][1 if q0[1] < 0 else 0]
            if abs(q0[1]) < 0.2:
                d = (-0.25 * side, -0.02)
            elif q0[1] < 0:
                d = (0.2 * side, 0.2 * level)
            else:
                d = (-0.17 * side, -0.2 * level) if not inner else (0.0, 0.25)
            number(self.c, self[k] + d, n, CENTRE if n == self.first else "mutedtext")


INSIDE = ((0, 0), (-0.2, 0.22), (0.16, 0.18), (0.2, 0.19), (0.2, -0.16), (0.0, -0.25))          # the way from a corner of the chair to its number


def corners(turn=-20.0, tilt=26.0):
    """The ideal chair on the page: for each corner its place and the ends of its upright and of its outward bond, for bonds of length 1. Corner 0 is the oxygen
    atom at the back right, and the corners run clockwise as seen from above. The corners 0, 2 and 4 stand above the others: the chair 4C1 of the D sugars."""
    r, z, t, out = math.sqrt(8 / 9), 1 / 6, math.radians(tilt), []
    flat = lambda p: np.array([p[0], p[2] * math.cos(t) + p[1] * math.sin(t)])
    for k in range(6):
        a, s = math.radians(60 - 60 * k + turn), 1 if k % 2 == 0 else -1
        u = np.array([math.cos(a), math.sin(a), 0])
        p = r * u + (0, 0, s * z)
        out.append((flat(p), flat(p + (0, 0, s)), flat(p + math.sqrt(8 / 9) * u - (0, 0, s / 3)), s))
    return out


class Chair(Sugar):
    """The chair. A group that stands upright is brown when upright=True."""

    def __init__(self, c, x, y, sugar="glc", form="b", size=0.9, paper=False, numbers=False, mark=True, change=None, leave=(), colours=None, upright=False, reach=0.8,
                 hydrogens=False, wrong=None, turn=-20.0, tilt=26.0):
        self._begin(c, sugar, form, change, leave, colours)
        s, o = (-1 if paper else 1), np.array([x, y], float)
        shape = corners(turn, tilt)
        self.s, self.o, self.at = s, o, {k: o + s * size * q[0] for k, q in zip(self.ring, shape, strict=True)}
        if mark:
            disc(c, self[self.first])
        for j in range(6):
            a, b = self.ring[j], self.ring[(j + 1) % 6]
            p, q = self[a], self[b]
            c.segment(stop(q, p) if a == "O" else p, stop(p, q) if b == "O" else q, color="ink", width=1.1)
        group(c, self["O"], "O")
        for k in self.ring[1:]:
            up, low = self.two.get(k, ("", ""))
            base, axial, out, high = shape[self.ring.index(k)]
            for way, name in (("up", up), ("down", low)):
                stands = (way == "up") == (high > 0)
                far = 0.95 if stands and self.ring.index(k) == 2 else reach + 0.25 if name == "CH2OH" else reach
                q = self[k] + s * far * size * ((axial if stands else out) - base)
                if wrong == k and name:                                             # the fault of a drawing: the group on the side where no bond can be
                    q, stands = self[k] - s * 0.55 * size * (axial - base) + (s * 0.24, 0), True
                self.tip[k, way] = q
                if not name and not hydrogens:
                    continue
                ink = self.colours.get((k, way)) or self.colours.get(k) or (OUT if upright and stands and name else None)
                j = self.ring.index(k)
                left = (j in (3, 4) and wrong != k) or (j == 2 and not stands) if s > 0 else j in (1, 5) or (j == 2 and stands)
                side = "left" if left else "right"
                if name:
                    group(c, q, name, side, ink)
                    if stands and j == 2:                                               # this bond is in front of the bond between corner 5 and the oxygen atom
                        c.segment(self[k] + 0.35 * (q - self[k]), stop(self[k], q), color="white", width=5.0)
                    c.segment(self[k], stop(self[k], q), color=ink or "ink", width=1.4 if ink else 1.0)
                else:
                    q = self[k] + 0.75 * (q - self[k])
                    group(c, q, "H", "right", GREY)
                    c.segment(self[k], stop(self[k], q, 0.15), color=GREY, width=0.7)
        if numbers:
            for k in self.ring[1:]:
                number(c, self.inside(k), k, CENTRE if k == self.first else "mutedtext")
            self._six()

    def inside(self, k):
        """The free place beside corner k, inside the ring."""
        return self[k] + self.s * np.array(INSIDE[self.ring.index(k)])


class Skeleton(Sugar):
    """The ring in the page, with a full wedge for a group above it and a broken one for a group below. start turns the ring."""

    def __init__(self, c, x, y, sugar="glc", form="b", size=0.75, start=30.0, numbers=False, mark=True, change=None, colours=None):
        self._begin(c, sugar, form, change, (), colours)
        n = len(self.ring)
        self.o = np.array([x, y], float)
        ways = {k: math.radians(start - 360 / n * j) for j, k in enumerate(self.ring)}
        self.at = {k: self.o + size * np.array([math.cos(a), math.sin(a)]) for k, a in ways.items()}
        if mark:
            disc(c, self[self.first])
        for j in range(n):
            a, b = self.ring[j], self.ring[(j + 1) % n]
            p, q = self[a], self[b]
            c.segment(stop(q, p) if a == "O" else p, stop(p, q) if b == "O" else q, color="ink", width=1.0)
        group(c, self["O"], "O")
        for k, (up, low) in self.two.items():
            for way, name in (("up", up), ("down", low)):
                if name:
                    u = np.array([math.cos(ways[k]), math.sin(ways[k])])
                    q = self[k] + 0.85 * size * u
                    self.tip[k, way] = q
                    ink = self.colours.get(k)
                    group(c, q, name, "left" if u[0] < -0.3 else "right", ink)
                    wedge(c, self[k], stop(self[k], q), "w" if way == "up" else "h", ink or "ink")
        if numbers:
            for k in self.ring[1:]:
                number(c, self.o + 0.66 * (self[k] - self.o), k, CENTRE if k == self.first else "mutedtext")
            self._six()


def ladder(c, x, y, rows, top="CHO", bottom="CH2OH", step=0.62, arm=0.5, numbers=False, colours=None, first=1, mark=True):
    """The projection of Fischer: rows is a word such as "RLRR" for the inner carbon atoms from above. first is the row of the C=O (0 is above the word).
    Gives the places of the carbon atoms from above, with the ends."""
    n = len(rows)
    at = [np.array([x, y + (n + 1) / 2 * step - k * step]) for k in range(n + 2)]
    colours = colours or {}
    for k in range(1, n):
        c.segment(at[k], at[k + 1], color="ink", width=1.0)
    for k, name, q in ((0, top, at[1]), (n + 1, bottom, at[n])):
        group(c, at[k], name)
        tie(c, q, at[k])
    if mark:
        disc(c, at[first - 1])
    for k, way in enumerate(rows, 1):
        s = {"R": 1, "L": -1, "=": 0}[way]
        if s == 0:
            q = at[k] + (arm, 0)
            for d in (-0.04, 0.04):
                c.segment(at[k] + (0, d), stop(at[k], q) + (0, d), color="ink", width=1.0)
            group(c, q, "O")
            continue
        q, h = at[k] + (s * arm, 0), at[k] - (s * arm, 0)
        ink = colours.get(k + 1)
        group(c, q, "OH", "right" if s > 0 else "left", ink)
        tie(c, at[k], q, ink or "ink")
        group(c, h, "H")
        tie(c, at[k], h)
    if numbers:
        for k, p in enumerate(at):
            number(c, (x - arm - 0.62, p[1]), k + 1, CENTRE if k + 1 == first else "mutedtext")
    return at


# ---------------------------------------------------------------------------------------------------------------- bridges, signs, frames
def bridge(c, p, q, y=None, colour="ink", width=1.4):
    """The oxygen atom between two corners: below or above them when y is given, else half way. Gives its place."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    m = np.array([(p[0] + q[0]) / 2, (p[1] + q[1]) / 2 if y is None else y])
    group(c, m, "O", colour=None if colour == "ink" else colour)
    tie(c, p, m, colour, width)
    tie(c, q, m, colour, width)
    return m


def lock(c, x, y, closed=True, colour=None, s=0.17):
    """A small lock: closed, or with its bow open."""
    colour = colour or (OUT if closed else CENTRE)
    a = np.radians(np.linspace(0, 180, 24))
    dx = 0.0 if closed else -1.15 * s
    bow = [(x + dx + 0.72 * s * math.cos(t), y + 0.55 * s + 1.0 * s * math.sin(t)) for t in a]
    if closed:
        bow = [(bow[0][0], y), *bow, (bow[-1][0], y)]
    else:
        bow = [(bow[0][0], y), *bow]
    c.path(bow, color=colour, width=1.5)
    c.rounded_rect(x - 1.05 * s, y - 1.0 * s, x + 1.05 * s, y + 0.6 * s, 0.04, color=colour, width=0.6, fill=colour)


# ---------------------------------------------------------------------------------------------------------------- two rings with one oxygen atom between them
PAIRS = {                              # the left ring, the right ring, the view of the right one, the corner of the right one that takes the bond
    "maltose": (("glc", "a"), ("glc", "a"), "", 4),
    "cellobiose": (("glc", "b"), ("glc", "b"), "over", 4),
    "lactose": (("gal", "b"), ("glc", "b"), "over", 4),
    "chitin": (("nag", "b"), ("nag", "b"), "over", 4),
    "trehalose": (("glc", "a"), ("glc", "a"), "round", 1),
    "sucrose": (("glc", "a"), ("frf", "b"), "aside", 2),
    "isomaltose": (("glc", "a"), ("glc", "a"), "", 6),
    "allolactose": (("gal", "b"), ("glc", "b"), "", 6),
}


def pair(c, x, y, kind, size=0.8, gap=0.95, ink="ink", numbers=False, left=None, right=None, joined=True, **more):
    """Two flat rings of PAIRS with the oxygen atom between them. (x, y) is the middle of the left ring. left and right have more settings of one ring.
    Gives both rings and the place of the oxygen atom."""
    (s1, f1), (s2, f2), view, end = PAIRS[kind]
    way = "down" if f1 == "a" else "up"
    left, right = dict(left or {}), dict(right or {})
    left["leave"] = [*left.get("leave", ()), (1, way)]
    a = Flat(c, x, y, s1, f1, size, numbers=numbers, **{**more, **left})
    d = 1 if way == "up" else -1
    if end == 6:
        o = a[1] + (0, d * 0.62 * size)
        carbon = o + (0.95, 0)
        five = carbon - (0, 0.72 * size)
        b = Flat(c, five[0] + 0.5 * size, five[1] - 0.56 * size, s2, f2, size, view, numbers=numbers, **{**more, "leave": [(5, "up")], **right})
        group(c, o, "O", colour=None if ink == "ink" else ink)
        tie(c, a[1], o, ink, 1.4)
        c.segment(stop(carbon, o), carbon, color=ink, width=1.4)
        c.segment(carbon, five, color=ink, width=1.4)
        return a, b, o
    own = "down" if end == 4 else ("down" if f2 == "a" else "up")
    width = 1.0 if end != 2 else 0.92
    right["leave"] = [*right.get("leave", ()), (end, own)]
    b = Flat(c, x + (1 + width) * size + gap, y, s2, f2, size, view, numbers=numbers, **{**more, **right})
    if not joined:
        return a, b, None
    o = bridge(c, a[1], b[end], a[1][1] + d * 0.55 * size, ink)
    return a, b, o


def door(c, ring, closed=False, s=0.15, dx=0.42, dy=0.0):
    """The small lock beside the first carbon atom of a ring."""
    way = np.sign(ring[ring.first][0] - ring.o[0])
    lock(c, ring[ring.first][0] + way * dx, ring[ring.first][1] + dy, closed, s=s)


def panel(c, x0, y0, x1, y1, colour="light", fill="white", width=0.8):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=colour, width=width, fill=fill, layer=FILL)


def arrow(c, p, q, top="", low="", colour="ink", width=0.9, dash="solid", way="->"):
    c.path([p, q], color=colour, width=width, arrow=way, dash=dash)
    x, y = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    if top:
        say(c, x, y + 0.26, top)
    if low:
        say(c, x, y - 0.28, low)


def bent(c, p, q, rise=0.4, colour="accent", width=1.0):
    """A curved arrow drawn by hand."""
    _bent(c, p, q, rise, colour, False, width)


def polar(deg, r=1.0):
    return r * np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


# ---------------------------------------------------------------------------------------------------------------- numbers: the readings, a frame with scales, a ruler
def readings(form, celsius="20"):
    """The readings of Isbell and Pigman in °S: the times in minutes, the readings, and the one at the end."""
    with open(DIAL / "readings.csv", encoding="utf-8") as h:
        rows = [r for r in csv.DictReader(h) if r["form"] == form and r["celsius"] == celsius]
    return ([float(r["minutes"]) for r in rows if r["minutes"] != "end"], [float(r["reading_degree_s"]) for r in rows if r["minutes"] != "end"],
            next(float(r["reading_degree_s"]) for r in rows if r["minutes"] == "end"))


def fit(form, celsius="20"):
    """Their fitted line: the end in °S, start minus end, the decimal rate for a minute, and the degrees of an angle for one °S."""
    with open(DIAL / "lines.csv", encoding="utf-8") as h:
        r = next(r for r in csv.DictReader(h) if r["form"] == form and r["celsius"] == celsius)
    return tuple(float(r[k]) for k in ("end_reading", "start_minus_end", "decimal_rate_per_minute", "degrees_per_reading"))


class Frame:
    """A frame with two scales. f(x, y) gives the place on the page."""

    def __init__(self, c, box, xs, ys, xticks, yticks, across="", up="", grid=True):
        self.box, self.xs, self.ys = box, xs, ys
        x0, y0, x1, y1 = box
        for t in yticks:
            q = self(xs[0], t)
            if grid:
                c.segment(q, (x1, q[1]), color="light", width=0.5)
            c.text((x0 - 0.12, q[1]), minus(t), pos="left", gap=0)
        for t in xticks:
            q = self(t, ys[0])
            c.segment(q, q - (0, 0.09), color="ink", width=0.7)
            c.text((q[0], y0 - 0.3), minus(t), gap=0)
        c.path([(x0, y1), (x0, y0), (x1, y0)], color="ink", width=0.9)
        if across:
            c.text((x1, y0 - 0.72), STRUT + across, pos="left", gap=0)
        if up:
            c.text((x0, y1 + 0.3), STRUT + up, pos="right", gap=0)

    def __call__(self, x, y):
        x0, y0, x1, y1 = self.box
        return np.array([x0 + (x - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (y - self.ys[0]) / (self.ys[1] - self.ys[0]) * (y1 - y0)])


def minus(t, sign=False):
    """A number for a scale, with a true minus."""
    words = f"{abs(t):g}"
    return "$-$" + words if t < 0 else ("+" if sign and t > 0 else "") + words


def ruler(c, x0, x1, y, beta, alpha, end, name, step=10, ask=True):
    """A ruler from pure β to pure α, with a mark at the end of the dial."""
    at = lambda v: x0 + (v - beta) / (alpha - beta) * (x1 - x0)
    c.polygon([(x0, y), (x1, y), (x1, y + 0.5), (x0, y + 0.5)], color="ink", width=0.9, fill=tint(HONEY, 0.82))
    v = math.ceil(beta / step) * step
    while v <= alpha:
        c.segment((at(v), y), (at(v), y + (0.26 if v % (5 * step) == 0 else 0.15)), color="ink", width=0.7)
        v += step
    for v, form, colour in ((beta, "β", BETA), (alpha, "α", ALPHA)):
        heading(c, at(v), y + 0.85, f"pure {form} {name}".strip(), colour)
        c.text((at(v), y - 0.3), f"{v:+.1f}".replace("-", "$-$"), color=colour, gap=0)
    m = at(end)
    c.polygon([(m, y + 0.5), (m - 0.16, y + 0.86), (m + 0.16, y + 0.86)], color=CENTRE, width=0.5, fill=CENTRE)
    say(c, m, y + 1.12, "at the end " + minus(end, True), CENTRE)
    for a, b, colour in ((x0, m, BETA), (m, x1, ALPHA)):
        c.path([(a + 0.06, y - 0.78), (b - 0.06, y - 0.78)], color=colour, width=1.1, arrow="<->")
    return at


# ---------------------------------------------------------------------------------------------------------------- the open chain, bent like a ring
class Open:
    """The bent open chain, or the ring at the moment after it has closed. way is "up" or "down": where the oxygen atom of carbon 1 is. The OH groups of
    carbon 2, 3 and 4 are left out. bond=True joins the oxygen atom of carbon 5 to carbon 1. o5 and o1 are the letters of the two oxygen atoms."""

    def __init__(self, c, x, y, size=1.1, way="up", bond=False, o5="OH", o1="O", double=True, numbers=(1, 2, 5), wide=1.6, tint_o=None):
        s = 1 if way == "up" else -1
        flat = {"O": (0.5, 0.56), 1: (1.0, 0.0), 2: (0.5, -0.56), 3: (-0.5, -0.56), 4: (-1.0, 0.0), 5: (-0.5, 0.56)}
        if not bond:
            flat.update({"O": (0.34, 0.66), 1: (1.2, -0.12)})
        self.at = at = {k: np.array([x, y]) + size * np.array(q) for k, q in flat.items()}
        disc(c, at[1])
        for a, b in ((2, 3), (3, 4), (4, 5)):
            c.segment(at[a], at[b], color="ink", width=1.0)
        c.segment(at[1], at[2], color="ink", width=1.0)
        tie(c, at[5], at["O"])
        self.o1 = o = at[1] + (0, s * 0.78 * size)
        self.six = at[5] + (0, 0.62 * size)
        tie(c, at[5], self.six)
        group(c, self.six, "CH2OH", "left")
        if double:
            u = np.array([0.045, 0])
            for d in (-1, 1):
                c.segment(at[1] + d * u, stop(at[1], o) + d * u, color="ink", width=1.0)
            q = at[1] + (0.42 * size, -0.12 * s)
            group(c, q, "H")
            tie(c, at[1], q)
        else:
            tie(c, at[1], o)
        group(c, o, o1, colour=tint_o)
        if bond:
            c.segment(stop(at[1], at["O"]), at[1], color=OUT, width=wide)
        group(c, at["O"], "O")
        self.h = None
        if o5 == "OH":
            self.h = at["O"] + (0.06, 0.46 * size)
            tie(c, at["O"], self.h)
            group(c, self.h, "H")
        for k in numbers:
            d = {1: (-0.24, 0.02), 2: (0.1, -0.25), 5: (0.05, -0.27)}[k]
            number(c, at[k] + d, k, CENTRE if k == 1 else "mutedtext")

    def __getitem__(self, k):
        return self.at[k]


def dots(c, p, deg, colour="ink"):
    """A pair of electrons beside the letter at p, in the direction deg."""
    u, n = polar(deg, 0.23), polar(deg + 90, 0.055)
    for s in (-1, 1):
        c.circle(np.asarray(p) + u + s * n, 0.028, color=colour, width=0.3, fill=colour)


def charge(c, p, sign, colour=None):
    colour = colour or (OUT if sign == "+" else IN)
    c.circle(p, 0.12, color=colour, width=0.6, fill="white")
    c.segment((p[0] - 0.065, p[1]), (p[0] + 0.065, p[1]), color=colour, width=0.8)
    if sign == "+":
        c.segment((p[0], p[1] - 0.065), (p[0], p[1] + 0.065), color=colour, width=0.8)


def both_ways(c, x, y, w=0.7, colour="ink"):
    """Two half arrows, one each way."""
    c.path([(x - w / 2, y + 0.06), (x + w / 2, y + 0.06), (x + w / 2 - 0.16, y + 0.17)], color=colour, width=0.9)
    c.path([(x + w / 2, y - 0.06), (x - w / 2, y - 0.06), (x - w / 2 + 0.16, y - 0.17)], color=colour, width=0.9)


# ---------------------------------------------------------------------------------------------------------------- things of the kitchen
def jar(c, x, y, w=2.6, h=3.0, level=0.72, fill=HONEY, lid=None, grains=0, seed=3):
    """A glass jar on the line y. grains is the number of pale crystals in it."""
    a, b = x - w / 2, x + w / 2
    top = y + level * h
    c.rounded_rect(a + 0.08, y + 0.08, b - 0.08, top, 0.16, color=None, fill=fill, layer=FILL)
    c.rounded_rect(a, y, b, y + h, 0.24, color=GREY, width=1.3)
    if lid:
        c.rounded_rect(a + 0.1, y + h, b - 0.1, y + h + 0.45, 0.08, color=GREY, width=1.0, fill=lid)
    specks(c, (a + 0.2, y + 0.2, b - 0.2, top - 0.12), grains, seed)


def tile(c, p, r=0.42, turn=0.0, colour=GREY, fill="white", o=None, width=1.3, sides=6):
    """A ring as a small tile. o is the number of the corner with the oxygen atom."""
    q = [np.asarray(p, float) + r * polar(turn + 360 / sides * k) for k in range(sides)]
    c.polygon(q, color=colour, width=width, fill=fill)
    if o is not None:
        c.circle(q[o], 0.2 * r + 0.02, color="ink", width=0.4, fill=elements.colour("O"))
    return q


def key(c, x, y, letter, colour, s=1.0):
    """A key with a letter in its bow."""
    c.segment((x + 0.3 * s, y), (x + 1.15 * s, y), color=colour, width=2.4)
    for d in (0.8, 1.05):
        c.segment((x + d * s, y), (x + d * s, y - 0.2 * s), color=colour, width=2.0)
    c.circle((x, y), 0.3 * s, color=colour, width=2.0, fill="white")
    c.text((x, y), letter, color=colour)


def oval(c, p, a, b, colour=GREY, width=1.0, fill=None, turn=0.0):
    """An ellipse with the half axes a and b."""
    t, w = np.linspace(0, 2 * np.pi, 49)[:-1], math.radians(turn)
    x, y = a * np.cos(t), b * np.sin(t)
    c.polygon(np.column_stack([p[0] + x * math.cos(w) - y * math.sin(w), p[1] + x * math.sin(w) + y * math.cos(w)]), color=colour, width=width, fill=fill)


def specks(c, box, n, seed=3, r=(0.05, 0.11), fill="white"):
    """n small crystals in a box: cut squares, each turned in its own way."""
    rng = np.random.default_rng(seed)
    x0, y0, x1, y1 = box
    done = []
    for _ in range(60 * n):
        if len(done) == n:
            break
        p, s, a = rng.uniform((x0, y0), (x1, y1)), rng.uniform(*r), rng.uniform(0, 90)
        if all(np.hypot(*(p - q)) > s + t + 0.02 for q, t in done):
            done.append((p, s))
            c.polygon([p + polar(a + d, s * k) for d, k in ((0, 1.3), (70, 0.9), (180, 1.3), (250, 0.9))], color=GREY, width=0.35, fill=fill)


__all__ = ["ALPHA", "BETA", "CENTRE", "CM", "Chair", "Flat", "Frame", "GREY", "HONEY", "IN", "OUT", "Open", "SUGARS", "SYRUP", "Skeleton", "WRONG", "arrow",
           "bent", "BONDS", "between", "both_ways", "bridge", "charge", "cut_sucrose", "disc", "door", "dots", "fit", "group", "heading", "jar", "key",
           "ladder", "lock", "minus", "number", "oval", "page", "pair", "panel", "part", "polar", "readings", "rings_round", "ruler", "say", "solid",
           "specks", "stop", "tag", "tie", "tile", "tint", "wedge"]


# ---------------------------------------------------------------------------------------------------------------- in space, and between two drawings
def solid(name):
    """The record of a molecule as (molecule with all its H atoms, places in angstroms), turned so that the middle plane of its first ring of six lies level and
    the ring oxygen atom is at the back. For a sugar with the numbers going round clockwise from above, above is up. Gives also the atoms of the ring: O and carbon 1 to 5."""
    full, places = mo.solid(mo.load(str(Path(__file__).resolve().parents[2] / "structures" / f"{name}.yaml")))
    p = np.asarray(places, float)
    ring = ring_of(full)
    mid = p[ring].mean(axis=0)
    up = sum(np.cross(p[ring[k]] - mid, p[ring[(k + 1) % 6]] - mid) for k in range(6))
    up = -up / np.linalg.norm(up)                                              # clockwise from above
    back = p[ring[0]] - mid
    back = back - back @ up * up
    back /= np.linalg.norm(back)
    right = np.cross(up, -back)
    return full, np.stack([(p - mid) @ right, (p - mid) @ up, -(p - mid) @ back], axis=1), ring


def ring_of(full):
    """The atoms of the ring of six with one oxygen atom: O, then carbon 1 (it has two oxygen atoms) to carbon 5."""
    sym = [a.symbol for a in full.atoms]
    for o in (i for i, s in enumerate(sym) if s == "O"):
        for first in full._near(o):
            if sum(sym[j] == "O" for j in full._near(first)) != 2:
                continue
            ways = [[first]]
            while ways:
                w = ways.pop()
                if len(w) == 5:
                    if o in full._near(w[-1]):
                        return [o, *w]
                    continue
                ways += [[*w, j] for j in full._near(w[-1]) if sym[j] == "C" and j not in w]
    raise ValueError("no ring of six with one oxygen atom")


def part(full, places, keep, add=None):
    """Some atoms of a molecule as a molecule of their own. add = (atom of keep, atom outside): one more H atom in the direction of the bond that was cut."""
    keep = list(keep)
    new = {i: k for k, i in enumerate(keep)}
    atoms, xyz = [full.atoms[i] for i in keep], [places[i] for i in keep]
    bonds = [mo.Bond(new[b.a], new[b.b], b.order) for b in full.bonds if b.a in new and b.b in new]
    if add:
        i, j = add
        u = places[j] - places[i]
        bonds.append(mo.Bond(new[i], len(atoms)))
        atoms.append(mo.Atom("H"))
        xyz.append(places[i] + 0.97 * u / np.linalg.norm(u))
    xyz = np.array(xyz)
    heavy = [k for k, a in enumerate(atoms) if a.symbol != "H"]
    return mo.Molecule("", atoms, bonds, record={"space": {"xyz": (xyz - (xyz[heavy].min(axis=0) + xyz[heavy].max(axis=0)) / 2).tolist()}})


def cut_sucrose():
    """Sucrose and its two halves as they sit in it, moved apart. The oxygen atom between them is in both halves, and each has a new H atom on it. For each molecule
    comes the number of this oxygen atom and those of the carbon atoms that hold two oxygen atoms."""
    full, p, ring = solid("sucrose")
    sym = [a.symbol for a in full.atoms]
    c1 = ring[1]
    mid = next(o for o in full._near(c1) if sym[o] == "O" and o != ring[0])
    c2 = next(j for j in full._near(mid) if j != c1)

    def side(start):
        seen, todo = {mid}, [start]
        while todo:
            i = todo.pop()
            if i not in seen:
                seen.add(i)
                todo += [j for j in full._near(i) if j not in seen]
        return sorted(seen)

    glucose, fructose = side(c1), side(c2)
    whole = part(full, p, range(len(sym)))
    return [(whole, [mid], [c1, c2]), (part(full, p, glucose, (mid, c2)), [glucose.index(mid)], [glucose.index(c1)]),
            (part(full, p, fructose, (mid, c1)), [fructose.index(mid)], [fructose.index(c2)])]


def rings_round(c, mol, marks, turn, tilt, scale, at, colour):
    """A ring round each marked atom of a molecule in space."""
    _, places = mo.solid(mol)
    for i in marks:
        q = models.view(places[i], turn, tilt)
        f = 14 / (14 - q[2])
        c.circle(np.asarray(at) + scale * f * np.asarray(q[:2]), 0.44 * scale * f, color=colour, width=1.8)


def stages():
    """The four drawings of β-glucose as places of the same atoms, with a bond of the ring as the length 1 or nearly so: ladder, flat ring, chair, skeleton.
    1 to 6 are the carbon atoms, "O" is the oxygen atom of the ring, and "a" to "d" are those of carbon 1 to 4."""
    class Nothing:
        def __getattr__(self, name):
            return lambda *a, **k: None

    names = {1: "a", 2: "b", 3: "c", 4: "d", 5: 6}
    ladder_at = {k: np.array([0.0, 2.52 - 0.72 * k]) for k in range(1, 7)}
    arms = {"a": ladder_at[1] + (0.5, 0.42), **{n: ladder_at[k] + (0.68 * s, 0) for k, n, s in ((2, "b", 1), (3, "c", -1), (4, "d", 1), (5, "O", 1))}}
    beside = {1: (0.3, -0.06), 2: (-0.27, 0), 3: (0.27, 0), 4: (-0.27, 0), 5: (-0.27, 0)}
    out = [({**ladder_at, **arms}, beside)]
    flat_beside = {1: (0.25, -0.16), 2: (-0.05, 0.25), 3: (0, -0.27), 4: (-0.22, 0.14), 5: (-0.26, 0.07)}
    for kind, size, near in ((Flat, 1.15, flat_beside), (Chair, 1.1, {**{k: INSIDE[k] for k in range(2, 6)}, 1: (0.08, -0.28)}), (Skeleton, 1.05, None)):
        r = kind(Nothing(), 0, 0, "glc", "b", size, mark=False)
        at = {**r.at, **{names[k]: q for (k, way), q in r.tip.items() if r.two[k][0 if way == "up" else 1]}}
        out.append((at, near or {**{k: -0.32 * at[k] for k in range(2, 6)}, 1: np.array([0, -0.32])}))
    return out


BONDS = ((1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (5, "O"), (1, "a"), (2, "b"), (3, "c"), (4, "d"))


def curl():
    """For each bond of BONDS its length and its angle in the ladder and in the flat ring. The chain curls clockwise, and so do O3 and carbon 6."""
    (a, _), (b, _) = stages()[:2]
    out = []
    for i, j in BONDS:
        (l0, a0), (l1, a1) = ((np.hypot(*(s[j] - s[i])), math.degrees(math.atan2(*(s[j] - s[i])[::-1]))) for s in (a, b))
        if j == "c":
            a0 = -180.0
        if j in (2, 3, 4, 5, 6, "c"):
            while a1 > a0:
                a1 -= 360
        out.append((l0, a0, l1, a1))
    return out


def between(t):
    """The places at the step t, from 0 (ladder) to 3 (skeleton), and the ways from the carbon atoms to their numbers. In the first step the chain curls: each bond
    turns, so what was right goes down. At 0.65 the chain is a C, and then carbon 5 turns: its OH comes up and carbon 6 goes out of the way."""
    s = stages()
    k = min(int(t), 2)
    w = t - k
    f = w if k else min(w / 0.65, 1)
    near = {n: (1 - f) * np.array(s[k][1][n]) + f * np.array(s[k + 1][1][n]) for n in range(1, 6)}
    if k:
        return {n: (1 - w) * s[k][0][n] + w * s[k + 1][0][n] for n in s[k][0]}, near
    at = {1: np.zeros(2)}
    u, v = min(w / 0.65, 1), max((w - 0.65) / 0.35, 0)
    for (i, j), (l0, a0, l1, a1) in zip(BONDS, curl(), strict=True):
        way = {"O": -45.0, 6: -330.0}.get(j, a1)
        far = (1 - v) * l0 + v * l1 if j == "O" else (1 - u) * l0 + u * l1
        at[j] = at[i] + far * polar((1 - u) * a0 + u * way + v * (a1 - way))
    ends = [np.mean([x[n] for n in range(1, 6)], axis=0) for x in (s[0][0], s[1][0])]
    move = (1 - w) * ends[0] + w * ends[1] - np.mean([at[n] for n in range(1, 6)], axis=0)
    return {n: q + move for n, q in at.items()}, near
