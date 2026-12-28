"""Shared by the figures of P10, Chapter 12: the page in centimetres, words, plots, the four signs of the elements in the channel, the profile of the
channel, the time on a wall and the brake, and the ranges behind a count.

Lead is a grey disc, mercury a blue square, radon a red triangle and flerovium a teal star, in every figure of the chapter. A measured point is filled, an
invented one open, and a curve from an equation carries the word "model". An alpha particle is yellow and has its letter.
"""

import csv
import math
from pathlib import Path

import numpy as np
from chb.figlib import BACK, FILL, FULL, MARK, figure, tint

W = 2.54 * FULL                                            # the width of the page in centimetres
INK, GREY, PALE = "#1F2328", "#6B7280", "#D1D5DB"
ALPHA, WRONG, RIGHT = "#A16207", "#BE123C", "#0F6868"
GOLD, ICE, COLD, QUARTZ = "#E8B93A", "#BFE3F5", "#1E6091", "#E5E7EB"
SIGN = {"lead": ("#4B5563", "disc"), "mercury": ("#1D4ED8", "square"), "radon": ("#BE123C", "triangle"), "flerovium": ("#0F6868", "star")}
FLEROVIUM = SIGN["flerovium"][0]
STRUT = r"\strut "
FINE = "footnotesize"
DATA = Path(__file__).resolve().parents[2] / "data" / "P10"
YEAR, DAY = 3.15569e7, 86400.0


def rows(folder, name):
    with open(DATA / folder / "extract" / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


EVENTS = rows("eight-atoms", "events.csv")
WARM = [e for e in EVENTS if int(e["counter"]) <= 32]
assert len(EVENTS) == 8 and len(WARM) == 5


# ------------------------------------------------------------------------------------------ page, words, boxes
def page(c, high):
    """The canvas in centimetres, with the lower left corner at (0, 0)."""
    c.view(0, W, 0, 2.54 * high)


def words(c, x, y, text, pos="center", color=INK, **more):
    """Words with their middle, their left end (pos="right") or their right end (pos="left") at (x, y)."""
    c.text((x, y), STRUT + text, pos=pos, color=color, gap=0, **more)


def lines(c, x, y, texts, step=0.44, **kw):
    """Lines of words under each other. (x, y) is the place of the first one."""
    for k, text in enumerate(texts):
        words(c, x, y - k * step, text, **kw)


def bold(t):
    return rf"\textbf{{{t}}}"


def card(c, x0, y0, x1, y1, color=GREY, k=0.94, width=0.9, fill=None):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=color, width=width, fill=fill or tint(color, k), layer=BACK)


def rect(c, x0, y0, x1, y1, fill, color=None, width=0.8, layer=FILL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width, layer=layer)


def step(c, p, q, color=INK, width=1.6, dash="solid"):
    c.path([p, q], color=color, width=width, arrow="->", dash=dash)


def cross(c, x, y, r=0.16, color=WRONG, width=1.8):
    c.segment((x - r, y - r), (x + r, y + r), color=color, width=width, layer=MARK)
    c.segment((x - r, y + r), (x + r, y - r), color=color, width=width, layer=MARK)


def tick(c, x, y, r=0.18, color=RIGHT, width=2.0):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=color, width=width, layer=MARK)


def soft(pts, times=3):
    """A closed line with its corners cut off, for shores and clouds."""
    for _ in range(times):
        out = []
        for i, (x0, y0) in enumerate(pts):
            x1, y1 = pts[(i + 1) % len(pts)]
            out += [(0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1), (0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1)]
        pts = out
    return pts


def sign(c, name, x, y, r=0.13, full=True):
    """The sign of an element: lead a disc, mercury a square, radon a triangle, flerovium a star."""
    color, shape = SIGN[name]
    fill = color if full else "white"
    if shape == "disc":
        c.circle((x, y), r, fill=fill, color=color, width=1.1, layer=MARK)
        return
    if shape == "star":
        pts = [(x + (1.35 if k % 2 == 0 else 0.6) * r * math.sin(math.pi * k / 5), y + (1.35 if k % 2 == 0 else 0.6) * r * math.cos(math.pi * k / 5)) for k in range(10)]
    elif shape == "square":
        pts = [(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)]
    else:
        pts = [(x, y + 1.25 * r), (x + 1.15 * r, y - 0.75 * r), (x - 1.15 * r, y - 0.75 * r)]
    c.polygon(pts, fill=fill, color=color, width=1.1, layer=MARK)


class Plot:
    """A frame from (x0, y0) to (x1, y1) in centimetres for the numbers xs = (from, to) and ys = (from, to), each with equal steps or with equal factors."""

    def __init__(self, c, frame, xs, ys, log=(False, False)):
        self.c, self.frame, self.log = c, frame, log
        self.xs, self.ys = [self.scale(v, 0) for v in xs], [self.scale(v, 1) for v in ys]

    def scale(self, v, k):
        return math.log10(v) if self.log[k] else v

    def at(self, x, y):
        x0, y0, x1, y1 = self.frame
        a, b = self.scale(x, 0), self.scale(y, 1)
        return (x0 + (a - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (b - self.ys[0]) / (self.ys[1] - self.ys[0]) * (y1 - y0))

    def axes(self, xticks, yticks, xlabel="", ylabel="", grid=True):
        """xticks and yticks are pairs (number, words)."""
        x0, y0, x1, y1 = self.frame
        c = self.c
        low, base = (10**v[0] if log else v[0] for v, log in ((self.xs, self.log[0]), (self.ys, self.log[1])))
        for y, what in yticks:
            v = self.at(low, y)[1]
            c.segment((x0 - 0.09, v), (x0, v), color=INK, width=0.6)
            if grid and v > y0 + 0.01:
                c.segment((x0, v), (x1, v), color="#E5E7EB", width=0.5, layer=BACK)
            words(c, x0 - 0.16, v, what, "left", size=FINE)
        for x, what in xticks:
            u = self.at(x, base)[0]
            c.segment((u, y0 - 0.09), (u, y0), color=INK, width=0.6)
            words(c, u, y0 - 0.32, what, size=FINE)
        c.segment((x0, y0), (x0, y1), color=INK, width=0.9)
        c.segment((x0, y0), (x1, y0), color=INK, width=0.9)
        if xlabel:
            words(c, (x0 + x1) / 2, y0 - 0.8, xlabel)
        if ylabel:
            words(c, x0 - 0.5, y1 + 0.32, ylabel, "right")

    def curve(self, xs, ys, color=INK, width=1.6, dash="solid"):
        self.c.path([self.at(a, b) for a, b in zip(xs, ys, strict=True)], color=color, width=width, dash=dash)

    def dot(self, x, y, color=INK, r=0.09, full=True):
        self.c.circle(self.at(x, y), r, fill=color if full else "white", color=color, width=1.2, layer=MARK)

    def text(self, x, y, what, pos="center", dx=0.0, dy=0.0, **kw):
        u, v = self.at(x, y)
        words(self.c, u + dx, v + dy, what, pos, **kw)


def numbers(vs, form="{:g}"):
    """Ticks from numbers, with a true minus sign."""
    return [(v, form.format(v).replace("-", "$-$")) for v in vs]


# ------------------------------------------------------------------------------------------ the channel and its model
R = 8.314462618e-3                                         # kJ/mol for a kelvin
SWING, GAP, MASS = 1e-13, 1e-3, 0.289                      # our assumptions: one swing in s, the gap in m; kg/mol of flerovium-289
PROFILE = ((0, 21.0), (33, 21.0), (39, -7.0), (52, -32.0), (61, -121.0), (62, -135.0), (64, -160.0))      # the last one is drawn by us


def celsius(counter):
    """The temperature at a counter from 1 to 64: the places that the paper names, and straight lines between them."""
    xs, ys = zip(*PROFILE, strict=True)
    return float(np.interp(counter, xs, ys))


def in_gas(t):
    """The time between two touches at t in °C, in seconds."""
    return 2 * GAP / math.sqrt(8000 * R * (t + 273.15) / (math.pi * MASS))


def on_wall(hold, t):
    return SWING * math.exp(hold / (R * (t + 273.15)))


def brake(hold, t):
    return 1 + on_wall(hold, t) / in_gas(t)


def stops(hold, half=2.4, pace=0.4):
    """The share of the atoms that decay at each of the 64 counters, and the share that leaves the channel."""
    left, out = 1.0, []
    for k in range(1, 65):
        stay = 0.5 ** (pace / 32 * brake(hold, celsius(k)) / half)
        out.append(left * (1 - stay))
        left *= stay
    return out, left


assert abs(in_gas(21) - 1.36e-5) < 1e-7 and round(brake(40, 21), 1) == 1.1 and round(brake(50, 21), 1) == 6.6 and round(brake(60, 21), -1) == 330


# ------------------------------------------------------------------------------------------ the ranges behind a count
def up_to(k, n, p):
    """The chance of k or fewer of n."""
    return sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * math.log(p) + (n - i) * math.log(1 - p)) for i in range(k + 1))


def halve(f, a=1e-12, b=1 - 1e-12):
    for _ in range(100):
        m = (a + b) / 2
        a, b = (m, b) if f(m) > 0 else (a, m)
    return a


def allowed(k, n):
    """The exact range of the true share at 95 percent."""
    return halve(lambda p: 0.025 - (1 - up_to(k - 1, n, p))), halve(lambda p: up_to(k, n, p) - 0.025)


assert [round(v, 3) for v in allowed(5, 8)] == [0.245, 0.915]

__all__ = [
    "ALPHA", "BACK", "COLD", "DAY", "EVENTS", "FILL", "FINE", "FLEROVIUM", "FULL", "GOLD", "GREY", "ICE", "INK", "MARK", "PALE", "PROFILE", "QUARTZ", "RIGHT", "SIGN", "WARM",
    "WRONG", "YEAR", "Plot", "R", "W", "allowed", "bold", "brake", "card", "celsius", "cross", "figure", "in_gas", "lines", "math", "np", "numbers", "on_wall", "page",
    "rect", "rows", "sign", "soft", "step", "stops", "tick", "tint", "up_to", "words",
]
