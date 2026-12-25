"""Shared by the figures of O3, Chapter 13: the two maps with their balls, the camera picture of speeds, small atoms and axes.

    m = Land(c, road, (1.0, 3.5), (1.0, 3.5), (1.4, 0.9, 5.0, 5.0), STEPS)      # a map in the box (x, y, wide, high) on the page
    m.way([(a, b), ...], "1")                                                    # the way of ball 1
    camera(c, x, y, r, "disc")                                                   # speeds of an ion, with the circle of the largest speed

The numbers of the balls come from _o3_13_model.py and are models. The speeds of iodide are those of the chapter, checked here.
"""

import functools
import itertools
import math

import _o3_13_model as balls
from _o3 import CENTRE, GREY, IN, OUT, STRUT, computed, cross, hook, model, page, tag
from _o3_ideas import box, link
from chb.figlib import physics, tint
from chb.figlib.tikz import FILL, MARK

INK, IODINE = "#334155", "#7C3AED"
VALLEY, HILL, TOP = "#D3E6EE", "#EBDCC0", "#DCC79C"
BALLS = {"1": ("#1D4ED8", "solid"), "2": ("#B45309", "dashed"), "3": ("#6B2F8A", "dash dot")}
STEPS = tuple(range(10, 101, 10))                        # kJ/mol: the lines of the road
DEEP = tuple(range(-110, 41, 10))                        # kJ/mol from the pass: the lines of the fork
KJ = 96.485                                              # kJ/mol for 1 eV
MASS = {"Cl": 35.453, "CH3I": 141.939, "CH3Cl": 50.488, "I": 126.904}


def largest(energy, free=0.55):
    """The largest speed of iodide (m/s) after a meeting with this energy in eV."""
    a, b = MASS["I"], MASS["CH3Cl"]
    return b / (a + b) * math.sqrt(2 * (energy + free) * KJ * 1e6 / (a * b / (a + b)))


SLOW, FAST = largest(0.39), largest(1.90)
assert (round(SLOW), round(FAST)) == (638, 1030)


def mix(a, b, k):
    p, q = ([int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in (a, b))
    return "#" + "".join(f"{round(u + k * (v - u)):02X}" for u, v in zip(p, q, strict=True))


def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def lines(c, x, y, rows, colour="ink", pos="center", leading=0.42, **kw):
    """Words on more than one line, with their middle at the height y."""
    for k, t in enumerate(rows):
        words(c, x, y + leading * ((len(rows) - 1) / 2 - k), t, colour, pos, **kw)


def number(c, x, y, t, colour=INK, r=0.2):
    """A number or a letter in a ring."""
    c.circle((x, y), r, n=48, fill="white", color=colour, width=1.1)
    c.text((x, y), r"\textbf{" + t + "}", color=colour, size="footnotesize", gap=0)


def frame(c, x0, y0, x1, y1, colour=GREY, width=0.8, fill=None):
    c.rounded_rect(x0, y0, x1, y1, 0.1, color=colour, width=width, fill=fill, layer=FILL)


# ------------------------------------------------------------------------------------------------ the maps
@functools.cache
def road(a, b):
    return balls.road(a, b)[0]


@functools.cache
def fork(x, y):
    return balls.fork(x, y)[0]


class Land:
    """A map with filled bands and lines of equal height. skew is (angle in degrees, stretch) for axes that are not at a right angle.
    Call it with two values to get the place on the page."""

    def __init__(self, c, f, xr, yr, place, steps, n=72, skew=(90.0, 1.0), line=0.45):
        self.c, self.xr, self.yr, self.place = c, xr, yr, place
        self.cos, self.sin = skew[1] * math.cos(math.radians(skew[0])), skew[1] * math.sin(math.radians(skew[0]))
        wide = xr[1] - xr[0] + abs(self.cos) * (yr[1] - yr[0])
        self.k = place[2] / wide, place[3] / (self.sin * (yr[1] - yr[0]))
        if skew[0] != 90.0:
            self.k = (min(self.k),) * 2
        (x0, x1), (y0, y1) = xr, yr
        hx, hy = (x1 - x0) / n, (y1 - y0) / n

        def walled(a, b):
            return f(a, b) if x0 - 1e-6 < a < x1 + 1e-6 and y0 - 1e-6 < b < y1 + 1e-6 else 1e7
        rim = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        c.path([self(*p) for p in rim], closed=True, color=None, fill=TOP, layer=FILL)
        m = len(steps) - 1
        for i in range(m, -1, -1):
            for p in physics.contour(walled, (x0 - hx, x1 + hx, y0 - hy, y1 + hy), steps[i], n=n + 2):
                c.path([self(min(max(a, x0), x1), min(max(b, y0), y1)) for a, b in p], closed=True, color=None,
                       fill=mix(VALLEY, HILL, (i / m) ** 0.8), layer=FILL)
        for i, v in enumerate(steps):
            for p in physics.contour(f, (x0, x1, y0, y1), v, n=n):
                c.path([self(*q) for q in p], color=mix("#5C8CA3", "#9A7B45", i / m), width=line, layer=FILL)
        c.path([self(*p) for p in rim], closed=True, color=GREY, width=0.8)

    def __call__(self, a, b):
        return (self.place[0] + self.k[0] * (a - self.xr[0] + self.cos * (b - self.yr[0])),
                self.place[1] + self.k[1] * self.sin * (b - self.yr[0]))

    def inside(self, a, b):
        return self.xr[0] <= a <= self.xr[1] and self.yr[0] <= b <= self.yr[1]

    def way(self, pts, name="1", width=1.5, colour=None, dash=None, arrow=True):
        """The way of a ball with an arrow at its end. Points outside of the map are left out."""
        col, d = BALLS.get(name, BALLS["1"])
        col, d = colour or col, dash or d
        pts = [self(*p) for p in pts if self.inside(*p)]
        self.c.path(pts, color="white", width=width + 1.4)
        self.c.path(pts, color=col, width=width, dash=d)
        if arrow:
            k = next((i for i in range(len(pts) - 2, -1, -1) if math.dist(pts[i], pts[-1]) > 0.16), 0)
            self.c.arrow(pts[k], pts[-1], color=col, width=width)
        return pts

    def cross(self, a, b, r=0.13, colour="#111827"):
        x, y = self(a, b)
        for s in (-1, 1):
            self.c.segment((x - r, y - s * r), (x + r, y + s * r), color="white", width=3.0)
        for s in (-1, 1):
            self.c.segment((x - r, y - s * r), (x + r, y + s * r), color=colour, width=1.5)


def rolled(energy, angle, short=None):
    """The points (a, b) of a ball on the road, and how it ended. short leaves out the last part of the time."""
    path, end = balls.roll(energy, angle)
    return [(a, b) for t, a, b in path if short is None or t < short], end


def fallen(vx, vy, y=0.0):
    path, side = balls.fall(vx, vy, y)
    return [(a, b) for _, a, b in path], side


@functools.cache
def lowest_way():
    """The lowest way over the pass of the road from the valley of BC to the valley of AB: (length, a, b, energy), length from the pass."""
    d, top = balls.pass_of_road()
    a, b, s, out = d + 0.004, d - 0.004, 0.004 * math.sqrt(2), [(0.0, d, d, top)]
    while a < 3.4 and len(out) < 6000:
        v, ga, gb = balls.road(a, b)
        out.append((s, a, b, v))
        g = math.hypot(ga, gb)
        a, b, s = a - 0.002 * ga / g, b - 0.002 * gb / g, s + 0.002
    out = out[::4]
    return tuple([(-s, a, b, v) for s, a, b, v in reversed(out)] + [(s, b, a, v) for s, a, b, v in out[1:]])


# ------------------------------------------------------------------------------------------------ the camera
CLOUD = "#7C3AED"


def _wedge(x, y, r0, r1, half, middle=0.0, n=28):
    a = [math.radians(middle - half + 2 * half * k / n) for k in range(n + 1)]
    return [(x + r1 * math.cos(t), y + r1 * math.sin(t)) for t in a] + [(x + r0 * math.cos(t), y + r0 * math.sin(t)) for t in reversed(a)]


def camera(c, x, y, r, shape="", spots=(), edge=True):
    """The speeds of an ion: no speed at the middle (x, y), the largest speed at the radius r. shape is "disc" for all directions alike,
    and spots is a list of (radius of 1, half angle, middle angle, strength of 1)."""
    if shape == "disc":
        for k in range(9):
            c.circle((x, y), r * (0.8 - 0.075 * k), fill=tint(CLOUD, 0.93 - 0.075 * k), color=None, layer=FILL)
    if shape == "middle":
        for k in range(4):
            c.circle((x, y), r * (0.5 - 0.1 * k), fill=tint(CLOUD, 0.94 - 0.04 * k), color=None, layer=FILL)
    for rad, half, mid, strong in spots:
        for k in range(7):
            w = 1 - k / 7
            c.path(_wedge(x, y, r * (rad - 0.17 * w), r * min(0.995, rad + 0.09 * w), half * (0.25 + 0.75 * w), mid), closed=True, color=None,
                   fill=tint(CLOUD, 0.93 - strong * 0.11 * k), layer=FILL, smooth=False)
    if edge:
        c.circle((x, y), r, color=INK, width=1.0, dash="dashed")
    for dx, dy in ((0.14, 0), (0, 0.14)):
        c.segment((x - dx, y - dy), (x + dx, y + dy), color=INK, width=1.0, layer=MARK)


def came(c, x, y, r, name="$\\mathrm{Cl^-}$", colour=IN, length=0.9):
    """The arrow of the partner that comes in from the left, outside of the circle."""
    c.arrow((x - r - length - 0.1, y), (x - r - 0.1, y), color=colour, width=1.8)
    words(c, x - r - length / 2 - 0.1, y + 0.32, name, colour)


def three_maps(c, shape, spots, speed, edge):
    """What model A and model B foretell, and the measured picture, for a figure of 2.5 inches. speed is where the bright part lies."""
    for k, t in enumerate(("foretold by", "foretold by", "measured (sketch)")):
        x = 2.05 + 4.3 * k + (0.45 if k == 2 else 0)
        camera(c, x, 2.95, 1.6 if k < 2 else 2.0, ("", "disc", shape)[k], ([(0.93, 27, 0, 1.0)], (), spots)[k])
        words(c, x - (0.3 if k < 2 else 0), 5.75, t)
        if k < 2:
            tag(c, "AB"[k], x + 1.15, 5.77)
    for k in (0, 1):
        (cross if (k == 0) == (shape == "disc") else hook)(c, 2.05 + 4.3 * k, 0.75)
    words(c, 11.1, 0.62, f"circle: {edge} m/s", "mutedtext")
    c.arrow((11.1, 2.95), (11.1 + 2.0 * speed / float(edge.replace(",", "")), 2.95), color=INK, width=1.0)
    words(c, 11.35, 3.25 if shape == "disc" else 3.27, f"{speed:,}", pos="right", size="footnotesize")
    c.arrow((0.1, 0.75), (1.1, 0.75), color=IN, width=1.6)
    words(c, 0.1, 0.32, "chloride", IN, pos="right")


# ------------------------------------------------------------------------------------------------ atoms
SIZE = {"I": 0.42, "Cl": 0.33, "C": 0.24, "H": 0.14}
SKIN = {"I": OUT, "Cl": IN, "C": INK, "H": GREY}


def atom(c, kind, x, y, k=1.0, letter=True):
    fill = {"C": INK, "H": "white"}.get(kind, tint(SKIN[kind], 0.7))
    c.circle((x, y), SIZE[kind] * k, n=60, fill=fill, color=SKIN[kind], width=1.0, layer=MARK)
    if letter and kind in ("I", "Cl"):
        c.text((x, y), r"\textbf{" + kind + "}", color=SKIN[kind], size="footnotesize", gap=0)


def group(c, x, y, angle=0.0, umbrella=1.0, k=1.0, iodine=None, chlorine=None):
    """A CH3 group with its carbon at (x, y). iodine and chlorine are the distances of the two on both sides. angle turns the drawing (0: iodide at
    the right). umbrella is 1 with the H atoms away from iodine, 0 when they are flat, and -1 when the umbrella has turned over."""
    t = math.radians(angle)

    def at(u, v):
        return x + k * (u * math.cos(t) - v * math.sin(t)), y + k * (u * math.sin(t) + v * math.cos(t))
    for d in (iodine, None if chlorine is None else -chlorine):
        if d is not None and abs(d) < 0.95:
            c.segment(at(0, 0), at(d, 0), color=INK, width=2.4 * k)
    for v, lean in ((0.5, 0.24), (-0.5, 0.24), (0.06, 0.4)):
        h = at(-lean * umbrella, v)
        c.segment(at(0, 0), h, color=INK, width=1.6 * k)
        atom(c, "H", *h, k)
    atom(c, "C", x, y, k)
    if iodine is not None:
        atom(c, "I", *at(iodine, 0), k)
    if chlorine is not None:
        atom(c, "Cl", *at(-chlorine, 0), k)
    return at


# ------------------------------------------------------------------------------------------------ axes and sketches
class Graph:
    """Two axes with ticks in the box (x, y, wide, high) on the page. Call it with two values to get the place."""

    def __init__(self, c, xr, yr, place, xt, yt, xlabel, ylabel, log=False, fmt=str):
        self.xr, self.yr, self.p, self.log = xr, yr, place, log
        x, y, w, h = place
        c.path([(x, y + h), (x, y), (x + w, y)], color=INK, width=0.9)
        for v in xt:
            p = self(v, 10 ** yr[0] if log else yr[0])[0]
            c.segment((p, y), (p, y - 0.1), color=INK, width=0.7)
            words(c, p, y - 0.32, fmt(v))
        for v, t in yt:
            q = self(xr[0], v)[1]
            c.segment((x, q), (x - 0.1, q), color=INK, width=0.7)
            words(c, x - 0.18, q, t, pos="left")
        words(c, x + w / 2, y - 0.78, xlabel)
        words(c, x - 0.1, y + h + 0.32, ylabel, pos="right")

    def __call__(self, u, v):
        x, y, w, h = self.p
        v = math.log10(v) if self.log else v
        return x + w * (u - self.xr[0]) / (self.xr[1] - self.xr[0]), y + h * (v - self.yr[0]) / (self.yr[1] - self.yr[0])


def soft(points, n=16):
    """A curve through points with level tops and bottoms at each of them: the way of a profile."""
    out = []
    for (x0, y0), (x1, y1) in itertools.pairwise(points):
        for k in range(n):
            t = k / n
            out.append((x0 + t * (x1 - x0), y0 + (y1 - y0) * (1 - math.cos(math.pi * t)) / 2))
    return [*out, points[-1]]


def profile(c, points, colour=INK, width=1.7, dash="solid"):
    c.path(soft(points), color=colour, width=width, dash=dash)


FOUR = {"A": (5, 0, 0.0), "B": (5, 0, 0.1), "C": (5, 4, -0.1), "D": (5, -5, 0.0)}      # Å/ps, Å/ps, Å: the starts of the problem


def fork_paper(c):
    """The land with the fork for the problem on paper, with the pass and the two valleys."""
    m = Land(c, fork, (-0.9, 3.1), (-1.3, 1.3), (1.0, 0.85, 9.0, 5.3), DEEP)
    m.cross(0, 0, 0.1)
    words(c, m(-0.35, 0)[0], m(0, 0)[1] - 0.4, "pass")
    c.segment(m(0.95, 0), m(3.0, 0), color="#7A5A1E", width=1.2, dash="dashed")
    words(c, *m(2.3, 1.13), "left valley", IN)
    words(c, *m(2.3, -1.13), "right valley", OUT)
    words(c, 5.5, 0.4, "way of the reaction")
    model(c, 13.2, 0.4)
    return m


__all__ = ["CENTRE", "GREY", "IN", "OUT", "balls", "box", "computed", "cross", "hook", "link", "model", "page", "physics", "tag"]
