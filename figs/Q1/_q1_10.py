"""Shared by the figures of Q1, Chapter 10: the hydrogen molecule ion with its functions, clouds, maps and curves.

Every number comes from data/Q1/h2plus-exact, which solves the wave equation of the ion. Lengths are in bohr and energies in
hartree. A positive part of a function is blue and full, a negative part orange and dashed. Densities are purple. A cost of
motion is red, a cost of place green, and the sum of both black.
"""

import functools
import importlib.util
import math
import os

import numpy as np
from _q1 import GREY, KINETIC, MINUS, PLUS, POTENTIAL, SQUARE, TOTAL, page, tint

from chb.figlib import BACK, FILL, FULL, figure
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
_spec = importlib.util.spec_from_file_location("h2plus_exact", os.path.join(ROOT, "data", "Q1", "h2plus-exact", "fetch.py"))
ION = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ION)

SMALL, INK = "footnotesize", "#1F2328"
NARROW = 0.95 * FULL                                              # inches, for a block of 0.95 of the text
BEST = 2.49283                                                    # bohr, the best distance of two unchanged functions
LEVELS = [0.24 / 2**k for k in range(8)]                          # the heights of the lines in the maps
assert LEVELS[3] == 0.03


# ------------------------------------------------------------------------------------------------ words, lines, small things
def text(c, x, y, words, color=INK, pos="center", **kw):
    """Words at a point; "$...$" inside them is math."""
    kw.setdefault("size", SMALL)
    c.text((x, y), words, pos=pos, color=color, **kw)


def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def area(c, pts, color, k=0.85):
    """A filled piece without an edge."""
    c.path(pts, closed=True, color=None, fill=tint(color, k), layer=FILL)


def wave(c, pts, base, width=1.7, fill=True, k=0.82):
    """A function as points of the drawing around the height `base`: blue and full above it, orange and dashed below it."""
    pts = [tuple(map(float, p)) for p in pts]
    runs, now = [], [pts[0]]
    for p, q in zip(pts, pts[1:]):
        a, b = p[1] - base, q[1] - base
        if a * b < 0:
            t = a / (a - b)
            m = (p[0] + t * (q[0] - p[0]), base)
            runs.append([*now, m])
            now = [m]
        now.append(q)
        if abs(b) < 1e-9 and len(now) > 1:
            runs.append(now)
            now = [q]
    runs.append(now)
    for r in runs:
        if len(r) < 2:
            continue
        up = max(r, key=lambda p: abs(p[1] - base))[1] > base
        col = PLUS if up else MINUS
        if fill:
            area(c, [(r[0][0], base), *r, (r[-1][0], base)], col, k)
        c.path(r, color=col, width=width, dash="solid" if up else "dashed")


def proton(c, x, y, r=0.13, name=None, pos="below", color=INK):
    """A nucleus: a dark ball with a plus."""
    c.circle((x, y), r, n=40, color=None, fill=color)
    for dx, dy in ((0.55 * r, 0), (0, 0.55 * r)):
        c.segment((x - dx, y - dy), (x + dx, y + dy), color="white", width=0.8)
    if name:
        text(c, x, y + (-r if pos == "below" else r), name, pos=pos, gap=2)


def cross(c, x0, y0, x1, y1):
    """A wrong picture is crossed out, as in the other volumes."""
    c.segment((x0, y0), (x1, y1), color=KINETIC, width=2.2)
    c.segment((x0, y1), (x1, y0), color=KINETIC, width=2.2)


def upright(c, f, ticks, name=r"\mathrm{energy}", unit=r"E_\mathrm{h}", digits=1, grid=True, over=0.3):
    """The axis at the left of a frame, with its ticks and with light lines across."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    c.path([f(x0, y0), f(x0, y1) + np.array([0, over])], color=INK, width=0.5, arrow="->", layer=BACK)
    for t in ticks:
        if grid:
            c.path([f(x0, t), f(x1, t)], color="light", width=0.4, layer=BACK)
        c.tick(f(x0, t), (1, 0))
        c.label(f(x0, t), f"{t:.{digits}f}", pos="left", size=SMALL, gap=2.6, tick=True)
    c.label(f(x0, y1) + np.array([0, over]), name + (rf"\;({unit})" if unit else ""), pos="right", gap=4)


def level_axis(c, f, ticks, at=None, unit="bohr", name=r"R", over=0.3, numbers=True):
    """The axis of the distance at the foot of a frame, or at the height `at`."""
    (x0, x1), y = f.xr, f.yr[0] if at is None else at
    c.path([f(x0, y), f(x1, y) + np.array([over, 0])], color=INK, width=0.5, arrow="->", layer=BACK)
    for t in ticks:
        c.tick(f(t, y), (0, 1))
        if numbers:
            c.label(f(t, y), f"{t:g}", pos="below", size=SMALL, gap=2.6, tick=True)
    if name:
        c.label(f(x1, y) + np.array([over, 0]), rf"{name}\;(\mathrm{{{unit}}})", pos="below left", gap=11)


def line(c, f, g, a, b, color=TOTAL, width=1.6, dash="solid", n=90):
    """The curve y = g(x) from a to b, only where it is inside of the frame."""
    pts = [(x, g(x)) for x in np.linspace(a, b, n)]
    c.path([f(x, y) for x, y in pts if f.yr[0] - 1e-9 <= y <= f.yr[1] + 1e-9], color=color, width=width, dash=dash)


# ------------------------------------------------------------------------------------------------ the ion
@functools.lru_cache(maxsize=None)
def exact(R, state=0, za=1.0, zb=1.0):
    """(energy, kinetic, potential) of the exact answer; both energies with the push of the nuclei in the second one."""
    return tuple(float(v) for v in ION.exact(R, state, za, zb)[:3])


def curve(k=0, state=0, za=1.0, zb=1.0):
    """A smooth function of R for one of the three exact numbers, from a table with small steps."""
    xs = np.concatenate([np.arange(0.7, 4, 0.1), np.arange(4, 14.01, 0.4)])
    ys = np.array([exact(float(x), state, za, zb)[k] for x in xs])
    slopes = np.gradient(ys, xs)

    def g(x):
        i = min(max(int(np.searchsorted(xs, x)) - 1, 0), len(xs) - 2)
        h, t = xs[i + 1] - xs[i], (x - xs[i]) / (xs[i + 1] - xs[i])
        return float((1 + 2 * t) * (1 - t) ** 2 * ys[i] + t * (1 - t) ** 2 * h * slopes[i]
                     + t * t * (3 - 2 * t) * ys[i + 1] + t * t * (t - 1) * h * slopes[i + 1])
    return g


def atom(z, z0=0.0, rho=0.0, k=1.0):
    """The function of a hydrogen atom at z0."""
    return k**1.5 / math.sqrt(math.pi) * math.exp(-k * math.hypot(z - z0, rho))


def pair(z, R, sign=1, k=1.0):
    """The sum or the difference of two functions, normalized, along the line through the protons."""
    return (atom(z, -R / 2, k=k) + sign * atom(z, R / 2, k=k)) / math.sqrt(2 + 2 * sign * ION.parts(R, k)[0])


def lines(d, level, box, n=150):
    """The lines of one height of a map d(z, y), as arrays of points in bohr. The map is mirrored at the axis."""
    x0, x1, y0, y1 = box
    Z, Y = np.meshgrid(np.linspace(x0, x1, n + 1), np.linspace(y0, y1, n + 1))
    values = iter(np.asarray(d(Z, np.abs(Y))).ravel())
    return [p for p in pl.contour(lambda x, y: next(values), box, level, n) if len(p) > 3]


def cloud_map(c, at, k, d, levels=None, box=(-4.6, 4.6, -3.6, 3.6), color=SQUARE, width=0.9, dash="solid", fill=True, n=150, bold=None):
    """The map of a cloud: the lines of equal density, k cm for a bohr, with the middle of the ion at the point `at`."""
    levels = LEVELS if levels is None else levels
    low = min(levels)
    for v in sorted(levels):
        for p in lines(d, v, box, n):
            q = [(at[0] + k * x, at[1] + k * y) for x, y in p]
            shut = math.dist(q[0], q[-1]) < 1e-6
            if fill and shut:
                c.path(q, closed=True, color=None, fill=tint(color, max(0.5, 0.95 - 0.055 * math.log2(v / low))), layer=FILL)
            c.path(q, color=color, width=1.7 if v == bold else width, dash=dash)


def cut(d, z, y=0.0):
    """The density of a cloud at one place."""
    return float(d(np.array([float(z)]), np.array([abs(float(y)) + 1e-9]))[0])


def dots(R, count, seed):
    """Points thrown from the exact density of the ion at the distance R, or of the atom (R = 0), as pairs of the page."""
    rng = np.random.default_rng(seed)
    out = np.zeros((0, 2))
    d, e = (ION.cloud("exact", R), ION.cloud("half", R)) if R else (None, None)
    while len(out) < count:
        n = 6 * count
        r = rng.gamma(3, 0.5, n)                                  # r^2 exp(-2 r)
        u, a = rng.uniform(-1, 1, n), rng.uniform(0, 2 * math.pi, n)
        z, s = r * u, r * np.sqrt(1 - u * u)
        if R:
            z = z + rng.choice([-R / 2, R / 2], n)
            ratio = d(z, s) / e(z, s)
            assert ratio.max() < 4
            keep = rng.uniform(0, 4, n) < ratio
            z, s, a = z[keep], s[keep], a[keep]
        out = np.concatenate([out, np.stack([z, s * np.cos(a)], axis=1)])
    return out[:count]


def scale_bar(c, x, y, k, pm=100):
    """A bar of 100 pm in a drawing with k cm for a bohr."""
    w = k * pm / ION.BOHR
    c.segment((x, y), (x + w, y), color=INK, width=1.0)
    for a in (x, x + w):
        c.segment((a, y - 0.07), (a, y + 0.07), color=INK, width=1.0)
    text(c, x + w / 2, y, f"{pm} pm", pos="above", gap=2)


__all__ = ["BACK", "BEST", "FILL", "FULL", "GREY", "INK", "ION", "KINETIC", "LEVELS", "MINUS", "NARROW", "PLUS", "POTENTIAL", "SMALL", "SQUARE", "TOTAL",
           "area", "atom", "cloud_map", "cross", "curve", "cut", "dots", "exact", "figure", "frame", "level_axis", "line", "lines", "math", "np", "page",
           "pair", "pl", "proton", "scale_bar", "text", "tint", "upright", "wave"]
