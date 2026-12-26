"""Shared by the figures of B3 Chapter 2: the worth of the ten steps, the curve of melting of a short helix, the open places of a long one, the flat bases
and the plates of the helix. The canvas is in centimetres (_b3.page).

    melts(H, S, n, salt)                   the melting temperature in degrees C for 1 umol/L of two different strands
    opened(T, H, tm)                       the share of open helices, two states
    closed_pairs(letters, T)               for each pair of a long helix the share of the time in which it is closed
    base(c, "G", frame((x, y), 0.4))       a base with its atoms, in the common frame of a pair
    plates(c, at, 4)                       four pairs as plates, with the two lines of phosphates

The places of the atoms are those of figs/B1/_b1_12.py: mean flat bases, in angstroms. y runs along the pair, and x runs to the wide groove.
"""

import math
import re

import numpy as np
from _b3 import DNA, EDGE, PHOSPHORUS, STRUT, tint
from _b3_numbers import SALT, _pair_step
from _b3_strand import BONE, FILL, FOOT, LONG, SHORT, SIGN, TOOTH, long, phosphate
from chb.figlib import elements
from chb.figlib.molecules import _write

# The table of Volume B1, in kJ/mol at 37 degrees C and 1 mol/L of salt, and the price of an end
WORTH = {"AA": -4.26, "AT": -3.67, "TA": -2.50, "CA": -6.12, "GT": -6.09, "CT": -5.40, "GA": -5.51, "CG": -9.07, "GC": -9.36, "GG": -7.66}
ENDS = {"A": 4.31, "T": 4.31, "G": 4.05, "C": 4.05}
TWENTY = (-646.0, -1741.4, 19)                      # AGCCTTTGTGAACCAACACC: kJ/mol, J/(mol K), number of steps; 1 mol/L of salt
NINETEEN = (-608.8, -1632.6, 18)                    # AGGGAGCAGATGCTGGTAC
RJ = 8.314462618                                    # J/(mol K)
SOFT, PALE, BRINE, FRESH = "#6D8FD8", "#A3B8E6", "#0F6868", "#C2410C"
ION, WET = "#C2410C", "#0E7490"


def turned(two):
    return "".join({"A": "T", "T": "A", "G": "C", "C": "G"}[a] for a in reversed(two))


def worth(two):
    return WORTH.get(two, WORTH.get(turned(two)))


def whole(letters):
    """The sum over the steps with its two ends, in kJ/mol."""
    return sum(worth(letters[i:i + 2]) for i in range(len(letters) - 1)) + ENDS[letters[0]] + ENDS[letters[-1]]


def melts(h, s, n, salt, strands=1e-6):
    return 1000 * h / (s + 4.184 * SALT * n * math.log(salt) + RJ * math.log(strands / 4)) - 273.15


def opened(celsius, h, tm):
    """The share of open helices: x closed gives x/(1 - x)^2 = 2 K/K(Tm)."""
    k = 2 * math.exp(-1000 * h / RJ * (1 / (celsius + 273.15) - 1 / (tm + 273.15)))
    return 1 - (2 * k + 1 - math.sqrt(4 * k + 1)) / (2 * k)


def closed_pairs(letters, celsius, salt=0.05, price=4.5e-5, power=1.7):
    """Each pair is closed or open. A closed step gives its worth, and a loop of k open pairs costs price * (2k + 1)^-power."""
    n, kelvin = len(letters), celsius + 273.15
    gain = [math.exp(-(h - kelvin * (s + SALT * math.log(salt)) / 1000) / 1.987e-3 / kelvin) for h, s in (_pair_step(letters[i:i + 2]) for i in range(n - 1))]
    loop = np.array([0.0] + [price * (2 * k + 1) ** -power for k in range(1, n + 1)])

    def run(g):
        z, log, one, size = np.zeros(n), np.zeros(n), 1.0, 0.0
        for i in range(n):
            v = one + (z[i - 1] * g[i - 1] if i else 0)
            if i > 1:
                v += float(np.dot(z[:i - 1], loop[i - 1:0:-1]))
            z[i] = v
            if v > 1e100:
                z[:i + 1] *= 1e-100
                one *= 1e-100
                size += 100 * math.log(10)
            log[i] = math.log(max(z[i], 1e-300)) + size
        return log
    a, b = run(gain), run(gain[::-1])[::-1]
    top = a.max()
    every = np.logaddexp(top + math.log(np.exp(a - top).sum()), 0)
    return np.exp(a + b - every)


def rows(closed):
    """The open pieces as (first, last), counted from 1."""
    out, start = [], None
    for k, p in enumerate([*closed, 1.0]):
        if p < 0.5 and start is None:
            start = k + 1
        if p >= 0.5 and start is not None:
            out.append((start, k))
            start = None
    return out


# ---------------------------------------------------------------------------------------------------------------- the bases
CM = 2.54 / 72.27
WIDE = {"C": 6.5, "H": 6.75, "O": 7.0, "N": 6.75}
ATOMS = {
    "A": {"C1'": (-2.48, 5.35), "N9": (-1.29, 4.50), "C8": (0.02, 4.90), "N7": (0.88, 3.90), "C5": (0.07, 2.77), "C6": (0.37, 1.40), "N6": (1.61, 0.91),
          "N1": (-0.67, 0.53), "C2": (-1.91, 1.02), "N3": (-2.32, 2.29), "C4": (-1.27, 3.12)},
    "G": {"C1'": (-2.48, 5.40), "N9": (-1.29, 4.55), "C8": (0.02, 4.96), "N7": (0.87, 3.97), "C5": (0.07, 2.83), "C6": (0.42, 1.46), "O6": (1.55, 0.96),
          "N1": (-0.70, 0.64), "C2": (-2.00, 1.09), "N2": (-2.95, 0.14), "N3": (-2.34, 2.36), "C4": (-1.27, 3.18)},
    "C": {"C1'": (-2.48, 5.40), "N1": (-1.29, 4.54), "C2": (-1.47, 3.16), "O2": (-2.63, 2.71), "N3": (-0.39, 2.34), "C4": (0.84, 2.87), "N4": (1.88, 2.03),
          "C5": (1.06, 4.28), "C6": (-0.02, 5.07)},
    "T": {"C1'": (-2.48, 5.35), "N1": (-1.28, 4.50), "C2": (-1.46, 3.14), "O2": (-2.56, 2.61), "N3": (-0.30, 2.41), "C4": (0.99, 2.90), "O4": (1.94, 2.12),
          "C5": (1.11, 4.34), "C7": (2.47, 4.96), "C6": (-0.02, 5.06)},
}
BONDS = {
    "A": "C1'-N9 N9-C8 C8=N7 N7-C5 C5=C4 C4-N9 C5-C6 C6=N1 N1-C2 C2=N3 N3-C4 C6-N6",
    "G": "C1'-N9 N9-C8 C8=N7 N7-C5 C5=C4 C4-N9 C5-C6 C6=O6 C6-N1 N1-C2 C2=N3 N3-C4 C2-N2",
    "C": "C1'-N1 N1-C2 C2=O2 C2-N3 N3=C4 C4-N4 C4-C5 C5=C6 C6-N1",
    "T": "C1'-N1 N1-C2 C2=O2 C2-N3 N3-C4 C4=O4 C4-C5 C5=C6 C6-N1 C5-C7",
}
RARE = {"G": BONDS["G"].replace("C6=O6", "C6-O6").replace("C6-N1", "C6=N1")}        # the form of G with its H at the oxygen
TWO_RINGS = (("C4", "C5", "N7", "C8", "N9"), ("N1", "C2", "N3", "C4", "C5", "C6"))
ONE_RING = (("N1", "C2", "N3", "C4", "C5", "C6"),)
RINGS = {"A": TWO_RINGS, "G": TWO_RINGS, "C": ONE_RING, "T": ONE_RING}
GIVES = {"A": ("N6",), "T": ("N3",), "G": ("N1", "N2"), "C": ("N4",)}


def frame(o, size, right=False, shift=(0.0, 0.0), turn=0.0):
    """The place on the page of a point of the frame of a pair, for the left or for the right strand. shift moves the base (across, along) in angstroms."""
    s, t = (1 if right else -1), math.radians(turn)

    def at(p):
        x, y = p[0] * math.cos(t) - p[1] * math.sin(t) + shift[0], p[0] * math.sin(t) + p[1] * math.cos(t) + shift[1]
        return np.array([o[0] + s * size * y, o[1] + size * x])
    return at


def group(c, p, letters, side="right", colour=None):
    """A group of letters with the atom of its bond at p. side is where the rest goes."""
    p = np.asarray(p, float)
    row = [(a, (sum(WIDE.get(ch, 5.0) for ch in a) + (4.7 * len(n) if n else 0)) * CM, rf"\mathrm{{{a}}}" + (f"_{{{n}}}" if n else ""))
           for a, n in re.findall(r"([A-Z][a-z]?)(\d*)", letters)]
    if side == "left":
        row = [*row[1:], row[0]]
    own = WIDE.get(row[0 if side == "right" else -1][0], 6.5) * CM
    x = p[0] - own / 2 if side == "right" else p[0] + own / 2 - sum(r[1] for r in row)
    for a, w, tex in row:
        _write(c, (x + w / 2, p[1]), tex, w, colour or (elements.word_colour(a) if a in ("O", "N") else "ink"))
        x += w


def bond(c, p, q, a=0.0, b=0.0, colour="ink", width=1.0, dash="solid"):
    """A line from p to q that keeps a and b free at its ends, for letters."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    c.segment(p + a * u, q - b * u, color=colour, width=width, dash=dash)


def dots(c, p, q, colour=WET, a=0.17, b=0.17):
    """A hydrogen bond."""
    bond(c, p, q, a, b, colour, 1.6, "dotted")


def protons(letter, n, at, bonds=None):
    """The places of the H atoms of a nitrogen atom of the edge, the one for the partner first."""
    size = np.linalg.norm(at["C5"] - at["C6"]) / 1.4
    near = [m for b in (bonds or BONDS[letter]).split() for m in [re.split("[-=]", b)] if n in m]
    near = [at[m[0] if m[1] == n else m[1]] for m in near]
    away = at[n] - np.mean(near, axis=0)
    away = away / np.linalg.norm(away)
    if len(near) > 1:
        return [at[n] + 1.02 * size * away]
    out = []
    for deg in (60, -60):
        t = math.radians(deg)
        out.append(at[n] + 1.02 * size * np.array([away[0] * math.cos(t) - away[1] * math.sin(t), away[0] * math.sin(t) + away[1] * math.cos(t)]))
    far = np.mean(list(at.values()), axis=0) - at["C1'"]
    return sorted(out, key=lambda h: -float((h - at[n]) @ far))


def base(c, letter, place, fill=None, room=0.165, width=1.0, bonds=None, gives=None, hot=()):
    """A base with its atoms and with the H atoms of its edge. bonds and gives replace the usual ones, and hot names the nitrogen or oxygen atoms whose H
    is shown in red. Gives the places by name; the H atoms are H + the name of their atom."""
    at = {n: place(p) for n, p in ATOMS[letter].items()}
    bonds, gives = bonds or BONDS[letter], GIVES[letter] if gives is None else gives
    if fill:
        for r in RINGS[letter]:
            c.polygon([at[n] for n in r], color=None, fill=fill)
    centres = [np.mean([at[n] for n in r], axis=0) for r in RINGS[letter]]
    lettered = {n for n in at if n[0] in "NO" or n == "C7"}
    for b in bonds.split():
        a, two, z = re.match(r"(.+?)([-=])(.+)", b).groups()
        ra, rb = (room if a in lettered else 0), (room if z in lettered else 0)
        p, q = at[a], at[z]
        n = np.array([p[1] - q[1], q[0] - p[0]]) / np.linalg.norm(q - p)
        if two == "=" and z[0] == "O":
            for s in (1, -1):
                bond(c, p + 0.045 * s * n, q + 0.045 * s * n, 0, rb, width=width)
            continue
        bond(c, p, q, ra, rb, width=width)
        if two == "=":
            mid = next(m for r, m in zip(RINGS[letter], centres, strict=True) if a in r and z in r)
            s, u = (1 if (mid - p) @ n > 0 else -1), (q - p) / np.linalg.norm(q - p)
            bond(c, p + 0.1 * s * n + 0.07 * u, q + 0.1 * s * n - 0.07 * u, ra * 0.6, rb * 0.6, width=width)
    for n in lettered:
        words_ = "CH3" if n == "C7" else n[0]
        group(c, at[n], words_, "right" if at[n][0] >= np.mean(centres, axis=0)[0] else "left")
    out = dict(at)
    for n in gives:
        ink = "#BE123C" if n in hot else None
        for k, h in enumerate(protons(letter, n, at, bonds)):
            bond(c, at[n], h, room, room, ink or "ink", width)
            group(c, h, "H", colour=ink)
            out[("H" if k == 0 else "K") + n] = h
    return out


# ---------------------------------------------------------------------------------------------------------------- the plates
RISE_A, TWIST = 3.32, 34.3                           # angstroms and degrees from pair to pair


def outline(wide=0.55):
    """The outline of a pair as a plate: the hull of its atoms, a little wider, as points (x, y) in angstroms."""
    pts = [(x, s * y) for letter, s in (("A", 1), ("T", -1), ("G", 1), ("C", -1)) for n, (x, y) in ATOMS[letter].items() if n not in ("C1'", "C7", "N2", "O2")]
    pts = sorted({(round(x + wide * math.cos(t), 3), round(y + wide * math.sin(t), 3)) for x, y in pts for t in np.linspace(0, 2 * math.pi, 9)[:-1]})
    def half(ps):
        h = []
        for p in ps:
            while len(h) > 1 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0:
                h.pop()
            h.append(p)
        return h[:-1]
    return half(pts) + half(pts[::-1])


def about(p, k, z=0.0):
    """A point of pair k of the helix, in angstroms; the axis is z and the helix is right-handed."""
    t = math.radians(TWIST * k)
    return np.array([p[0] * math.cos(t) - p[1] * math.sin(t), p[0] * math.sin(t) + p[1] * math.cos(t), RISE_A * k + z])


def phosphorus(k, strand):
    """The phosphate of pair k: 9 angstroms from the axis, 28 degrees further round than the sugar and 1.9 higher on the strand that runs down."""
    a = math.radians(180 - strand * 95)
    return about((9.0 * math.cos(a), 9.0 * math.sin(a)), k, 1.9 * strand)


def plates(c, at, n=4, inks=(DNA, SOFT), thick=2.9, chain=True):
    """n pairs as plates. at gives for a point in space (across, up, towards the reader). The plates are painted from the far end of the axis."""
    ring = outline()
    order = range(n) if at((0, 0, 1))[2] >= at((0, 0, 0))[2] else range(n - 1, -1, -1)
    pieces = []
    for s in (1, -1) if chain else ():
        ways = [phosphorus(k, s) for k in range(n)]
        sugars = [about((-1.6, s * 4.9), k) for k in range(n)]
        pieces += [(a, b, tint(DNA, 0.35 if s > 0 else 0.6), 2.6) for a, b in zip(ways, ways[1:], strict=False)]
        pieces += [(a, b, "#94A3B8", 1.8) for a, b in zip(ways, sugars, strict=True)]
    balls = [phosphorus(k, s) for s in (1, -1) for k in range(n)] if chain else []

    def thread(front):
        for a, b, ink, w in pieces:
            p, q = at(a), at(b)
            if ((p[2] + q[2]) / 2 > 0) == front:
                c.segment(p[:2], q[:2], color="white", width=w + 1.6)
                c.segment(p[:2], q[:2], color=ink, width=w)
        for b in balls:
            p = at(b)
            if (p[2] > 0) == front:
                c.circle(p[:2], 0.17, fill=PHOSPHORUS, color="#7C2D12", width=0.7)
    thread(False)
    for k in order:
        low, high = ([at(about(p, k, z)) for p in ring] for z in (-thick / 2, thick / 2))
        ink = inks[k % 2]
        sides = []
        for j in range(len(ring)):
            i = (j + 1) % len(ring)
            quad = [low[j], low[i], high[i], high[j]]
            sides.append((sum(q[2] for q in quad), quad))
        for _, quad in sorted(sides, key=lambda e: e[0]):
            c.polygon([q[:2] for q in quad], fill=tint(ink, 0.25), color=tint(ink, 0.25), width=0.4)
        face = high if order.step > 0 else low
        c.polygon([q[:2] for q in face], fill=tint(ink, 0.62), color=ink, width=1.1)
        mid = [at(about((-2.0 if m == 0 else 1.7, 0), k, thick / 2 if order.step > 0 else -thick / 2)) for m in (0, 1)]
        c.segment(mid[0][:2], mid[1][:2], color=ink, width=0.9)
    thread(True)


def seen(o, scale, turn=0.0, tilt=0.0, mid=0.0):
    """A view of the helix with its axis upright. tilt=90 looks down the axis. Right, up and towards the reader are a right-handed frame, so the helix stays right-handed."""
    a, b = math.radians(turn), math.radians(tilt)

    def at(p):
        x, y, z = p[0], p[1], p[2] - mid
        u, w = x * math.cos(a) - y * math.sin(a), -x * math.sin(a) - y * math.cos(a)
        return o[0] + scale * u, o[1] + scale * (z * math.cos(b) - w * math.sin(b)), w * math.cos(b) + z * math.sin(b)
    return at


# ---------------------------------------------------------------------------------------------------------------- small things
def degrees(t):
    return f"{t:g} °C"


def leader(c, p, q, colour=EDGE):
    c.segment(p, q, color=colour, width=0.8)


def tile(c, x, y, letter, up=True, k=2.0, width=0.5):
    """A letter of _b3_strand, k times as large, with its foot at (x, y)."""
    d, n = (1 if up else -1), (3 if letter in "GC" else 2)
    high = y + d * k * (LONG if long(letter) else SHORT)
    x0, u = x - k * width / 2, k * width / (2 * n + 1)
    tip = high + d * k * TOOTH if long(letter) else high - d * k * TOOTH
    top = [(x0, high)]
    for j in range(n):
        a, b = x0 + (2 * j + 1) * u, x0 + (2 * j + 2) * u
        top += [(a, high), (a, tip), (b, tip), (b, high)]
    c.polygon([(x0, y), *top, (x0 + k * width, high), (x0 + k * width, y)], fill=FILL[letter], color=BONE, width=0.9)
    c.text((x, (y + high) / 2 - d * (0 if long(letter) else 0.5 * k * TOOTH)), STRUT + letter, color=SIGN[letter], gap=0)


def fitted(c, x, y, a, b, k=2.0):
    """Two letters with their edges towards each other; y is the foot of the lower one."""
    tile(c, x, y, a, True, k)
    tile(c, x, y + k * (LONG + SHORT), b, False, k)


def minus_line(c, x0, x1, y, pitch=0.3):
    """A line of phosphates."""
    c.segment((x0, y), (x1, y), color=BONE, width=1.3)
    n = round((x1 - x0) / pitch)
    for k in range(n):
        phosphate(c, x0 + (k + 0.5) * (x1 - x0) / n, y)


def ion(c, x, y, sign, r=0.12):
    """A small ion with its sign: +, - or 2+."""
    ink = EDGE if sign == "-" else ION
    c.circle((x, y), r, fill=tint(ink, 0.75), color=ink, width=0.7)
    if sign == "2+":
        c.text((x, y), r"$2{+}$", size="scriptsize", gap=0)
        return
    c.segment((x - 0.5 * r, y), (x + 0.5 * r, y), color=ink, width=0.9)
    if sign == "+":
        c.segment((x, y - 0.5 * r), (x, y + 0.5 * r), color=ink, width=0.9)


def walk(n, stiff, step, seed, start=0.0):
    """A thread in the plane that forgets its direction after `stiff`: n steps of the length `step`, each turned a little by chance. In the plane the mean
    square of the turn is 2 * step / stiff, so that the mean cosine falls as exp(-s/stiff)."""
    turn = np.random.default_rng(seed).normal(0, math.sqrt(2 * step / stiff), n)
    a = start + np.cumsum(turn)
    return np.concatenate([[[0, 0]], np.cumsum(np.stack([np.cos(a), np.sin(a)], axis=1) * step, axis=0)])


__all__ = ["ATOMS", "BONDS", "BRINE", "ENDS", "FRESH", "ION", "NINETEEN", "PALE", "RARE", "RISE_A", "SOFT", "TWENTY", "TWIST", "WET", "WORTH", "about", "base", "bond",
           "closed_pairs", "degrees", "dots", "fitted", "frame", "group", "ion", "leader", "melts", "minus_line", "opened", "outline", "phosphorus", "plates", "protons", "rows", "seen", "tile", "turned", "walk", "whole", "worth"]
