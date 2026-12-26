"""Shared by the figures of Chapter 10 of B1: a sugar as a flat ring, as a chair, as an open chain and as a plate seen from above, two rings with a link, and the
coil and the band in space.

A sugar is a short record: the atoms round its ring and, for each of them, the group above the ring and the group below it, for the view with the numbers going
round clockwise. All drawings take the groups from the same record, so they cannot differ. The canvas is in centimetres (_b1.page). α is brown and β is blue,
the carbon atom with two oxygen atoms has a green disc, and what differs from glucose is red violet."""

import math
import re
from itertools import pairwise
from pathlib import Path

import numpy as np
import yaml
from _b1 import STRUT, tint
from chb.figlib import elements
from chb.figlib.molecules import _write
from chb.figlib.tikz import FILL

GREY = "#6B7280"
ALPHA, BETA, CENTRE, OTHER = "#B45309", "#1D4ED8", "#4D7C0F", "#A21CAF"
IODINE, STAIN, PAPER = "#1E2A5A", "#92400E", "#F7F4EA"
CM = 2.54 / 72.27
WIDE = {"C": 6.5, "H": 6.75, "O": 7.0, "N": 6.75, "R": 6.6, "=": 7.0, "u": 5.0}

RING6, RING5 = ("O", 1, 2, 3, 4, 5), ("O", 2, 3, 4, 5)
SUGARS = {                                                 # number: (above, below)
    "glc": (RING6, {2: ("", "OH"), 3: ("OH", ""), 4: ("", "OH"), 5: ("CH2OH", "")}),
    "man": (RING6, {2: ("OH", ""), 3: ("OH", ""), 4: ("", "OH"), 5: ("CH2OH", "")}),
    "all": (RING6, {2: ("", "OH"), 3: ("", "OH"), 4: ("", "OH"), 5: ("CH2OH", "")}),
    "gal": (RING6, {2: ("", "OH"), 3: ("OH", ""), 4: ("OH", ""), 5: ("CH2OH", "")}),
    "frf": (RING5, {3: ("OH", ""), 4: ("", "OH"), 5: ("CH2OH", "")}),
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
                ink = self.colours.get((k, way)) or self.colours.get(k) or (ALPHA if upright and stands and name else None)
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


def bridge(c, p, q, y=None, colour="ink", width=1.4):
    """The oxygen atom between two corners: below or above them when y is given, else half way. Gives its place."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    m = np.array([(p[0] + q[0]) / 2, (p[1] + q[1]) / 2 if y is None else y])
    group(c, m, "O", colour=None if colour == "ink" else colour)
    tie(c, p, m, colour, width)
    tie(c, q, m, colour, width)
    return m


PAIRS = {                              # the left ring, the right ring, the view of the right one, the corner of the right one that takes the bond
    "maltose": (("glc", "a"), ("glc", "a"), "", 4),
    "cellobiose": (("glc", "b"), ("glc", "b"), "over", 4),
    "lactose": (("gal", "b"), ("glc", "b"), "over", 4),
    "trehalose": (("glc", "a"), ("glc", "a"), "round", 1),
    "sucrose": (("glc", "a"), ("frf", "b"), "aside", 2),
    "isomaltose": (("glc", "a"), ("glc", "a"), "", 6),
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
            c.segment(stop(at[1], at["O"]), at[1], color=ALPHA, width=wide)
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


def polar(deg, r=1.0):
    return r * np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


def bent(c, p, q, rise=0.4, colour="accent", width=1.0):
    """A curved arrow for a pair of electrons, bowed to the left of its way by rise."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    n = np.array([p[1] - q[1], q[0] - p[0]]) / np.linalg.norm(q - p)
    t = np.linspace(0, 1, 25)[:, None]
    m = (p + q) / 2 + 2 * rise * n
    c.path((1 - t) ** 2 * p + 2 * t * (1 - t) * m + t ** 2 * q, color=colour, width=width, arrow="->")


# ---------------------------------------------------------------------------------------------------------------- the two chains in space
# One unit of each chain, in Å. The next unit is the same one after a turn about the third axis and a step along it. We computed the places for this page: the bonds
# are those of a glucose ring, and the turn and the step are those of the measured coil (six units and 8 Å for one turn) and of the measured band (10.38 Å for two).
UNITS = {
    "alpha": {"O4": (3.547, -2.034, -0.503), "C4": (3.206, -3.402, -0.242), "C3": (2.870, -3.542, 1.242), "C2": (2.183, -4.869, 1.562),
              "C1": (0.986, -5.103, 0.622), "O5": (1.436, -5.083, -0.727), "C5": (2.016, -3.829, -1.115), "C6": (2.427, -3.915, -2.593),
              "O6": (2.369, -2.644, -3.231), "O2": (1.793, -4.861, 2.943), "O3": (4.091, -3.440, 1.996), "O1": (0.012, -4.089, 0.830)},
    "beta": {"O4": (-0.451, -0.821, -2.144), "C4": (-0.019, -0.249, -0.905), "C3": (-1.032, 0.772, -0.389), "C2": (-0.540, 1.366, 0.929),
              "C1": (-0.155, 0.239, 1.900), "O5": (0.765, -0.683, 1.334), "C5": (0.198, -1.321, 0.178), "C6": (1.123, -2.443, -0.314),
              "O6": (0.482, -3.233, -1.311), "O2": (-1.581, 2.193, 1.472), "O3": (-1.206, 1.815, -1.359), "O1": (0.451, 0.821, 3.046)},
}
SCREW = {"alpha": (-60.0, 8.0 / 6), "beta": (180.0, 10.38 / 2)}
SHEET = (116.0, 8.0)                      # the next band of a sheet: its direction in degrees and its distance in Å. Here each OH group finds a partner at 2.8 Å.
RING = ("O5", "C1", "C2", "C3", "C4", "C5")


def chain_in_space(kind, n):
    """n units as a list of (number of the unit, atom, place), with the oxygen atom O1 of the last one. The axis is the third direction, and the middle of the chain is at 0."""
    turn, step = SCREW[kind]
    out = []
    for k in range(n):
        a = math.radians(turn * k)
        m = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
        out += [(k, name, m @ np.array(p) + (0, 0, step * k)) for name, p in UNITS[kind].items() if name != "O1" or k == n - 1]
    mid = np.mean([p[2] for _, name, p in out if name[0] == "C"])
    return [(k, name, p - (0, 0, mid)) for k, name, p in out]


def view(scale, o, turn=0.0, end=False):
    """The place on the page and the height towards the reader. From the side the axis runs to the right, and the direction `turn` (in degrees) goes up. end=True looks along the axis."""
    up, to = np.array([*polar(turn), 0]), np.array([*polar(turn - 90), 0])
    if end:
        return lambda p: (o[0] + scale * float(p @ to), o[1] + scale * float(p @ up), float(p[2]))
    return lambda p: (o[0] + scale * float(p[2]), o[1] + scale * float(p @ up), -float(p @ to))


def ruler(c, x, y, scale, length, words):
    """A ruler for a drawing with scale cm for each Å. length is in Å."""
    w = scale * length
    c.segment((x, y), (x + w, y), color="ink", width=1.2)
    for q in (x, x + w):
        c.segment((q, y - 0.08), (q, y + 0.08), color="ink", width=0.8)
    say(c, x + w / 2, y + 0.27, words)


def sticks(c, atoms, at, r=0.09, width=1.5, colours=None, link=None, far=1.75, halo=True, faded=0.0):
    """A molecule as sticks. at gives for a place its place on the page and its height towards the reader. link is the colour of the oxygen atoms between two units."""
    seen = [at(p) for *_, p in atoms]
    last = max(k for k, *_ in atoms)
    paint = []
    low, high = min(s[2] for s in seen), max(s[2] for s in seen)
    pale = lambda h: faded * (1 - (h - low) / max(high - low, 1e-9))
    bonds = [(i, j) for i in range(len(atoms)) for j in range(i + 1, len(atoms)) if np.linalg.norm(atoms[i][2] - atoms[j][2]) < far]
    # a ball is painted after its own bonds, so that it stays a full disc
    front = {i: max([seen[i][2]] + [(seen[m][2] + seen[n][2]) / 2 for m, n in bonds if i in (m, n)]) for i in range(len(atoms))}
    for i, (k, a, p) in enumerate(atoms):
        for m, j in bonds:
            if m == i:
                h = (seen[i][2] + seen[j][2]) / 2
                ink = (colours or {}).get(k, "#374151")
                paint.append((h - 0.01, "line", seen[i][:2], seen[j][:2], tint(ink, pale(h)) if faded else ink, width))
        if a[0] == "O":
            between = a == "O4" and k > 0
            ink = link if between and link else elements.colour("O")
            paint.append((front[i], "ball", seen[i][:2], None, tint(ink, pale(seen[i][2])) if faded else ink, r * (1.35 if between and link else 1)))
    for _, what, p, q, ink, w in sorted(paint, key=lambda e: e[0]):
        if what == "line":
            if halo:
                c.segment(p, q, color="white", width=w + 1.5)
            c.segment(p, q, color=ink, width=w)
        else:
            c.circle(p, w, fill=ink, color="white", width=0.5)
    return last


# ---------------------------------------------------------------------------------------------------------------- a plate seen from above, tiles
class Plate:
    """A sugar ring seen from above, in the plane of the page. turn is the direction of the ring oxygen atom in degrees. The numbers go round clockwise, or against the
    clock when over=True: then the ring is turned over. The number 6 is the CH2OH group. A group that is up in the flat ring comes out of the paper (a full wedge), and with over=True it goes behind it."""

    def __init__(self, c, x, y, sugar="glc", form="b", turn=90.0, size=0.62, over=False, show=(), numbers=True, colour="ink", six=True, far=0.6):
        self.c, self.over, self.size = c, over, size
        self.ring, self.two = groups_of(sugar, form)
        n, s = len(self.ring), 1 if over else -1
        self.o = np.array([x, y], float)
        self.way = {k: turn + s * 360 / n * j for j, k in enumerate(self.ring)}
        self.at = {k: self.o + size * polar(a) for k, a in self.way.items()}
        disc(c, self.at[self.ring[1]], r=0.17)
        for j in range(n):
            a, b = self.ring[j], self.ring[(j + 1) % n]
            p, q = self.at[a], self.at[b]
            c.segment(stop(q, p, 0.15) if a == "O" else p, stop(p, q, 0.15) if b == "O" else q, color=colour, width=1.2)
        group(c, self.at["O"], "O")
        if numbers:
            for k in self.ring[1:]:
                number(c, self.o + 0.6 * (self.at[k] - self.o), k, CENTRE if k == self.ring[1] else "mutedtext")
        for k in show:
            up, low = self.two[k]
            self.stub(k, up or low, "up" if up else "down", far)
        if six:
            self.arm(5, 6, "up")

    def arm(self, k, n, way, angle=None, far=0.5):
        """A carbon atom outside the ring, without a letter: only its number n stands there."""
        p, a = self.at[k], self.way[k] if angle is None else angle
        q = p + far * polar(a)
        wedge(self.c, p, q, "w" if (way == "up") != self.over else "h")
        number(self.c, q + 0.18 * polar(a), n)

    def __getitem__(self, k):
        return self.at[k]

    def end(self, k, far=0.6):
        return self.at[k] + far * polar(self.way[k])

    def stub(self, k, name, way, far=0.6, colour="ink"):
        q = self.end(k, far)
        w = self.way[k] % 360
        side = "left" if 100 < w < 260 else "right"
        group(self.c, q, name, side, colour if colour != "ink" else None)
        wedge(self.c, self.at[k], stop(self.at[k], q), "w" if (way == "up") != self.over else "h", colour)


def plates(c, a, i, wi, b, j, wj, colour="ink"):
    """The link between two plates: an oxygen atom between corner i of a and corner j of b, with a wedge at each end. wi and wj are "up" or "down" for the ring itself."""
    p, q = a[i], b[j]
    u, v = polar(a.way[i]), polar(b.way[j])
    m = (p + 0.62 * u + q + 0.62 * v) / 2
    group(c, m, "O", colour=colour)
    for ring, s, w in ((a, p, wi), (b, q, wj)):
        wedge(c, s, stop(s, m), "w" if (w == "up") != ring.over else "h", colour)
    return m


def tile(c, p, r=0.42, turn=30.0, colour=GREY, fill="white", o=None, width=1.2):
    """A ring as a small tile with six corners. o is the number of the corner with the oxygen atom."""
    q = [np.asarray(p, float) + r * polar(turn + 60 * k) for k in range(6)]
    c.polygon(q, color=colour, width=width, fill=fill)
    if o is not None:
        c.circle(q[o], 0.2 * r + 0.02, color="white", width=0.4, fill=elements.colour("O"))
    return q


def oval(c, p, a, b, colour=GREY, width=1.0, fill=None, turn=0.0):
    """An ellipse with the half axes a and b."""
    t, w = np.linspace(0, 2 * np.pi, 49)[:-1], math.radians(turn)
    x, y = a * np.cos(t), b * np.sin(t)
    c.polygon(np.column_stack([p[0] + x * math.cos(w) - y * math.sin(w), p[1] + x * math.sin(w) + y * math.cos(w)]), color=colour, width=width, fill=fill)


# ---------------------------------------------------------------------------------------------------------------- a frame with two scales
class Frame:
    """A frame with two scales. f(x, y) gives the place on the page. With log=True the upright scale goes in steps of ten."""

    def __init__(self, c, box, xs, ys, xticks, yticks, across="", up="", log=False, words=None):
        self.box, self.xs, self.ys, self.log = box, xs, ys, log
        x0, y0, x1, y1 = box
        for t in yticks:
            q = self(xs[0], t)
            c.segment(q, (x1, q[1]), color="light", width=0.5)
            c.text((x0 - 0.12, q[1]), (words or {}).get(t) or minus(t), pos="left", gap=0)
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
        f = math.log10 if self.log else float
        a, b = f(self.ys[0]), f(self.ys[1])
        return np.array([x0 + (x - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (f(y) - a) / (b - a) * (y1 - y0)])

    def curve(self, c, xs, f, colour, width=1.8, dash="solid"):
        c.path([self(x, f(x)) for x in xs], color=colour, width=width, dash=dash)


def minus(t):
    """A number for a scale, with a true minus."""
    return ("$-$" if t < 0 else "") + f"{abs(t):g}"


def panel(c, x0, y0, x1, y1, colour="light", fill="white", width=0.8):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=colour, width=width, fill=fill, layer=FILL)


def arrow(c, p, q, colour="ink", width=0.9, dash="solid"):
    c.path([p, q], color=colour, width=width, arrow="->", dash=dash)


# ---------------------------------------------------------------------------------------------------------------- a coil of tiles
def tiled_coil(c, o, n, step, wide, deep, r, width=1.4):
    """n tiles on a coil with six in each turn, with a ball for each link. o is the middle, deep is how far the coil swings along the line. The tiles at the back are pale."""
    phase = [math.radians(60 * k + 40) for k in range(n)]
    at = [np.array([o[0] + step * (k - (n - 1) / 2) + deep * math.cos(a), o[1] + wide * math.sin(a)]) for k, a in enumerate(phase)]
    near = [math.cos(a) for a in phase]
    for front in (False, True):
        for k, (p, q) in enumerate(pairwise(at)):
            if (near[k] + near[k + 1] > 0) == front:
                ink = ALPHA if front else tint(ALPHA, 0.6)
                c.segment(p, q, color=ink, width=width)
                c.circle((p + q) / 2, 0.24 * r, color=None, fill=ink)
        for p, z in zip(at, near, strict=True):
            if (z > 0) == front:
                tile(c, p, r, 0, "#4B5563" if front else "#B6BCC6", width=1.0)


# ---------------------------------------------------------------------------------------------------------------- one glucose ring in space
HEAVY = ("C6", "C5", "C4", "C3", "C2", "C1", "O5", "O1", "O2", "O3", "O4", "O6")        # the order of the atoms in structures/alpha- and beta-d-glucose


def ring_in_space(form):
    """The atoms of one glucose ring as (name, place) from the record in structures/. The ring lies level, with carbon 1 to the right and the ring oxygen atom at the back.
    The three directions are right, up and towards the reader."""
    path = Path(__file__).parents[2] / "structures" / f"{form}-d-glucose.yaml"
    p = np.array(yaml.safe_load(path.read_text(encoding="utf-8"))["space"]["xyz"], float)
    at = dict(zip(HEAVY, p, strict=False))
    ring = np.array([at[k] for k in RING])
    p = p - ring.mean(axis=0)
    up = np.linalg.svd(ring - ring.mean(axis=0))[2][2]
    if up @ sum(np.cross(ring[k], ring[k - 1]) for k in range(6)) < 0:           # from above the numbers go round clockwise
        up = -up
    right = at["C1"] - at["C4"]
    right = right - (right @ up) * up
    right = right / np.linalg.norm(right)
    p = p @ np.column_stack([right, up, np.cross(right, up)])
    return [(HEAVY[k] if k < 12 else "H", q) for k, q in enumerate(p)]
