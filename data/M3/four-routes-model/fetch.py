"""Make the four pictures of the data lab of M3 Chapter 11 and count on them.

Nothing is fetched here: all four pictures are invented, and no piece of alumina looks like this. A program puts starts in a field of
60 by 32 micrometres, and the grain of a start is all that lies nearer to it than to any other start. Then it puts pores on the
corners of the grains (picture A), one wide hole (picture C) or rows of flat pores (picture D). Picture B is one crystal.

usage:
  python3 -I fetch.py --check   make all again and compare it with the files of extract/
  python3 -I fetch.py --write   the same, and write the files of extract/

Date of the first run: 2026-12-28.
"""

import csv
import io
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W, H = 60.0, 32.0                                       # the field of each picture, in micrometres
LEVEL, UPRIGHT = (10.0, 21.0), (10.0, 20.0, 30.0, 40.0, 50.0)      # the heights of the level lines, the places of the upright ones
NET = [(3.0 + 6.0 * i, 1.6 + 3.2 * j) for j in range(10) for i in range(10)]


# The functions below are the same as in figs/M3/_micro.py, so this folder stands without the figures.
def clip(poly, a, b, c):
    """The part of a polygon with a x + b y <= c."""
    out = []
    for i, p in enumerate(poly):
        q = poly[(i + 1) % len(poly)]
        u, v = a * p[0] + b * p[1] - c, a * q[0] + b * q[1] - c
        if u <= 0:
            out.append(p)
        if u * v < 0:
            t = u / (u - v)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def cells(seeds, w, h):
    """The Voronoi cell of each seed in the box from 0 to w and 0 to h."""
    res = []
    for i, (x, y) in enumerate(seeds):
        poly = [(0, 0), (w, 0), (w, h), (0, h)]
        for d, j in sorted((math.dist((x, y), s), j) for j, s in enumerate(seeds) if j != i):
            if not poly or d / 2 > max(math.dist((x, y), p) for p in poly):
                break
            u, v = seeds[j]
            poly = clip(poly, u - x, v - y, (u * u + v * v - x * x - y * y) / 2)
        res.append(poly)
    return res


def area(poly):
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1]))) / 2


def starts(n, w, h, seed, near=0.7):
    """n seeds that keep a distance: near = 1 would be nearly a regular pattern."""
    r, res, gap = random.Random(seed), [], near * math.sqrt(w * h / n)
    while len(res) < n:
        p = (r.uniform(0, w), r.uniform(0, h))
        if all(math.dist(p, s) > gap for s in res):
            res.append(p)
        else:
            gap *= 0.9995
    return res


def at(seeds, x, y):
    """The number of the grain in which a point lies."""
    return min(range(len(seeds)), key=lambda i: (seeds[i][0] - x) ** 2 + (seeds[i][1] - y) ** 2)


def powder():
    """A: small round grains with a pore on many of their corners."""
    seeds = starts(84, W, H, 11)
    r = random.Random(4)
    corners = sorted({(round(x, 3), round(y, 3)) for p in cells(seeds, W, H) for x, y in p if 0.5 < x < W - 0.5 and 0.5 < y < H - 0.5})
    pores = []
    for x, y in corners:
        if r.random() < 0.62:
            s = r.uniform(0.75, 1.45)
            pores.append((x, y, s, s))
    return seeds, pores


def poured():
    """C: a skin of small grains at the upper edge, long grains below it, round ones in the middle of the piece."""
    r = random.Random(8)
    seeds = [(3.0 * i + 1.5 + r.uniform(-0.6, 0.6), 30.9 + r.uniform(-0.4, 0.4)) for i in range(20)]
    seeds += [(4.0 * i + 2.0 + r.uniform(-0.6, 0.6), 24.0 + r.uniform(-0.6, 0.6)) for i in range(15)]
    seeds += [(12.0 * i + 6.0 + r.uniform(-1.5, 1.5), 3.5 + r.uniform(-1.0, 1.0)) for i in range(5)]
    return seeds, [(34.0, 4.4, 4.6, 1.7)]


def printed():
    """D: grains that are longer in the direction of building, and flat pores in rows between the layers."""
    r = random.Random(21)
    seeds = [(3.75 * i + 1.9 + r.uniform(-0.7, 0.7), 24.0 * j + 4.0 + 12.0 * (i % 2) + r.uniform(-2.0, 2.0)) for i in range(16) for j in range(2)]
    pores = [(8.6 * i + 4.0 + 2.9 * j + r.uniform(-1.5, 1.5), 8.0 * (j + 1), r.uniform(1.2, 2.0), 0.42) for j in range(3) for i in range(7)]
    return [(x, y) for x, y in seeds if y < H], [p for p in pores if 2.4 < p[0] < W - 2.4]


PICTURES = {"A": powder, "B": lambda: ([(30.0, 16.0)], []), "C": poured, "D": printed}


def hole(pores, x, y):
    return any(((x - u) / a) ** 2 + ((y - v) / b) ** 2 <= 1 for u, v, a, b in pores)


def crossed(seeds, pores, points):
    """Borders on a line of points. A pore between two grains counts as one border, and so does a pore inside a grain."""
    n, old, empty = 0, None, False
    for x, y in points:
        if hole(pores, x, y):
            empty = True
            continue
        new = at(seeds, x, y)
        if old is not None and (new != old or empty):
            n += 1
        old, empty = new, False
    return n


def count(seeds, pores):
    level = sum(crossed(seeds, pores, [(W * k / 3000, y) for k in range(3001)]) for y in LEVEL)
    upright = sum(crossed(seeds, pores, [(x, H * k / 2000) for k in range(2001)]) for x in UPRIGHT)
    hits = sum(hole(pores, x, y) for x, y in NET)
    true = sum(hole(pores, W * (i + 0.5) / 600, H * (j + 0.5) / 320) for i in range(600) for j in range(320)) / 192000
    return level, upright, hits, true


def table(rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def make():
    a, b, c = [("picture", "x_um", "y_um")], [("picture", "x_um", "y_um", "half_width_um", "half_height_um")], [
        ("picture", "borders_on_120_um_level", "borders_on_160_um_upright", "points_of_100_on_pores", "share_of_pores")]
    for k, f in PICTURES.items():
        seeds, pores = f()
        a += [(k, f"{x:.3f}", f"{y:.3f}") for x, y in seeds]
        b += [(k, f"{x:.3f}", f"{y:.3f}", f"{u:.3f}", f"{v:.3f}") for x, y, u, v in pores]
        level, upright, hits, true = count(seeds, pores)
        c.append((k, level, upright, hits, f"{true:.3f}"))
    return {"starts.csv": table(a), "pores.csv": table(b), "counts.csv": table(c)}


def main():
    faults = []
    for name, text in make().items():
        path = HERE / "extract" / name
        if "--write" in sys.argv:
            path.write_text(text)
        elif not path.exists() or path.read_text() != text:
            faults.append(f"{name} is not what the program makes")
    print((HERE / "extract" / "counts.csv").read_text().strip())
    print("\n".join(faults) or "all numbers agree")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
