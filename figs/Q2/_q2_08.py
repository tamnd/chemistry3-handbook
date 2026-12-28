"""Shared by the figures of Q2, Chapter 8: the ball of Born, flat molecules of water, an ion, and the exchange of one chloride ion for the other.

Energies are in kJ/mol and lengths in pm. WALL is the colour of the smooth body, and MINUS and PLUS are the colours of the two signs of charge.
"""

import csv
import math
from pathlib import Path

import numpy as np
from _q2 import (BACK, BAD, FORCE, GOOD, HF, HYBRID, INK, MEASURED, SLOPE, STRUT, WAVE, bar, box, by_others, card, computed, frame, lines,
                 measured, num, page, pl, tint)

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib.models import molecule
from chb.figlib.molecules import structure

DATA = Path(__file__).resolve().parents[2] / "data"
PAIR = 138935.458                  # e^2 N_A / (4 pi eps0), in kJ/mol times pm
SEA = "#3B82F6"                    # the smooth body and water
PLUS, MINUS = el.role("positive"), el.role("negative")
WATER = 78.4                       # relative permittivity of water at 25 degrees C
TEN = ["methane", "butane", "benzene", "toluene", "dimethyl ether", "ethanal", "acetone", "methanol", "ethanol", "acetamide"]


def born(r, eps=WATER, q=1.0):
    """The gain of a ball with the radius r in pm: negative, in kJ/mol."""
    return -PAIR * q * q / (2 * r) * (1 - 1 / eps)


def rows(*path):
    with open(DATA.joinpath(*path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sea(c, x0, y0, x1, y1, k=0.8, edge=False):
    """A piece of the smooth body."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=SEA if edge else None, fill=tint(SEA, k), width=0.8, layer=BACK)


def ion(c, p, r, sign="-", color=None, size="", symbol=""):
    """A ball with one charge."""
    col = color or (MINUS if sign == "-" else PLUS)
    c.circle(p, r, color=col, fill=tint(col, 0.6), width=1.1)
    if symbol:
        c.text(p, symbol, pos="center", gap=0, halo=False, size=size)
    elif sign == "-":
        c.segment((p[0] - 0.11, p[1]), (p[0] + 0.11, p[1]), color=INK, width=1.2)
    elif sign == "+":
        c.segment((p[0] - 0.11, p[1]), (p[0] + 0.11, p[1]), color=INK, width=1.2)
        c.segment((p[0], p[1] - 0.11), (p[0], p[1] + 0.11), color=INK, width=1.2)


def water(c, p, to, s=1.0, side="H"):
    """A flat water molecule with its oxygen atom at p. side="H" points one hydrogen atom in the direction `to` (degrees), and side="O"
    turns both away from it. The numbers 0.96 and 104.5 are those of the molecule in angstroms and degrees."""
    a = (to, to + 104.5) if side == "H" else (to + 180 - 52.25, to + 180 + 52.25)
    x, y = p
    for t in a:
        t = math.radians(t)
        q = (x + 0.62 * s * math.cos(t), y + 0.62 * s * math.sin(t))
        c.circle(q, 0.20 * s, color="#6B7280", fill="white", width=0.7)
    c.circle(p, 0.36 * s, color=el.colour("O"), fill=el.colour("O"), width=0.7)


def ball(c, p, symbol, r, letters=True):
    col = el.colour(symbol)
    c.circle(p, r, color="#6B7280" if symbol == "H" else col, fill="white" if symbol == "H" else col, width=0.8)
    if letters and symbol != "H":
        c.text(p, symbol, pos="center", gap=0, halo=False, color="#" + el.element(symbol).ink, size="footnotesize")


def exchange(c, p, s, where):
    """The two chlorine atoms, the carbon atom and three hydrogen atoms on their way, flat and to scale: s is the length of 100 pm. In
    front of the bond lies one hydrogen atom, and two lie behind it. where is "start", "pass" or "end"."""
    x, y = p
    left, right, tilt = {"start": (3.2, 1.78, -0.32), "pass": (2.32, 2.32, 0.0), "end": (1.78, 3.2, 0.32)}[where]
    kw = {"width": 1.6}
    hs = [(tilt, 1.0), (tilt, -0.72), (tilt + 0.10, -0.42)]
    c.segment((x - left * s, y), (x, y), color="muted", dash="solid" if where == "end" else "dashed" if where == "pass" else "dotted", **kw)
    c.segment((x + right * s, y), (x, y), color="muted", dash="solid" if where == "start" else "dashed" if where == "pass" else "dotted", **kw)
    for a, b in hs:
        c.segment((x, y), (x + a * s, y + b * s), color="muted", **kw)
    for a, b in hs:
        ball(c, (x + a * s, y + b * s), "H", 0.21 * s)
    ball(c, p, "C", 0.36 * s, letters=s > 0.5)
    ball(c, (x - left * s, y), "Cl", 0.5 * s, letters=s > 0.4)
    ball(c, (x + right * s, y), "Cl", 0.5 * s, letters=s > 0.4)
    return left * s, right * s


def middle(c, mol, turn, tilt, scale, at, xyz=None, **kw):
    """A molecule with the middle of its drawing at `at`. It gives the places of the atoms on the page."""
    from chb.figlib.models import EYE, mo, view
    xyz = np.array(mo.solid(mol)[1] if xyz is None else xyz, float)
    xyz = xyz - (xyz.max(axis=0) + xyz.min(axis=0)) / 2
    q = view(xyz, turn, tilt)
    q = q[:, :2] * (EYE / (EYE - q[:, 2]))[:, None]
    at = np.asarray(at, float) - scale * (q.max(axis=0) + q.min(axis=0)) / 2
    molecule(c, mol, turn=turn, tilt=tilt, scale=scale, at=at, xyz=xyz, **kw)
    return [at + scale * p for p in q]


def cluster(c, atoms, turn, tilt, k, at, r=None, hold=(), color="muted", letters=False):
    """Atoms with places in pm as balls and sticks: k is the length of 100 pm. Hydrogen bonds up to 260 pm from a hydrogen atom to the
    atoms in `hold` are dashed. It gives the places on the page."""
    from chb.figlib.models import view
    s = [a for a, _ in atoms]
    x = np.array([p for _, p in atoms], float)
    q = view(x - x.mean(axis=0), turn, tilt)
    q[:, :2] -= (q[:, :2].max(axis=0) + q[:, :2].min(axis=0)) / 2
    q = q * k / 100
    q[:, 0] += at[0]
    q[:, 1] += at[1]
    size = {"H": 0.26, "O": 0.40, "N": 0.40, "C": 0.40, "Cl": 0.75, **(r or {})}
    items = [(z, "atom", i, i) for i, z in enumerate(q[:, 2])]
    reach = {"H": 38, "O": 72, "N": 74, "C": 79, "Cl": 105}
    for i in range(len(s)):
        for j in range(i):
            d = np.linalg.norm(x[i] - x[j])
            if "H" in (s[i], s[j]) and s[i] == s[j]:
                continue
            if d < reach[s[i]] + reach[s[j]]:
                items.append(((q[i, 2] + q[j, 2]) / 2, "bond", i, j))
            elif d < 260 and "H" in (s[i], s[j]) and (s[i] in hold or s[j] in hold):
                items.append(((q[i, 2] + q[j, 2]) / 2, "hold", i, j))
    for z, what, i, j in sorted(items):
        if what == "atom":
            ball(c, q[i, :2], s[i], size[s[i]] * k, letters=letters and s[i] != "H")
        else:
            c.segment(q[i, :2], q[j, :2], color=color if what == "bond" else MINUS, width=1.8 * k ** 0.5 if what == "bond" else 0.9, dash="solid" if what == "bond" else "densely dashed")
    return q


def table(c, x0, y1, widths, body, h=0.5, head=True, colors=None, lines_at=None, size="", left=(0,)):
    """A small table: the columns in `left` stand left, the others right in their widths. `body` is a list of rows of words."""
    edge = np.concatenate([[0], np.cumsum(widths)]) + x0
    for i, r in enumerate(body):
        y = y1 - (i + 0.5) * h
        for j, w in enumerate(r):
            kw = {"color": (colors or {}).get((i, j), "muted" if head and i == 0 else "ink"), "size": size}
            if j in left:
                c.text((edge[j] + 0.1, y), STRUT + w, pos="right", gap=0, **kw)
            else:
                c.text((edge[j + 1] - 0.1, y), STRUT + w, pos="left", gap=0, **kw)
    if head:
        c.segment((edge[0], y1 - h), (edge[-1], y1 - h), color="muted", width=0.7)
    for i in lines_at or ():
        c.segment((edge[0], y1 - i * h), (edge[-1], y1 - i * h), color="light", width=0.6)
    return edge


__all__ = ["BACK", "BAD", "DATA", "FORCE", "FULL", "GOOD", "HF", "HYBRID", "INK", "MEASURED", "MINUS", "PAIR", "PLUS", "SEA", "SLOPE", "STRUT", "TEN",
           "WATER", "WAVE", "ball", "bar", "born", "box", "by_others", "card", "cluster", "computed", "el", "exchange", "figure", "frame", "ion", "lines",
           "math", "measured", "middle", "np", "num", "page", "pl", "rows", "sea", "structure", "table", "tint", "water"]
