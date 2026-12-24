"""Shared by the figures of F6, Chapter 13: words, boxes, busts without faces, chains and small rings, pipes, mice, and the axes of a graph.

    page(c, FULL, 3.0)                              the canvas in centimetres
    ring(c, 3, 1)                                   a small ring of three pieces
    chain(c, wander(4, (0, 0, 6, 4), 60))           a long chain on a way that turns by chance, always the same for one seed
    pipe(c, 2, 1, 3.0)                              a glass with a wall, and a pipe in which the solution stands 3.0 high
    g = Graph(c, (1.4, 0.9, 13, 7), (0, 8), (0, 70))    the frame of a graph; g.x(v) and g.y(v) are places on the page

In all pictures of this chapter a brown bead is one piece, a thick line is a chemical bond and a grey dashed line is a weak attraction.
A number that a source prints is blue, and one that we computed is black.
"""

import math
import random

from _f6 import CREAM, GREY, INK, SLIP, SOURCE, STRUT, TODAY, WOOD, canvas, chair, dot, land, strip, tint, today, when
from _f6 import page as paper

from chb.figlib import FULL, figure

W = 2.54 * FULL
page = canvas
SOFT = "#D1D5DB"                                        # the line of a thing that is not in question
PIECE, MARK, WATER = "#9A5B2A", "#7C3AED", "#DCEBF5"    # one piece of a chain, the one that we follow, the liquid


def say(c, x, y, words, pos="center", color=INK, size="footnotesize", lead=0.42):
    """Words on one or several lines. words is a string or a list of strings; y is the height of the first line."""
    for k, line in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - k * lead), STRUT + line, pos=pos, gap=0, color=color, size=size)


def bold(words):
    return rf"\textbf{{{words}}}"


def box(c, x0, y0, x1, y1, color=GREY, fill="white", width=0.8, dash="solid", r=0.09):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, dash=dash)


def rect(c, x0, y0, x1, y1, color=GREY, fill="white", width=0.8, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=fill, width=width, **kw)


def person(c, x, y, color=GREY, s=1.0, dash="solid"):
    """A person without a face: a head over shoulders. The bust is 1.0 s wide and 1.05 s high, with the middle of its foot at (x, y)."""
    pts = [(x + 0.5 * s * math.cos(math.pi * k / 24), y + 0.55 * s * math.sin(math.pi * k / 24)) for k in range(25)]
    c.polygon(pts, color=color, fill="white" if dash == "dashed" else tint(color, 0.6), width=1.1, dash=dash)
    c.circle((x, y + 0.78 * s), 0.25 * s, n=36, color=color, fill="white" if dash == "dashed" else tint(color, 0.75), width=1.1, dash=dash)


def ring(c, x, y, r=0.24, color=PIECE, turn=0.0, n=3, bead=0.085):
    """A small ring of n pieces: a closed line with beads on it."""
    pts = [(x + r * math.cos(turn + 2 * math.pi * k / n), y + r * math.sin(turn + 2 * math.pi * k / n)) for k in range(n)]
    c.path(pts, closed=True, color=color, width=1.8)
    for q in pts:
        c.circle(q, bead, n=14, color=color, fill=tint(color, 0.45), width=0.6)


def chain(c, pts, color=PIECE, width=1.8, bead=0.075, every=1):
    """A chain along the points, with a bead on each of them (bead=0 leaves them out)."""
    c.path(pts, color=color, width=width)
    if bead:
        for q in pts[::every]:
            c.circle(q, bead, n=12, color=color, fill=tint(color, 0.45), width=0.5)


def wander(seed, frame, n, step=0.22, turns=1.0):
    """The way of a tangled chain: n points inside the frame (x0, y0, x1, y1), each about `step` from the last. The first way after
    `seed` is taken that has no sharp corner and does not run back over itself. A larger `turns` makes it turn more often."""
    best = None
    for more in range(300):
        out = _way(seed + 1000 * more, frame, n, step, turns)
        head = [math.atan2(q[1] - p[1], q[0] - p[0]) for p, q in zip(out, out[1:], strict=False)]
        turn = max(abs(math.remainder(b - a, 2 * math.pi)) for a, b in zip(head, head[1:], strict=False))
        near = sum(math.dist(out[i], out[j]) < 0.7 * step for i in range(n) for j in range(i - 3)) / n
        bad = max(0, turn - 0.7) + 4 * near
        if best is None or bad < best[0]:
            best = (bad, out)
        if bad < 0.1:
            break
    return best[1]


def _way(seed, frame, n, step, turns):
    """One way: a sum of waves in both directions."""
    rng = random.Random(seed)
    x0, y0, x1, y1 = frame
    f = [turns * rng.uniform(a, b) for a, b in ((0.5, 0.75), (1.5, 2.0), (0.62, 0.9), (1.6, 2.2))]
    q = [rng.uniform(0, 2 * math.pi) for _ in range(4)]

    def at(t):
        u = 0.66 * math.sin(f[0] * t + q[0]) + 0.34 * math.sin(f[1] * t + q[1])
        v = 0.62 * math.sin(f[2] * t + q[2]) + 0.38 * math.sin(f[3] * t + q[3])
        return (x0 + x1) / 2 + u * (x1 - x0) / 2, (y0 + y1) / 2 + v * (y1 - y0) / 2

    t, out = 0.0, [at(0.0)]
    while len(out) < n:
        t += 0.004
        if math.dist(at(t), out[-1]) >= step:
            out.append(at(t))
    return out


def smooth(pts, k=3):
    """The same way with k points for each old one, rounded at the corners."""
    out = []
    for p0, p1, p2, p3 in zip([pts[0], *pts[:-2]], pts[:-1], pts[1:], [*pts[2:], pts[-1]], strict=True):
        for i in range(k):
            t = i / k
            out.append(tuple(0.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t ** 3) for a, b, d, e in zip(p0, p1, p2, p3, strict=True)))
    return [*out, pts[-1]]


def places(seed, frame, n, apart):
    """n places inside a frame, no two of them nearer than `apart`."""
    rng, out = random.Random(seed), []
    x0, y0, x1, y1 = frame
    for _ in range(60000):
        p = rng.uniform(x0, x1), rng.uniform(y0, y1)
        if all(math.dist(p, q) >= apart for q in out):
            out.append(p)
            if len(out) == n:
                return out
    raise ValueError("no room for so many")


def glass(c, x0, y0, x1, y1, level):
    """A beaker from the side, filled up to the height `level`."""
    rect(c, x0, y0, x1, level, None, WATER, 0)
    c.segment((x0, level), (x1, level), color="#7FA8C4", width=0.9)
    c.path([(x0 - 0.06, y1), (x0, y1 - 0.08), (x0, y0), (x1, y0), (x1, y1 - 0.08), (x1 + 0.06, y1)], color=GREY, width=1.4)


def pipe(c, x, y, high, w=4.6, h=2.2, room=4.0, unit=None):
    """A closed vessel with a wall in the middle: left the pure solvent, right the solution, on which stands a pipe. The liquid in the
    pipe is `high` above the level outside. (x, y) is the lower left corner. Gives (the frame of the left half, of the right half, the
    middle of the pipe, the level)."""
    mid, top, px = x + w / 2, y + h, x + 0.75 * w
    rect(c, x, y, x + w, top, None, WATER, 0)
    rect(c, px - 0.14, top, px + 0.14, top + high, None, "#A9CFE6", 0)
    c.segment((px - 0.14, top + high), (px + 0.14, top + high), color=INK, width=1.6)
    c.path([(px - 0.14, top + room), (px - 0.14, top), (mid, top), (mid, top + 0.25)], color=GREY, width=1.3)
    c.path([(px + 0.14, top + room), (px + 0.14, top), (x + w, top), (x + w, y), (x, y), (x, top + 0.25)], color=GREY, width=1.3)
    c.segment((x, top), (mid, top), color="#7FA8C4", width=0.9)
    n = 9
    for k in range(n):                                  # the wall with its holes
        a = y + h * k / n
        c.segment((mid, a + 0.05), (mid, a + h / n - 0.05), color=INK, width=2.2)
    return (x + 0.2, y + 0.2, mid - 0.2, top - 0.2), (mid + 0.25, y + 0.25, x + w - 0.25, top - 0.25), px, top


def mouse(c, x, y, s=1.0, color=MARK, ill=False):
    """A mouse from the side that looks to the right, 1.5 s long, with its feet at the height y and its middle at x. A mouse that did
    not live through the night is a dashed outline."""
    line = {"color": color, "width": 1.1, "dash": "dashed" if ill else "solid"}
    fill = "white" if ill else tint(color, 0.7)
    tail = [(x - 0.42 * s - 0.5 * s * t, y + 0.12 * s + 0.16 * s * math.sin(5 * t)) for t in (k / 14 for k in range(15))]
    c.path(tail, **line)
    body = [(x - 0.45 * s, y)]
    for k in range(25):
        a = math.pi * (1 - k / 24)
        body.append((x - 0.02 * s + 0.44 * s * math.cos(a), y + 0.08 * s + 0.4 * s * math.sin(a) * (1 if a > 1.2 else 0.86)))
    body += [(x + 0.62 * s, y + 0.12 * s), (x + 0.5 * s, y)]
    c.polygon(body, fill=fill, **line)
    c.circle((x + 0.24 * s, y + 0.46 * s), 0.13 * s, n=24, fill=fill, **line)
    if not ill:
        c.circle((x + 0.42 * s, y + 0.2 * s), 0.028 * s, n=10, color=INK, fill=INK, width=0.3)


def table(c, x0, top, widths, rows, h=0.62, head=True, lead=0.4):
    """A table: rows of cells from the height top down. A cell is a string or a list of lines. h is the height of a row or a list with
    the height of each row. Gives the middle of each row."""
    hs, y, mids = [h] * len(rows) if isinstance(h, int | float) else h, top, []
    x1 = x0 + sum(widths)
    for k, (row, hh) in enumerate(zip(rows, hs, strict=True)):
        if head and k == 0:
            rect(c, x0, y - hh, x1, y, None, "#F1F3F6", 0)
        x, mid = x0, y - hh / 2
        for w, cell in zip(widths, row, strict=True):
            lines = [cell] if isinstance(cell, str) else cell
            if lines and lines[0]:
                say(c, x + 0.12, mid + lead * (len(lines) - 1) / 2, [bold(w_) for w_ in lines] if head and k == 0 else lines, pos="right", lead=lead)
            x += w
        y -= hh
        mids.append(mid)
        c.segment((x0, y), (x1, y), color=SOFT, width=0.7)
    return mids


class Graph:
    """A frame for a graph: rect is (x0, y0, x1, y1) in centimetres, xs and ys are the ranges of the two axes."""

    def __init__(self, c, rect, xs, ys):
        self.c, self.r, self.xs, self.ys = c, rect, xs, ys

    def x(self, v):
        return self.r[0] + (self.r[2] - self.r[0]) * (v - self.xs[0]) / (self.xs[1] - self.xs[0])

    def y(self, v):
        return self.r[1] + (self.r[3] - self.r[1]) * (v - self.ys[0]) / (self.ys[1] - self.ys[0])

    def frame(self, yticks, xticks=(), grid=True, low=0.33):
        """The two axes. A tick is a number, or a pair of the number and its word."""
        c, (x0, y0, x1, y1) = self.c, self.r
        for t in yticks:
            v, w = t if isinstance(t, tuple) else (t, f"{t:,}" if t >= 10_000 else str(t))
            if grid:
                c.segment((x0, self.y(v)), (x1, self.y(v)), color="#E5E7EB", width=0.6)
            c.segment((x0 - 0.08, self.y(v)), (x0, self.y(v)), color=GREY, width=1.0)
            say(c, x0 - 0.15, self.y(v), w, pos="left", color=GREY)
        for t in xticks:
            v, w = t if isinstance(t, tuple) else (t, str(t))
            c.segment((self.x(v), y0 - 0.08), (self.x(v), y0), color=GREY, width=1.0)
            say(c, self.x(v), y0 - low, w, color=GREY)
        c.segment((x0, y0), (x1, y0), color=GREY, width=1.1)
        c.segment((x0, y0), (x0, y1), color=GREY, width=1.1)


R, T = 8.314, 298.0                                     # J/(mol K) and K, as in the text


def push(mass, grams=1.0):
    """The osmotic pressure in pascals of `grams` in one litre of a substance with this molar mass in g/mol, at 25 degrees."""
    return 1000 * grams * R * T / mass


assert round(push(100_000)) == 25 and round(push(68.1), -2) == 36_400

__all__ = ["CREAM", "FULL", "GREY", "Graph", "INK", "MARK", "PIECE", "SLIP", "SOFT", "SOURCE", "STRUT", "TODAY", "W", "WATER", "WOOD", "bold", "box", "canvas", "chain", "chair", "dot", "figure", "glass",
           "land", "math", "mouse", "page", "paper", "person", "pipe", "places", "push", "random", "rect", "ring", "say", "smooth", "strip", "table", "tint", "today", "wander", "when"]
