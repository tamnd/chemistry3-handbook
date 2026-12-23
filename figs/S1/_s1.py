"""Shared by the figures of S1: the people of the book, the materials with their patterns, the pots and the things.

One look for the whole volume. Each material has a colour and a pattern, so that a child also finds it in a grey print:
wood has grain, metal has white shine, plastic has dots, glass has two bright strokes, pottery has a blue glaze line,
paper has ruled lines, kitchen paper has a net of dents, cloth has a weave, rubber has a zigzag, stone has speckles. Three silly ones come on top for
Chapter 1: chocolate has squares, wool has stitches, ice has cracks.

The people have fixed clothes. Mai: black hair, red shirt, blue trousers. Sam: curly hair, green and white stripes, grey
trousers. The grandfather: grey hair, glasses, blue jacket, brown trousers. Teddy: brown, with a blue patch. The adult
stands or sits beside the child in every picture of an activity, and the child has both feet on the floor.

Every drawing is in centimetres of the printed page. An `Art` is a place on the canvas with its own size and turn; `warp`
bends all that is drawn through it, pattern included, so that a pot of chocolate can go soft.
"""

import math
import random

import numpy as np

from chb.figlib import LABEL, MAIN

COLOURS = "real"
CM = 2.54
INK = "#2B2B33"
TEA, WATER, WATER_EDGE = "#C27A2C", "#A9DBF2", "#4A9CC7"
WALL, FLOOR, TABLE, TABLE_EDGE = "#FFF6E3", "#EAD9BF", "#E9BE8A", "#9A6A3A"
STRUT = r"\vphantom{\"Ag}"                             # it keeps the words of a row on one line
WORD = "LARGE"                                    # the size of the words in a picture

# fill, outline, colour of the pattern
MATERIALS = {
    "wood": ("#DDAE74", "#7A4B22", "#B57F45"),
    "metal": ("#BFC8D2", "#46505C", "#FFFFFF"),
    "plastic": ("#F26B5E", "#8F261D", "#FFD0C8"),
    "glass": ("#DDF2FB", "#4C93B5", "#FFFFFF"),
    "pottery": ("#FBF4E6", "#4C4A55", "#2F6DB5"),
    "paper": ("#FFFFFF", "#5B6472", "#A9BBD6"),
    "kitchen paper": ("#FFFFFF", "#5B6472", "#B9CFE4"),
    "sponge": ("#F6D465", "#8A6A1E", "#D9AE3A"),
    "cloth": ("#A894DC", "#4B3A86", "#D6CBF2"),
    "rubber": ("#3F8F68", "#1C4A35", "#9AD3B5"),
    "stone": ("#B4AFA8", "#55504A", "#6F6962"),
    "chocolate": ("#7B4A2D", "#3F2112", "#9C6643"),
    "wool": ("#F2A3B7", "#A33D5C", "#CC5F80"),
    "ice": ("#D3EDF9", "#4F9FC4", "#FFFFFF"),
}


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, CM * width, 0, CM * height)
    c.size = WORD


# ---------------------------------------------------------------------------------------------- shapes
def spline(pts, closed=True, n=8):
    """A soft curve through the points."""
    p = np.asarray(pts, float)
    k = len(p)
    get = (lambda i: p[i % k]) if closed else (lambda i: p[min(max(i, 0), k - 1)])
    out = []
    for i in range(k if closed else k - 1):
        a, b, c, d = get(i - 1), get(i), get(i + 1), get(i + 2)
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    if not closed:
        out.append(p[-1])
    return np.array(out)


def oval(p, rx, ry, turn=0.0, n=40):
    a = np.linspace(0, 2 * math.pi, n, endpoint=False)
    x, y, t = rx * np.cos(a), ry * np.sin(a), math.radians(turn)
    return np.stack([p[0] + x * math.cos(t) - y * math.sin(t), p[1] + x * math.sin(t) + y * math.cos(t)], axis=1)


def box(x0, y0, x1, y1, r=0.1):
    """A rectangle with round corners, with points on its long sides, so that a warp can bend them."""
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
    out = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        out += [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in np.radians(np.linspace(a0, a0 + 90, 5))]
    return dense(out, 0.25)


def dense(pts, step=0.25, closed=True):
    """The same line with a point on each `step`."""
    p, out = [np.asarray(q, float) for q in pts], []
    ends = p[1:] + p[:1] if closed else p[1:]
    for a, b in zip(p, ends, strict=closed):
        n = max(1, int(np.linalg.norm(b - a) / step))
        out += [a + (b - a) * i / n for i in range(n)]
    return np.array(out if closed else [*out, p[-1]])


def tube(pts, w0, w1=None, soft=True):
    """The outline of a thick line with round ends, w0 wide at its start and w1 at its end."""
    p = spline(pts, closed=False) if soft and len(pts) > 2 else dense(pts, 0.2, closed=False)
    p = np.array([q for i, q in enumerate(p) if i == 0 or np.linalg.norm(q - p[i - 1]) > 1e-6])
    d = np.gradient(p, axis=0)
    d /= np.linalg.norm(d, axis=1)[:, None]
    nrm = np.stack([-d[:, 1], d[:, 0]], axis=1)
    w = np.linspace(w0, w0 if w1 is None else w1, len(p))[:, None] / 2

    def cap(q, e, r):
        a0 = math.atan2(e[1], e[0])
        return [(q[0] + r * math.cos(a0 + t), q[1] + r * math.sin(a0 + t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 9)[1:-1]]

    return np.array([*(p - nrm * w), *cap(p[-1], d[-1], w[-1][0]), *(p + nrm * w)[::-1], *cap(p[0], -d[0], w[0][0])])


def inside(poly, pts):
    """For each point: does it lie in the polygon?"""
    pts = np.atleast_2d(np.asarray(pts, float))
    x, y, hit = pts[:, 0], pts[:, 1], np.zeros(len(pts), bool)
    q = np.asarray(poly, float)
    for (x0, y0), (x1, y1) in zip(q, np.roll(q, -1, axis=0), strict=True):
        cut = (y0 > y) != (y1 > y)
        with np.errstate(divide="ignore", invalid="ignore"):
            hit ^= cut & (x < (x1 - x0) * (y - y0) / (y1 - y0) + x0)
    return hit


class Art:
    """A place on the canvas: `at` in centimetres, `s` centimetres for a unit, a turn in degrees, a mirror, a warp."""

    def __init__(self, c, at=(0, 0), s=1.0, turn=0.0, flip=False, warp=None, up=None):
        self.c, self.at, self.s, self.turn, self.flip, self.warp, self.up = c, np.asarray(at, float), s, math.radians(turn), flip, warp, up

    def sub(self, at=(0, 0), s=1.0, turn=0.0, flip=False, warp=None):
        """A place in this place."""
        return Art(self.c, at, s, turn, flip, warp, up=self)

    def T(self, pts):
        p = np.atleast_2d(np.asarray(pts, float)).copy()
        if self.warp:
            p = np.array([self.warp(x, y) for x, y in p], float)
        if self.flip:
            p[:, 0] *= -1
        co, si = math.cos(self.turn), math.sin(self.turn)
        p = self.at + self.s * np.stack([p[:, 0] * co - p[:, 1] * si, p[:, 0] * si + p[:, 1] * co], axis=1)
        return self.up.T(p) if self.up else p

    @property
    def size(self):
        return self.s * (self.up.size if self.up else 1.0)

    def shape(self, pts, fill, line=INK, width=1.2, opacity=None):
        self.c.path(self.T(pts), closed=True, fill=fill, color=line, width=width, opacity=opacity, layer=MAIN)

    def stroke(self, pts, color=INK, width=1.2, soft=True):
        p = spline(pts, closed=False) if soft and len(pts) > 2 else pts
        self.c.path(self.T(p), color=color, width=width, layer=MAIN)

    def dot(self, p, r, fill=INK, line=None, width=0.8):
        self.shape(oval(p, r, r, n=24), fill, line, width)

    def made(self, pts, material, along=0.0, seed=1, step=1.0, width=1.3):
        """A shape of a material: its colour, its pattern, its outline. `along` is the way of the grain in degrees."""
        fill, line, _ = MATERIALS[material]
        self.shape(pts, fill, None)
        pattern(self, np.asarray(pts, float), material, along, seed, step)
        self.c.path(self.T(pts), closed=True, color=line, width=width, layer=MAIN)

    def word(self, p, words, size=WORD, color=INK):
        self.c.text(self.T(p)[0], STRUT + words, size=size, color=color)


def _runs(a, poly, line, color, width):
    """The pieces of a line that lie in the shape."""
    p = np.asarray(line, float)
    ok, run = inside(poly, p), []
    for q, y in [*zip(p, ok, strict=True), (None, False)]:
        if y:
            run.append(q)
        else:
            if len(run) > 1:
                a.c.path(a.T(run), color=color, width=width, layer=MAIN)
            run = []


def pattern(a, poly, material, along=0.0, seed=1, step=1.0):
    """The pattern of a material in a shape. The step is in centimetres of the page, so all things have one pattern."""
    rng = random.Random(seed)
    u = step / a.size                                       # a centimetre of the page in the units of this place
    (x0, y0), (x1, y1) = poly.min(axis=0), poly.max(axis=0)
    mx, my, r = (x0 + x1) / 2, (y0 + y1) / 2, 0.5 * math.hypot(x1 - x0, y1 - y0) + 0.1 * u
    co, si = math.cos(math.radians(along)), math.sin(math.radians(along))
    col = MATERIALS[material][2]

    def put(s, t):                                          # s runs along the grain, t across it
        return mx + s * co - t * si, my + s * si + t * co

    def lines(gap, wave=0.0, length=0.6, width=0.8, start=0.5, zig=False):
        n = int(r / (gap * u)) + 1
        for k in range(-n, n + 1):
            t, ph, ss = (k + start) * gap * u, rng.uniform(0, 6.3) if wave and not zig else 0.0, np.arange(-r, r, 0.03 * u)
            f = (lambda s: 2 / math.pi * np.arcsin(np.sin(s))) if zig else np.sin
            _runs(a, poly, [put(s, t + wave * u * f(2 * math.pi * s / (length * u) + ph)) for s in ss], col, width)

    if material == "wood":
        lines(0.17, 0.025, 1.3, 0.8)
    elif material == "paper":
        lines(0.2, width=0.7)
    elif material == "kitchen paper":                       # soft paper with a net of small dents
        co, si = math.cos(math.radians(along + 45)), math.sin(math.radians(along + 45))
        lines(0.3, width=1.0)
        co, si = -si, co
        lines(0.3, width=1.0)
    elif material == "cloth":
        lines(0.13, width=0.6)
        co, si = -si, co
        lines(0.13, width=0.6)
    elif material == "rubber":
        lines(0.24, 0.06, 0.28, 1.0, zig=True)
    elif material == "chocolate":
        lines(0.42, width=1.4)
        co, si = -si, co
        lines(0.42, width=1.4)
    elif material in ("plastic", "stone", "wool"):
        gap = {"plastic": 0.26, "stone": 0.15, "wool": 0.2}[material] * u
        n = int(r / gap) + 1
        for i in range(-n, n + 1):
            for j in range(-n, n + 1):
                x, y = mx + (i + 0.5 * (j % 2) * (material != "wool")) * gap, my + 0.87 * j * gap
                if material == "wool":
                    v = np.array([(x - 0.4 * gap, y + 0.3 * gap), (x, y - 0.35 * gap), (x + 0.4 * gap, y + 0.3 * gap)])
                    if inside(poly, v).all():
                        a.c.path(a.T(v), color=col, width=1.0, layer=MAIN)
                    continue
                if material == "stone":
                    x, y = x + rng.uniform(-0.4, 0.4) * gap, y + rng.uniform(-0.4, 0.4) * gap
                rr = (0.055 if material == "plastic" else rng.uniform(0.012, 0.03)) * u
                if inside(poly, oval((x, y), 1.3 * rr, 1.3 * rr, n=8)).all():
                    a.c.circle(a.T((x, y))[0], rr * a.size, color=None, fill=col, layer=MAIN)
    elif material in ("glass", "metal"):
        for t, w, k in ((0.32, 2.6, 0.42), (0.2, 1.2, 0.3)):
            s = np.linspace(-k, k, 60) * 2 * r
            g = math.radians(55 if material == "glass" else 65)
            _runs(a, poly, [(mx - t * (x1 - x0) + q * math.cos(g) * 0.6, my + q * math.sin(g) * 0.6) for q in s], "#FFFFFF", w)
    elif material == "ice":
        for _ in range(5):
            p = (rng.uniform(x0, x1), rng.uniform(y0, y1))
            q = [p]
            for _ in range(3):
                q.append((q[-1][0] + rng.uniform(-0.25, 0.35) * u, q[-1][1] + rng.uniform(-0.3, 0.05) * u))
            _runs(a, poly, dense(q, 0.03 * u, closed=False), "#FFFFFF", 1.6)


# ---------------------------------------------------------------------------------------------- pots
BODY = [(-1.05, 0.05), (0.0, -0.02), (1.05, 0.05), (1.5, 0.75), (1.45, 1.5), (0.95, 2.05), (0.0, 2.15), (-0.95, 2.05), (-1.45, 1.5), (-1.5, 0.75)]


def pot(a, material, lid=True, hole=False, spots=()):
    """A teapot, 2.6 units high and 4.6 wide, on the line y = 0. The spout is on the right. A metal
    pot has a handle of wood, because a handle must stay cool."""
    a.made(tube([(-1.2, 1.72), (-2.05, 1.75), (-2.25, 1.05), (-1.75, 0.55), (-1.3, 0.55)], 0.3), "wood" if material == "metal" else material)
    a.made(np.array([*spline([(1.1, 0.45), (1.65, 0.7), (1.95, 1.3), (2.3, 1.95)], closed=False),
                     *spline([(2.0, 2.1), (1.65, 1.65), (1.4, 1.45), (1.05, 1.4)], closed=False)]), material, seed=2)
    a.made(spline(BODY), material)
    if material == "pottery":
        blue = MATERIALS["pottery"][2]
        a.stroke([(-1.47, 1.35), (-0.8, 1.2), (0, 1.15), (0.8, 1.2), (1.47, 1.35)], blue, 2.6)
        for x in (-0.95, -0.32, 0.32, 0.95):
            a.dot((x, 0.72), 0.13, blue)
    for p, r in spots:                                      # places that are wet
        a.shape(oval(p, r, 0.8 * r), "#C7B79A" if material == "paper" else MATERIALS[material][1], None, opacity=0.75)
    if hole:
        a.shape(spline([(0.05, 0.12), (0.45, 0.2), (0.75, 0.15), (0.7, 0.55), (0.35, 0.72), (0.0, 0.5)]), "#6E5230", MATERIALS[material][1], 1.0)
    if lid:
        a.made(spline([(-0.85, 2.05), (-0.6, 2.35), (0, 2.5), (0.6, 2.35), (0.85, 2.05), (0, 1.95)]), material, seed=3)
        a.made(oval((0, 2.65), 0.24, 0.2), material, seed=4)
    else:
        a.shape(oval((0, 2.08), 0.78, 0.17), "#5A4630" if material != "ice" else "#9FCFE6", MATERIALS[material][1], 1.1)


def soft(k):
    """The warp of a thing that goes soft from below: k from 0 (as new) to 1 (a heap). The middle sinks and gets wide,
    the spout and the handle hang down."""
    def go(x, y):
        out = max(0.0, abs(x) - 1.2)
        w = 1 + 0.32 * k * max(0.0, 1 - y / 2.6)
        side = x * w if out == 0 else math.copysign(1.2 * w + out * (1 - 0.35 * k), x)
        return side + 0.05 * k * y * y, max(0.02 * y, y * (1 - 0.58 * k) - 0.75 * k * min(1.0, out) * min(1.0, y))
    return go


def puddle(a, w, fill=WATER, line=WATER_EDGE, y=0.0):
    a.shape(spline([(-w, y), (-0.5 * w, y + 0.09 * w), (0.4 * w, y + 0.08 * w), (w, y + 0.01), (0.6 * w, y - 0.12 * w), (-0.45 * w, y - 0.13 * w)]), fill, line, 1.0)


def drop(a, p, r=0.12, fill=WATER, line=WATER_EDGE):
    x, y = p
    a.shape(spline([(x, y + 1.9 * r), (x + 0.75 * r, y + 0.3 * r), (x + 0.6 * r, y - 0.65 * r), (x, y - r), (x - 0.6 * r, y - 0.65 * r), (x - 0.75 * r, y + 0.3 * r)]), fill, line, 0.9)


def steam(a, p, n=2, h=0.9):
    for k in range(n):
        x, y = p[0] + 0.35 * (k - (n - 1) / 2), p[1]
        a.stroke([(x, y), (x + 0.14, y + 0.25 * h), (x - 0.06, y + 0.55 * h), (x + 0.12, y + h)], "#9AA3AF", 1.6)


def shadow(a, w, y=0.0):
    a.shape(oval((0, y), w, 0.1 * w), "#000000", None, opacity=0.13)


def bowl(a, level=0.0):
    """A bowl of clear yellow plastic on the line y = 0, 2.6 units wide and 1.1 high. Cold water stands in it up to
    `level`, from 0 (empty) to 1 (full), flat at the top, and the child sees through the side how much it is."""
    line = "#8A6A1E"
    side = [(0.0, 0.0), (0.75, 0.08), (1.18, 0.55), (1.3, 1.0)]
    right = spline(side, closed=False)
    a.shape(np.array([*right, *(right[::-1] * (-1, 1))]), "#FCEBAE", None)
    a.shape(oval((0, 1.0), 1.3, 0.24), "#FFF7DA", line)
    if level:
        y = 0.12 + 0.78 * level
        r = np.array([p for p in right if p[1] < y] + [(np.interp(y, right[:, 1], right[:, 0]), y)]) * (0.93, 1) + (0, 0.05)
        a.shape(np.array([*r, *(r[::-1] * (-1, 1))]), WATER, None)
        a.shape(oval((0, y + 0.05), r[-1][0], 0.1), "#D3EEFA", WATER_EDGE, 0.9)
    a.stroke(np.array([*(right[::-1] * (-1, 1)), *right]), line, soft=False)


def below(poly, y):
    """The part of a polygon under the height y, all in centimetres of the page: water in a pot that leans has a flat top."""
    q, out = np.asarray(poly, float), []
    for a, b in zip(q, np.roll(q, -1, axis=0), strict=True):
        if a[1] <= y:
            out.append(a)
        if (a[1] < y) != (b[1] < y):
            out.append(a + (b - a) * (y - a[1]) / (b[1] - a[1]))
    return np.array(out)


def jug(a, water=True):
    """A clear plastic jug, 2.4 units high, with the lip on the right. In a jug that leans, the water stands at the lip, with a flat top."""
    a.stroke([(-0.6, 1.9), (-1.25, 1.75), (-1.2, 0.8), (-0.6, 0.55)], "#46505C", 3.4)
    body = np.array([(-0.65, 0.0), (0.65, 0.0), (0.72, 1.9), (1.0, 2.3), (-0.7, 2.3)])
    a.shape(body, "#EDF6FA", "#46505C", 1.2)
    if water and a.turn:
        Art(a.c).shape(below(a.T(body), a.T((1.0, 2.3))[0][1] - 0.03), WATER, None)
        a.shape(body, "none", "#46505C", 1.2)
    elif water:
        a.shape(np.array([(-0.64, 0.05), (0.64, 0.05), (0.68, 1.1), (-0.66, 1.1)]), WATER, None)


def towel(a, w, y=0.0, h=0.16):
    """A folded towel under a thing, 2 w units wide, with its top at y."""
    a.shape(box(-w, y - h, w, y, 0.07), "#F4A9A0", "#A5463C", 1.0)
    for x in np.arange(-w + 0.25, w - 0.1, 0.3):
        a.stroke([(x, y - h), (x, y)], "#FFFFFF", 1.2, soft=False)


# ---------------------------------------------------------------------------------------------- things
def spoon(a, material):
    """A spoon that stands on its handle: 4 units high, the bowl on top."""
    along = 90 if material == "wood" else 0
    a.made(tube([(0, 0.15), (0, 1.4), (0, 2.75)], 0.34, 0.24), material, along)
    a.made(oval((0, 3.2), 0.62, 0.82), material, along, seed=2)
    line = MATERIALS[material][1]
    a.shape(oval((0, 3.22), 0.42, 0.6), line, None, opacity=0.16)
    if material in ("metal", "plastic"):
        a.stroke([(-0.38, 3.42), (-0.22, 3.68), (0.05, 3.8)], "#FFFFFF", 2.0)


def thing(a, name, material):
    """A thing of a material, about 2 units wide and 2.4 units high, on the line y = 0."""
    line = MATERIALS[material][1]
    if name == "spoon":
        spoon(a.sub(s=0.6), material)
    elif name == "chair":
        for x in (-0.5, 0.72):
            a.made(box(x, 0.35, x + 0.16, 1.05, 0.04), material, 90)
        for x in (-0.85, 0.45):
            a.made(box(x, 0, x + 0.18, 2.4 if x < 0 else 1.0, 0.05), material, 90, seed=2)
        a.made(box(-0.5, 1.2, -0.34, 2.4, 0.05), material, 90, seed=3)
        for y in (1.45, 1.95):
            a.made(box(-0.8, y, -0.36, y + 0.26, 0.05), material, 0, seed=4)
        a.made(np.array([(-0.9, 0.95), (0.68, 0.95), (0.95, 1.2), (-0.55, 1.2)]), material, 0, seed=5)
        a.made(box(-0.9, 0.8, 0.68, 0.97, 0.04), material, 0, seed=6)
    elif name == "table":
        for x in (-0.72, 0.56):
            a.made(box(x, 0.45, x + 0.16, 1.4, 0.03), material, 90)
        for x in (-1.12, 0.94):
            a.made(box(x, 0, x + 0.2, 1.3, 0.04), material, 90, seed=2)
        a.made(np.array([(-1.2, 1.4), (1.2, 1.4), (0.92, 1.85), (-0.92, 1.85)]), material, 0, seed=5)
        a.made(box(-1.2, 1.22, 1.2, 1.42, 0.04), material, 0, seed=6)
    elif name == "door":
        a.shape(box(-0.86, 0, 0.86, 2.5, 0.05), "#FFFFFF", line, 1.2)
        a.made(box(-0.72, 0, 0.72, 2.36, 0.04), material, 90)
        for y in (0.3, 1.35):
            a.shape(box(-0.48, y, 0.48, y + 0.75, 0.05), line, line, 1.0, opacity=0.25)
        a.dot((0.58, 1.18), 0.1, MATERIALS[material][0], line, 1.1)    # the knob is of the material of the door
    elif name == "pencil":
        b = a.sub((0, 0.2), 1.0, turn=-28)
        b.made(np.array([(-0.2, 0.35), (0.2, 0.35), (0.06, -0.02), (-0.06, -0.02)]), material, 90)
        b.shape(np.array([(-0.075, 0.03), (0.075, 0.03), (0, -0.18)]), INK, INK, 0.8)
        b.made(box(-0.2, 0.35, 0.2, 2.25, 0.02), material, 90, seed=3)
        b.shape(box(-0.2, 1.75, 0.2, 2.25, 0.08), "#3E9B5B", INK, 1.0)
    elif name == "window":
        b = box(-0.95, 0.15, 0.95, 2.35, 0.05)
        a.shape(b, "#C98B4E", "#7A4B22", 1.2)
        for x0, x1 in ((-0.8, -0.06), (0.06, 0.8)):
            for y0, y1 in ((0.3, 1.19), (1.31, 2.2)):
                a.made(box(x0, y0, x1, y1, 0.02), material, 0, seed=int(7 * y0 + 3 * x1))
    elif name == "pillow":
        a.made(spline([(-1.15, 0.1), (0, 0.22), (1.15, 0.1), (1.02, 0.65), (1.15, 1.2), (0, 1.1), (-1.15, 1.2), (-1.02, 0.65)]), material)
    elif name == "boot":
        a.made(spline([(-0.55, 0.2), (0.1, 0.18), (0.95, 0.18), (1.12, 0.45), (0.95, 0.78), (0.45, 0.95), (0.2, 1.25), (0.2, 2.1), (-0.25, 2.2), (-0.62, 2.1), (-0.58, 1.1)]), material)
        a.shape(box(-0.62, 0.02, 1.1, 0.22, 0.08), line, line, 1.0)
        a.shape(oval((-0.21, 2.12), 0.41, 0.12), line, line, 1.0)
    elif name == "umbrella":
        a.stroke([(0, 1.3), (0, 0.45), (0.1, 0.2), (0.3, 0.2), (0.4, 0.42)], INK, 2.6)
        a.stroke([(0, 2.3), (0, 2.55)], INK, 2.6, soft=False)
        top = [(1.25 * math.cos(q), 1.25 + 1.1 * math.sin(q)) for q in np.linspace(0, math.pi, 24)]
        low = []
        for k in range(4):
            x0 = -1.25 + 0.625 * k
            low += [(x0 + 0.625 * u, 1.25 + 0.16 * math.sin(math.pi * u)) for u in np.linspace(0, 1, 7)[:-1]]
        a.made(np.array(top + low), material)
        for x in (-0.62, 0.0, 0.62):
            a.stroke([(0, 2.35), (0.75 * x, 1.95), (x, 1.25)], line, 1.0)
    elif name == "cup":
        a.made(tube([(0.62, 1.3), (1.12, 1.25), (1.1, 0.65), (0.55, 0.5)], 0.2), material)
        a.made(spline([(-0.75, 1.55), (-0.68, 0.6), (-0.42, 0.08), (0, 0.02), (0.42, 0.08), (0.68, 0.6), (0.75, 1.55), (0, 1.5)]), material, seed=2)
        a.shape(oval((0, 1.55), 0.75, 0.17), line, line, 1.1, opacity=0.35)
    elif name == "pan":
        a.made(tube([(0.9, 0.75), (2.0, 0.95)], 0.24), material)
        a.made(spline([(-1.0, 0.95), (-0.95, 0.3), (-0.7, 0.04), (0.7, 0.04), (0.95, 0.3), (1.0, 0.95)]), material, seed=2)
        a.shape(oval((0, 0.95), 1.0, 0.2), line, line, 1.2, opacity=0.4)
    elif name == "jar":
        a.made(spline([(-0.62, 0.1), (0, 0.02), (0.62, 0.1), (0.68, 0.9), (0.6, 1.5), (0.42, 1.75), (0.42, 1.95), (-0.42, 1.95), (-0.42, 1.75), (-0.6, 1.5), (-0.68, 0.9)]), material)
        a.shape(oval((0, 1.95), 0.46, 0.12), MATERIALS[material][0], line, 1.1)
    elif name == "glass":
        a.made(np.array([(-0.42, 0.02), (0.42, 0.02), (0.58, 1.5), (-0.58, 1.5)]), material)
        a.shape(oval((0, 1.5), 0.58, 0.13), MATERIALS[material][0], line, 1.1)
    elif name == "book":
        a.made(np.array([(0, 0.2), (1.15, 0.38), (1.15, 1.62), (0, 1.42)]), material)
        a.made(np.array([(0, 0.2), (-1.15, 0.38), (-1.15, 1.62), (0, 1.42)]), material, seed=2)
    elif name == "plate":                                   # it stands on its rim and shows its face
        a.shape(oval((0, 0.9), 0.88, 0.9), MATERIALS[material][0], line, 1.3)
        a.shape(oval((0, 0.9), 0.56, 0.58), MATERIALS[material][0], MATERIALS[material][2], 1.8)
    elif name == "bucket":
        a.stroke([(-0.82, 1.42), (-0.6, 2.05), (0, 2.28), (0.6, 2.05), (0.82, 1.42)], line, 2.4)
        a.made(np.array([(-0.55, 0.02), (0.55, 0.02), (0.86, 1.45), (-0.86, 1.45)]), material)
        a.shape(oval((0, 1.45), 0.86, 0.19), MATERIALS[material][0], line, 1.2)
        a.shape(oval((0, 1.45), 0.74, 0.12), line, None, opacity=0.35)
    elif name == "ball":
        a.made(oval((0, 0.8), 0.8, 0.8), material)
    elif name == "stone":
        a.made(spline([(-1.05, 0.08), (0, 0.0), (1.0, 0.1), (1.12, 0.6), (0.7, 1.15), (-0.1, 1.3), (-0.85, 1.0), (-1.18, 0.5)]), material)
    elif name == "towel":                                   # it hangs on a rail
        a.made(box(-0.7, 0.2, 0.7, 2.3, 0.05), material)
        a.stroke([(-0.95, 2.3), (0.95, 2.3)], INK, 3.0, soft=False)
        for x in np.arange(-0.6, 0.65, 0.2):
            a.stroke([(x, 0.2), (x, 0.02)], line, 1.0, soft=False)
    elif name == "shirt":
        a.made(np.array([(-0.55, 0.1), (0.55, 0.1), (0.55, 1.35), (0.85, 1.1), (1.2, 1.5), (0.55, 2.15), (0.28, 2.2), (0, 2.02), (-0.28, 2.2), (-0.55, 2.15), (-1.2, 1.5), (-0.85, 1.1), (-0.55, 1.35)]), material)
    elif name == "sheet":
        a.made(box(-0.8, 0.05, 0.8, 2.2, 0.02), material)
    elif name == "sponge":
        a.made(box(-1.15, 0.05, 1.15, 1.25, 0.25), material)
        for x, y, r in ((-0.8, 0.95, 0.13), (-0.35, 0.4, 0.17), (0.1, 0.9, 0.11), (0.45, 0.45, 0.14), (0.85, 0.9, 0.15), (-0.85, 0.35, 0.09), (0.9, 0.3, 0.08), (-0.25, 0.95, 0.08)):
            a.shape(oval((x, y), r, 0.8 * r), line, None, opacity=0.55)
    elif name == "board":                                   # a flat board that lies
        a.made(np.array([(-1.2, 0.18), (1.2, 0.18), (0.95, 0.75), (-0.95, 0.75)]), material)
        a.made(box(-1.2, 0.0, 1.2, 0.2, 0.02), material, seed=2)
    elif name == "bottle":                                  # it stands, with its lid on
        a.made(spline([(-0.5, 0.05), (0, 0.02), (0.5, 0.05), (0.52, 0.9), (0.46, 1.4), (0.2, 1.85), (0.18, 2.1), (-0.18, 2.1), (-0.2, 1.85), (-0.46, 1.4), (-0.52, 0.9)]), material)
        a.shape(box(-0.24, 2.05, 0.24, 2.32, 0.05), "#FFFFFF", line, 1.1)
    elif name == "bowl":
        a.made(spline([(-1.15, 1.0), (-1.0, 0.45), (-0.5, 0.06), (0, 0.02), (0.5, 0.06), (1.0, 0.45), (1.15, 1.0), (0, 0.94)]), material)
        a.shape(oval((0, 1.0), 1.15, 0.2), line, line, 1.2, opacity=0.4)
    elif name == "swatch":
        a.made(box(-1.0, 0.0, 1.0, 1.5, 0.12), material)
    else:
        raise ValueError(f"_s1.thing: no thing {name}")


def apple(a):
    """An apple with a stalk and a leaf, 1.7 units wide, on the line y = 0."""
    a.shape(spline([(-0.25, 0.02), (0, 0.08), (0.25, 0.02), (0.75, 0.35), (0.85, 0.95), (0.5, 1.4), (0, 1.25), (-0.5, 1.4), (-0.85, 0.95), (-0.75, 0.35)]), "#D8392F", INK, 1.2)
    a.stroke([(-0.6, 1.05), (-0.62, 0.8), (-0.55, 0.6)], "#FFFFFF", 2.2)
    a.stroke([(0, 1.22), (0.03, 1.5), (0.12, 1.72)], "#5B3A1E", 2.6)
    a.shape(spline([(0.08, 1.5), (0.35, 1.78), (0.75, 1.72), (0.45, 1.5)]), "#3E9B5B", INK, 1.0)


def flat(a, material, w=1.0, seed=1):
    """A square piece of a material that lies on a table and is seen a little from above, 2 w units wide, round (0, 0)."""
    a.made(dense([(-w, -0.24 * w), (w, -0.24 * w), (0.74 * w, 0.24 * w), (-0.74 * w, 0.24 * w)], 0.2), material, seed=seed, width=1.1)


def sieve(a, material=None, drips=0, w=0.95):
    """A kitchen sieve of blue plastic that sits on bowl(a), with a piece of a material in it, and `drips` drops that
    fall from below into the bowl. Its handle is on the right, and its rim is at y = 1.18."""
    blue, line = "#CFE0F5", "#3D66A8"
    dish = spline([(-1.12, 1.15), (-0.95, 0.8), (-0.5, 0.56), (0, 0.5), (0.5, 0.56), (0.95, 0.8), (1.12, 1.15)], closed=False)
    a.shape(dish, blue, None, opacity=0.8)
    for x in np.arange(-0.9, 0.95, 0.15):
        _runs(a, dish, [(x, y) for y in np.arange(0.4, 1.2, 0.02)], line, 0.5)
    for y in (0.65, 0.8, 0.95):
        _runs(a, dish, [(x, y) for x in np.arange(-1.2, 1.2, 0.02)], line, 0.5)
    a.stroke(dish, line, 1.3, soft=False)
    a.shape(tube([(1.15, 1.18), (2.15, 1.3)], 0.17), blue, line, 1.2)
    a.shape(oval((0, 1.18), 1.2, 0.27), "#EEF4FC", line, 1.6)
    if material:
        flat(a.sub((0, 1.18)), material, w)
    for k in range(drips):
        drop(a, ((0, -0.22, 0.24)[k], (0.36, 0.3, 0.32)[k]), 0.085)


def hoops(c, places, words, colours=("#3F78B5", "#C2562E")):
    """One or two hoops with a word over each. A place is (x, y, rx, ry) in centimetres. Draw the things after it."""
    a = Art(c)
    for (x, y, rx, ry), col in zip(places, colours, strict=False):
        a.shape(oval((x, y), rx, ry, n=90), col, None, opacity=0.1)
    for (x, y, rx, ry), col, w in zip(places, colours, words, strict=False):
        a.c.path(oval((x, y), rx, ry, n=90), closed=True, color=col, width=3.0, layer=MAIN)
        a.word((x, y + ry + 0.42), w)


def weave(a, r, w=0.62, gap=0.0, holes="#FFF6E3"):
    """Cloth as a hand lens shows it: threads that go over and under each other, in the circle of radius r round the
    middle of a. A thread comes after each w, and `gap` is the part of w that is a hole."""
    def cut(pts):
        d = np.hypot(*np.asarray(pts, float).T)
        return np.asarray(pts, float) * np.minimum(1, r / np.maximum(d, 1e-9))[:, None]

    line, n, t = MATERIALS["cloth"][1], int(r / w) + 1, 0.5 * w * (1 - gap)
    a.shape(oval((0, 0), r, r, n=80), holes if gap else "#6E5BB0", None)
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x, y, over = i * w, j * w, (i + j) % 2 == 0
            if math.hypot(x, y) > r + 0.55 * w:
                continue
            u, v = (w - t, t) if over else (t, w - t)
            a.shape(cut(dense([(x - u, y - v), (x + u, y - v), (x + u, y + v), (x - u, y + v)], 0.08)), "#C3B4EC" if over else "#A894DC", line, 0.9)


def card(c, x0, y0, x1, y1, words="", fill="#FFFFFF"):
    """A white card with a word on its foot. Gives the place of a thing on it: 1 unit is a third of the free height."""
    a = Art(c)
    a.shape(box(x0, y0, x1, y1, 0.25), fill, "#C9B99C", 1.2)
    low = y0 + (0.85 if words else 0.2)
    if words:
        a.word(((x0 + x1) / 2, y0 + 0.47), words)
    return Art(c, ((x0 + x1) / 2, low), min((y1 - low - 0.2) / 2.6, (x1 - x0) / 2.9))


# ---------------------------------------------------------------------------------------------- people
PEOPLE = {
    "mai": dict(skin="#F4CFA6", hair="#23202A", top="#E4483C", legs="#3D66A8", shoe="#FFFFFF", s=1.0),
    "sam": dict(skin="#B97D54", hair="#3A241A", top="#FFFFFF", legs="#7C8595", shoe="#E4483C", s=1.0),
    "grandfather": dict(skin="#EFC49A", hair="#C9CCD1", top="#3F78B5", legs="#8A6A4C", shoe="#4A3B30", s=1.32),
}


def _arm(a, who, shoulder, hand, out, sleeve=0.62):
    """An arm of two bones from the shoulder to the hand. `out` is +1 when the elbow points to the right."""
    v, (sx, sy), (hx, hy) = PEOPLE[who], shoulder, hand
    d = math.hypot(hx - sx, hy - sy)
    b = 1.18
    if d > 2 * b - 0.02:
        hx, hy, d = sx + (hx - sx) * (2 * b - 0.02) / d, sy + (hy - sy) * (2 * b - 0.02) / d, 2 * b - 0.02
    h = min(0.42, math.sqrt(max(b * b - d * d / 4, 0)))      # an arm of a picture book bends softly
    ex, ey = (sx + hx) / 2, (sy + hy) / 2
    nx, ny = -(hy - sy) / d, (hx - sx) / d
    side = min((1, -1), key=lambda q: -(out * q * nx) + 0.8 * q * ny)  # outwards, and down
    elbow = (ex + side * h * nx, ey + side * h * ny)
    a.shape(tube([(sx, sy), elbow, (hx, hy)], 0.42, 0.34), v["skin"])
    a.dot((hx, hy), 0.27, v["skin"], INK, 1.1)
    f = spline([(sx, sy), elbow, (hx, hy)], closed=False)
    cut = f[: max(3, int(sleeve * len(f)))]
    s = tube(cut, 0.56, 0.5, soft=False)
    a.shape(s, v["top"])
    if who == "sam":
        _bands(a, s, cut)


def _bands(a, poly, axis=None):
    """The green stripes of Sam."""
    green = "#3E9B5B"
    if axis is None:
        for y in np.arange(poly[:, 1].min() + 0.22, poly[:, 1].max(), 0.42):
            _runs(a, poly, [(x, y) for x in np.arange(poly[:, 0].min() - 0.1, poly[:, 0].max() + 0.1, 0.02)], green, 0.2 * a.size * 28.45)
    else:
        n = len(axis)
        for k in range(3, n - 1, 5):
            d = axis[k] - axis[k - 1]
            d = d / np.linalg.norm(d)
            q = [(axis[k][0] - d[1] * t, axis[k][1] + d[0] * t) for t in np.linspace(-0.24, 0.24, 5)]
            a.c.path(a.T(q), color=green, width=0.16 * a.size * 28.45, layer=MAIN)
    a.c.path(a.T(poly), closed=True, color=INK, width=1.2, layer=MAIN)


def hand(a, who, p):
    """A hand on top of a thing. `a` is the place that `person` gave back."""
    a.dot(p, 0.27, PEOPLE[who]["skin"], INK, 1.1)


def person(c, who, at, s=0.6, left=(-1.1, 2.0), right=(1.1, 2.0), mood="smile", look=(0.0, 0.0), legs=True, sleeve=0.62):
    """A person with the feet at `at`. s is the radius of the head of a child in centimetres; the grandfather is larger.
    left and right are the places of the hands, on the left and on the right of the picture, in units from the feet.
    look moves the eyes. Gives the place back, for hand()."""
    v = PEOPLE[who]
    big = who == "grandfather"
    a = Art(c, at, s * v["s"])
    y = 0.0
    if legs:
        for x in (-0.42, 0.42):
            a.shape(tube([(x, 1.9), (x * 1.1, 0.35)], 0.66, 0.56), v["legs"])
            a.shape(spline([(x * 1.1 - 0.36, 0.0), (x * 1.1 - 0.34, 0.3), (x * 1.1, 0.42), (x * 1.1 + 0.34, 0.3), (x * 1.1 + 0.36, 0.0)]), v["shoe"])
    if who == "mai":                                        # the hair behind the head
        a.shape(spline([(-1.12, 4.35), (-1.25, 5.2), (-0.85, 6.15), (0, 6.42), (0.85, 6.15), (1.25, 5.2), (1.12, 4.35), (0, 4.25)]), v["hair"])
    a.shape(tube([(0, 4.4), (0, 3.9)], 0.5), v["skin"])
    body = spline([(-0.78, 1.65), (-0.86, 2.6), (-0.85, 3.6), (-0.5, 4.08), (0, 3.98), (0.5, 4.08), (0.85, 3.6), (0.86, 2.6), (0.78, 1.65), (0, 1.58)])
    a.shape(body, v["top"])
    if who == "sam":
        _bands(a, body)
    if big:
        a.shape(np.array([(-0.3, 4.0), (0.0, 2.7), (0.3, 4.0)]), "#FBF4E6", INK, 1.0)
        a.stroke([(0, 2.7), (0, 1.62)], INK, 1.0)
        for q in (2.3, 1.95):
            a.dot((0.16, q), 0.06, INK)
    for x in (-1.02, 1.02):
        a.dot((x, 5.05), 0.2, v["skin"], INK, 1.1)
    a.shape(oval((0, 5.15), 1.05, 0.98), v["skin"])
    if who == "mai":
        a.shape(spline([(-1.06, 5.0), (-1.1, 5.6), (-0.65, 6.15), (0, 6.28), (0.65, 6.15), (1.1, 5.6), (1.06, 5.0), (0.85, 5.55), (0.3, 5.62), (-0.3, 5.62), (-0.85, 5.55)]), v["hair"], v["hair"])
    elif who == "sam":
        for x, q, r in ((-0.95, 5.55, 0.3), (0.95, 5.55, 0.3), (-0.72, 5.92, 0.36), (0.72, 5.92, 0.36), (-0.28, 6.12, 0.4), (0.3, 6.12, 0.4), (0.0, 5.88, 0.34)):
            a.dot((x, q), r, v["hair"], v["hair"], 1.0)
        for x, q in ((-0.7, 5.95), (-0.25, 6.15), (0.3, 6.15), (0.75, 5.95)):
            a.stroke([(x - 0.12, q), (x, q + 0.12), (x + 0.12, q)], "#7A5642", 1.0)
    else:
        for x in (-1, 1):
            a.shape(spline([(x * 1.08, 5.0), (x * 1.18, 5.5), (x * 0.9, 5.98), (x * 0.55, 6.12), (x * 0.75, 5.75), (x * 0.95, 5.3)]), v["hair"])
        a.shape(spline([(-0.62, 6.02), (-0.2, 6.3), (0.4, 6.28), (0.64, 6.0), (0, 5.98)]), v["hair"])
    ex, ey = look
    for x in (-0.38, 0.38):
        a.shape(oval((x + 0.12 * ex, 5.16 + 0.1 * ey), 0.095, 0.125), INK, None)
        a.stroke([(x - 0.15, 5.47 + (0.08 if mood == "o" else 0)), (x, 5.53 + (0.1 if mood == "o" else 0)), (x + 0.15, 5.47 + (0.08 if mood == "o" else 0))], v["hair"] if not big else "#8C9199", 1.3)
        if who != "sam":
            a.shape(oval((x * 1.75, 4.82), 0.17, 0.11), "#F19A8E", None, opacity=0.6)
    if big:
        for x in (-0.38, 0.38):
            a.c.path(a.T(oval((x, 5.15), 0.31, 0.29)), closed=True, color="#4A4F58", width=1.3, layer=MAIN)
        a.stroke([(-0.08, 5.18), (0.08, 5.18)], "#4A4F58", 1.3)
        a.shape(spline([(0, 4.86), (-0.28, 4.86), (-0.55, 4.66), (-0.2, 4.68), (0, 4.74), (0.2, 4.68), (0.55, 4.66), (0.28, 4.86)]), "#E3E5E8", "#7E848D", 0.9)
    if mood == "smile":
        a.stroke([(-0.3, 4.66 - 0.1 * big), (0, 4.52 - 0.08 * big), (0.3, 4.66 - 0.1 * big)], INK, 1.4)
    elif mood == "o":
        a.shape(oval((0, 4.58 - 0.06 * big), 0.14, 0.17), "#8F2F2A", INK, 1.0)
    else:
        a.stroke([(-0.24, 4.56), (0, 4.62), (0.24, 4.56)], INK, 1.4)
    for h, x in ((left, -1), (right, 1)):
        if h:
            _arm(a, who, (0.72 * x, 3.62), h, x, sleeve)
    return a


FUR, FUR2, PATCH = "#B9814B", "#EBCB9C", "#5B8FCB"


def teddy(c, at, s=0.5, left=(-1.7, 1.6), right=(1.7, 1.6), mood="smile", hat=False, legs=True, sit=True):
    """Teddy with the seat (or the feet) at `at`: 4.9 units high."""
    a = Art(c, at, s)
    if legs:
        for x in (-1, 1):
            if sit:
                a.shape(tube([(0.6 * x, 0.75), (1.45 * x, 0.42)], 0.85, 0.8), FUR)
                a.shape(oval((1.62 * x, 0.45), 0.34, 0.42), FUR2, INK, 1.0)
            else:
                a.shape(tube([(0.55 * x, 0.9), (0.62 * x, 0.35)], 0.85, 0.8), FUR)
    for x in (-1, 1):
        a.dot((0.92 * x, 4.45), 0.44, FUR, INK, 1.2)
        a.dot((0.92 * x, 4.45), 0.23, FUR2)
    a.shape(oval((0, 1.55), 1.2, 1.4), FUR)
    a.shape(oval((0, 1.45), 0.75, 0.95), FUR2, None)
    a.shape(box(0.05, 0.95, 0.62, 1.5, 0.05), PATCH, INK, 0.9)
    for q in ((0.05, 1.1), (0.05, 1.35), (0.62, 1.1), (0.62, 1.35), (0.2, 1.5), (0.48, 1.5), (0.2, 0.95), (0.48, 0.95)):
        dx, dy = (0.08, 0) if q[0] in (0.05, 0.62) else (0, 0.08)
        a.stroke([(q[0] - dx, q[1] - dy), (q[0] + dx, q[1] + dy)], INK, 0.9)
    a.shape(oval((0, 3.6), 1.22, 1.05), FUR)
    a.shape(oval((0, 3.28), 0.6, 0.45), FUR2, INK, 0.9)
    a.shape(oval((0, 3.5), 0.2, 0.13), INK, None)
    for x in (-0.48, 0.48):
        a.dot((x, 3.85), 0.12, INK)
        a.dot((x + 0.04, 3.89), 0.04, "#FFFFFF")
    if mood == "smile":
        a.stroke([(-0.26, 3.2), (0, 3.06), (0.26, 3.2)], INK, 1.3)
    elif mood == "o":
        a.shape(oval((0, 3.12), 0.12, 0.14), "#8F2F2A", INK, 0.9)
    else:
        a.stroke([(-0.24, 3.06), (0, 3.18), (0.24, 3.06)], INK, 1.3)
    if hat:
        a.shape(spline([(-0.62, 4.5), (-0.95, 5.1), (-0.55, 5.55), (0, 5.72), (0.55, 5.55), (0.95, 5.1), (0.62, 4.5), (0, 4.62)]), "#FFFFFF")
        a.stroke([(-0.62, 4.72), (0, 4.84), (0.62, 4.72)], INK, 1.0)
    for h, x in ((left, -1), (right, 1)):
        if h:
            a.shape(tube([(0.85 * x, 2.45), ((0.85 * x + h[0]) / 2 + 0.15 * x, (2.45 + h[1]) / 2 - 0.1), h], 0.72, 0.66), FUR)
    return a


def lens(c, p, r, handle=-45.0):
    """The rim and the handle of a hand lens with its middle at p. Draw first what it shows, in the circle of radius r."""
    a = Art(c, p)
    g = math.radians(handle)
    a.shape(tube([((r + 0.24) * math.cos(g), (r + 0.24) * math.sin(g)), (2.1 * r * math.cos(g), 2.1 * r * math.sin(g))], 0.42), "#3D66A8", INK, 1.2)
    a.c.path(a.T(oval((0, 0), r, r, n=80)), closed=True, color=INK, width=6.0, layer=MAIN)
    a.c.path(a.T(oval((0, 0), r, r, n=80)), closed=True, color="#8FB2DE", width=3.4, layer=MAIN)


# ---------------------------------------------------------------------------------------------- places
def ground(c, x0, y0, x1, y1, floor=None, wall=WALL, under=FLOOR):
    """The wall and the floor of a room, as a card with round corners."""
    a = Art(c)
    if wall:
        a.shape(box(x0, y0, x1, y1, 0.3), wall, None)
    if floor:
        r = box(x0, y0, x1, y1, 0.3)
        a.shape(np.array([(x, min(y, floor)) for x, y in r]), under, None)
        a.stroke([(x0, floor), (x1, floor)], TABLE_EDGE if under == TABLE else "#C9B08A", 1.2)
    return a


def table(c, x0, x1, y, depth=1.0, leg=None):
    """A table top seen a little from above: from y - depth (front) to y (back), with its front edge below."""
    a = Art(c)
    a.shape(np.array([(x0 + 0.5, y), (x1 - 0.5, y), (x1, y - depth), (x0, y - depth)]), TABLE, TABLE_EDGE, 1.2)
    a.shape(box(x0, y - depth - 0.32, x1, y - depth, 0.06), "#D2A067", TABLE_EDGE, 1.2)
    if leg is not None:
        for x in (x0 + 0.3, x1 - 0.65):
            a.shape(box(x, leg, x + 0.35, y - depth - 0.32, 0.04), "#D2A067", TABLE_EDGE, 1.2)
    return a


def number(c, p, n):
    """The number of a picture in a strip."""
    c.circle(p, 0.36, fill=INK, color=None, layer=MAIN)
    c.text(p, rf"\textbf{{{n}}}", color="white", size="Large")


def strip(c, n, width, height, gap=0.3, wall=WALL, x0=0.05, top=None, behind=None, y0=0.0, first=1):
    """n pictures in a row with their numbers, on a page of this width and height in inches. With `top` each picture has
    a table up to that height, and behind(k, box) draws who stands behind the table of picture k. A second
    row stands at another y0, in centimetres, and `first` is its first number. Gives the box (x0, y0, x1, y1) of each."""
    w = (CM * width - 2 * x0 - (n - 1) * gap) / n
    out = []
    for k in range(n):
        x = x0 + k * (w + gap)
        b = (x, y0 + 0.05, x + w, y0 + CM * height - 0.05)
        ground(c, *b, wall=wall)
        if behind:
            behind(k, b)
        if top:
            ground(c, *b, floor=y0 + top, wall=None, under=TABLE)
        c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
        out.append(b)
    for k, (x, _, _, y) in enumerate(out):
        number(c, (x + 0.5, y - 0.5), k + first)
    return out


__all__ = ["CM", "COLOURS", "INK", "LABEL", "MAIN", "MATERIALS", "PEOPLE", "STRUT", "TEA", "WATER", "WATER_EDGE", "WORD", "Art", "apple", "bowl", "box", "card", "dense", "drop",
           "flat", "ground", "hand", "hoops", "inside", "jug", "lens", "number", "oval", "page", "pattern", "person", "pot", "puddle", "shadow", "sieve", "soft", "spline",
           "spoon", "steam", "strip", "table", "teddy", "thing", "towel", "tube", "weave"]
