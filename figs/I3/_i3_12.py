"""The numbers and the drawings of I3, Chapter 12 (chains that a metal makes).

    strokes(c, 1.0, 2.0, "uuuduuu")                       # a chain as strokes up and down, with the letters m and r below
    front(c, (3, 3), left="chain", right="C2H4")          # the metal between its two rings, seen from the open side
    zigzag(c, (1, 2), 6)                                  # a chain of carbon atoms as a line

A unit that went in with the wrong face has a ring round its end, an empty place is a dashed field with the word "empty". Run the file to check
the numbers.
"""

import csv
import math
import os

from _i3 import CARBON, EMPTY, HYDROGEN, METAL, SHORE, WRONG, say
from _i3_complex import Mol

from chb.figlib import tint

GAS = 8.314462618
DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "I3", "pentads", "extract")
CHAIN, GOOD, BAD = "#334155", "#1D4ED8", WRONG

# --- the letters of a chain

WINDOWS = ("mmmm", "mmmr", "rmmr", "mmrr", "mmrm+rmrr", "rmrm", "rrrr", "mrrr", "mrrm")


def letters(units):
    return "".join("m" if a == b else "r" for a, b in zip(units, units[1:], strict=False))


def one_way(window):
    return max(window, window[::-1]) if window[::-1] in WINDOWS or window[::-1] == "mmrm" else window


def shares(p, rule):
    """The shares of the nine windows, from all chains of five units. p is the chance of the right face, or that a unit follows the one before."""
    out = dict.fromkeys(WINDOWS, 0.0)
    for k in range(32):
        units = [(k >> j) & 1 for j in range(5)]
        w = letters(units)
        chance = 1.0
        if rule == "site":
            for u in units:
                chance *= p if u else 1 - p
        else:
            chance = 0.5
            for x in w:
                chance *= p if x == "m" else 1 - p
        for name in WINDOWS:
            if w in name.split("+") or w[::-1] in name.split("+"):
                out[name] += chance
    return out


def computed():
    """The rows of data/I3/pentads/extract/computed.csv in percent."""
    with open(os.path.join(DATA, "computed.csv"), encoding="utf-8") as f:
        return {r["chain"]: {w: float(r[w]) for w in WINDOWS} for r in csv.DictReader(f)}


# a fixed list of random numbers between 0 and 1, one for each unit of a growing chain. A unit goes in with the wrong face when its number is
# smaller than the chance of an error. The same list stands in interactive/grow-a-chain-with-errors.
CHANCE = (0.7, 0.8, 0.72, 0.15, 0.34, 0.04, 0.4, 0.46, 0.93, 0.82, 0.16, 0.2, 0.15, 0.6, 0.44, 0.22, 0.9, 0.64, 0.07, 0.77, 0.7, 0.54, 0.66, 0.75)


def grown(rule, error, n=24):
    """The units of a chain as letters u and d, and the numbers of the wrong ones, counted from zero."""
    units, wrong, last = "", [], "u"
    for k in range(n):
        bad = CHANCE[k] < error
        base = "u" if rule == "site" else last
        last = {"u": "d", "d": "u"}[base] if bad else base
        units += last
        if bad:
            wrong.append(k)
    return units, wrong


def right_share(kj, celsius):
    x = math.exp(kj * 1000 / (GAS * (273.15 + celsius)))
    return x / (1 + x)


# --- the spread of lengths: each chain ends by chance

def by_mass(n, mean):
    """The share of the mass for each unit of length, for one kind of place with this mean length."""
    return n / mean ** 2 * math.exp(-n / mean)


def dispersity(means):
    """Mw/Mn of a mixture of kinds with equal masses."""
    return sum(2 * m for m in means) / len(means) * sum(1 / m for m in means) / len(means)


# --- the crystal of Cp2ZrCl2: record 2003328 of the Crystallography Open Database, 298 K, the first of two molecules, in angstrom from Zr. x looks
# to one chlorine atom, y out of the open side, z from one ring to the other. "The file may be used within the scientific community so long as proper
# attribution is given to the journal article from which the data were obtained."

ZIRCONOCENE = (("Zr", (0.0, 0.0, 0.0)), ("Cl", (1.83, 1.62, 0.01)), ("Cl", (-1.83, 1.62, -0.01)),
               ("C", (0.94, -1.58, 1.66)), ("C", (-0.39, -1.93, 1.49)), ("C", (-1.17, -0.89, 2.01)), ("C", (-0.29, 0.07, 2.49)), ("C", (0.98, -0.35, 2.29)),
               ("C", (0.30, 0.09, -2.49)), ("C", (1.20, -0.88, -2.01)), ("C", (0.43, -1.93, -1.50)), ("C", (-0.90, -1.61, -1.66)), ("C", (-0.97, -0.39, -2.30)))


def zirconocene():
    ties = [(0, 1), (0, 2)]
    for a in (3, 8):
        ties += [(a + k, a + (k + 1) % 5) for k in range(5)]
    return Mol(list(ZIRCONOCENE), ties)


def middles():
    """The middles of the two rings."""
    return [tuple(sum(p[i] for _, p in ZIRCONOCENE[a:a + 5]) / 5 for i in range(3)) for a in (3, 8)]


def angle(p, q):
    return math.degrees(math.acos(sum(a * b for a, b in zip(p, q, strict=True)) / math.hypot(*p) / math.hypot(*q)))


# --- the screw of isotactic polypropylene: a model with one bond length, one angle, and bonds that turn by 180 and 60 degrees in turn

BOND, BEND = 1.54, 114.0
OUT, SIDE = 1.54 * math.cos(math.radians(54.75)), 1.54 * math.sin(math.radians(54.75))


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _less(a, b):
    return tuple(p - q for p, q in zip(a, b, strict=True))


def _one(a):
    n = math.hypot(*a)
    return tuple(p / n for p in a)


def _on(a, b, s=1.0):
    return tuple(p + s * q for p, q in zip(a, b, strict=True))


def _dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


def _next(a, b, d, turn):
    """The place of an atom from the three before it."""
    t, w = math.radians(BEND), math.radians(turn)
    along = _one(_less(d, b))
    n = _one(_cross(_less(b, a), along))
    m = _cross(n, along)
    return tuple(d[i] + BOND * (-math.cos(t) * along[i] + math.sin(t) * math.cos(w) * m[i] + math.sin(t) * math.sin(w) * n[i]) for i in range(3))


def screw(units):
    """The atoms of the screw as (kind, place): c for the chain, g for a methyl group. The axis is z. Gives the atoms and the bonds."""
    n = 2 * units + 1
    t = math.radians(BEND)
    line = [(0.0, 0.0, 0.0), (BOND, 0.0, 0.0), (BOND - BOND * math.cos(t), BOND * math.sin(t), 0.0)]
    while len(line) < max(n, 13):
        line.append(_next(*line[-3:], 180 if len(line) % 2 == 0 else 60))
    axis = _one(_less(line[8], line[2]))
    best = None
    for start in (1, 2):                                               # the methyl groups stand on every second atom, on one of two sides: take the roomier
        for s in (1, -1):
            groups = []
            for k in range(start, len(line) - 1, 2):
                out = _one(_on(_one(_less(line[k], line[k - 1])), _one(_less(line[k], line[k + 1]))))
                side = _one(_cross(_less(line[k + 1], line[k]), _less(line[k - 1], line[k])))
                groups.append((k, _on(_on(line[k], out, OUT), side, s * SIDE)))
            near = min([math.dist(p, q) for k, p in groups for j, q in enumerate(line) if abs(j - k) > 2]
                       + [math.dist(p, q) for i, (_, p) in enumerate(groups) for _, q in groups[i + 1:]])
            if best is None or near > best[0]:
                best = (near, groups)
    u = _one(_cross(axis, (0.31, 0.95, 0.0)))
    v = _cross(axis, u)
    turned = lambda p: (_dot(p, u), _dot(p, v), _dot(p, axis))
    whole = [turned(p) for p in line]
    mid = [sum(p[i] for p in whole[:12]) / 12 for i in range(2)] + [0.0]
    put = lambda p: _less(turned(p), mid)
    atoms = [("c", put(p)) for p in line[:n]]
    ties = [(k, k + 1) for k in range(n - 1)]
    for k, p in best[1]:
        if k < n:
            ties.append((k, len(atoms)))
            atoms.append(("g", put(p)))
    low = (min(p[2] for _, p in atoms) + max(p[2] for _, p in atoms)) / 2
    return [(k, (p[0], p[1], p[2] - low)) for k, p in atoms], ties, best[0]


def flat(units):
    """The same chain stretched flat, along z, with 255 pm for each unit."""
    step, rise, n = 1.275, math.sqrt(BOND ** 2 - 1.275 ** 2), 2 * units + 1
    atoms = [("c", (0.0, rise * (k % 2 - 0.5), (k - (n - 1) / 2) * step)) for k in range(n)]
    ties = [(k, k + 1) for k in range(n - 1)]
    for k in range(units):
        x, y, z = atoms[2 * k + 1][1]
        ties.append((2 * k + 1, len(atoms)))
        atoms.append(("g", (x + SIDE, y + OUT, z)))
    return atoms, ties


def shorter(p, q, far):
    """The line from p to q ends before the ball at q."""
    d = math.dist(p, q)
    f = max(0.0, 1 - far / d) if d else 0.0
    return p[0] + f * (q[0] - p[0]), p[1] + f * (q[1] - p[1])


def balls(c, o, atoms, ties, s=0.5, turn=0.0, end=False, big=0.62):
    """The chain as balls and sticks with its axis from left to right, or seen from its end. turn goes round the axis."""
    a = math.radians(turn)
    at = []
    for _, (x, y, z) in atoms:
        p, q = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
        at.append((o[0] + s * p, o[1] + s * q, z) if end else (o[0] + s * z, o[1] + s * p, q))
    far, near = min(p[2] for p in at), max(p[2] for p in at)
    pale = lambda z: 0.0 if near - far < 0.5 else 0.5 * (near - z) / (near - far)
    things = [((at[i][2] + at[j][2]) / 2 - 0.05, "tie", (i, j)) for i, j in ties] + [(p[2], "ball", k) for k, p in enumerate(at)]
    for z, what, k in sorted(things, key=lambda t: t[0]):
        if what == "tie":
            p, q = at[k[0]][:2], at[k[1]][:2]
            if atoms[k[1]][0] == "g":
                q = shorter(p, q, big * s)
            c.segment(p, q, color="white", width=3.4)
            c.segment(p, q, color=tint(CHAIN, pale(z)), width=1.9)
        elif atoms[k][0] == "c":
            c.circle(at[k][:2], 0.3 * s, fill=tint(CHAIN, pale(z)), color="white", width=0.5)
        else:
            c.circle(at[k][:2], big * s, fill=tint(HYDROGEN, 0.25 + pale(z)), color=HYDROGEN, width=0.8)
    return at


# --- a chain as strokes

def strokes(c, x, y, units, step=0.5, high=0.42, wrong=(), names=True, size="small"):
    """The chain seen from its edge: a line, and a stroke up or down for each unit. wrong are units with a ring. Gives the places of the units on the line."""
    xs = [x + k * step for k in range(len(units))]
    c.segment((xs[0] - 0.4 * step, y), (xs[-1] + 0.4 * step, y), color=CHAIN, width=1.7)
    for k, (q, u) in enumerate(zip(xs, units, strict=True)):
        e = (q, y + (high if u == "u" else -high))
        c.segment((q, y), e, color=GOOD if u == "u" else BAD, width=1.9)
        if u == "u":
            c.circle(e, 0.085, fill=GOOD, color=GOOD, width=0.8)
        else:
            c.circle(e, 0.085, fill="white", color=BAD, width=1.3)
        if k in wrong:
            c.circle(e, 0.2, color=BAD, width=1.1)
    if names:
        for a, b, w in zip(xs, xs[1:], letters(units), strict=False):
            say(c, (a + b) / 2, y - high - 0.36, f"${w}$", color=BAD if w == "r" else "ink", size=size)
    return xs


# --- the metal between two rings, seen from the open side

WORD = {"chain": "chain", "CH3": r"$\mathrm{CH_3}$", "Cl": r"$\mathrm{Cl}$", "C2H4": r"$\mathrm{C_2H_4}$", "H": r"$\mathrm{H}$", "C3H7": r"$\mathrm{C_3H_7}$",
        "C3H6": r"$\mathrm{C_3H_6}$", "empty": "empty"}
WIDE = {"chain": 0.52, "CH3": 0.4, "Cl": 0.32, "C2H4": 0.5, "H": 0.27, "C3H7": 0.52, "C3H6": 0.52, "empty": 0.5}
TONE = {"chain": (CARBON, 0.72), "CH3": (HYDROGEN, 0.78), "Cl": ("#15803D", 0.8), "C2H4": (GOOD, 0.82), "H": (HYDROGEN, 0.78), "C3H7": (CARBON, 0.72), "C3H6": (GOOD, 0.82)}


def field(c, x, y, what, high=0.25):
    """A neighbour as a field with its word."""
    w = WIDE[what]
    if what == "empty":
        c.rounded_rect(x - w, y - high, x + w, y + high, 0.2, color=EMPTY, width=1.2, fill="white", dash="dashed")
        say(c, x, y, "empty", color=EMPTY, size="footnotesize")
        return
    hue, light = TONE[what]
    c.rounded_rect(x - w, y - high, x + w, y + high, 0.1, color=hue, width=0.9, fill=tint(hue, light))
    say(c, x, y, WORD[what], size="small")


def oval(c, x, y, a, b, fill="#E2E8F0", hue=SHORE, width=1.2, lean=0.0):
    t = math.radians(lean)
    pts = []
    for k in range(40):
        u, v = a * math.cos(math.pi * k / 20), b * math.sin(math.pi * k / 20)
        pts.append((x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t)))
    c.polygon(pts, fill=fill, color=hue, width=width)


def core(c, o, word="Zr", r=0.33):
    c.circle(o, r, fill="#CBD5E1", color=METAL, width=1.2)
    say(c, *o, rf"$\mathrm{{{word}}}$", size="small")


def front(c, o, left=None, right=None, word="Zr", s=1.0, plus=True, ring="Cp"):
    """The metal between two rings. The neighbours stand left and right in the open plane."""
    x, y = o
    for k in (1, -1):
        c.segment(o, (x, y + k * 0.95 * s), color=SHORE, width=1.3)
        oval(c, x, y + k * 0.98 * s, 0.68 * s, 0.2 * s)
        if ring:
            say(c, x, y + k * 0.98 * s, ring, size="footnotesize")
    for k, what in ((-1, left), (1, right)):
        if what:
            p = (x + k * (0.72 + WIDE[what]) * s, y)
            if what != "empty":
                c.segment(o, p, color=CARBON, width=1.7, dash="dashed" if what in ("C2H4", "C3H6") else "solid")
            field(c, *p, what)
    core(c, o, word)
    if plus:
        c.circle((x + 0.92 * s, y + 0.6 * s), 0.15, fill="white", color="ink", width=0.8)
        c.segment((x + 0.92 * s - 0.08, y + 0.6 * s), (x + 0.92 * s + 0.08, y + 0.6 * s), width=0.9)
        c.segment((x + 0.92 * s, y + 0.6 * s - 0.08), (x + 0.92 * s, y + 0.6 * s + 0.08), width=0.9)


def zigzag(c, p, n, step=0.36, rise=0.13, start=1, colour=CHAIN, width=1.8, turn=0.0, dots=False):
    """A chain of n carbon atoms from p on. Gives their places."""
    t = math.radians(turn)
    pts = []
    for k in range(n):
        u, v = k * step, rise * (start if k % 2 else -start) + rise * start
        pts.append((p[0] + u * math.cos(t) - v * math.sin(t), p[1] + u * math.sin(t) + v * math.cos(t)))
    c.path(pts, color=colour, width=width)
    if dots:
        for q in pts:
            c.circle(q, 0.07, fill=colour, color=colour)
    return pts


def wave(c, p, q, colour=CHAIN, width=1.8, high=0.1, turns=None):
    """The rest of a chain as a wavy line."""
    d = math.dist(p, q)
    n = turns or max(2, round(d / 0.42))
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    pts = []
    for k in range(10 * n + 1):
        a, b = d * k / (10 * n), high * math.sin(2 * math.pi * k / 10)
        pts.append((p[0] + a * u[0] - b * u[1], p[1] + a * u[1] + b * u[0]))
    c.path(pts, color=colour, width=width)


def span_line(c, x, a, b, words="", hue="ink", side="right"):
    """A distance from a to b on an upright line, with its words."""
    for y in (a, b):
        c.segment((x - 0.12, y), (x + 0.12, y), color=hue, width=1.0)
    m = (a + b) / 2
    c.arrow((x, m), (x, b), color=hue, width=0.9)
    c.arrow((x, m), (x, a), color=hue, width=0.9)
    if words:
        say(c, x + (0.2 if side == "right" else -0.2), m, words, pos=side, color=hue, size="footnotesize")


def axes(c, box, xr, yr, xt=(), yt=(), x="", y="", grid=True, xl=None, yl=None):
    """The axes of a graph. Gives the two scales."""
    x0, y0, x1, y1 = box
    fx, fy = (lambda v: x0 + (x1 - x0) * (v - xr[0]) / (xr[1] - xr[0])), (lambda v: y0 + (y1 - y0) * (v - yr[0]) / (yr[1] - yr[0]))
    for k, v in enumerate(yt):
        if grid:
            c.segment((x0, fy(v)), (x1, fy(v)), color="light", width=0.6)
        say(c, x0 - 0.12, fy(v), yl[k] if yl else f"{v:g}", pos="left", size="footnotesize")
    for k, v in enumerate(xt):
        c.segment((fx(v), y0), (fx(v), y0 - 0.08), width=0.8)
        say(c, fx(v), y0 - 0.32, xl[k] if xl else f"{v:g}", size="footnotesize")
    c.segment((x0, y0), (x1, y0), width=1.0)
    c.segment((x0, y0), (x0, y1), width=1.0)
    if x:
        say(c, (x0 + x1) / 2, y0 - 0.75, x, size="footnotesize")
    if y:
        say(c, x0 - 0.1, y1 + 0.3, y, pos="right", size="footnotesize")
    return fx, fy


def bars(c, x, y, rows, unit, h=0.5, hues=None, digits=1, thick=0.3):
    """Bars that lie, with a name before and a number behind. rows are (name, value), y is the upper edge."""
    for k, (name, v) in enumerate(rows):
        at = y - (k + 0.5) * h
        hue = hues.get(name, CHAIN) if hues else CHAIN
        say(c, x - 0.12, at, " $+$ ".join(f"${w}$" for w in name.split("+")), pos="left", size="footnotesize")
        c.rounded_rect(x, at - thick / 2, x + max(v * unit, 0.03), at + thick / 2, 0.01, fill=hue, color=None)
        say(c, x + v * unit + 0.1, at, f"{v:.{digits}f}", pos="right", size="footnotesize")
    c.segment((x, y), (x, y - h * len(rows)), color=SHORE, width=1.0)


def check():
    a, b = shares(0.92, "site"), shares(0.90, "end")
    table = computed()
    for w in WINDOWS:
        assert abs(100 * a[w] - table["A"][w]) < 0.06 and abs(100 * b[w] - table["B"][w]) < 0.06, (w, a[w], b[w])
    assert abs(sum(a.values()) - 1) < 1e-12 and abs(sum(b.values()) - 1) < 1e-12
    for p in (0.6, 0.8, 0.95):
        s = shares(p, "site")
        assert abs(s["mmmr"] / s["mrrm"] - 2) < 1e-9 and abs(s["mmrr"] / s["mrrm"] - 2) < 1e-9
    one, two = middles()
    assert abs(angle(one, two) - 129.5) < 0.4 and abs(angle(ZIRCONOCENE[1][1], ZIRCONOCENE[2][1]) - 97.0) < 0.3
    assert all(abs(math.hypot(*ZIRCONOCENE[k][1]) - 2.446) < 0.006 for k in (1, 2))
    atoms, _, near = screw(7)
    line = [p for k, p in atoms if k == "c"]
    assert abs(line[8][2] - line[2][2]) - 6.50 < 0.005 and near > 2.9, (line[8][2] - line[2][2], near)
    groups = [math.degrees(math.atan2(p[1], p[0])) for k, p in atoms if k == "g"]
    turns = {round((q - p) % 360) for p, q in zip(groups, groups[1:], strict=False)}
    assert turns in ({120}, {240}), turns
    assert round(dispersity((1, 4, 16)), 1) == 6.1 and dispersity((3,)) == 2
    assert round(right_share(11.4, 25), 3) == 0.990 and round(right_share(11.4, 70), 3) == 0.982
    u = {round(100 * v, 1) for v in (shares(0.88, "site")["mmmm"], shares(0.88, "site")["mrrm"])}
    assert u == {52.8, 7.2}
    print("the numbers of I3, Chapter 12: checked; the nearest groups of the screw stand", round(100 * near), "pm apart")


if __name__ == "__main__":
    check()
