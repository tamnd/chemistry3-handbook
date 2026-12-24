"""Shared by the figures of Chapter 13 of O2: a sugar as a flat ring, as a chair, as a ladder and as a skeleton with wedges.

A sugar is a short record: the atoms round its ring and, for each of them, the group above the ring and the group below it, for the view with the numbers going
round clockwise. SUGARS has them, and each was compared with the hands of its record in structures/. All four drawings take the groups from the same record, so they
cannot differ. The canvas is in centimetres (_o2.page). α is brown and β is blue, and the carbon atom with two oxygen atoms has a green disc."""

import math
import re

import numpy as np
from _o2 import CENTRE, IN, OUT, STRUT, TRAFFIC, WRONG, page, tint
from _o2 import bent as _bent

from chb.figlib import elements
from chb.figlib.molecules import _write
from chb.figlib.tikz import FILL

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
            for k in self.ring[1:]:
                q0 = s * flat[self.ring.index(k)]
                side, level = np.sign(q0[0]), np.sign(q0[1])
                m = self[k] + ((-0.25 * side, -0.02) if abs(q0[1]) < 0.3 else (0.2 * side, 0.2 * level) if s * q0[1] < 0 else (-0.17 * side, -0.2 * level))
                number(c, m, k, CENTRE if k == self.first else "mutedtext")
            self._six()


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


__all__ = ["ALPHA", "BETA", "CENTRE", "CM", "Chair", "Flat", "GREY", "HONEY", "IN", "OUT", "SUGARS", "SYRUP", "Skeleton", "WRONG", "arrow", "bent", "bridge", "disc", "door",
           "group", "heading", "ladder", "lock", "number", "page", "pair", "panel", "polar", "say", "stop", "tag", "tie", "tint", "wedge"]
