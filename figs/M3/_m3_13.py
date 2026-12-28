"""Chapter 13 of M3: the measured lives, the round faces of a broken bar, axes with powers of ten, small signs for a clock and a counter."""

import importlib.util
import math
import random
from functools import lru_cache
from pathlib import Path

from _m3 import CRACK, GREY, LINE, METAL, soft, words
from _micro import cells, clip, shrink, starts

from chb.figlib import BACK, FILL, MAIN, MARK, tint

DATA = Path(__file__).resolve().parents[2] / "data" / "M3"
OLD, NEW = "#6B7280", "#D7DBE0"                          # the smooth old part of a break and the bright fresh one
ALU, STEELS = "#1D4ED8", "#374151"                       # the two alloys in the graphs of lives
A_WAY, B_WAY = "#B45309", "#0F6868"                      # two reactions that change places
B_GROW = 288e3 / (1 / 2.54 - 1 / 40.64)                  # loads times mm, fixed by the last measured point of the sheets


@lru_cache
def program():
    """The program fetch.py of the data folder of this chapter."""
    spec = importlib.util.spec_from_file_location("fetch_fatigue_naca", DATA / "fatigue-naca" / "fetch.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def short(n):
    """A number of loads in words: 13,100 or 1.2 million."""
    return rf"{n / 1e6:.1f} million" if n >= 1e6 else f"{round(n):,}"


def logs(c, box, xs, ys, xpowers, yticks, xlabel="", ylabel="", log=True, drop=0.8, grid=True):
    """Axes with powers of ten below and chosen numbers at the side, on a log or an even scale. xpowers are pairs (power, word)."""
    x0, y0, x1, y1 = box
    f = math.log10 if log else float

    def at(u, v):
        return (x0 + (x1 - x0) * (math.log10(u) - math.log10(xs[0])) / (math.log10(xs[1]) - math.log10(xs[0])),
                y0 + (y1 - y0) * (f(v) - f(ys[0])) / (f(ys[1]) - f(ys[0])))

    for p, word in xpowers:
        x = at(10**p, ys[0])[0]
        if grid:
            c.segment((x, y0), (x, y1), color="light", width=0.7, layer=BACK)
        c.segment((x, y0 - 0.1), (x, y0), width=0.8)
        words(c, x, y0 - 0.34, word)
    for v in yticks:
        y = at(xs[0], v)[1]
        if grid:
            c.segment((x0, y), (x1, y), color="light", width=0.7, layer=BACK)
        c.segment((x0 - 0.08, y), (x0, y), width=0.8)
        words(c, x0 - 0.1, y, f"{v:g}", pos="left", gap=1.5)
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - drop, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.25, y1 + 0.58, ylabel, pos="right", colour="mutedtext")
    return at


TENS = {0: "1", 1: "10", 2: "100", 3: "1000", 4: "10,000", 5: "100,000", 6: "1 million", 7: "10 million", 8: "100 million"}


def tens(*ps):
    return [(p, TENS[p]) for p in ps]


def face(c, x, y, r, start=-90, depth=1.0, rings=5, seed=1, old=OLD, new=NEW, ticks=None):
    """A round broken face with the middle (x, y). An old crack of the depth (in radii) began at the rim at the angle start and has rings."""
    c.circle((x, y), r, fill=new, color=LINE, width=1.3, layer=BACK)
    s = (x + r * math.cos(math.radians(start)), y + r * math.sin(math.radians(start)))

    def lens(d):
        """The border of the crack of the depth d, and the rim that belongs to it."""
        phi = 2 * math.asin(min(1.0, d / 2))
        a0, a1 = math.radians(start) + phi, math.radians(start) - phi
        p, q = (x + r * math.cos(a0), y + r * math.sin(a0)), (x + r * math.cos(a1), y + r * math.sin(a1))
        b0 = math.atan2(p[1] - s[1], p[0] - s[0])
        b1 = math.atan2(q[1] - s[1], q[0] - s[0])
        while b1 < b0:
            b1 += 2 * math.pi
        arc = [(s[0] + d * r * math.cos(b0 + (b1 - b0) * i / 60), s[1] + d * r * math.sin(b0 + (b1 - b0) * i / 60)) for i in range(61)]
        rim = [(x + r * math.cos(a1 + (a0 - a1) * i / 60), y + r * math.sin(a1 + (a0 - a1) * i / 60)) for i in range(61)]
        return arc, rim

    rnd, n = random.Random(seed), 0
    want = ticks if ticks is not None else int(150 * r * r)
    while n < want:
        u, a = r * math.sqrt(rnd.random()) * 0.96, rnd.uniform(0, 2 * math.pi)
        p = (x + u * math.cos(a), y + u * math.sin(a))
        n += 1
        if depth and math.dist(p, s) < depth * r + 0.03:
            continue
        b = rnd.uniform(0, math.pi)
        c.segment(p, (p[0] + 0.09 * math.cos(b), p[1] + 0.09 * math.sin(b)), color=GREY, width=0.7, layer=FILL)
    if depth:
        arc, rim = lens(depth)
        c.path([*arc, *rim], closed=True, color=LINE, width=1.0, fill=old, layer=MAIN)
        for k in range(1, rings + 1):
            arc, _ = lens(depth * (k / (rings + 1)) ** 0.75)
            c.path(arc, color="#E5E7EB", width=0.9, layer=MAIN)
        c.circle(s, 0.07, fill=CRACK, color=CRACK, width=0.6, layer=MARK)
    c.circle((x, y), r, fill=None, color=LINE, width=1.3, layer=MAIN)


def gaps(c, x, y, r, n=26, seed=4, gap=0.05):
    """A round broken face on which the grains have come apart: grains with gaps between them."""
    c.circle((x, y), r, fill="#111827", color=LINE, width=1.3, layer=BACK)
    for i, p in enumerate(cells(starts(n, 2 * r, 2 * r, seed=seed), 2 * r, 2 * r)):
        for k in range(48):
            a = 2 * math.pi * k / 48
            if len(p) < 3:
                break
            p = clip(p, math.cos(a), math.sin(a), r * (math.cos(a) + math.sin(a)) + r * 0.985)
        if len(p) < 3:
            continue
        p = shrink(p, gap * (0.5 + (i * 7 % 5) / 4))
        if len(p) > 2:
            c.path([(x - r + u, y - r + v) for u, v in p], closed=True, color=LINE, width=0.6, fill=("#D7DBE0", "#C3C9D1", "#E6E8EB")[i % 3], layer=FILL)


def clock(c, x, y, r=0.5, hour=10, minute=10, colour=METAL):
    c.circle((x, y), r, fill="#ffffff", color=colour, width=1.4, layer=FILL)
    for k in range(12):
        a = math.pi / 6 * k
        c.segment((x + 0.84 * r * math.cos(a), y + 0.84 * r * math.sin(a)), (x + 0.96 * r * math.cos(a), y + 0.96 * r * math.sin(a)), color=colour, width=0.7)
    for turn, s, w in (((hour % 12 + minute / 60) / 12, 0.5, 1.8), (minute / 60, 0.74, 1.2)):
        a = math.pi / 2 - 2 * math.pi * turn
        c.segment((x, y), (x + s * r * math.cos(a), y + s * r * math.sin(a)), color=colour, width=w)


def counter(c, x, y, text, w=1.7, h=0.5, colour=METAL):
    """A counter with its number, with the middle at (x, y)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, color=colour, width=1.2, fill="#ffffff", layer=FILL)
    words(c, x, y, text)


def chain(c, x, y, w, amp=0.13, waves=5, phase=0.0, colour="#15803D", width=2.0, cut=()):
    """A wavy chain from x to x + w, with gaps at the shares in cut."""
    edges = [0.0, *sorted(cut), 1.0]
    for a, b in zip(edges, edges[1:]):
        a, b = a + (0.012 if a else 0), b - (0.012 if b < 1 else 0)
        c.path([(x + w * t, y + amp * math.sin(2 * math.pi * waves * t + phase)) for t in (a + (b - a) * i / 60 for i in range(61))], color=colour, width=width)


def hand_line(c, pts, **kw):
    c.path(soft(pts), **kw)


def pale(colour, share=0.8):
    return tint(colour, share)


def lives(alloy):
    return program().lives(alloy)


def fitted(alloy):
    """(A, slope) of the line through the points of one alloy, equal pull and push."""
    return program().power(lives(alloy))


def grown(loads, start=2.54, b=B_GROW):
    """The half length of the crack in mm after so many loads."""
    return 1 / (1 / start - loads / b)


def loads_to(a, start=2.54, b=B_GROW):
    return b * (1 / start - 1 / a)


def window(x, y, r, e):
    """The force that a plate pulled upwards with the stress 1 carries between the middle line and (x, y), beside a window with the outline
    z = r (s - e / s^3), s on the unit circle: e = 0 is round, e = 1/6 is a square with round corners. Muskhelishvili's solution."""
    z = complex(x, y)
    s = z / r
    if abs(s) < 1.02:
        s = s / abs(s) * 1.02
    for _ in range(60):
        step = (r * (s - e / s**3) - z) / (r * (1 + 3 * e / s**4))
        s -= step
        if abs(step) < 1e-13:
            break
    a1, a3 = -r / 2 / (1 + e), e * r / 4
    phi, dphi, dw = r * s / 4 + a1 / s + a3 / s**3, r / 4 - a1 / s**2 - 3 * a3 / s**4, r * (1 + 3 * e / s**4)
    psi = -(r / (4 * s) + a1 * s + a3 * s**3 + r * (1 / s - e * s**3) / dw * dphi)
    return (phi + z * (dphi / dw).conjugate() + psi.conjugate()).real


def rim_stress(e, n=3600):
    """The highest stress at the rim of such a window, in units of the stress far away."""
    best = 0.0
    for i in range(n):
        a = 2 * math.pi * i / n
        s = complex(math.cos(a), math.sin(a))
        dphi, dw = 1 / 4 + 1 / 2 / (1 + e) / s**2 - 3 * e / 4 / s**4, 1 + 3 * e / s**4
        best = max(best, 4 * (dphi / dw).real)
    return best


def window_edge(y, r, e):
    """The half width of the window at the height y."""
    top = r * (1 - e)
    if abs(y) >= top and e == 0 or abs(y) > r * (1 + e) * math.sqrt(0.5):
        return 0.0
    pts = [(r * (math.cos(a) - e * math.cos(3 * a)), r * (math.sin(a) + e * math.sin(3 * a))) for a in (math.pi / 2 * i / 2000 for i in range(2001))]
    return max((p[0] for p, q in zip(pts, pts[1:]) if min(p[1], q[1]) <= abs(y) <= max(p[1], q[1])), default=0.0)


def window_lines(c, x, y, width, height, r, e, n=14, colour="#1D4ED8", stroke=1.1):
    """n lines of force round a window with the middle (x, y)."""
    out = [(r * (math.cos(a) - e * math.cos(3 * a)), r * (math.sin(a) + e * math.sin(3 * a))) for a in (2 * math.pi * i / 240 for i in range(240))]
    c.polygon([(x + u, y + v) for u, v in out], fill="#ffffff", color=LINE, width=1.4, layer=MAIN)
    for i in range(n // 2):
        k, side = (i + 0.5) * width / n, []
        for j in range(101):
            t = -1 + j / 50
            v = height / 2 * abs(t) ** 1.4 * (1 if t > 0 else -1)
            lo, hi = window_edge(v, r, e) + 1e-6, 40.0
            for _ in range(45):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if window(mid, v, r, e) < k else (lo, mid)
            side.append((lo, v))
        if max(u for u, _ in side) > width / 2 - 0.02:
            continue
        for sign in (-1, 1):
            c.path([(x + sign * u, y + v) for u, v in side], color=colour, width=stroke)


def hours_to_break(kelvin, number=18400):
    """The life of the invented bar of Section 13.4 by the rule of Larson and Miller with 20."""
    return 10 ** (number / kelvin - 20)


def creep_strain(hours, kelvin):
    """The strain in percent of our model of three stages. Its form depends only on the share of the life that is used."""
    u = hours / hours_to_break(kelvin)
    return 0.3 + 0.8 * (1 - math.exp(-u / 0.05)) + 1.6 * u + 1.8 * u**10


def blade(x, y, h=4.2):
    """The outline of a blade of a turbine with its foot at (x, y): the blade first, then the foot."""
    body = [(x - 0.62, y + 0.75), (x - 0.7, y + 1.6), (x - 0.62, y + h), (x + 0.45, y + h), (x + 0.6, y + 1.6), (x + 0.62, y + 0.75)]
    foot = [(x - 0.95, y + 0.75), (x + 0.95, y + 0.75), (x + 0.95, y + 0.5), (x + 0.6, y + 0.35), (x + 0.75, y + 0.15), (x + 0.4, y), (x - 0.4, y), (x - 0.75, y + 0.15), (x - 0.6, y + 0.35), (x - 0.95, y + 0.5)]
    return body, foot


def cut_to(poly, border):
    """The part of a grain inside a border that bulges outwards and runs against the clock or with it."""
    turn = 1 if sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(border, border[1:] + border[:1])) > 0 else -1
    for p, q in zip(border, border[1:] + border[:1]):
        a, b = turn * (q[1] - p[1]), turn * (p[0] - q[0])
        poly = clip(poly, a, b, a * p[0] + b * p[1])
        if len(poly) < 3:
            return []
    return poly
