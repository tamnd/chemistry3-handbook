"""Shared by the figures of B2, Chapter 8: a long chain as a zigzag line with its handle at the right, and panels.

    page(c, FULL, H)
    p = chain(c, 12.0, 3.0, 16)                       # the C=O at (12.0, 3.0), the tail to the left
    p = chain(c, 12.0, 3.0, 18, double=9, cis=True)   # p[9] is the point of carbon atom 9
    p = chain(c, 9.0, 3.0, 6, ring=True, end="acid")
    panel(c, 0.15, 0.1, 6.5, 3.0, "before")
"""

import csv
import math

from _b2_07 import (ACCENT, CARBON, COA, ELECTRON, FULL, GIBBS, GREY, LABEL, RIGHT, SMALL, SULFUR, WRONG, bend, carbon, cross, figure, hook, lines, mol, page,
                    proton, ring, road, say, thick, tint, tray)

FAT, SUGAR = "#334155", "#A16207"                     # the colours of the two stores in Chapter 1
WATER = "#0E7490"
PALE = "#D5D9DE"


def turned(p, q, a, b):
    """The point at the distance b from q, in the direction from p to q turned by a degrees."""
    d = math.atan2(q[1] - p[1], q[0] - p[0]) + math.radians(a)
    return q[0] + b * math.cos(d), q[1] + b * math.sin(d)


def short(p, q, a=0.0, b=0.0):
    """The line from p to q without a at its start and b at its end."""
    long = math.dist(p, q)
    u, v = (q[0] - p[0]) / long, (q[1] - p[1]) / long
    return (p[0] + a * u, p[1] + a * v), (q[0] - b * u, q[1] - b * v)


def two_lines(c, p, q, side=1, gap=0.07, color="ink", width=1.1, cut=0.12):
    """A double bond: the line and a shorter one beside it. side 0 puts both lines around the middle."""
    long = math.dist(p, q)
    nx, ny = -(q[1] - p[1]) / long * gap, (q[0] - p[0]) / long * gap
    if side == 0:
        for s in (-0.5, 0.5):
            c.segment((p[0] + s * nx, p[1] + s * ny), (q[0] + s * nx, q[1] + s * ny), color=color, width=width)
        return
    c.segment(p, q, color=color, width=width)
    a, b = short(p, q, cut * long, cut * long)
    c.segment((a[0] + side * nx, a[1] + side * ny), (b[0] + side * nx, b[1] + side * ny), color=color, width=width)


def chain(c, x, y, n, b=0.42, double=None, cis=False, oh=None, keto=None, ring=False, oxygen=None, end="coa", color="ink", width=1.1,
          numbers=(), tail=None, size=SMALL):
    """A chain of n carbon atoms with C1, the C=O, at (x, y) and the tail to the left. Gives the points by their numbers.

    double: the first carbon atom of a C=C, cis: its shape. oh, keto: a carbon atom with OH or with C=O. ring: a benzene ring on the last
    atom. oxygen: the place where an O stands in the chain. end: "coa", "acid", "carnitine" or None. numbers: the atoms with a number.
    tail: words in place of the rest of the chain, at the last atom."""
    p = {1: (x, y), 2: turned((x + 1, y), (x, y), 30, b)}
    down = -60                                        # the next turn of the zigzag line; at a cis bond it is the same twice
    for k in range(3, n + 2):
        p[k] = turned(p[k - 2], p[k - 1], down, b)
        if not (cis and k == double + 1):
            down = -down
    bare = {oxygen} if oxygen else set()
    for k in range(1, n):
        q, r = short(p[k], p[k + 1], 0.13 if k in bare else 0, 0.13 if k + 1 in bare else 0)
        if double == k:
            up = 1 if (p[k - 1][1] > p[k][1] if k > 1 else True) else -1
            two_lines(c, q, r, -up, color=color, width=width)
        else:
            c.segment(q, r, color=color, width=width)
    if oxygen:
        c.text(p[oxygen], "O", size=size, color=WRONG)

    def out(k):                                       # the way from an atom of the chain to the outside
        u = [(p[k][0] - p[m][0], p[k][1] - p[m][1]) for m in (k - 1, k + 1) if m in p]
        if k == 1:
            u = [(0, 1)]
        w = (sum(t[0] for t in u), sum(t[1] for t in u))
        long = math.hypot(*w)
        return w[0] / long, w[1] / long

    def group(k, words, twice):
        u = out(k)
        q = (p[k][0] + b * u[0], p[k][1] + b * u[1])
        s = short(p[k], q, 0, 0.13 if b < 0.6 else 0.17)
        if twice:
            two_lines(c, *s, 0, 0.1, color=color, width=width)
        else:
            c.segment(*s, color=color, width=width)
        if words == "OH":
            c.text(q, "O", size=size)
            c.text((q[0] + 0.09, q[1]), "H", pos="right", size=size, gap=0)
        else:
            c.text(q, words, size=size)
        return q

    group(1, "O", True)
    if keto:
        p["O"] = group(keto, "O", True)
    if oh:
        p["OH"] = group(oh, "OH", False)
    if end:
        q = turned(p[2], p[1], -60, b)
        c.segment(*short(p[1], q, 0, 0.13 if b < 0.6 else 0.17), color=color, width=width)
        p["S"] = q
        if end == "coa":
            c.text(q, "S", size=size, color=SULFUR)
            c.text((q[0] + 0.02, q[1]), r"$-$" + COA, pos="right", size=size, gap=0)
        elif end == "acid":
            c.text(q, "O", size=size)
            c.text((q[0] + 0.09, q[1]), "H", pos="right", size=size, gap=0)
        else:
            c.text(q, "O", size=size, color=ACCENT)
            c.text((q[0] + 0.05, q[1]), r"$-$" + end, pos="right", size=size, gap=0, color=ACCENT)
    if ring:
        u = p[n + 1]                                  # the place of the next atom
        d = math.atan2(u[1] - p[n][1], u[0] - p[n][0])
        m = (u[0] + 0.85 * b * math.cos(d), u[1] + 0.85 * b * math.sin(d))
        six = [(m[0] + 0.85 * b * math.cos(d + math.radians(60 * j)), m[1] + 0.85 * b * math.sin(d + math.radians(60 * j))) for j in range(6)]
        c.segment(p[n], six[3], color=color, width=width)
        c.polygon(six, fill=tint(LABEL, 0.88), color=LABEL, width=width)
        c.circle(m, 0.45 * b, color=LABEL, width=0.8 * width)
        p["ring"] = m
    for k in numbers:
        u = out(k)
        f = -0.26 if k in (1, oh, keto) else 0.22              # outside of the bend, if no group stands there
        c.text((p[k][0] + f * u[0], p[k][1] + f * u[1]), str(k), size="scriptsize", color="mutedtext")
    del p[n + 1]
    return p


def cut_line(c, p, k, long=0.45, color=WRONG, width=1.3):
    """The place of a cut between the atoms k and k + 1: a dashed line across the bond."""
    x, y = (p[k][0] + p[k + 1][0]) / 2, (p[k][1] + p[k + 1][1]) / 2
    c.segment((x, y - long), (x, y + long), color=color, width=width, dash="dashed")
    return x, y


def panel(c, x0, y0, x1, y1, words="", color=PALE, fill="white"):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=color, width=0.8, fill=fill)
    if words:
        say(c, x0 + 0.2, y1 - 0.32, words, "right", "mutedtext", SMALL)


def bar(c, a, b, color, k=0.7, width=1.0):
    """A bar with the corners a and b."""
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(color, k), color=color, width=width)


def pair(c, x, y, r=0.17, color=ACCENT):
    """An acetyl group in a count: two carbon atoms side by side."""
    c.segment((x - r, y), (x + r, y), color=color, width=1.4)
    for s in (-1, 1):
        c.circle((x + 1.1 * s * r, y), 0.75 * r, fill=color, color=color, width=0.8)


def heats(at="data/B2/fatty-acids-burned/extract/fatty-acids.csv"):
    """The measured heats: (carbon atoms, kJ/mol) of the seven acids."""
    with open(at, encoding="utf-8") as f:
        return [(int(r["carbon_atoms"]), float(r["heat_kJ_per_mol"])) for r in csv.DictReader(f)]


def harvest(n):
    """The ATP of a straight chain with an even number n of carbon atoms."""
    return 10 * (n // 2) + 4 * (n // 2 - 1) - 2


assert [harvest(n) for n in (12, 14, 16, 18)] == [78, 92, 106, 120]

__all__ = ["ACCENT", "CARBON", "COA", "ELECTRON", "FAT", "FULL", "GIBBS", "GREY", "LABEL", "PALE", "RIGHT", "SMALL", "SUGAR", "SULFUR", "WATER", "WRONG",
           "bar", "bend", "carbon", "chain", "cross", "cut_line", "figure", "harvest", "heats", "hook", "lines", "mol", "page", "pair", "panel", "proton", "ring",
           "road", "say", "short", "thick", "tint", "tray", "turned", "two_lines"]
