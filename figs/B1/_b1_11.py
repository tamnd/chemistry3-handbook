"""Shared by the figures of Chapter 11 of B1: a phospholipid as a formula and as a sign, a sheet of signs, a molecule from its record in two colours, and a frame
with two scales.

In this chapter ochre is the oily part of a molecule and green is the part for water. The canvas is in centimetres (_b1.page)."""

import csv
import math
import re
from pathlib import Path

import numpy as np
from _b1 import LIPID, POLAR, PROTEIN, STRUT, WATER, tint
from chb.figlib import elements
from chb.figlib.molecules import _write, structure
from chb.figlib.tikz import FILL

GREY, INK = "#6B7280", "#374151"
TAIL, HEAD = "#A16207", POLAR                              # the lines of tails and the outlines of heads
SEA = tint(WATER, 0.72)
OIL = tint(LIPID, 0.78)
EDGE, ION, COLD = "#BE123C", "#6D28D9", "#1D4ED8"
CM = 2.54 / 72.27
WIDE = {"C": 6.5, "H": 6.75, "O": 7.0, "N": 6.75, "P": 6.3}
DATA = Path(__file__).resolve().parents[2] / "data"


# ---------------------------------------------------------------------------------------------------------------- words and letters
def say(c, x, y, words, colour="ink", pos="center"):
    c.text((x, y), STRUT + words, color=colour, pos=pos, gap=0)


def heading(c, x, y, words, colour="ink", pos="center"):
    c.text((x, y), STRUT + r"\textbf{" + words + "}", color=colour, pos=pos, gap=0)


def tag(c, letter, x, y):
    c.text((x, y), r"\textbf{" + letter + "}", color="ink")


def group(c, p, letters, side="right", colour=None):
    """A group such as OH with the atom of its bond at p. side is where the rest goes."""
    row = re.findall(r"([A-Z][a-z]?)(\d*)", letters)
    if side == "left":
        row = row[1:] + row[:1]
    size = [((sum(WIDE.get(ch, 3.5) for ch in s) + 4.7 * len(n)) * CM) for s, n in row]
    x = p[0] - size[0] / 2 if side == "right" else p[0] + size[-1] / 2 - sum(size)
    for (s, n), w in zip(row, size, strict=True):
        _write(c, (x + w / 2, p[1]), rf"\mathrm{{{s}}}" + (f"_{{{n}}}" if n else ""), w, colour or (elements.word_colour(s) if s in ("O", "N", "P") else "ink"))
        x += w


def stop(p, q, room=0.17):
    """The place on the way from p to q that is `room` before q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    return q - room * (q - p) / np.linalg.norm(q - p)


def polar(deg, r=1.0):
    return r * np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


def rot(deg):
    a = math.radians(deg)
    return np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])


def arrow(c, p, q, colour="ink", width=0.9, dash="solid", both=False):
    c.path([p, q], color=colour, width=width, arrow="<->" if both else "->", dash=dash)


def bow(c, p, q, rise=0.4, colour="ink", width=1.0):
    """A curved arrow, bowed to the left of its way by rise."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    n = np.array([p[1] - q[1], q[0] - p[0]]) / np.linalg.norm(q - p)
    t = np.linspace(0, 1, 25)[:, None]
    m = (p + q) / 2 + 2 * rise * n
    c.path((1 - t) ** 2 * p + 2 * t * (1 - t) * m + t ** 2 * q, color=colour, width=width, arrow="->")


def panel(c, x0, y0, x1, y1, colour="light", fill="white", width=0.8):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=colour, width=width, fill=fill, layer=FILL)


def ruler(c, x, y, w, words, above=True):
    c.segment((x, y), (x + w, y), color="ink", width=1.2)
    for q in (x, x + w):
        c.segment((q, y - 0.08), (q, y + 0.08), color="ink", width=0.8)
    say(c, x + w / 2, y + (0.27 if above else -0.27), words)


def upright(c, x, y, h, words, side="right"):
    """A ruler that stands."""
    c.segment((x, y), (x, y + h), color="ink", width=1.2)
    for q in (y, y + h):
        c.segment((x - 0.08, q), (x + 0.08, q), color="ink", width=0.8)
    say(c, x + (0.15 if side == "right" else -0.15), y + h / 2, words, "ink", side)


def minus(t):
    return ("$-$" if t < 0 else "") + f"{abs(t):g}"


class Frame:
    """A frame with two scales. f(x, y) gives the place on the page. log is a word with the letters of the scales that go in steps of ten, such as "x"."""

    def __init__(self, c, box, xs, ys, xticks, yticks, across="", up="", log="", xwords=None, ywords=None, grid=True):
        self.box, self.xs, self.ys, self.log = box, xs, ys, log
        x0, y0, x1, y1 = box
        for t in yticks:
            q = self(xs[0], t)
            if grid:
                c.segment(q, (x1, q[1]), color="light", width=0.5)
            c.text((x0 - 0.12, q[1]), (ywords or {}).get(t) or minus(t), pos="left", gap=0)
        for t in xticks:
            q = self(t, ys[0])
            c.segment(q, q - (0, 0.09), color="ink", width=0.7)
            c.text((q[0], y0 - 0.3), (xwords or {}).get(t) or minus(t), gap=0)
        c.path([(x0, y1), (x0, y0), (x1, y0)], color="ink", width=0.9)
        if across:
            c.text((x1, y0 - 0.74), STRUT + across, pos="left", gap=0)
        if up:
            c.text((x0, y1 + 0.3), STRUT + up, pos="right", gap=0)

    def __call__(self, x, y):
        x0, y0, x1, y1 = self.box
        f = math.log10 if "x" in self.log else float
        g = math.log10 if "y" in self.log else float
        a, b, u, v = f(self.xs[0]), f(self.xs[1]), g(self.ys[0]), g(self.ys[1])
        return np.array([x0 + (f(x) - a) / (b - a) * (x1 - x0), y0 + (g(y) - u) / (v - u) * (y1 - y0)])

    def curve(self, c, xs, f, colour, width=1.8, dash="solid"):
        c.path([self(x, f(x)) for x in xs], color=colour, width=width, dash=dash)


# ---------------------------------------------------------------------------------------------------------------- formulas
def zigzag(p, along, n, b=0.36, first=1, cis=()):
    """n more corners of a chain that starts at p and runs in the direction `along` (degrees). cis has the numbers of the bonds that are cis double bonds (the bond
    from p is number 1). Gives n + 1 points."""
    out, a, s = [np.asarray(p, float)], along, first
    for k in range(1, n + 1):
        out.append(out[-1] + polar(a + 30 * s, b))
        if k in cis:                                       # the next bond turns to the same side as the last one
            a += 60 * s
        else:
            s = -s
    return out


def twin(c, p, q, colour="ink", width=1.0, side=1, gap=0.075, short=0.12):
    """The second line of a double bond, beside the first one."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = side * gap * np.array([-u[1], u[0]])
    c.segment(p + n + short * (q - p), q + n - short * (q - p), color=colour, width=width)


class Phospholipid:
    """The formula of a phospholipid with a straight tail of 16 carbon atoms and one of 18 with a cis double bond, as it is at pH 7.4. The middle carbon atom of
    glycerol is at o. turn=0 has the head at the left, and turn=-90 has it at the top. b is the length of a bond. letters=False leaves the letters out.
    flip=True gives the mirror drawing."""

    def __init__(self, c, o, b=0.42, turn=0.0, letters=True, width=1.0, tail=TAIL, head=HEAD, joint=INK, flip=False):
        m, o, side = rot(turn) @ np.diag([1.0, -1.0 if flip else 1.0]), np.asarray(o, float), -1 if flip else 1
        self.f = f = lambda x, y: o + b * (m @ np.array([x, y], float))
        h = math.sqrt(3) / 2
        put = lambda q, s: group(c, q, s) if letters else c.circle(q, 0.24 * b, color=None, fill=elements.colour(s))
        room = 0.17 if letters else 0.0
        c1, c2, c3 = f(0, 1), f(0, 0), f(-h, -0.5)
        o1, o2, o3 = f(h, 1.5), f(h, -0.5), f(-2 * h, 0)
        for p, q in ((c1, c2), (c2, c3)):
            c.segment(p, q, color=joint, width=width)
        for p, q in ((c1, o1), (c2, o2), (c3, o3)):
            c.segment(p, stop(p, q, room), color=joint, width=width)
        # the tails: the carbonyl carbon atom is number 1
        self.up = [f(*q) for q in zigzag((h, 2.5), 0, 15, 1.0, 1)]
        low = zigzag((h, -1.5), 0, 17, 1.0, -1, cis=(9,))
        self.low = [f(*q) for q in low]
        for o_, first, d, chain in ((o1, self.up[0], f(0, 3.0), self.up), (o2, self.low[0], f(0, -2.0), self.low)):
            c.segment(stop(first, o_, room), first, color=joint, width=width)
            c.segment(first, stop(first, d, room), color=joint, width=width)
            twin(c, stop(d, first, 0.0), stop(first, d, room), joint, width, side if chain is self.up else -side, 0.17 * b)
            put(d, "O")
            put(o_, "O")
            c.path(chain, color=tail, width=width * 1.25)
        twin(c, self.low[8], self.low[9], tail, width * 1.25, side, 0.19 * b)
        put(o3, "O")
        # the head
        k = max(1.1, 0.48 / b) if letters else 1.0                                  # longer bonds at P, so that they can be seen between the letters
        u, w = -(2 + k) * h, -k / 2
        p = f(u, w)
        a, d, e = f(u, w + k), f(u, w - k), f(u - k * h, 0)
        for q in (o3, a, d, e):
            c.segment(stop(q, p, room), stop(p, q, room), color=head, width=width)
        twin(c, stop(a, p, room), stop(p, a, room), head, width, side, 0.17 * b, 0.0)
        x = u - k * h
        g, i, n = f(x - h, -0.5), f(x - 2 * h, 0), f(x - 3 * h, -0.5)
        c.path([stop(g, e, room), g, i, stop(i, n, room)], color=head, width=width)
        for t in (110, 180, 250):
            q = n + max(b, 0.34 if letters else 0) * (m @ polar(t))
            c.segment(stop(q, n, room), q, color=head, width=width)
        for q, s in ((p, "P"), (a, "O"), (d, "O"), (e, "O"), (n, "N")):
            put(q, s)
        self.p, self.n, self.minus, self.plus = p, n, d, n
        if letters:
            c.text(d + ((0.2, 0.14) if not turn or flip else (-0.2, 0.16)), r"\footnotesize $-$", color="#BE123C", gap=0)
            c.text(n + ((0.17, 0.27) if turn else (0.12, 0.27)), r"\footnotesize $+$", color="#1D4ED8", gap=0)


class Bare:
    """A molecule from its record as a skeleton in our colours. paint gives a colour for the number of an atom (from 0). o is the place of the middle of the drawing."""

    def __init__(self, c, name, o, b=0.36, turn=0.0, flip=False, paint=None, width=1.1, letters=True):
        m = structure(f"structures/{name}.yaml")
        q = np.array(m.xy, float)
        if flip:
            q[:, 0] *= -1
        q = (q - (q.max(0) + q.min(0)) / 2) @ rot(turn).T
        q -= (q.max(0) + q.min(0)) / 2
        self.at = at = np.asarray(o, float) + b * q
        self.mol = m
        near = {k: [] for k in range(len(at))}
        for e in m.bonds:
            near[e.a].append(e.b)
            near[e.b].append(e.a)
        paint = paint or (lambda k: "ink")
        room = lambda k: 0.17 if m.atoms[k].symbol != "C" and letters else 0.0
        for e in m.bonds:
            p, r = at[e.a], at[e.b]
            s, t = stop(r, p, room(e.a)), stop(p, r, room(e.b))
            mid = (s + t) / 2
            for u, v, k in ((s, mid, e.a), (mid, t, e.b)):
                c.segment(u, v, color=paint(k), width=width)
            if e.order == 2:
                others = [at[k] for k in near[e.a] + near[e.b] if k not in (e.a, e.b)]
                n = np.array([-(r - p)[1], (r - p)[0]])
                side = 1 if sum(float((k - p) @ n) for k in others) >= 0 else -1
                twin(c, s, t, paint(e.a), width, side, 0.19 * b)
        for k, a in enumerate(m.atoms):
            if a.symbol != "C" and letters:
                side = "right" if all(at[j][0] <= at[k][0] + 0.02 for j in near[k]) else "left"
                group(c, at[k], a.symbol + ("H" + (str(a.h) if a.h > 1 else "") if a.h else ""), side, None)


# ---------------------------------------------------------------------------------------------------------------- the sign, and sheets of signs
def wave(p, along, length, bend=0.0, seed=1, soft=0.05, n=22, side=1):
    """A tail as a soft line from p. bend is how far a cis double bond throws the lower half to the side."""
    rng = np.random.default_rng(seed)
    f1, f2, a1, a2 = rng.uniform(0.9, 1.5), rng.uniform(1.8, 2.6), rng.uniform(0, 6.28), rng.uniform(0, 6.28)
    u = polar(along)
    v = np.array([-u[1], u[0]])
    out = []
    for t in np.linspace(0, 1, n):
        w = soft * min(1, 3 * t) * (math.sin(6.28 * f1 * t + a1) - math.sin(a1) * (1 - t) + 0.5 * math.sin(6.28 * f2 * t + a2))
        w += side * bend * max(0.0, (t - 0.5) / 0.5)
        out.append(np.asarray(p, float) + t * length * u + w * v)
    return out


def lipid(c, p, along=-90.0, tails=2, length=1.2, r=0.17, gap=None, head=HEAD, tail=TAIL, bend=0.0, seed=1, soft=0.05, width=1.3, fill=0.55, cholesterol=False):
    """The sign of a lipid: a disc for the head at p and one or two lines for the tails, which run in the direction `along` (degrees)."""
    p, u = np.asarray(p, float), polar(along)
    v = np.array([-u[1], u[0]])
    gap = 0.95 * r if gap is None else gap
    if cholesterol:
        c.path([p, p + 0.25 * length * u], color=tail, width=width)
        a, b = p + 0.18 * length * u, p + 0.62 * length * u
        c.polygon([a + 0.55 * r * v, b + 0.55 * r * v, b - 0.55 * r * v, a - 0.55 * r * v], color=tail, width=0.9, fill=tint(tail, 0.45))
        c.path(wave(b, along, 0.3 * length, 0, seed, soft), color=tail, width=width)
        c.circle(p, 0.5 * r, color=head, width=0.9, fill=tint(head, fill))
        return
    for k in range(tails):
        s = 0 if tails == 1 else (1 if k else -1)
        c.path(wave(p + 0.5 * s * gap * v, along, length, bend if k == tails - 1 else 0.0, 17 * seed + k, soft, side=s or 1), color=tail, width=width)
    c.circle(p, r, color=head, width=1.0, fill=tint(head, fill))


def sheet(c, x0, x1, y, half=1.45, step=0.42, r=0.17, seed=1, soft=0.05, leave=(), jitter=0.03, tails=2, marks=None, width=1.2, **more):
    """A flat piece of a sheet: the middle of the oil is at y, and the heads are `half` above and below. leave has pairs (layer, number) that stay empty.
    marks gives another colour of the head and of the tails for some. Gives the places of the heads."""
    rng, n = np.random.default_rng(seed), round((x1 - x0) / step) + 1
    out = {}
    for layer, s in (("up", 1), ("low", -1)):
        for k in range(n):
            q = (x0 + (x1 - x0) * k / (n - 1), y + s * (half + rng.uniform(-jitter, jitter)))
            out[layer, k] = np.array(q)
            if (layer, k) in leave:
                continue
            ink = (marks or {}).get((layer, k))
            lipid(c, q, -90 * s, tails, half - 0.06, r, seed=seed * 100 + k + (50 if s < 0 else 0), soft=soft, width=width, **({"head": ink, "tail": ink, "fill": 0.2} if ink else {}), **more)
    return out


def ball(c, o, inner, n_in, n_out, half=0.62, r=0.1, seed=1, a0=0.0, a1=360.0, soft=0.025, width=0.9, water=True):
    """A closed ball of a sheet, cut open: the inner heads are at the radius `inner`, and the outer ones at inner + 2 half + the gap."""
    o = np.asarray(o, float)
    outer = inner + 2 * half + 0.06
    full = a1 - a0 >= 360
    if water and full:
        c.circle(o, inner, color=None, fill=SEA, layer=FILL)
    for rad, n, s in ((inner, n_in, 1), (outer, n_out, -1)):
        for k in range(n):
            a = a0 + (a1 - a0) * (k / n if full else k / (n - 1))
            lipid(c, o + polar(a, rad), a if s > 0 else a + 180, 2, half - 0.02, r, seed=seed * 100 + k, soft=soft, width=width)
    return outer


def rows(path):
    with open(DATA / path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


__all__ = ["CM", "COLD", "DATA", "EDGE", "GREY", "HEAD", "INK", "ION", "LIPID", "OIL", "PROTEIN", "SEA", "TAIL", "WATER", "Bare", "Frame", "Phospholipid", "arrow",
           "ball", "bow", "group", "heading", "lipid", "minus", "panel", "polar", "rot", "rows", "ruler", "say", "sheet", "stop", "tag", "tint", "twin", "upright",
           "wave", "zigzag"]
