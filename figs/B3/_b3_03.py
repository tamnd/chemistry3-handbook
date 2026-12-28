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
from _b3_02 import seen

RED, BLUE, PAPER = "#BE123C", "#1D4ED8", "#FBF3DC"
SECOND = "#6D8FD8"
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
            out.append((at(1.06 * math.sin(t), 0.3 * (1 - t / math.pi)), math.cos(t)))
        return out
    back = [w[0] for w in way(math.pi / 2, 3 * math.pi / 2)]
    c.path(back, color=tint(thread, 0.55), width=width)
    c.path([at(math.cos(t) * abs(math.cos(t)) ** -0.35 if abs(math.cos(t)) > 1e-6 else 0, 0.62 * math.sin(t) * abs(math.sin(t)) ** -0.35 if abs(math.sin(t)) > 1e-6 else 0) for t in np.linspace(0, 2 * math.pi, 60)],
           color=ink, width=0.9, closed=True, fill=tint(ink, 0.72))
    for a, b in ((-math.pi / 2, math.pi / 2), (3 * math.pi / 2, 5 * math.pi / 2)):
        c.path([w[0] for w in way(a, b)], color=thread, width=width)
    return at


def pair_marks(c, x, y, top, up=(), down=(), old="", w=0.52, h=0.56):
    """A short double strand as fields with letters; (x, y) is its middle. up and down are the numbers of the letters with a methyl group, counted from the left on the page.
    old names the strands from before the copying: "t" the upper one, "b" the lower one; the others are pale."""
    low = "".join({"A": "T", "T": "A", "G": "C", "C": "G"}[a] for a in top)
    x0 = x - len(top) * w / 2
    for letters, s, marks, name in ((top, 1, up, "t"), (low, -1, down, "b")):
        for k, a in enumerate(letters):
            u, v = x0 + k * w, y + 0.03 * s
            c.polygon([(u, v), (u + w, v), (u + w, v + s * h), (u, v + s * h)], fill=tint(DNA, 0.62 if name in old else 0.92), color=DNA, width=0.8)
            c.text((u + w / 2, v + s * h / 2), r"\strut " + a, color="ink", gap=0)
            if k in marks:
                c.segment((u + w / 2, v + s * h), (u + w / 2, v + s * (h + 0.16)), color=RED, width=1.4)
                c.circle((u + w / 2, v + s * (h + 0.28)), 0.13, fill=RED, color="white", width=0.5)


def path():
    """The tables of the data set: phosphorus (strand, number, x, y, z), pairs (number, x, y, z), protein (chain, number, name, x, y, z)."""
    out = []
    for name, words in (("phosphorus", 2), ("pairs", 1), ("protein", 3)):
        rows = list(csv.reader((HERE / f"{name}.csv").open()))[1:]
        out.append([(*r[:words], *map(float, r[words:])) for r in rows])
    return out


def heap(o, r, n, step, seed, stiff=0.35, high=1.0):
    """A thread of n steps that stays inside an oval round o, as points. It bends back when it comes near the edge."""
    rng = np.random.default_rng(seed)
    p, a, out = np.zeros(2), rng.uniform(0, 6.28), []
    for _ in range(n):
        out.append((o[0] + p[0], o[1] + high * p[1]))
        a += rng.normal(0, math.sqrt(2 * step / stiff))
        far = np.linalg.norm(p) / r
        if far > 0.6:
            home = math.atan2(-p[1], -p[0])
            a += (0.55 * min(1, (far - 0.6) / 0.3)) * math.atan2(math.sin(home - a), math.cos(home - a))
        q = p + step * np.array([math.cos(a), math.sin(a)])
        p = q if np.linalg.norm(q) < r else q * r / np.linalg.norm(q)
    return out


def loop(x, y, r, turn=90, foot=14, n=60):
    """A loop with its foot at (x, y); turn is the direction in which it stands, in degrees."""
    a = math.radians(turn)
    m = (x + r * math.cos(a), y + r * math.sin(a))
    return [(m[0] + r * math.cos(b), m[1] + r * math.sin(b)) for b in (a + math.pi + math.radians(foot + (360 - 2 * foot) * k / n) for k in range(n + 1))]


def real_bead(c, o, scale, turn, tilt):
    """All pieces from back to front: units of protein, strands with their atoms, and a bar for each pair."""
    threads, _, protein = path()
    at, all_ = seen(o, scale, turn, tilt), []
    for *_, x, y, z in protein:
        p = at((x, y, z))
        all_.append((p[2], "unit", p))
    strand = {s: {int(n): np.array([x, y, z]) for t, n, x, y, z in threads if t == s} for s in "IJ"}
    for s, ink in (("I", DNA), ("J", SECOND)):
        q = strand[s]
        for n in q:
            if n + 1 in q:
                a, b = at(q[n]), at(q[n + 1])
                all_.append(((a[2] + b[2]) / 2, "line", (a, b, (ink, 0), 2.6)))
    for n, a in strand["I"].items():
        b = strand["J"].get(-n)
        if b is not None:
            p, q = at(a), at(b)
            m = tuple((u + v) / 2 for u, v in zip(p, q, strict=True))
            all_.append((p[2] * 0.75 + q[2] * 0.25, "line", (p, m, (DNA, 0.55), 0.9)))
            all_.append((p[2] * 0.25 + q[2] * 0.75, "line", (m, q, (SECOND, 0.45), 0.9)))
    low, high = min(e[0] for e in all_), max(e[0] for e in all_)
    for z, kind, e in sorted(all_, key=lambda e: e[0]):
        far = 0.45 * (high - z) / (high - low)
        if kind == "unit":
            c.circle(e[:2], 0.24 * scale, fill=tint(PROTEIN, 0.52 + 0.8 * far), color=tint(PROTEIN, 0.3 + far), width=0.3)
        else:
            a, b, (ink, pale), w = e
            if w > 2:
                c.segment(a[:2], b[:2], color="white", width=w + 1.4)
            c.segment(a[:2], b[:2], color=tint(ink, 1 - (1 - pale) * (1 - far)), width=w)


__all__ = ["BEND", "BLUE", "EDGE", "MINUS", "PAPER", "PLUS", "RED", "band", "bead", "coil", "crossings", "pair_marks", "heap", "loop", "path", "real_bead", "ring_of", "signs", "tangle", "turned_strip", "way"]
