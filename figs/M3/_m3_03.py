"""Shared by the figures of M3, Chapter 3: patterns from measured lines, peaks of elements, curves of mass, the cell of alumina, grey pictures.

Lines and energies come from the data set alumina-pattern (National Bureau of Standards; X-ray Data Booklet), the heights of the steps from
loss-model. A pattern is drawn with the square root of the strength, as in M2, so that a weak line can be seen. Grains and rows of ions are
drawn by us and are no measurement.
"""

import importlib.util
import math
import os
import random
import re

import numpy as np
from chb.figlib import physics as ph
from chb.figlib import tint

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(folder):
    spec = importlib.util.spec_from_file_location(folder.replace("-", "_"), os.path.join(HERE, "..", "..", "data", "M3", folder, "fetch.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


data, loss = _load("alumina-pattern"), _load("loss-model")

CLAY, SEA, BLUE, VIOLET, GREY = "#B45309", "#0F6868", "#1D4ED8", "#7C3AED", "#64748B"      # alumina is a ceramic: warm
EDGE, SHORE, SOFT, RED = "#334155", "#94A3B8", "#F1F5F9", "#BE123C"
HUE = {"Al2O3": CLAY, "Cr2O3": SEA, "CaCO3-calcite": BLUE, "CaCO3-aragonite": VIOLET, "SiO2-quartz": SEA, "Mg(OH)2": VIOLET}
RAY = 154.06                                                                             # pm, copper
STRUT = r"\strut "


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def say(c, x, y, words, pos="center", **kw):
    kw.setdefault("gap", 0)
    c.text((x, y), STRUT + words, pos=pos, **kw)


def rows(c, x, y, words, pos="center", step=0.42, **kw):
    """Lines of words, one below the other, the first at the height y."""
    for k, line in enumerate(words):
        say(c, x, y - k * step, line, pos=pos, **kw)


def ce(formula):
    return r"$\mathrm{" + re.sub(r"(?<=[A-Za-z)])(\d+)", r"_{\1}", formula) + "}$"


def bold(words):
    return rf"\textbf{{{words}}}"


def panel(c, x0, y0, x1, y1, title="", fill="white", hue=SHORE):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=hue, width=0.9, fill=fill)
    if title:
        say(c, (x0 + x1) / 2, y1 - 0.32, bold(title))


def box(c, x0, y0, x1, y1, words, hue=EDGE, fill="white", dash="solid"):
    """A box with one or more lines of words in its middle."""
    words = [words] if isinstance(words, str) else words
    c.rounded_rect(x0, y0, x1, y1, 0.1, color=hue, width=1.0, fill=fill, dash=dash)
    rows(c, (x0 + x1) / 2, (y0 + y1) / 2 + 0.2 * (len(words) - 1), words, step=0.4)


# --- patterns

def angle(d, ray=RAY):
    """The angle 2 theta in degrees for a distance d in pm."""
    return 2 * math.degrees(math.asin(ray / (2 * d)))


def lines(solid):
    """(angle, height) for each measured line, the height as the root of the strength."""
    return [(data.two_theta(d), math.sqrt(s / 100)) for _, d, s in data.lines(solid)]


def computed():
    """The lines of alumina with places from the cell and measured strengths."""
    a, b, k, g = data.cell("Al2O3")
    return [(data.two_theta(data.distance(hkl, a, b, k, g)), math.sqrt(s / 100)) for hkl, _, s in data.lines("Al2O3")]


def bell(x, at, wide):
    return np.exp(-4 * math.log(2) * ((x - at) / wide) ** 2)


def pattern(c, f, peaks, hue, wide=0.35, width=1.0, noise=0.0, n=1500):
    """The curve through the peaks (place, height) in the frame f."""
    a, b = f.xr
    x = np.linspace(a, b, n)
    y = np.zeros(n)
    for at, high in peaks:
        if a - 1 < at < b + 1:
            y = np.maximum(y, high * bell(x, at, wide))
    if noise:
        run = random.Random(3)
        y = y + noise * np.array([run.random() for _ in x])
    pts = f.pts(x, y)
    c.path([f(a, 0), *pts, f(b, 0)], color=None, closed=True, fill=tint(hue, 0.8))
    c.path(pts, color=hue, width=width)


def hill(f, top=0.5, at=21.62, wide=8.0, n=300):
    x = np.linspace(*f.xr, n)
    return f.pts(x, top * bell(x, at, wide))


def foot(c, place, x0, x1, ticks, numbers=True, words=r"2\theta\,/\,{}^\circ", top=1.15):
    """The frame of a pattern or a spectrum: one axis along the foot. place is the box (x0, y0, x1, y1) on the page."""
    f = ph.Frame(c, (x0, x1), (0, top), box=place)
    c.path([f(x0, 0), f(x1, 0)], color="ink", width=0.6)
    for t in ticks:
        c.tick(f(t, 0), (0, 1))
        if numbers:
            c.label(f(t, 0), f"{t:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    if words:
        c.label((place[2], place[1]), words, pos="right", gap=3, size="footnotesize")
    return f


# --- curves of mass

def curve(solid, t):
    return np.array([loss.mass(solid, u) for u in t])


# --- grains

def _cut(poly, p, q):
    """The part of the polygon that lies nearer to p than to q."""
    mid, way = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), (q[0] - p[0], q[1] - p[1])
    side = [(v[0] - mid[0]) * way[0] + (v[1] - mid[1]) * way[1] for v in poly]
    out = []
    for i, v in enumerate(poly):
        w, s, t = poly[(i + 1) % len(poly)], side[i], side[(i + 1) % len(poly)]
        if s <= 0:
            out.append(v)
        if (s < 0) != (t < 0) and s != t:
            u = s / (s - t)
            out.append((v[0] + u * (w[0] - v[0]), v[1] + u * (w[1] - v[1])))
    return out


def grains(x0, y0, x1, y1, size, seed=1, wild=0.36):
    """Grains that fill a box: (middle, corners), from points on a net that were shaken. size is the mean width of a grain."""
    run, seeds = random.Random(seed), []
    nx, ny = max(1, round((x1 - x0) / size)), max(1, round((y1 - y0) / size))
    sx, sy = (x1 - x0) / nx, (y1 - y0) / ny
    for i in range(-1, nx + 1):
        for j in range(-1, ny + 1):
            seeds.append((x0 + (i + 0.5 + 0.5 * (j % 2) - 0.25 + wild * (2 * run.random() - 1)) * sx, y0 + (j + 0.5 + wild * (2 * run.random() - 1)) * sy))
    out = []
    for p in seeds:
        poly = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        for q in seeds:
            if q != p and poly and math.dist(p, q) < 4 * max(sx, sy):
                poly = _cut(poly, p, q)
        if len(poly) > 2:
            out.append((p, poly))
    return out


def grey(v):
    """A shade between black (0) and white (1)."""
    k = max(0, min(255, round(255 * v)))
    return f"#{k:02X}{k:02X}{k:02X}"


def scan(c, x0, y0, x1, y1, size, seed=1, shade=0.52, spread=0.1, rim=0.93, holes=5, bright=(), light=0.88, rims=True):
    """A picture by scan: grey grains with bright rims and dark holes. bright has the numbers of the grains with heavier atoms."""
    run, all_, r = random.Random(seed + 50), grains(x0, y0, x1, y1, size, seed), size
    for k, (_, poly) in enumerate(all_):
        v = shade + spread * (2 * run.random() - 1)
        v = light if k in bright else v
        c.path(poly, color=grey(rim) if rims else grey(shade - 0.12), width=1.5 if rims else 0.7, closed=True, fill=grey(v))
    inner = [v for _, poly in all_ for v in poly if x0 + 0.12 * r < v[0] < x1 - 0.12 * r and y0 + 0.12 * r < v[1] < y1 - 0.12 * r]
    run.shuffle(inner)
    for v in inner[:holes]:
        c.circle(v, 0.09 * r, fill=grey(0.08), color=grey(rim if rims else 0.08), width=0.7)
    c.rounded_rect(x0, y0, x1, y1, 0.02, color=EDGE, width=1.0, fill=None)
    return all_


def bar(c, x, y, long, words, hue="white"):
    """The scale bar of a grey picture on a dark field."""
    c.rounded_rect(x - 0.1, y - 0.12, x + max(long, 1.1) + 0.1, y + 0.62, 0.05, color=None, fill=grey(0.1))
    c.segment((x, y + 0.04), (x + long, y + 0.04), color=hue, width=2.4)
    say(c, x + max(long, 1.1) / 2, y + 0.36, words, color=hue)


def columns(c, x0, y0, x1, y1, step=0.24, turn=(12, 47), tilt=0.5, r=0.055, back=0.2, border=True):
    """A picture through a thin piece: rows of bright spots in two grains that lean differently, and the border between them."""
    c.rounded_rect(x0, y0, x1, y1, 0.02, color=None, fill=grey(back))
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    lean = lambda y: mx + tilt * (y - my)
    for k, deg in enumerate(turn):
        a, n = math.radians(deg), int(2 * math.hypot(x1 - x0, y1 - y0) / step)
        for i in range(-n, n):
            for j in range(-n, n):
                u, v = step * i, step * 0.87 * j + 0.04
                u += 0.5 * step * (j % 2)
                x, y = mx + u * math.cos(a) - v * math.sin(a), my + u * math.sin(a) + v * math.cos(a)
                off = x - lean(y)
                if x0 + r < x < x1 - r and y0 + r < y < y1 - r and (off < -0.06 if k == 0 else off > 0.06):
                    c.circle((x, y), r, n=10, fill=grey(0.88), color=None)
    if border:
        c.segment((lean(y0), y0), (lean(y1), y1), color=grey(0.55), width=0.6, dash="dashed")
    c.rounded_rect(x0, y0, x1, y1, 0.02, color=EDGE, width=1.0, fill=None)


# --- the cell of alumina

A, C = 4.7606, 12.994                                                                    # angstroms, entry 1000017 of the open database
AL, OX = (0.0, 0.0, 0.35217), (0.69365, 0.0, 0.25)


def orbit(p):
    """All places in one cell that R -3 c makes from one."""
    x, y, z = p
    some = [(x, y, z), (-y, x - y, z), (y - x, -x, z), (y, x, 0.5 - z), (x - y, -y, 0.5 - z), (-x, y - x, 0.5 - z)]
    some += [tuple(-u for u in q) for q in some]
    out = []
    for q in some:
        for t in ((0, 0, 0), (2 / 3, 1 / 3, 1 / 3), (1 / 3, 2 / 3, 2 / 3)):
            r = tuple((u + v) % 1.0 for u, v in zip(q, t))
            r = tuple(0.0 if u > 0.9995 else u for u in r)
            if not any(all(min(abs(u - v), 1 - abs(u - v)) < 0.002 for u, v in zip(r, s)) for s in out):
                out.append(r)
    return out


def inside(kind):
    """The places in and on the cell, those on a face more than once."""
    out = []
    for q in orbit(kind):
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for k in (-1, 0, 1):
                    r = (q[0] + i, q[1] + j, q[2] + k)
                    if all(-0.004 <= u <= 1.004 for u in r):
                        out.append(r)
    return out


def place(q):
    return np.array([A * (q[0] - q[1] / 2), A * q[1] * math.sqrt(3) / 2, C * q[2]])


def cell(c, x, y, scale, turn=20.0, tilt=8.0, ra=0.42, ro=0.62):
    """The cell with its middle at (x, y); scale is in centimetres for one angstrom. Balls behind come first."""
    t, s = math.radians(turn), math.radians(tilt)
    mid = place((0.5, 0.5, 0.5))

    def look(p):
        a = p - mid
        u, w = a[0] * math.cos(t) - a[1] * math.sin(t), a[0] * math.sin(t) + a[1] * math.cos(t)
        return x + scale * u, y + scale * (a[2] * math.cos(s) + w * math.sin(s)), w * math.cos(s) - a[2] * math.sin(s)

    things, corner = [], [(0, 0), (1, 0), (1, 1), (0, 1)]
    for i in range(4):
        p, q = corner[i], corner[(i + 1) % 4]
        things += [(look(place((*p, 0))), look(place((*q, 0)))), (look(place((*p, 1))), look(place((*q, 1)))), (look(place((*p, 0))), look(place((*p, 1))))]
    draw = [(max(a[2], b[2]), "edge", a, b) for a, b in things]
    draw += [(look(place(q))[2], "Al", look(place(q)), None) for q in inside(AL)] + [(look(place(q))[2], "O", look(place(q)), None) for q in inside(OX)]
    for _, kind, a, b in sorted(draw, key=lambda d: -d[0]):
        if kind == "edge":
            c.segment(a[:2], b[:2], color=EDGE, width=0.8)
        else:
            c.circle(a[:2], scale * (ra if kind == "Al" else ro), n=40, fill="#94A3B8" if kind == "Al" else tint(CLAY, 0.62), color=EDGE if kind == "Al" else CLAY, width=0.8)
