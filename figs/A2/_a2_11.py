"""Shared by the figures of A2, Chapter 11: the ten suspects of structures/, each turned so that a group stands on top, circles and
threads at an atom, a computed ring region, and the measured spectrum of carvacrol.

    d = ring(c, "thymol", 3, 2, 0.6)                 the skeleton with OH on top, and its middle at (3, 2)
    d = ring(c, "thymol", 3, 2, 0.6, top="CH3")      the same with CH3 on top
    p = d.at[d.part["CH"]]                           the place of the CH of the propan-2-yl group; "O", "CH3" and "ring" are there, too
    way(c, d, 3, 11, MAPS["NOE"][0])                 the bonds from atom 3 to atom 11 in one colour, each with its number

Corner 1 of a ring has the OH. The numbers of the suspects are those of the table in 01-ten-suspects-on-a-ring.md.
"""

import copy
import csv
import math
from itertools import pairwise
from pathlib import Path

import numpy as np
from _a2 import CARBON, GREY, MAPS, OUT, PROTON, RIGHT, STRUT, WRONG, cross, hook, page, sign, strip, tint
from _a2_spectra import Sheet

from chb import molecule as mo
from chb.figlib import FULL, elements, figure, models, molecules, spectra
from chb.figlib.geom import fmt

WIDE = 13.46
INK, PAPER = "#1F2328", "#F8FAFC"
HMBC, NOE = MAPS["HMBC"][0], MAPS["NOE"][0]
DATA = Path(__file__).resolve().parents[2] / "data/A2/bmrb-carvacrol/extract"
Signal = spectra.Signal
SUSPECTS = {
    1: "2-methyl-6-propan-2-ylphenol", 2: "2-methyl-3-propan-2-ylphenol", 3: "3-methyl-2-propan-2-ylphenol",
    4: "3-methyl-5-propan-2-ylphenol", 5: "thymol", 6: "carvacrol", 7: "4-methyl-2-propan-2-ylphenol",
    8: "2-methyl-4-propan-2-ylphenol", 9: "4-methyl-3-propan-2-ylphenol", 10: "3-methyl-4-propan-2-ylphenol"}


def words(c, x, y, text, colour="ink", **kw):
    """Words with their middle at (x, y), on the line of their row."""
    c.text((x, y), STRUT + text, color=colour, **kw)


def rows(name):
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def parts(mol):
    """The groups of a ring with OH, CH3 and propan-2-yl, as numbers of atoms from 0. "ring" is the way round from the corner with the
    OH (or with the first group); "CH3" is a list for a ring with two of them."""
    circle = next(r for r in mol.rings() if len(r) == 6)
    out = {"CH3": []}
    for i in circle:
        for j in mol._near(i):
            if j in circle:
                continue
            a = mol.atoms[j]
            if a.symbol == "O":
                out["O"], first = j, i
            elif len(mol._near(j)) == 1:
                out["CH3"].append(j)
            else:
                out["CH"] = j
    first = locals().get("first", circle[0])
    k = list(circle).index(first)
    out["ring"] = [*circle[k:], *circle[:k]]
    return out


def ring(c, name, x, y, bond=0.6, top="O", turn=0.0, flip=False, letters=True, h=(), side=1, middle="ring", **kw):
    """The skeleton of a record with a group on top (top is "O", "CH3" or "CH"), and the middle of its ring at (x, y). The next group on
    the ring stands on the right for side=1. turn goes with the clock, in degrees, after that. flip turns it over like a pancake.
    h names atoms (from 1) whose hydrogen atoms are drawn; "ring" is all of the ring. d.part has the groups."""
    mol = copy.copy(molecules.structure(f"structures/{name}.yaml"))
    part = parts(mol)
    if h == "ring":
        h = [i + 1 for i in part["ring"] if mol.atoms[i].h]
    if h:
        mol = mol.with_hydrogens(h)
    xy = np.asarray(mol.xy, float)
    mid = xy[part["ring"]].mean(axis=0)
    xy = xy - mid
    head = part[top][0] if isinstance(part[top], list) else part[top]
    a = math.pi / 2 - math.atan2(xy[head][1], xy[head][0])
    turned = lambda p, a: np.stack([p[:, 0] * math.cos(a) - p[:, 1] * math.sin(a), p[:, 0] * math.sin(a) + p[:, 1] * math.cos(a)], axis=1)
    xy = turned(xy, a)
    groups = [part.get("O"), part.get("CH"), *part["CH3"]]
    others = [(xy[g][0], xy[g][1]) for g in groups if g is not None and g != head and abs(xy[g][0]) > 0.3]
    if others and max(others, key=lambda p: p[1])[0] * side < 0:
        xy[:, 0] *= -1
    if flip:
        xy[:, 0] *= -1
    xy = turned(xy, -math.radians(turn))
    if middle == "all":
        xy = xy - (xy.min(axis=0) + xy.max(axis=0)) / 2
    mol.xy = [tuple(p) for p in xy]
    d = molecules.skeletal(c, mol, at=tuple(np.array([x, y]) + bond * xy[0]), bond=bond,
                           letters=[i + 1 for i in part["CH3"]] if letters else (), **kw)
    d.part = part
    return d


def plain(c, name, x, y, bond=0.62, turn=0.0, flip=False, h=(), move=None, **kw):
    """The skeleton of any record with the middle of its atoms at (x, y). move has a new direction in degrees for single end atoms (from 0;
    "H5" is the hydrogen atom on atom 5), seen from their neighbour."""
    mol = copy.copy(molecules.structure(f"structures/{name}.yaml"))
    if h:
        mol = mol.with_hydrogens(h)
    a = math.radians(turn)
    xy = np.asarray(mol.xy, float) * ((-1, 1) if flip else (1, 1))
    xy = np.stack([xy[:, 0] * math.cos(a) - xy[:, 1] * math.sin(a), xy[:, 0] * math.sin(a) + xy[:, 1] * math.cos(a)], axis=1)
    for k, w in (move or {}).items():
        i = next(j for j in mol._near(int(k[1:])) if mol.atoms[j].symbol == "H") if isinstance(k, str) else k
        j = mol._near(i)[0]
        xy[i] = xy[j] + np.linalg.norm(xy[i] - xy[j]) * np.array([math.cos(math.radians(w)), math.sin(math.radians(w))])
    xy = xy - (xy.min(axis=0) + xy.max(axis=0)) / 2
    mol.xy = [tuple(p) for p in xy]
    return molecules.skeletal(c, mol, at=tuple(np.array([x, y]) + bond * xy[0]), bond=bond, **kw)


def hydrogens(d, i):
    """The drawn hydrogen atoms of atom i (from 0) of a drawing."""
    return [j for j in d.mol._near(i) if d.mol.atoms[j].symbol == "H"]


def path(mol, a, b):
    """The shortest way along the bonds from atom a to atom b, as numbers of atoms from 0."""
    back, todo = {a: None}, [a]
    while todo:
        i = todo.pop(0)
        if i == b:
            break
        for j in mol._near(i):
            if j not in back:
                back[j] = i
                todo.append(j)
    out = [b]
    while back[out[-1]] is not None:
        out.append(back[out[-1]])
    return out[::-1]


def way(c, d, a, b, colour, away=0.27, width=2.4, numbers=True, short=0.2, sides=None):
    """The bonds from atom a to atom b as thick lines in one colour, with their numbers beside them. sides has 1 or -1 for single
    numbers, to put them on the other side of the bond."""
    p = path(d.mol, a, b)
    mid = np.mean([d.at[i] for i in d.part["ring"]], axis=0) if hasattr(d, "part") else np.mean(d.at, axis=0)
    for k, (i, j) in enumerate(pairwise(p)):
        u, v = np.asarray(d.at[i], float), np.asarray(d.at[j], float)
        e = (v - u) / np.linalg.norm(v - u)
        s, t = (short if n in d.boxes else 0.0 for n in (i, j))
        c.segment(u + s * e, v - t * e, color=colour, width=width)
        if numbers:
            n = np.array([-e[1], e[0]])
            m = (u + v) / 2
            if np.dot(n, m - mid) < 0:
                n = -n
            words(c, *(m + away * n * (sides or {}).get(k + 1, 1)), str(k + 1), colour=colour, size="footnotesize")
    return p


def between(c, p, q, words_="", colour=NOE, bend=0.0, short=0.2, width=1.5, dash="dotted", gap=0.28, both=True):
    """A dotted thread through space from p to q with two tips, and words beside its middle."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    n = np.array([-(q - p)[1], (q - p)[0]]) / np.linalg.norm(q - p)
    t = np.linspace(0, 1, 60)[:, None]
    pts = (1 - t) ** 2 * p + 2 * t * (1 - t) * ((p + q) / 2 + 2 * bend * n) + t ** 2 * q
    keep = (np.hypot(*(pts - p).T) >= short) & (np.hypot(*(pts - q).T) >= short)
    pts = pts[keep]
    c.path(pts, color=colour, width=width, dash=dash, arrow="<->" if both else "->")
    if words_:
        words(c, *(pts[len(pts) // 2] + gap * n * (1 if bend >= 0 else -1)), words_, colour=colour)
    return pts[len(pts) // 2]


def frames(c, titles, top, foot=0.05, gap=0.2, x1=WIDE - 0.05, x0=0.05, fill="white", lift=0.32):
    """Frames side by side with their titles on top. Gives the middle, the left and the right of each."""
    n = len(titles)
    wide = (x1 - x0 - (n - 1) * gap) / n
    out = []
    for k, t in enumerate(titles):
        a = x0 + k * (wide + gap)
        c.rounded_rect(a, foot, a + wide, top, 0.15, color=GREY, width=0.8, fill=fill)
        if t:
            words(c, a + wide / 2, top + lift, t)
        out.append((a + wide / 2, a, a + wide))
    return out


def comb(c, box, signals, left, right, ticks=(), mhz=500.0, width=0.9, top=0.86, axis="shift of the proton in ppm", names=(), noise=None,
         most=None, colour=PROTON, bars=0.0, dy=0.24, **kw):
    """A computed proton spectrum in a sheet without the sign of its witness. names are words above the signals. most is the
    height that reaches `top`, to compare two sheets. noise is (scatter as a share of the tallest line, seed)."""
    s = Sheet(c, box, left, right, "proton", ticks, axis, colour, mark=False, **kw)
    f = spectra.nmr(signals, mhz, width)
    x, y = spectra.sample(f, left, right)
    most = most or y.max()
    if noise:
        x = np.linspace(left, right, 700)
        y = np.array([f(v) for v in x]) + noise[0] * most * np.random.default_rng(noise[1]).normal(size=x.size)
    c.path(thin([(s.x(a), s.y(b / most * top)) for a, b in zip(x, y, strict=True)]), color=colour, width=0.9)
    for q, w in zip(signals, names, strict=False):
        if w:
            high = max(f(p) for p, _ in q.lines(mhz)) / most * top
            for k, line in enumerate(reversed(w.split("|"))):
                s.name(q.shift, high, line, dy=dy + 0.42 * k)
    s.most = most
    return s


def thin(pts, least=0.006):
    """The points of a curve without those that the eye cannot see."""
    keep, todo = {0, len(pts) - 1}, [(0, len(pts) - 1)]
    p = np.asarray(pts, float)
    while todo:
        i, j = todo.pop()
        if j - i < 2:
            continue
        part = p[i + 1:j]
        line = p[i, 1] + (p[j, 1] - p[i, 1]) * (part[:, 0] - p[i, 0]) / ((p[j, 0] - p[i, 0]) or 1)
        far = np.abs(part[:, 1] - line)
        k = int(far.argmax())
        if far[k] > least:
            keep.add(i + 1 + k)
            todo += [(i, i + 1 + k), (i + 1 + k, j)]
    return [tuple(pts[k]) for k in sorted(keep)]


def measured(left, right):
    """The measured spectrum of carvacrol as pairs (shift, height), with 1 for the tallest line of the record."""
    data = [(float(r["shift_ppm"]), float(r["height"])) for r in rows("trace.csv")]
    return [p for p in data if min(left, right) <= p[0] <= max(left, right)]


def solid(name):
    """The atoms with all hydrogen atoms and their places in angstrom, from the record."""
    full, xyz = mo.solid(molecules.structure(f"structures/{name}.yaml"))
    return full, np.asarray(xyz, float)


PLACE = {1: (0, 0), 2: (1, 0), 3: (2, 0), 4: (3, 0), 5: (0, 1), 6: (1, 1), 7: (2, 1), 8: (0, 2), 9: (1, 2), 10: (2, 2)}
W, H = 3.2, 2.55


def wall(c, out=(), feet=None):
    """The ten suspects on cards in three families, with the OH on top. out are the numbers that are
    struck out, and feet has words for the foot of single cards."""
    for n, (i, j) in PLACE.items():
        x, y = 0.08 + W / 2 + i * (W + 0.12) + (0.18 if n == 4 else 0), 7.4 - j * (H + 0.1) - (0.5 if j else 0)
        grey = n in out
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.08, color=OUT if grey else GREY, width=0.8,
                       fill=tint(OUT, 0.88) if grey else "white")
        words(c, x - W / 2 + 0.3, y + H / 2 - 0.3, str(n), colour="mutedtext" if grey else "ink")
        ring(c, SUSPECTS[n], x + 0.08, y + (0.2 if n in (feet or {}) else 0.0), 0.43, middle="all", color="muted" if grey else None)
        if grey:
            c.segment((x - W / 2, y - H / 2), (x + W / 2, y + H / 2), color=OUT, width=1.4)
        if n in (feet or {}):
            c.text((x + W / 2 - 0.12, y - H / 2 + 0.24), STRUT + feet[n], pos="left", gap=0, color="mutedtext" if grey else "ink")


__all__ = ["CARBON", "FULL", "GREY", "HMBC", "INK", "MAPS", "NOE", "OUT", "PAPER", "PROTON", "RIGHT", "STRUT", "SUSPECTS", "Sheet", "Signal", "WIDE",
           "WRONG", "between", "comb", "cross", "elements", "figure", "fmt", "frames", "hook", "hydrogens", "math", "measured", "models",
           "molecules", "np", "page", "parts", "path", "plain", "ring", "rows", "sign", "solid", "spectra", "strip", "thin", "tint", "wall", "way", "words"]
