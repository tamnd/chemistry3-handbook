"""Shared by the figures of Chapter 2 of E3: a plot in centimetres, a sugar as a flat ring, two rings with a link, and chains of starch.

The flat ring is the drawing of Chapter 10 of B1 and the plot that of B2, cut to what this chapter needs. A sugar is a short record: the atoms round its ring and,
for each of them, the group above and the group below. The canvas is in centimetres (_e3.page). The carbon atom with two oxygen atoms has a green disc. A link that
points down (α) is ochre, as sugar is in this volume, and a link that points up (β) is blue violet.
"""

import csv
import math
import re
from pathlib import Path

import numpy as np
from _e3 import AIR, COMPUTED, FAT, FILL, GREY, INK, INVENTED, MEASURED, PROTEIN, STRUT, SUGAR, WATER, bubble, coil, drop, hexagon, page, tint, words, zigzag
from chb.figlib import BACK, FULL, WIDE, elements, figure
from chb.figlib.molecules import _write
from chb.figlib.tikz import FILL as UNDER

FINE = "footnotesize"
DOWN, UP, CENTRE = SUGAR, "#6D28D9", "#4D7C0F"
CM = 2.54 / 72.27
WIDTH = {"C": 6.5, "H": 6.75, "O": 7.0, "N": 6.75, "R": 6.6}
DATA = Path(__file__).resolve().parents[2] / "data" / "E3"
UNIT, WATER_MASS = 162.14, 18.015                         # g/mol of one unit of a chain of glucose and of water

RING6, RING5 = ("O", 1, 2, 3, 4, 5), ("O", 2, 3, 4, 5)
SUGARS = {                                                 # number: (above, below)
    "glc": (RING6, {2: ("", "OH"), 3: ("OH", ""), 4: ("", "OH"), 5: ("CH2OH", "")}),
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


def tokens(letters):
    out = []
    for symbol, number in re.findall(r"([A-Z][a-z]?|=)(\d*)", letters):
        w = (sum(WIDTH.get(ch, 3.5) for ch in symbol) + (4.7 * len(number) if number else 0)) * CM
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
    own = WIDTH.get((row[0] if side == "right" else row[-1])[0], 6.5) * CM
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
    c.circle(p, r, color=None, fill=tint(colour, pale), layer=UNDER)


def number(c, p, n, colour="mutedtext"):
    c.text(p, r"\footnotesize " + str(n), color=colour)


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


def figures(v, form="{:g}"):
    """A number with a true minus sign."""
    s = form(v) if callable(form) else form.format(v)
    return "$-$" + s[1:] if s.startswith("-") else s


def power(v):
    """A power of ten as the text writes it: 1, 10, 100, and then ten with an exponent."""
    k = round(math.log10(v))
    return {0: "1", 1: "10", 2: "100"}.get(k, f"$10^{{{k}}}$")


class Plot:
    """A frame from (x0, y0) to (x1, y1) in centimetres for the numbers xs = (from, to) and ys = (from, to)."""

    def __init__(self, c, frame, xs, ys, logx=False, logy=False):
        self.c, self.frame, self.logx, self.logy = c, frame, logx, logy
        self.xs, self.ys = [math.log10(v) for v in xs] if logx else list(xs), [math.log10(v) for v in ys] if logy else list(ys)

    def at(self, x, y):
        x0, y0, x1, y1 = self.frame
        x, y = math.log10(x) if self.logx else x, math.log10(y) if self.logy else y
        return (x0 + (x - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (y - self.ys[0]) / (self.ys[1] - self.ys[0]) * (y1 - y0))

    def u(self, x):
        return self.at(x, 1 if self.logy else 0)[0]

    def v(self, y):
        return self.at(1 if self.logx else 0, y)[1]

    def axes(self, xticks=(), yticks=(), xlabel="", ylabel="", fx=None, fy=None, left=True, bottom=True, grid=False):
        c, (x0, y0, x1, y1) = self.c, self.frame
        fx, fy = fx or (power if self.logx else "{:g}"), fy or (power if self.logy else "{:g}")
        for y in yticks:
            v = self.v(y)
            if grid and y0 + 0.02 < v:
                c.segment((x0, v), (x1, v), color=tint(GREY, 0.78), width=0.4, layer=BACK)
            c.segment((x0 - 0.09, v), (x0, v), color=INK, width=0.6)
            c.text((x0 - 0.16, v), figures(y, fy), pos="left", gap=0, size=FINE, tick=True)
        for x in xticks:
            u = self.u(x)
            c.segment((u, y0 - 0.09), (u, y0), color=INK, width=0.6)
            c.text((u, y0 - 0.32), STRUT + figures(x, fx), size=FINE, tick=True)
        if left:
            c.segment((x0, y0), (x0, y1), color=INK, width=0.8)
        if bottom:
            c.segment((x0, y0), (x1, y0), color=INK, width=0.8)
        if xlabel:
            c.text(((x0 + x1) / 2, y0 - (0.78 if xticks else 0.3)), STRUT + xlabel)
        if ylabel:
            c.text((x0 - 0.1, y1 + 0.3), STRUT + ylabel, pos="right", gap=0)

    def points(self, xs, ys, color=INK, width=1.0, dash="solid", **kw):
        """A line through the points. What lies outside the frame is an error of the figure and not of the reader."""
        path = [self.at(float(a), float(b)) for a, b in zip(xs, ys, strict=True)]
        x0, y0, x1, y1 = self.frame
        assert all(x0 - 0.05 <= a <= x1 + 0.05 and y0 - 0.05 <= b <= y1 + 0.05 for a, b in path), "a point outside the frame"
        self.c.path(path, color=color, width=width, dash=dash, **kw)

    def dots(self, xs, ys, r=1.5, color=INK, hollow=False):
        for a, b in zip(xs, ys, strict=True):
            self.c.point(self.at(float(a), float(b)), color=color, r=r, hollow=hollow)

    def upright(self, x, y0=None, y1=None, color=GREY, width=0.9, dash="dashed"):
        u = self.u(x)
        self.c.segment((u, self.frame[1] if y0 is None else self.v(y0)), (u, self.frame[3] if y1 is None else self.v(y1)), color=color, width=width, dash=dash)

    def level(self, y, a=None, b=None, color=GREY, width=0.9, dash="dashed"):
        v = self.v(y)
        self.c.segment((self.frame[0] if a is None else self.u(a), v), (self.frame[2] if b is None else self.u(b), v), color=color, width=width, dash=dash)

    def room(self, a, b, color=GREY, k=0.88):
        """A pale stripe from a to b behind the plot."""
        x0, x1 = self.u(a), self.u(b)
        self.c.polygon([(x0, self.frame[1]), (x1, self.frame[1]), (x1, self.frame[3]), (x0, self.frame[3])], fill=tint(color, k), color=None, layer=BACK)

    def text(self, x, y, said, color=INK, pos="center", **kw):
        kw.setdefault("gap", 0)
        self.c.text(self.at(x, y), STRUT + said, color=color, pos=pos, **kw)


def card(c, x0, y0, x1, y1, color="muted", fill="white", width=0.9, r=0.14):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill, layer=UNDER)


def rect(c, x0, y0, x1, y1, fill, color=None, width=0.6, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width, **kw)


def head(c, x, y, said, color=INK, pos="center"):
    c.text((x, y), STRUT + r"\textbf{" + said + "}", color=color, pos=pos, gap=0)


def table(folder, name):
    """The rows of a file of data/E3."""
    with open(DATA / folder / "extract" / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def foods():
    """The composition of the foods, by name, per 100 g."""
    return {r["food"]: r for r in table("foods-composition", "foods.csv")}
