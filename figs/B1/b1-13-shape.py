"""B1, Chapter 13, Section 5 and the summary: a ring of six atoms at three resolutions, ubiquitin with its blur, and five tools on one card.

The clouds are computed: the electrons of six carbon atoms (four Gauss terms of the International Tables) with all waves shorter than the
resolution left out, and with more blur for the coarse maps."""

import csv
import math
from pathlib import Path

import numpy as np
from _b1 import MINUS, PLUS, PROTEIN, badge, page, scalebar, tint
from _b1_13 import BLUE, GEL, GREY, band, bar, bead, body, diamond, words
from chb.figlib import FULL, figure

COLOURS = "real"
DATA = Path(__file__).resolve().parents[2] / "data/B1/ubiquitin-backbone/extract"
W = FULL * 2.54
A, B, C0 = (2.3100, 1.0200, 1.5886, 0.8650), (20.8439, 10.2075, 0.5687, 51.6512), 0.2156
RING = [(1.39 * math.cos(math.radians(a)), 1.39 * math.sin(math.radians(a))) for a in range(30, 390, 60)]
CASES = ((1.0, 8.0), (2.0, 20.0), (3.5, 60.0))      # resolution in angstrom and blur B in square angstrom


def cloud(r, res, blur):
    """The electrons of one carbon atom at the distance r, from waves down to the resolution."""
    s = np.linspace(1e-6, 1 / res, 300)
    f = sum(a * np.exp(-b * s * s / 4) for a, b in zip(A, B)) + C0
    k = 2 * np.pi * np.outer(np.atleast_1d(r), s)
    y = 4 * np.pi * s * s * f * np.exp(-blur * s * s / 4) * np.sinc(k / np.pi)
    return ((y[:, 1:] + y[:, :-1]) / 2 * np.diff(s)).sum(axis=1)


def contour(z, xs, ys, level):
    """The closed lines at one level of a table z[j][i], by marching squares."""
    step = {}
    nx, ny = len(xs), len(ys)

    def cut(p, q):
        (i, j), (k, m) = p, q
        t = (level - z[j, i]) / (z[m, k] - z[j, i])
        return (xs[i] + t * (xs[k] - xs[i]), ys[j] + t * (ys[m] - ys[j]))
    where = {}
    for j in range(ny - 1):
        for i in range(nx - 1):
            corners = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            up = [z[b, a] > level for a, b in corners]
            edges = []
            for e in range(4):
                if up[e] != up[(e + 1) % 4]:
                    p, q = sorted((corners[e], corners[(e + 1) % 4]))
                    where[p, q] = cut(p, q)
                    edges.append((p, q))
            for e, f in ((edges[0], edges[1]),) if len(edges) == 2 else ((edges[0], edges[1]), (edges[2], edges[3])) if len(edges) == 4 else ():
                step.setdefault(e, []).append(f)
                step.setdefault(f, []).append(e)
    out, seen = [], set()
    for e in step:
        if e in seen:
            continue
        loop, now, last = [], e, None
        while now not in seen:
            seen.add(now)
            loop.append(where[now])
            nxt = [f for f in step[now] if f != last and f not in seen]
            if not nxt:
                break
            last, now = now, nxt[0]
        out.append(loop)
    return out


def rings_at(res, blur, n=101, half=3.6):
    xs = np.linspace(-half, half, n)
    r = np.linspace(0, 8, 400)
    line = cloud(r, res, blur)
    x, y = np.meshgrid(xs, xs)
    z = sum(np.interp(np.hypot(x - a, y - b), r, line) for a, b in RING)
    return xs, z


@figure("b1-13-what-two-angstrom-means", size=(FULL, 2.2), kind="structure",
        alt="Three maps of the electrons in one flat ring of six carbon atoms, as lines of equal height. At 1.0 angstrom there are six separate hills. At 2.0 angstrom "
            "there is a ring with a hole in the middle. At 3.5 angstrom there is one round hill without a hole.")
def maps(c):
    page(c, FULL, 2.2)
    size = 0.58
    for k, (res, blur) in enumerate(CASES):
        x0, y0 = 2.3 + 4.45 * k, 2.5
        xs, z = rings_at(res, blur)
        top = z.max()
        mid, atom, bond = z[50, 50], np.interp(1.39, xs, z[:, 50]), z[50, 50 + round(1.39 * math.cos(math.radians(30)) / (xs[1] - xs[0]))]
        assert (bond < 0.75 * top and mid < 0.2 * top) if k == 0 else (0.75 * top < bond and mid < 0.75 * top) if k == 1 else mid > 0.95 * top, (k, mid / top, bond / top, atom / top)
        for i, level in enumerate((0.3, 0.45, 0.6, 0.75, 0.9)):
            for loop in contour(z, xs, xs, level * top):
                if len(loop) > 5:
                    c.path([(x0 + size * a, y0 + size * b) for a, b in loop], color=tint(BLUE, 0.55 - 0.12 * i), width=1.0, closed=True)
        for j in range(6):
            a, b = RING[j], RING[(j + 1) % 6]
            c.segment((x0 + size * a[0], y0 + size * a[1]), (x0 + size * b[0], y0 + size * b[1]), color="#B45309", width=1.1)
        for a in RING:
            c.circle((x0 + size * a[0], y0 + size * a[1]), 0.055, fill="#B45309", color=None)
        words(c, (x0, 5.2), f"{res} Å", "ink", "center", 0)
    scalebar(c, 0.35, 0.35, 2 * size, "2 Å")


def ramp(u):
    """Blue-green for a sharp place, orange for a blurred one."""
    lo, hi = np.array([0x0F, 0x68, 0x68]), np.array([0xEA, 0x58, 0x0C])
    t = min(max((u - 0.35) / 0.33, 0), 1)
    return "#" + "".join(f"{round(v):02X}" for v in lo + t * (hi - lo))


BLUR = (10.38, 9.07, 5.07, 4.68, 3.87, 6.12, 7.48, 14.15, 19.24, 18.74, 11.91, 9.85, 11.84, 9.63, 9.03, 11.5, 8.85, 7.08, 7.07, 6.28, 7.7, 6.01, 9.92, 11.81, 10.96, 5.53, 4.14,
        7.74, 7.9, 5.58, 8.67, 14.01, 14.0, 10.07, 6.29, 6.07, 9.18, 9.08, 14.96, 10.76, 3.87, 6.97, 3.51, 5.55, 4.7, 7.15, 11.68, 8.82, 7.18, 7.41, 11.9, 16.56, 11.77, 9.05,
        9.03, 8.29, 9.0, 7.91, 8.45, 13.94, 11.78, 15.52, 11.97, 10.94, 6.9, 3.8, 3.85, 4.17, 3.97, 6.26, 16.06, 25.83, 30.76, 35.33, 36.07, 36.19)


@figure("b1-13-what-a-file-leaves-out", size=(FULL, 3.0), kind="structure",
        alt="Left, the chain of ubiquitin as a line through its 76 residues. Most of it is blue-green, two loops are a little orange, and the last four residues at the free "
            "end are orange. A scale shows the blur from 0.35 to 0.68 angstrom. Right, three lines of bars: 602 atoms in the file and 629 hydrogen atoms that are not in it.")
def file(c):
    page(c, FULL, 3.0)
    with open(DATA / "backbone.csv", encoding="utf-8") as f:
        ca = np.array([[float(r[k]) for k in ("x_A", "y_A", "z_A")] for r in csv.DictReader(f) if r["atom"] == "CA"])
    assert len(ca) == len(BLUR) == 76
    p = ca - ca.mean(axis=0)
    tail = p[75] / np.linalg.norm(p[75])
    side = np.linalg.svd(p - np.outer(p @ tail, tail))[2][0]
    side -= (side @ tail) * tail
    side /= np.linalg.norm(side)
    q = np.stack([p @ tail, p @ side, p @ np.cross(tail, side)], axis=1)
    pts, val = [], []
    for i in range(75):
        a, b, d, e = q[max(i - 1, 0)], q[i], q[i + 1], q[min(i + 2, 75)]
        for t in np.linspace(0, 1, 8, endpoint=i == 74):
            pts.append(0.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t ** 3))
            val.append(math.sqrt((BLUR[i] * (1 - t) + BLUR[i + 1] * t) / (8 * math.pi ** 2)))
    pts = np.array(pts)
    s = 0.155
    x0, y0 = 3.75, 3.75
    lo, hi = pts[:, 2].min(), pts[:, 2].max()
    n = 4
    parts = [(pts[i:i + n + 1], val[i + n // 2]) for i in range(0, len(pts) - 1, n)]
    for seg, u in sorted(parts, key=lambda v: v[0][:, 2].mean()):
        z = (seg[:, 2].mean() - lo) / (hi - lo)
        flat = [(x0 + s * a, y0 + s * b) for a, b, _ in seg]
        c.path(flat, color="white", width=6.0)
        c.path(flat, color=ramp(u) if z > 0.45 else tint(ramp(u), 0.5 * (0.45 - z)), width=3.0)
    for i, t, pos in ((0, "1", "left"), (-1, "76", "above")):
        words(c, (x0 + s * pts[i, 0], y0 + s * pts[i, 1]), t, "ink", pos, 4)
    for k in range(24):
        x = 0.6 + 0.12 * k
        c.polygon([(x, 0.62), (x + 0.125, 0.62), (x + 0.125, 0.85), (x, 0.85)], fill=ramp(0.35 + 0.33 * (k + 0.5) / 24), color=None)
    words(c, (0.55, 0.3), "0.35", gap=0)
    words(c, (3.55, 0.3), "0.68 Å", pos="left", gap=0)
    words(c, (3.7, 0.72), "blur", gap=0)
    scalebar(c, 5.4, 0.62, s * 10, "10 Å")
    x, u = 8.9, 4.3 / 629
    for y, num, t, colour in ((5.9, 602, "atoms in the file", PROTEIN), (4.2, 629, "hydrogen atoms, not in it", GREY)):
        words(c, (x, y + 0.62), t, "ink", gap=0)
        bar(c, x, y - 0.25, num * u, 0.5, colour, tint(colour, 0.55) if colour == PROTEIN else "white")
        words(c, (x + 0.1, y), str(num), "ink", gap=0)
    words(c, (x, 3.12), "58 molecules of water", "ink", gap=0)
    for k in range(58):
        c.circle((x + 0.1 + 0.148 * (k % 29), 2.65 - 0.2 * (k // 29)), 0.05, fill="#7DB7E8", color=None)
    words(c, (x, 1.72), "movement: one number for each", "ink", gap=0)
    words(c, (x, 1.3), "atom. Its work: nothing.", "ink", gap=0)


@figure("b1-13-summary-tools", size=(FULL, 3.1), kind="drawing",
        alt="Five cards side by side. Sieve: asks for one property; does not part what is alike in it. Books: ask how much is left and how pure; do not say who the others are. "
            "Ladder: asks how long the chain is; does not say if it is one protein. Mass: asks how heavy; does not count well. Shape: asks where the atoms are; does not show "
            "movement.")
def tools(c):
    page(c, FULL, 3.1)
    cards = (("sieve", ["In which property", "does it differ?"], ["who is alike", "in it: they", "stay together"]),
             ("books", ["How much is left,", "and how pure?"], ["who the", "others are"]),
             ("ladder", ["How long is", "the chain?"], ["if it is one", "protein or two"]),
             ("mass", ["How heavy is it,", "whole and cut?"], ["how much of it", "there is"]),
             ("shape", ["Where are", "the atoms?"], ["how it moves,", "what it does"]))
    w, d = 2.56, 2.69
    for k, (name, asks, not_) in enumerate(cards):
        x = 0.08 + d * k
        m = x + w / 2
        c.rounded_rect(x, 0.1, x + w, 7.75, 0.12, fill="#F8FAFC", color="light", width=0.9)
        words(c, (m, 7.3), name, PROTEIN, "center", 0)
        for i, t in enumerate(asks):
            words(c, (m, 3.35 - 0.42 * i), t, "ink", "center", 0)
        c.segment((x + 0.3, 2.45), (x + w - 0.3, 2.45), color="light", width=0.8)
        words(c, (m, 2.05), "does not say", GREY, "center", 0)
        for i, t in enumerate(not_):
            words(c, (m, 1.55 - 0.42 * i), t, "mutedtext", "center", 0)
    y = 5.35
    m = 0.08 + w / 2
    bead(c, m - 0.55, y, 0.62)
    for a in (-40, 0, 40):
        badge(c, "minus", m - 0.55 + 0.62 * math.cos(math.radians(a)), y + 0.62 * math.sin(math.radians(a)), 0.13)
    body(c, "", m + 0.58, y, 0.42, PROTEIN)
    badge(c, "plus", m + 0.2, y, 0.13)
    m += d
    for i, (a, b) in enumerate(((1.0, 1.0), (0.42, 0.88), (0.2, 0.77), (0.06, 0.68))):
        bar(c, m - 0.95 + 0.5 * i, y - 0.85, 0.19, 1.7 * a, GREY, tint(GREY, 0.55), 0.6)
        bar(c, m - 0.75 + 0.5 * i, y - 0.85, 0.19, 1.7 * b, PROTEIN, tint(PROTEIN, 0.55), 0.6)
    c.segment((m - 1.0, y - 0.85), (m + 1.0, y - 0.85), color="ink", width=0.9)
    m += d
    c.polygon([(m - 0.75, y - 1.0), (m + 0.75, y - 1.0), (m + 0.75, y + 1.0), (m - 0.75, y + 1.0)], fill=GEL, color="#94A3B8", width=0.8)
    for i, h in enumerate((0.75, 0.62, 0.42, 0.2, -0.1, -0.35, -0.75)):
        band(c, m - 0.35, y + h, 0.5, 0.4, 0.07)
    band(c, m + 0.35, y - 0.22, 0.5, 0.8, 0.09)
    m += d
    c.segment((m - 1.0, y - 0.85), (m + 1.0, y - 0.85), color="ink", width=0.9)
    for a, h in ((-0.85, 0.3), (-0.6, 1.0), (-0.3, 1.65), (0.06, 1.4), (0.46, 0.75), (0.9, 0.25)):
        c.segment((m + a, y - 0.85), (m + a, y - 0.85 + h), color=PROTEIN, width=1.6)
    m += d
    size = 0.33
    xs, z = rings_at(*CASES[1])
    for i, level in enumerate((0.3, 0.5, 0.7, 0.9)):
        for loop in contour(z, xs, xs, level * z.max()):
            if len(loop) > 5:
                c.path([(m + size * a, y + size * b) for a, b in loop], color=tint(BLUE, 0.5 - 0.12 * i), width=0.9, closed=True)
    for j in range(6):
        a, b = RING[j], RING[(j + 1) % 6]
        c.segment((m + size * a[0], y + size * a[1]), (m + size * b[0], y + size * b[1]), color="#B45309", width=1.1)


_ = (MINUS, PLUS, diamond)
