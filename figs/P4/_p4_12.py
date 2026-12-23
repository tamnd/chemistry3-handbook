"""Shared by the figures of P4, Chapter 12: a crowd of round molecules, the two partners, the two walkers of the lab, and the
numbers of the text with an `assert` for each.

Partner A is blue and partner B is rose on each page of the chapter, and the letter repeats the colour. Water is a grey ball
without a letter. The way to the partner is teal and the act is violet. An axis with powers of ten carries the logarithm.
"""

import math
import os

import numpy as np
from _p4 import BACK, FORMED, FORWARD, GREY, HIDDEN, USED, page, tint

from chb.figlib import BACK as UNDER
from chb.figlib import FILL, FULL, MAIN, WIDE
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
A_COL, B_COL, WATER = USED, BACK, "#94A3B8"
WAY, ACT = FORWARD, HIDDEN
PLUS, MINUS = BACK, USED

# ------------------------------------------------------------------------------- the numbers of the chapter
T0, R = 298.15, 8.314462618
RT = R * T0
NA, E0, EPS0 = 6.02214076e23, 1.602176634e-19, 8.8541878128e-12
EPS_WATER, EPS_HEXANE = 78.375, 1.89


def viscosity(t):
    """The viscosity of water in Pa s at t degrees Celsius (iapws2011, equation 7)."""
    x = (t + 273.15) / 300
    return 1e-6 * sum(a * x**b for a, b in ((280.68, -1.9), (511.45, -7.7), (61.131, -19.6), (0.45903, -40.0)))


def limit(eta, t=25.0):
    """The limit 8RT/(3 eta) in L/(mol s), eta in Pa s."""
    return 1000 * 8 * R * (t + 273.15) / (3 * eta)


ETA = viscosity(25)
KD = limit(ETA)
assert round(ETA * 1e4, 2) == 8.90 and round(KD / 1e9, 1) == 7.4


def reach(eps):
    """The distance in nm at which the pull of two single charges is RT."""
    return 1e9 * E0**2 * NA / (4 * math.pi * EPS0 * eps * RT)


RC = reach(EPS_WATER)
assert round(RC, 3) == 0.715 and round(reach(EPS_HEXANE), 1) == 29.7


def factor(z, d=0.75):
    """The factor of the limit for a product z of the charges and a touching distance d in nm."""
    x = z * RC / d
    return x / math.expm1(x) if z else 1.0


assert [round(factor(z), 2) for z in (-2, -1, 0, 1)] == [2.24, 1.55, 1.0, 0.60]


def whole(act, way=KD):
    """The constant of way and act in a row."""
    return way * act / (way + act)


assert [round(whole(a) / 1e9, 2) for a in (1e8, 1e9, KD, 1e11)] == [0.10, 0.88, 3.71, 6.91]


def salt(i):
    """The variable of the salt law."""
    return math.sqrt(i) / (1 + math.sqrt(i))


def salted(z, i):
    """k/k0 for the product z of the charges and the ionic strength i in mol/L."""
    return 10 ** (1.02 * z * salt(i))


assert [round(salted(2, i), 2) for i in (0.001, 0.01, 0.02, 0.05)] == [1.15, 1.53, 1.79, 2.36]


# ------------------------------------------------------------------------------- plots and words
def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def tens(lo, hi, every=1):
    """Ticks for an axis that carries the logarithm: the places and their labels."""
    at = list(range(lo, hi + 1, every))
    return at, [f"10^{{{n}}}" for n in at]


def lines(c, x, y, *words, step=0.42, pos="center", gap=0, **kw):
    """Some lines of words under each other."""
    for i, w in enumerate(words):
        c.text((x, y - i * step), w, pos=pos, gap=gap, **kw)


def card(c, x0, y0, x1, y1, color="muted", fill="white", r=0.12, width=0.7):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, layer=UNDER)


def way(c, *pts, color="muted", width=0.9, **kw):
    """A thin arrow through the points."""
    c.path(list(pts), color=color, width=width, arrow="->", **kw)


def bar(c, x0, y0, x1, y1, color, k=0.55, width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=tint(color, k), width=width)


# ------------------------------------------------------------------------------- balls
def ball(c, x, y, letter="", color=GREY, r=0.3, k=0.75, width=0.9, size="footnotesize"):
    """One ball with its letter or its sign (math)."""
    c.circle((x, y), r, width=width, color=color, fill=tint(color, k), layer=FILL)
    if letter:
        c.label((x, y), letter, pos="center", size=size, tick=True)


def partner(c, x, y, who, r=0.3, letter=True):
    ball(c, x, y, "\\mathrm{" + who + "}" if letter else "", A_COL if who == "A" else B_COL, r, k=0.6)


def water(c, x, y, r=0.3, k=0.82, width=0.6):
    c.circle((x, y), r, width=width, color=WATER, fill=tint(WATER, k), layer=FILL)


def ion(c, x, y, sign, r=0.3):
    """An ion with its sign, as "+", "2-"."""
    ball(c, x, y, sign.replace("-", "{-}").replace("+", "{+}"), PLUS if sign.endswith("+") else MINUS, r, k=0.6)


def crowd(box, r, fixed=(), seed=1, spread=1.04, shake=0.35, rounds=300):
    """The centres of balls of radius r that fill the box, all round the fixed ones [(x, y, radius)]. Balls push each other
    apart until hardly any two overlap."""
    x0, y0, x1, y1 = box
    rng = np.random.default_rng(seed)
    s = 2 * r * spread
    pts = []
    for j in range(int((y1 - y0) / (s * 0.866)) + 1):
        for i in range(int((x1 - x0) / s) + 1):
            p = (x0 + r + s * (i + 0.5 * (j % 2)), y0 + r + s * 0.866 * j)
            if p[0] <= x1 - r + 1e-9 and p[1] <= y1 - r + 1e-9:
                pts.append(p)
    p = np.array(pts) + shake * r * rng.normal(size=(len(pts), 2))
    p = np.array([q for q in p if all(math.hypot(q[0] - f[0], q[1] - f[1]) > 0.72 * (r + f[2]) for f in fixed)])
    for _ in range(rounds):
        d = p[:, None, :] - p[None, :, :]
        far = np.hypot(d[..., 0], d[..., 1]) + 10 * np.eye(len(p))
        push = np.clip(2 * r - far, 0, None)[..., None] * d / far[..., None]
        p = p + 0.45 * push.sum(axis=1)
        for f in fixed:
            e = p - np.array(f[:2])
            g = np.hypot(e[:, 0], e[:, 1])
            p = p + np.clip(r + f[2] - g, 0, None)[:, None] * e / g[:, None]
        p[:, 0] = np.clip(p[:, 0], x0 + r, x1 - r)
        p[:, 1] = np.clip(p[:, 1], y0 + r, y1 - r)
    return p


def round_pair(a, b, near, n, start=0.0):
    """n places at the distance `near` from the closer one of a and b, spread evenly along that outline (b lies right of a)."""
    d, half = b[0] - a[0], math.pi * near
    out = []
    for k in range(n):
        s = (start + k / n) % 1.0 * (2 * d + 2 * half)
        if s < d:
            out.append((a[0] + s, a[1] + near))
        elif s < d + half:
            t = math.pi / 2 - (s - d) / near
            out.append((b[0] + near * math.cos(t), b[1] + near * math.sin(t)))
        elif s < 2 * d + half:
            out.append((b[0] - (s - d - half), a[1] - near))
        else:
            t = -math.pi / 2 - (s - 2 * d - half) / near
            out.append((a[0] + near * math.cos(t), a[1] + near * math.sin(t)))
    return out


# ------------------------------------------------------------------------------- the two walkers of the lab
STEPS = {1: (0, 1), 2: (1, 0), 3: (0, -1), 4: (-1, 0), 5: (0, 0), 6: (0, 0)}
LONG = 2147483647


def dice(seed):
    """Throws from a short rule that interactive/two-in-a-cage has too, so that page and reader play the same games."""
    x = seed
    while True:
        x = x * 48271 % LONG
        yield 1 + 6 * x // LONG


def game(seed, most=400):
    """One game: the places (A, B) after each turn, the start first, until they are 4 squares or more apart."""
    d, a, b = dice(seed), (0, 0), (1, 0)
    out = [(a, b)]
    while abs(a[0] - b[0]) + abs(a[1] - b[1]) < 4 and len(out) < most:
        s = STEPS[next(d)]
        t = (a[0] + s[0], a[1] + s[1])
        a = a if t == b else t
        s = STEPS[next(d)]
        t = (b[0] + s[0], b[1] + s[1])
        b = b if t == a else t
        out.append((a, b))
    return out


def near(state):
    (a, b) = state
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1


def touches(run):
    """The strokes of a game: the start does not count."""
    return sum(near(s) for s in run[1:])


def squares(c, x0, y0, nx, ny, s, color="light"):
    """A piece of squared paper with its lower left corner at (x0, y0)."""
    for i in range(nx + 1):
        c.segment((x0 + i * s, y0), (x0 + i * s, y0 + ny * s), color=color, width=0.6, layer=UNDER)
    for j in range(ny + 1):
        c.segment((x0, y0 + j * s), (x0 + nx * s, y0 + j * s), color=color, width=0.6, layer=UNDER)


# ------------------------------------------------------------------------------- the three kinds of step
KINDS = {
    "forms": (("", "", True), (r"\delta{+}", r"\delta{-}")),
    "spreads": (("-", "", False), (r"\delta{-}", r"\delta{-}")),
    "vanishes": (("+", "-", False), (r"\delta{+}", r"\delta{-}")),
}


def _part(c, x, y, sign, r):
    """One half of a pair: a full charge is dark, a part of a charge is pale, no charge is grey."""
    colour = PLUS if "+" in sign else MINUS if "-" in sign else GREY
    ball(c, x, y, sign if "delta" in sign else sign.replace("-", "{-}").replace("+", "{+}"), colour, r, k=0.8 if "delta" in sign else 0.45 if sign else 0.85)


def before(c, x, y, which, r=0.4):
    """The start of a step: a whole molecule, or two partners apart."""
    a, b, bound = KINDS[which][0]
    d = 1.05 * r if bound else 1.75 * r
    if bound:
        c.segment((x - d, y), (x + d, y), width=2.4, layer=UNDER)
    _part(c, x - d, y, a, r)
    _part(c, x + d, y, b, r)


def at_the_pass(c, x, y, which, r=0.4):
    """The pair at the pass, with a dashed bond."""
    a, b = KINDS[which][1]
    c.segment((x - 1.35 * r, y), (x + 1.35 * r, y), width=1.6, dash="dashed", layer=UNDER)
    _part(c, x - 1.35 * r, y, a, r)
    _part(c, x + 1.35 * r, y, b, r)


__all__ = [
    "ACT", "A_COL", "BACK", "B_COL", "EPS_HEXANE", "EPS_WATER", "ETA", "FILL", "FORMED", "FORWARD", "FULL", "GREY", "HIDDEN", "KD",
    "MAIN", "MINUS", "NA", "PLUS", "RC", "ROOT", "RT", "STEPS", "T0", "UNDER", "USED", "WATER", "WAY", "WIDE", "R", "ball", "bar",
    "card", "crowd", "dice", "factor", "frame", "game", "ion", "limit", "lines", "math", "near", "np", "os", "page", "partner", "pl", "reach", "round_pair",
    "salt", "salted", "squares", "tens", "tint", "touches", "before", "at_the_pass", "viscosity", "water", "way", "whole",
]  # fmt: skip
