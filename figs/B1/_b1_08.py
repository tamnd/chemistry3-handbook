"""Shared by the figures of Chapter 8 of B1: an enzyme with one pocket and its guests, the samples of 1913, the law and its curve.

    enzyme(c, x, y, 0.4, turn=90, guest="S")      # the pocket looks up; guest: None, "S", "G", "F", "A" or "B"
    guest(c, x, y, 0.4, "S", turn=20)             # the same guest free in the water, for an enzyme of radius 0.4
    s = share(20.8, 60, KM, RMAX, BRAKE)          # the share that has reacted at 60 min, from the law over the whole run
"""

import csv
import math
from pathlib import Path

import numpy as np
from _b1 import PROTEIN, STRUT, tint
from _b1_numbers import AUTHORS_1913, SUGAR_1913

GLUCOSE, FRUCTOSE, OTHER, SOFT = "#7C3AED", "#DB2777", "#374151", "#9CA3AF"
RUN = dict(zip(SUGAR_1913, ("#E39A72", "#D9605A", "#B03A72", "#742A78", "#3B1F63")))      # from thin to thick, light to dark
MARKS = dict(zip(SUGAR_1913, ("solid", "dashed", "dash dot", "densely dashed", "solid")))
BRAKE = 1 / AUTHORS_1913["fructose"] + 1 / AUTHORS_1913["glucose"]                        # L/mmol, for the two products together
KM, RMAX = 16.45, 0.7635                          # mmol/L, mmol/(L min): the best pair with the products
KM0, RMAX0 = 19.58, 0.6844                        # the best pair without them
DATA = Path(__file__).resolve().parents[2] / "data/P2/michaelis-menten-1913/extract/time-courses.csv"


def samples(late=False):
    """The samples (sugar at the start, minutes, share that has reacted): 29, and 31 with the two of the next day."""
    rows = [(float(r["sucrose_mmol_per_L"]), float(r["t_min"]), float(r["part_reacted"])) for r in csv.DictReader(DATA.open())]
    return [r for r in rows if late or r[1] < 1000]


def law(s, km=1.0, rmax=1.0):
    return rmax * s / (km + s)


def share(s0, t, km, rmax, a=0.0):
    """The share that has reacted after t minutes, with the brake a of the products."""
    low, high = 0.0, 1 - 1e-15
    for _ in range(60):
        m = (low + high) / 2
        if m * s0 * (1 - km * a) - km * (1 + a * s0) * math.log(1 - m) < rmax * t:
            low = m
        else:
            high = m
    return (low + high) / 2


def misses(km, rmax, a=0.0):
    """Measured minus computed for the 29 samples, and the sum of the squares."""
    out = [(s0, t, x - share(s0, t, km, rmax, a)) for s0, t, x in samples()]
    return out, sum(m * m for _, _, m in out)


def _turn(points, x, y, turn):
    a = math.radians(turn)
    return [(x + p * math.cos(a) - q * math.sin(a), y + p * math.sin(a) + q * math.cos(a)) for p, q in points]


def _capsule(p0, p1, w, n=12):
    """A rod with round ends along the first axis, from p0 to p1, of half width w."""
    t = np.linspace(-math.pi / 2, math.pi / 2, n)
    return [(p1 - w + w * math.cos(u), w * math.sin(u)) for u in t] + [(p0 + w - w * math.cos(u), -w * math.sin(u)) for u in t]


def enzyme(c, x, y, r, turn=90, kind=None, colour=PROTEIN, k=0.62, width=0.9, shade=None):
    """A round enzyme with one deep pocket that looks along `turn`, and the guest in it."""
    w, deep = 0.34 * r, -0.28 * r
    edge = math.asin(w / r)
    p = [(r * math.cos(u), r * math.sin(u)) for u in np.linspace(edge, 2 * math.pi - edge, 60)]
    p += [(deep + w - w * math.cos(u), -w * math.sin(u)) for u in np.linspace(math.pi / 2, -math.pi / 2, 16)]
    c.polygon(_turn(p, x, y, turn), fill=shade or tint(colour, k), color=colour, width=width)
    if kind:
        a = math.radians(turn)
        guest(c, x + 0.4 * r * math.cos(a), y + 0.4 * r * math.sin(a), r, kind, turn, seat=True)


def guest(c, x, y, r, kind="S", turn=0.0, seat=False):
    """A guest for an enzyme of radius r. S is sucrose: G, a glucose with six corners, and F, a fructose with five. In a pocket the
    glucose sits at the bottom and the fructose at the mouth. A and B are two rods."""
    def ring(n, at, colour, size):
        first = 0 if n == 6 else 180
        q = [(at + size * math.cos(math.radians(first + 360 * i / n)), size * math.sin(math.radians(first + 360 * i / n))) for i in range(n)]
        c.polygon(_turn(q, x, y, turn), fill=colour, color="white", width=0.4)
    if kind in ("A", "B"):
        c.polygon(_turn(_capsule(-0.5 * r, 0.5 * r, 0.24 * r), x, y, turn), fill=GLUCOSE if kind == "A" else OTHER, color="white", width=0.4)
        return
    if kind in ("S", "G"):
        ring(6, -0.27 * r if kind == "S" or seat else 0, GLUCOSE, 0.31 * r)
    if kind in ("S", "F"):
        ring(5, 0.27 * r if kind == "S" or seat else 0, FRUCTOSE, 0.31 * r)


def scatter(n, x0, y0, x1, y1, gap, seed, taken=()):
    """n places in a box, drawn by chance, at least `gap` apart from each other; `taken` holds (x, y, distance) of places in use."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(200000):
        if len(out) == n:
            return out
        p = (float(rng.uniform(x0, x1)), float(rng.uniform(y0, y1)))
        if all(math.dist(p, q) >= gap for q in out) and all(math.dist(p, q[:2]) >= q[2] for q in taken):
            out.append(p)
    raise ValueError("the box is too small for so many")


def grid(n, x0, y0, x1, y1, across, seed, shake=0.12):
    """n places in rows with `across` in each, moved a bit by chance."""
    rng = np.random.default_rng(seed)
    down = math.ceil(n / across)
    dx, dy = (x1 - x0) / across, (y1 - y0) / down
    return [(x0 + dx * (k % across + 0.5) + rng.uniform(-shake, shake) * dx, y1 - dy * (k // across + 0.5) + rng.uniform(-shake, shake) * dy) for k in range(n)]


def line(c, at, f, x0, x1, colour=PROTEIN, width=2.0, dash="solid", n=160, power=1.0):
    """The curve of f from x0 to x1 in a graph; `power` over 1 puts more points at the start."""
    c.path([at(x, f(x)) for x in x0 + (x1 - x0) * np.linspace(0, 1, n) ** power], color=colour, width=width, dash=dash)


def dot(c, p, colour="ink", r=0.085, fill=None):
    c.circle(p, r, n=28, fill=fill or colour, color=colour if fill else "white", width=0.9 if fill else 0.5)


def say(c, p, text, pos="right", colour="ink", gap=4, **kw):
    c.text(p, STRUT + text, pos=pos, color=colour, gap=gap, **kw)


def sample(c, x, y, colour, words, dash="solid", length=0.75, mark=False, width=2.0):
    """One row of a key: a piece of the line, or a dot, and its words."""
    if mark:
        dot(c, (x + length / 2, y), colour)
    else:
        c.segment((x, y), (x + length, y), color=colour, width=width, dash=dash)
    say(c, (x + length, y), words)


def plain(t):
    """Numbers for an axis: 0, 0.5, 1, 10,000."""
    return f"{t:,.0f}" if abs(t - round(t)) < 1e-9 else f"{t:g}"


def pane(c, x, y, w, h, fill="#F1F7FB", color="muted", width=0.8):
    """A box of water with its lower left corner at (x, y)."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=fill, color=color, width=width)


def squares(km, rmax, a=BRAKE):
    """The sum of the squares of the 29 misses, fast enough for a map."""
    s0, t, x = np.array(samples()).T if not hasattr(squares, "rows") else squares.rows
    squares.rows = s0, t, x
    low, high = np.zeros_like(x), np.full_like(x, 1 - 1e-15)
    for _ in range(50):
        m = (low + high) / 2
        less = m * s0 * (1 - km * a) - km * (1 + a * s0) * np.log(1 - m) < rmax * t
        low, high = np.where(less, m, low), np.where(less, high, m)
    return float(np.sum((x - (low + high) / 2) ** 2))


def lowest(f, a, b, n=60):
    """The place between a and b at which f is smallest, for a valley with one bottom."""
    g = (math.sqrt(5) - 1) / 2
    for _ in range(n):
        p, q = b - g * (b - a), a + g * (b - a)
        if f(p) < f(q):
            b = q
        else:
            a = p
    return (a + b) / 2


def crossing(f, a, b, n=50):
    """The place between a and b at which f changes its sign."""
    up = f(b) > 0
    for _ in range(n):
        m = (a + b) / 2
        if (f(m) > 0) == up:
            b = m
        else:
            a = m
    return (a + b) / 2


def brake_run(u, s0=83.0, km=KM, rmax=RMAX, a=BRAKE):
    """The product in mmol/L of a run after u minutes with one part of the enzyme of 1913, or after u/2 with two parts."""
    return s0 * share(s0, u, km, rmax, a)


def lived(u, parts=1.0, half=60.0):
    """Time multiplied by enzyme that counts, for an enzyme that dies with a half-life: the area under its amount, when u is the
    time multiplied by the enzyme at the start."""
    k = math.log(2) / half
    return parts * (1 - math.exp(-k * u / parts)) / k


def small(c, x, y, w, h, xr, yr):
    """A small graph without numbers; gives the map from numbers to the page."""
    c.path([(x, y + h), (x, y), (x + w, y)], width=1.0)
    return lambda p, q: (x + w * (p - xr[0]) / (xr[1] - xr[0]), y + h * (q - yr[0]) / (yr[1] - yr[0]))


def letter(c, x, y, name):
    c.text((x, y), rf"\strut\textit{{{name}}}", pos="right", gap=0)
