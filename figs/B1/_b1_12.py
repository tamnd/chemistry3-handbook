"""Shared by the figures of Chapter 12 of B1: the five bases as flat rings, the ring of the sugar, a chain with its links, the places of 1BNA, the light that a
screw sends to a film, and the sum over neighbours.

The bases lie in the common frame of a pair: the first strand is on the left, and the wide groove is above. All drawings of a pair take the same places, so
the bonds to the two sugars cannot move. DNA is dark blue and RNA is purple. The canvas is in centimetres (_b1.page)."""

import csv
import math
import re
from pathlib import Path

import numpy as np
from _b1 import DNA, RNA, STRUT, tint
from chb.figlib import elements
from chb.figlib.molecules import _write
from chb.figlib.tikz import FILL

GREY, GOOD, BAD, WET = "#6B7280", "#0F6868", "#BE123C", "#0E7490"
SECOND, HOT = "#6D8FD8", "#C2410C"                         # the second strand, and what the reader has to look at
CM = 2.54 / 72.27
WIDE = {"C": 6.5, "H": 6.75, "O": 7.0, "N": 6.75, "P": 6.6}
DATA = Path(__file__).resolve().parents[2] / "data" / "B1"

# The places of the atoms in the frame of a pair, in Å: mean flat bases, rounded. y runs along the pair, and x runs to the wide groove.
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
ATOMS["U"] = {k: v for k, v in ATOMS["T"].items() if k != "C7"}
BONDS = {
    "A": "C1'-N9 N9-C8 C8=N7 N7-C5 C5=C4 C4-N9 C5-C6 C6=N1 N1-C2 C2=N3 N3-C4 C6-N6",
    "G": "C1'-N9 N9-C8 C8=N7 N7-C5 C5=C4 C4-N9 C5-C6 C6=O6 C6-N1 N1-C2 C2=N3 N3-C4 C2-N2",
    "C": "C1'-N1 N1-C2 C2=O2 C2-N3 N3=C4 C4-N4 C4-C5 C5=C6 C6-N1",
    "U": "C1'-N1 N1-C2 C2=O2 C2-N3 N3-C4 C4=O4 C4-C5 C5=C6 C6-N1",
}
BONDS["T"] = BONDS["U"] + " C5-C7"
RINGS = {"A": (("C4", "C5", "N7", "C8", "N9"), ("N1", "C2", "N3", "C4", "C5", "C6"))}
RINGS["G"] = RINGS["A"]
RINGS["C"] = RINGS["T"] = RINGS["U"] = (("N1", "C2", "N3", "C4", "C5", "C6"),)
EDGE = {"A": (("N6", "give"), ("N1", "take")), "T": (("O4", "take"), ("N3", "give")), "U": (("O4", "take"), ("N3", "give")),
        "G": (("O6", "take"), ("N1", "give"), ("N2", "give")), "C": (("N4", "give"), ("N3", "take"), ("O2", "take"))}
LETTERS = {"N6": "NH2", "N4": "NH2", "N2": "NH2", "C7": "CH3", "O2": "O", "O4": "O", "O6": "O", "N9": "N", "N7": "N"}
LARGE = "AG"
PARTNER = {"A": "T", "T": "A", "G": "C", "C": "G", "U": "A"}


# ---------------------------------------------------------------------------------------------------------------- words, letters, lines
def say(c, x, y, words, colour="ink", pos="center"):
    c.text((x, y), STRUT + words, color=colour, pos=pos, gap=0)


def heading(c, x, y, words, colour="ink", pos="center"):
    c.text((x, y), STRUT + r"\textbf{" + words + "}", color=colour, pos=pos, gap=0)


def arrow(c, p, q, colour="ink", width=0.9, dash="solid"):
    c.path([p, q], color=colour, width=width, arrow="->", dash=dash)


def panel(c, x0, y0, x1, y1, colour="light", fill="white", width=0.8):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=colour, width=width, fill=fill, layer=FILL)


def polar(deg, r=1.0):
    return r * np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


def group(c, p, letters, side="right", colour=None, charge=""):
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
    if charge:
        c.label((x + 0.06, p[1] + 0.13), charge, pos="center", box=(0.18, 0.18), color=colour or "ink")


def stop(p, q, room=0.17):
    p, q = np.asarray(p, float), np.asarray(q, float)
    return q - room * (q - p) / np.linalg.norm(q - p)


def line(c, p, q, a=0.0, b=0.0, colour="ink", width=1.0, dash="solid"):
    """A bond from p to q that keeps a and b free at its ends, for letters."""
    c.segment(stop(q, p, a) if a else p, stop(p, q, b) if b else q, color=colour, width=width, dash=dash)


# ---------------------------------------------------------------------------------------------------------------- the bases
def frame(o, size, right=False):
    """The place on the page of a point of the frame of a pair, for the left or for the right strand."""
    s = 1 if right else -1
    return lambda p: np.array([o[0] + s * size * p[1], o[1] + size * p[0]])


def hung(letter, at, angle, size, flip=False):
    """The place on the page for a base that hangs with its carbon 1' at `at`. angle is the direction of the bond to the base. flip shows the other face."""
    a = ATOMS[letter]
    first = np.array(a["C1'"])
    m = np.diag([1.0, -1.0 if flip else 1.0])
    v = m @ (np.array(a["N9" if letter in LARGE else "N1"]) - first)
    t = math.radians(angle) - math.atan2(v[1], v[0])
    turn = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    return lambda p: np.asarray(at, float) + size * turn @ m @ (np.asarray(p, float) - first)


def middle(letter, place):
    names = sorted({n for r in RINGS[letter] for n in r})
    return np.mean([place(ATOMS[letter][n]) for n in names], axis=0)


def base(c, letter, place, ink="ink", fill=None, hydrogens=False, room=0.165, width=1.0, sugar=True, colours=None, skip=()):
    """A base with its atoms. place gives the page for a point of the frame. hydrogens=True draws the H atoms of the edge apart. Gives the places by name."""
    at = {n: place(p) for n, p in ATOMS[letter].items()}
    if fill:
        for r in RINGS[letter]:
            c.polygon([at[n] for n in r], color=None, fill=fill, layer=FILL)
    centres = [np.mean([at[n] for n in r], axis=0) for r in RINGS[letter]]
    lettered = {n for n in at if n[0] in "NO" or n == "C7"}
    for bond in BONDS[letter].split():
        a, two, b = re.match(r"(.+?)([-=])(.+)", bond).groups()
        if (a == "C1'" and not sugar) or b in skip:
            continue
        ra, rb = (room if a in lettered else 0), (room if b in lettered else 0)
        p, q = at[a], at[b]
        n = np.array([p[1] - q[1], q[0] - p[0]]) / np.linalg.norm(q - p)
        if two == "=" and b[0] == "O":
            for s in (1, -1):
                line(c, p + 0.045 * s * n, q + 0.045 * s * n, 0, rb, ink, width)
            continue
        line(c, p, q, ra, rb, ink, width)
        if two == "=":
            mid = next(m for r, m in zip(RINGS[letter], centres, strict=True) if a in r and b in r)
            s = 1 if (mid - p) @ n > 0 else -1
            u = (q - p) / np.linalg.norm(q - p)
            line(c, p + 0.1 * s * n + 0.07 * u, q + 0.1 * s * n - 0.07 * u, ra * 0.6, rb * 0.6, ink, width)
    for n, spot in at.items():
        if n in lettered and n not in skip:
            words = LETTERS.get(n, "N")
            inner = n[0] == "N" and len(words) == 1
            gives = (n, "give") in EDGE[letter]
            if hydrogens and gives:
                words = "N"
            elif inner and gives:
                words = "NH"
            side = "right" if spot[0] >= np.mean(centres, axis=0)[0] else "left"
            group(c, spot, words, side, (colours or {}).get(n))
    if hydrogens:
        for n, what in EDGE[letter]:
            if what == "give":
                for h in protons(letter, n, at):
                    line(c, at[n], h, room, room, ink, width)
                    group(c, h, "H")
    return at


def protons(letter, n, at):
    """The places of the H atoms of a nitrogen atom at the edge, the one for the partner first."""
    size = np.linalg.norm(at["C5"] - at["C6"]) / 1.4
    near = [m for b in BONDS[letter].split() for m in [re.split("[-=]", b)] if n in m]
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


def dots(c, p, q, colour=WET, a=0.17, b=0.17):
    """A hydrogen bond."""
    c.segment(stop(q, p, a), stop(p, q, b), color=colour, width=1.5, dash="dotted")


def plate(c, letter, place, colour=DNA, pale=0.78, marks=True, size=0.13, name=True, far=0.55):
    """A base as a flat plate with its letter and with the marks of its edge: full gives a hydrogen atom, open takes one."""
    at = {n: place(p) for n, p in ATOMS[letter].items()}
    ring = [n for r in RINGS[letter] for n in r]
    if letter in LARGE:
        ring = ["C4", "N9", "C8", "N7", "C5", "C6", "N1", "C2", "N3"]
    c.polygon([at[n] for n in ring], color=colour, width=1.2, fill=tint(colour, pale))
    first = at["N9" if letter in LARGE else "N1"]
    c.segment(at["C1'"], first, color=colour, width=1.6)
    if name:
        heading(c, *middle(letter, place), letter, colour)
    towards = place((0, 0)) - place((0, 1))
    out = {}
    for n, what in EDGE[letter] if marks else ():
        root = next(m for b in BONDS[letter].split() for m in [re.split("[-=]", b)[0]] if re.split("[-=]", b)[1] == n) if n not in ring else None
        if root:
            c.segment(at[root], at[n], color=colour, width=1.2)
        out[n] = at[n] + (0 if root else far) * towards * (0.6 if not root else 1)
        if not root:
            c.segment(at[n], out[n], color=colour, width=1.2)
        mark(c, out[n], what, colour, size)
    return at, out


def mark(c, p, what, colour=DNA, r=0.13):
    c.circle(p, r, color=colour, width=1.3, fill=colour if what == "give" else "white")


# ---------------------------------------------------------------------------------------------------------------- the sugar and the chain
FIVE = {"O4": (0.0, 0.62), "C1": (0.95, 0.12), "C2": (0.55, -0.55), "C3": (-0.55, -0.55), "C4": (-0.95, 0.12)}


def sugar(c, x, y, size=1.0, two="H", three="OH", colour=DNA, fill=True, numbers=False, wide=0.075, arm=0.62, hot=True):
    """The ring of the sugar as seen from the side with its front edge below: carbon 1' at the right, carbon 5' at the upper left. Gives the places."""
    at = {n: np.array([x, y]) + size * np.array(p) for n, p in FIVE.items()}
    at["C5"] = at["C4"] + (0, size * 0.8)
    if fill:
        c.polygon([at[n] for n in FIVE], color=None, fill=tint(colour, 0.84), layer=FILL)
    line(c, at["C4"], at["O4"], 0, 0.17)
    line(c, at["C1"], at["O4"], 0, 0.17)
    n = np.array([0, wide / 2])
    c.polygon([at["C3"] - n, at["C2"] - n, at["C2"] + n, at["C3"] + n], color=None, fill="ink")
    c.polygon([at["C4"], at["C3"] - n, at["C3"] + n], color=None, fill="ink")
    c.polygon([at["C1"], at["C2"] - n, at["C2"] + n], color=None, fill="ink")
    group(c, at["O4"], "O")
    c.segment(at["C4"], at["C5"], color="ink", width=1.0)
    for name, what in (("C2", two), ("C3", three)):
        if what:
            low = at[name] - (0, size * arm)
            line(c, at[name], low, 0, 0.17 if what != "-" else 0)
            at["low" + name] = low
            if what != "-":
                group(c, low, what, "right" if name == "C2" or what != "OH" else "left", (HOT if hot and name == "C2" and what == "OH" else None))
    if numbers:
        for name, d in (("C1", (0.26, -0.1)), ("C2", (0.24, -0.16)), ("C3", (-0.24, -0.16)), ("C4", (-0.27, -0.1)), ("C5", (-0.05, 0.26))):
            c.text(at[name] + d, name[1] + r"$'$", color="mutedtext", gap=0)
    return at


def tile(c, p, letter, colour=DNA, high=0.62, wide=None):
    """A base as a strip with its letter: long for A and G, short for the others. p is the middle of the left side."""
    w = wide or (1.35 if letter in LARGE else 0.9)
    c.rounded_rect(p[0], p[1] - high / 2, p[0] + w, p[1] + high / 2, 0.08, color=colour, width=1.1, fill=tint(colour, 0.8 if letter in LARGE else 0.9))
    heading(c, p[0] + w / 2, p[1], letter, colour)
    return p[0] + w


def pentagon(p, r):
    """The ring in a chain that runs down the page: C1' at the right, C4' at the upper left, C3' at the lower left."""
    return {n: np.asarray(p, float) + polar(a, r) for n, a in (("C1", 0), ("O4", 72), ("C4", 144), ("C3", 216), ("C2", 288))}


# ---------------------------------------------------------------------------------------------------------------- 1BNA
def places():
    """The places of 1BNA in the frame of its axis, by (strand, number, atom), in Å."""
    with (DATA / "dodecamer" / "extract" / "places.csv").open(encoding="utf-8") as f:
        return {(r["strand"], int(r["number"]), r["atom"]): np.array([float(r["x_A"]), float(r["y_A"]), float(r["z_A"])]) for r in csv.DictReader(f)}


def smooth(points, n=10):
    """A smooth line through the points."""
    p = [2 * np.asarray(points[0]) - points[1], *points, 2 * np.asarray(points[-1]) - points[-2]]
    out = []
    for a, b, q, d in zip(p, p[1:], p[2:], p[3:]):
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * b + (q - a) * t + (2 * a - 5 * b + 4 * q - d) * t ** 2 + (3 * b - a - 3 * q + d) * t ** 3))
    return np.array([*out, points[-1]])


def look(o, scale, turn=0.0, mid=18.4):
    """From the side, with the axis upright. The reader stands at the direction `turn` (in degrees). Gives the place on the page and the height to the reader."""
    s, k = math.sin(math.radians(turn)), math.cos(math.radians(turn))
    return lambda p: (o[0] + scale * (-s * p[0] + k * p[1]), o[1] + scale * (p[2] - mid), k * p[0] + s * p[1])


def paint(c, pieces):
    """Pieces (depth, colour, width, points), the far ones first, each with a white border."""
    for _, colour, width, pts in sorted(pieces, key=lambda e: e[0]):
        c.path(pts, color="white", width=width + 1.8)
        c.path(pts, color=colour, width=width)


def helix(c, at, wide=4.5, rung=2.6, colours=(DNA, SECOND)):
    """1BNA: two bands through the phosphorus atoms, and a bar for each pair from sugar to sugar, in two colours for its two bases."""
    p, pieces = places(), []
    for strand, first, ink in (("A", 2, colours[0]), ("B", 14, colours[1])):
        path = [at(q) for q in smooth([p[strand, k, "P"] for k in range(first, first + 11)])]
        for a, b, d in zip(path[::2], path[1::2], path[2::2]):
            pieces.append((b[2], ink, wide, [a[:2], b[:2], d[:2]]))
    for k in range(1, 13):
        a, b = p["A", k, "C1'"], p["B", 25 - k, "C1'"]
        near = [next(p[s, n, x] for x in ("N1", "N3") if (s, n, x) in p) for s, n in (("A", k), ("B", 25 - k))]
        m = (near[0] + near[1]) / 2
        for u, v, ink in ((a, m, colours[0]), (b, m, colours[1])):
            for t in np.linspace(0, 1, 4)[:-1]:
                x, y = at(u + t * (v - u)), at(u + (t + 1 / 3) * (v - u))
                pieces.append(((x[2] + y[2]) / 2, tint(ink, 0.25), rung, [x[:2], y[:2]]))
    paint(c, pieces)


# ---------------------------------------------------------------------------------------------------------------- light from a screw
LIGHT, FILM, RADIUS, SHIFT = 0.154, 100.0, 0.92, 3 / 8     # nm, mm, nm, and the way of the second strand as a part of a turn


def bessel(n, x):
    t = (np.arange(200) + 0.5) * math.pi / 200
    return float(np.mean(np.cos(n * t - x * np.sin(t))))


def spots(step, count, top=56.0):
    """The spots of a screw on a film, as (line, x, y, half width, strength), in mm. step is in nm, and count is the number of steps in a turn."""
    turn, out = step * count, []
    for n in range(-2 * count, 2 * count + 1):
        s = n * LIGHT / turn
        if abs(s) >= 0.62:
            continue
        up, both = math.asin(s), math.cos(math.pi * n * SHIFT) ** 2
        rs = np.linspace(0, 2.6, 131)                      # 1/nm, across the line
        light = np.array([both * sum(bessel(n - count * m, 2 * math.pi * r * RADIUS) ** 2 for m in (-2, -1, 0, 1, 2)) * math.exp(-0.5 * (r / 1.5) ** 2) for r in rs])
        if abs(n) == count:                                 # the flat bases, one at each step on the axis
            out.append((n, 0.0, FILM * math.tan(up), 3.4, 1.0))
        for k in range(len(rs)):
            if light[k] < 0.02 or (abs(n) == count and k == 0) or (k and light[k] < light[k - 1]) or (k + 1 < len(rs) and light[k] <= light[k + 1]):
                continue
            q = (1 + math.cos(up) ** 2 - (LIGHT * rs[k]) ** 2) / (2 * math.cos(up))
            if q > 1 and rs[k] > 0:                         # no part of the fibre stands right for this light
                continue
            side = math.acos(min(q, 1.0))
            x, y = FILM * math.tan(side), FILM * math.tan(up) / math.cos(side)
            if abs(y) <= top:
                out += [(n, a, y, 3.4, float(light[k])) for a in ((x, -x) if x > 0.5 else (0.0,))]
    return out


def film(c, o, scale, step, count, wide=46.0, top=56.0, paper="#EFEFEA"):
    """The film with its spots, the middle at o. scale is in cm for each mm."""
    x, y = o
    c.rounded_rect(x - scale * wide, y - scale * top, x + scale * wide, y + scale * top, 0.08, color="muted", width=0.8, fill=paper)
    for n, a, b, w, s in spots(step, count, top - 2.5):
        if abs(a) > wide - 3 or n == 0:
            continue
        dark = min(1.0, s ** 0.5 * 1.9)
        for f, k in ((1.0, 0.75), (0.75, 0.5), (0.5, 0.25), (0.3, 0.0)):
            t = np.linspace(0, 2 * math.pi, 25)[:-1]
            c.polygon(np.stack([x + scale * (a + 1.3 * w * f * np.cos(t)), y + scale * (b + 0.5 * w * f * np.sin(t))], axis=1), color=None,
                      fill=tint("#1F2937", 1 - dark * (1 - k) * 0.95))
    c.circle((x, y), scale * 2.6, color=None, fill="#1F2937")


def level(n, turn):
    """The height of line n on the film at its middle, in mm."""
    return FILM * math.tan(math.asin(n * LIGHT / turn))


# ---------------------------------------------------------------------------------------------------------------- the sum over neighbours
GAS = 8.314


def steps():
    with (DATA / "dna-neighbours" / "extract" / "steps.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def other(strand):
    return "".join(PARTNER[x] for x in reversed(strand))


def parts(strand):
    """The parts of the sum: (name, ΔH, ΔS, ΔG) for the first end, for each step and for the last end."""
    table = {}
    for r in steps():
        v = tuple(float(r[k]) for k in ("dH_kJ_mol", "dS_J_mol_K", "dG37_kJ_mol"))
        for name in r["step"].replace("end ", "").split(" or ") if r["step"].startswith("end") else (r["step"], r["other_strand"]):
            table[name] = v
    return [(strand[0], *table[strand[0]]), *((strand[k:k + 2], *table[strand[k:k + 2]]) for k in range(len(strand) - 1)), (strand[-1], *table[strand[-1]])]


def whole(strand):
    rows = parts(strand)
    own = other(strand) == strand
    return sum(r[1] for r in rows), sum(r[2] for r in rows) - (GAS * math.log(2) if own else 0)


def melts(strand, amount=1e-6):
    """The melting temperature in °C at `amount` mol/L of strands."""
    h, s = whole(strand)
    return 1000 * h / (s + GAS * math.log(amount if other(strand) == strand else amount / 4)) - 273.15


def paired(strand, celsius, amount=1e-6):
    """The part of the strands that is in a helix."""
    h, s = whole(strand)
    k = math.exp(-1000 * h / (GAS * (celsius + 273.15)) + s / GAS)
    a = k * amount * (2 if other(strand) == strand else 0.5)
    return (2 * a + 1 - math.sqrt(4 * a + 1)) / (2 * a)


# ---------------------------------------------------------------------------------------------------------------- a frame for graphs
def minus(t):
    return ("$-$" if t < 0 else "") + f"{abs(t):g}"


class Frame:
    """A frame with two scales. f(x, y) gives the place on the page."""

    def __init__(self, c, box, xs, ys, xticks, yticks, across="", up=""):
        self.box, self.xs, self.ys = box, xs, ys
        x0, y0, x1, y1 = box
        for t in yticks:
            q = self(xs[0], t)
            c.segment(q, (x1, q[1]), color="light", width=0.5)
            c.text((x0 - 0.12, q[1]), minus(t), pos="left", gap=0)
        for t in xticks:
            q = self(t, ys[0])
            c.segment(q, q - (0, 0.09), color="ink", width=0.7)
            c.text((q[0], y0 - 0.3), minus(t), gap=0)
        c.path([(x0, y1), (x0, y0), (x1, y0)], color="ink", width=0.9)
        if across:
            c.text((x1, y0 - 0.72), STRUT + across, pos="left", gap=0)
        if up:
            c.text((x0, y1 + 0.3), STRUT + up, pos="right", gap=0)

    def __call__(self, x, y):
        x0, y0, x1, y1 = self.box
        return np.array([x0 + (x - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (y - self.ys[0]) / (self.ys[1] - self.ys[0]) * (y1 - y0)])

    def curve(self, c, xs, f, colour, width=1.8, dash="solid"):
        c.path([self(x, f(x)) for x in xs], color=colour, width=width, dash=dash)


__all__ = [
    "ATOMS",
    "BAD",
    "DNA",
    "EDGE",
    "GOOD",
    "GREY",
    "HOT",
    "LARGE",
    "PARTNER",
    "RNA",
    "SECOND",
    "WET",
    "Frame",
    "arrow",
    "base",
    "dots",
    "film",
    "frame",
    "group",
    "heading",
    "helix",
    "hung",
    "level",
    "line",
    "look",
    "mark",
    "melts",
    "middle",
    "minus",
    "other",
    "paint",
    "paired",
    "panel",
    "parts",
    "pentagon",
    "places",
    "plate",
    "polar",
    "protons",
    "say",
    "smooth",
    "spots",
    "steps",
    "stop",
    "sugar",
    "tile",
    "whole",
]
