"""Drawings shared by the figures of B3 Chapter 3, in centimetres (_b3.page).

    marks = tangle(c, [(coil(3), DNA)], at)       closed lines with a gap where one passes under another; gives the crossings with their signs
    band(c, flat(1), at, 0.4)                     a ribbon of paper with a red and a blue edge
    bead(c, 3.0, 4.0, 0.5)                        a bead with its thread, small
    table = path()                                the places of entry 1KX5 (data/B3/path-round-the-bead)
"""

import csv
import math
from pathlib import Path

import numpy as np
from _b3 import DNA, EDGE, PROTEIN, tint

RED, BLUE, PAPER = "#BE123C", "#1D4ED8", "#FBF3DC"
PLUS, MINUS = "#0F6868", "#B45309"
HERE = Path(__file__).resolve().parents[2] / "data/B3/path-round-the-bead/extract"
BEND = 0.332                                     # nm for a pair


def coil(k, long=2.0, high=0.42, n=480, turn=0.12):
    """The axis of a closed ring that passes over itself k times, as points (x, y, z). For missing turns the halves wind to the right."""
    t = np.linspace(0, 2 * math.pi, n, endpoint=False) + 0.013
    if k == 0:
        return np.stack([0.62 * long * np.cos(t), 0.5 * long * np.sin(t), 0 * t], axis=1)
    m = k + 1
    return np.stack([long * np.cos(t), high * np.sin(m * t) * (1 + turn * np.cos(t) ** 2), 0.4 * np.sin(t) * np.cos(m * t)], axis=1)


def ring_of(k, length=9.0, high=0.42):
    """coil(k) with a given length of its line, so that rings with more crossings are slimmer and not longer."""
    a, b = 0.3, length
    for _ in range(40):
        m = (a + b) / 2
        p = coil(k, m, high)[:, :2]
        if np.linalg.norm(np.roll(p, -1, axis=0) - p, axis=1).sum() > length:
            b = m
        else:
            a = m
    return coil(k, a, high)


def way(c, p, k, at, ink=DNA, size=0.16):
    """A head of an arrow on a line at its point k, in the direction of the points."""
    a, b = np.array(at(p[k % len(p)][:2])), np.array(at(p[(k + 3) % len(p)][:2]))
    u = (b - a) / np.linalg.norm(b - a)
    n = np.array([-u[1], u[0]])
    c.polygon([a + 1.5 * size * u, a - 0.6 * size * u + size * n, a - 0.6 * size * u - size * n], fill=ink, color="white", width=0.6)


def signs(c, marks, far=0.36, ways=None):
    """+1 or -1 beside each crossing. ways gives for a crossing the direction in which its sign stands, in degrees."""
    for k, (*_, spot, s) in enumerate(marks):
        t = math.radians((ways or {}).get(k, 90))
        x, y = spot[0] + far * math.cos(t), spot[1] + far * math.sin(t)
        c.text((x, y), "$+1$" if s > 0 else "$-1$", color=PLUS if s > 0 else MINUS, gap=0)


def crossings(curves):
    """The places where the lines cross in the picture: (i, a, j, b, point, sign), with i over j; a and b are the numbers of the pieces."""
    out = []
    for i, p in enumerate(curves):
        for j, q in enumerate(curves):
            if j < i:
                continue
            p2, q2 = np.roll(p, -1, axis=0), np.roll(q, -1, axis=0)
            for a in range(len(p)):
                d = p2[a] - p[a]
                e = q2 - q
                den = d[0] * e[:, 1] - d[1] * e[:, 0]
                w = q - p[a]
                with np.errstate(divide="ignore", invalid="ignore"):
                    s = (w[:, 0] * e[:, 1] - w[:, 1] * e[:, 0]) / den
                    u = (w[:, 0] * d[1] - w[:, 1] * d[0]) / den
                for b in np.nonzero((s >= 0) & (s < 1) & (u >= 0) & (u < 1))[0]:
                    if i == j and (b <= a + 1 or (a == 0 and b == len(p) - 1)):
                        continue
                    za, zb = p[a][2] + s[b] * d[2], q[b][2] + u[b] * e[b][2]
                    over = za > zb
                    o, v = (d, e[b]) if over else (e[b], d)
                    sign = 1 if o[0] * v[1] - o[1] * v[0] > 0 else -1
                    spot = (p[a] + s[b] * d)[:2]
                    out.append((i, a, j, int(b), spot, sign) if over else (j, int(b), i, a, spot, sign))
    return out


def tangle(c, curves, at=lambda p: p, width=2.4, gap=0.17, core=None):
    """Closed lines [(points, ink), ...] with the lower one broken at each crossing. at brings a point of the drawing to the page."""
    pts = [np.array([[*at(p[:2]), p[2]] for p in q]) for q, _ in curves]
    marks = crossings(pts)
    for i, (_, ink) in enumerate(curves):
        p = pts[i]
        hide = np.zeros(len(p), bool)
        for _, _, j, b, spot, _ in marks:
            if j != i:
                continue
            for way in (1, -1):
                k = b if way < 0 else b + 1
                while np.hypot(*(p[k % len(p)][:2] - spot)) < gap:
                    hide[k % len(p)] = True
                    k += way
        first = int(np.argmax(hide)) if hide.any() else 0
        order = [(first + k) % len(p) for k in range(len(p) + 1)]
        run = []
        for k in [*order, None]:
            if k is not None and not hide[k]:
                run.append(tuple(p[k][:2]))
                continue
            if len(run) > 1:
                c.path(run, color=ink, width=width)
                if core:
                    c.path(run, color=core, width=0.35 * width)
            run = []
    return marks


def band(c, pts, at, wide=0.42, edges=(RED, BLUE), pale=PAPER, closed=True):
    """A ribbon that lies flat: its middle line is pts (x, y, z). The pieces are painted from below to above."""
    p = np.array([[*at(q[:2]), q[2]] for q in pts])
    q = np.roll(p, -1, axis=0) if closed else p[1:]
    d = (np.roll(p, -1, axis=0) - np.roll(p, 1, axis=0))[:, :2] if closed else np.gradient(p[:, :2], axis=0)
    n = np.stack([-d[:, 1], d[:, 0]], axis=1) / np.linalg.norm(d, axis=1)[:, None] * wide / 2
    m = np.roll(n, -1, axis=0) if closed else n[1:]
    for k in sorted(range(len(q)), key=lambda k: p[k][2]):
        a, b, e, f = p[k][:2] + n[k], q[k][:2] + m[k], q[k][:2] - m[k], p[k][:2] - n[k]
        s = 0.94                                 # the paper ends under its edges and does not hide them
        c.polygon([p[k][:2] + s * n[k], q[k][:2] + s * m[k], q[k][:2] - s * m[k], p[k][:2] - s * n[k]], fill=pale, color=pale, width=0.3)
        c.segment(a, b, color=edges[0], width=1.4)
        c.segment(f, e, color=edges[1], width=1.4)


def turned_strip(c, x, y, long, wide, turns, edges=(RED, BLUE), n=160):
    """A strip whose right end was turned round `turns` times, from the side."""
    u = np.linspace(0, 1, n + 1)
    calm = np.clip((u - 0.12) / 0.76, 0, 1)
    a = 2 * math.pi * turns * calm
    up, deep = wide / 2 * np.cos(a), np.sin(a)
    for k in range(n):
        quad = [(x + long * u[k], y + up[k]), (x + long * u[k + 1], y + up[k + 1]), (x + long * u[k + 1], y - up[k + 1]), (x + long * u[k], y - up[k])]
        c.polygon(quad, fill=PAPER, color=PAPER, width=0.4)
    for s, ink in sorted(((1, edges[0]), (-1, edges[1]))):
        c.path([(x + long * v, y + s * w) for v, w in zip(u, up, strict=True)], color=ink, width=1.4)
    # the edge that lies in front is drawn once more over the other one
    for s, ink in ((1, edges[0]), (-1, edges[1])):
        run = []
        for v, w, z in [*zip(u, up, deep, strict=True), (None, None, -s)]:
            if z * s > 0.02:
                run.append((x + long * v, y + s * w))
            elif run:
                if len(run) > 1:
                    c.path(run, color="white", width=2.6)
                    c.path(run, color=ink, width=1.4)
                run = []


def bead(c, x, y, r=0.5, ink=PROTEIN, thread=DNA, turn=0.0, width=2.0, tails=False):
    """A bead with almost two turns of thread to the left, seen from the side with its axis upright (turn = 0)."""
    co, si = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    def at(u, v):
        return x + r * (u * co - v * si), y + r * (u * si + v * co)
    def way(a, b, n=24):
        """The thread between two angles; the front runs from the upper left to the lower right."""
        out = []
        for k in range(n + 1):
            t = a + (b - a) * k / n
            out.append((at(1.06 * math.sin(t), 0.62 - 0.36 * t / math.pi), math.cos(t)))
        return out
    back = [w[0] for w in way(math.pi / 2, 3 * math.pi / 2)]
    c.path(back, color=tint(thread, 0.55), width=width)
    c.path([at(math.cos(t) * abs(math.cos(t)) ** -0.35 if abs(math.cos(t)) > 1e-6 else 0, 0.62 * math.sin(t) * abs(math.sin(t)) ** -0.35 if abs(math.sin(t)) > 1e-6 else 0) for t in np.linspace(0, 2 * math.pi, 60)],
           color=ink, width=0.9, closed=True, fill=tint(ink, 0.72))
    for a, b in ((-math.pi / 2, math.pi / 2), (3 * math.pi / 2, 5 * math.pi / 2)):
        c.path([w[0] for w in way(a, b)], color=thread, width=width)
    return at


def path():
    """The tables of the data set: phosphorus (strand, number, x, y, z), pairs (number, x, y, z), protein (chain, number, name, x, y, z)."""
    out = []
    for name, words in (("phosphorus", 2), ("pairs", 1), ("protein", 3)):
        rows = list(csv.reader((HERE / f"{name}.csv").open()))[1:]
        out.append([(*r[:words], *map(float, r[words:])) for r in rows])
    return out


__all__ = ["BEND", "BLUE", "EDGE", "MINUS", "PAPER", "PLUS", "RED", "band", "bead", "coil", "crossings", "path", "ring_of", "signs", "tangle", "turned_strip", "way"]
