#!/usr/bin/env python3
"""The test surface of Müller and Brown: its valleys and passes, and walks on it. For Chapters 4 and 5 of volume Q2.

usage:
  python fetch.py --check     compute the tables again and compare them with extract/. Only the standard library, no network, some seconds
  python fetch.py --make      compute the tables and write them
"""

import csv
import io
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# Four hills and hollows: height, and the numbers a, b, c, x0, y0 of A exp(a (x-x0)^2 + b (x-x0)(y-y0) + c (y-y0)^2)
TERMS = ((-200, -1, 0, -10, 1, 0), (-100, -1, 0, -10, 0, 0.5), (-170, -6.5, 11, -6.5, -0.5, 1.5), (15, 0.7, 0.6, 0.7, -1, 1))
NEAR = {"deep valley": (-0.55, 1.4), "right valley": (0.6, 0.03), "middle valley": (-0.05, 0.47), "high pass": (-0.82, 0.62), "low pass": (0.21, 0.29)}
END = 1e-3                              # a walk stops when the slope is smaller than this
FACTORS = (0.0001, 0.0002, 0.0003, 0.0004, 0.00045, 0.0005, 0.0006, 0.0008)
STARTS = ((-1.0, 0.8), (-0.75, 0.55), (0.0, 1.5), (0.5, 0.5), (1.0, 1.0))


def surface(x, y):
    """Height, the two slopes and the three curvatures xx, xy, yy."""
    e = gx = gy = xx = xy = yy = 0.0
    for t, a, b, c, x0, y0 in TERMS:
        u, v = x - x0, y - y0
        w = t * math.exp(a * u * u + b * u * v + c * v * v)
        p, q = 2 * a * u + b * v, b * u + 2 * c * v
        e, gx, gy = e + w, gx + w * p, gy + w * q
        xx, xy, yy = xx + w * (p * p + 2 * a), xy + w * (p * q + b), yy + w * (q * q + 2 * c)
    return e, gx, gy, xx, xy, yy


def bends(x, y):
    """The two curvatures along the main directions, the smaller one first."""
    xx, xy, yy = surface(x, y)[3:]
    mean, far = (xx + yy) / 2, math.hypot((xx - yy) / 2, xy)
    return mean - far, mean + far


def newton(x, y):
    for _ in range(50):
        _, gx, gy, xx, xy, yy = surface(x, y)
        d = xx * yy - xy * xy
        x, y = x - (yy * gx - xy * gy) / d, y - (xx * gy - xy * gx) / d
    return x, y


def fixed(x, y, factor, most=1000):
    """Steps of factor times slope, downhill."""
    path = [(x, y)]
    while len(path) <= most:
        _, gx, gy, *_ = surface(x, y)
        if math.hypot(gx, gy) < END:
            return path, True
        x, y = x - factor * gx, y - factor * gy
        path.append((x, y))
    return path, False


def search(x, y):
    """Along the slope; the first length is 0.001 times the slope, and it is halved until the height falls enough."""
    path = [(x, y)]
    while len(path) <= 5000:
        e, gx, gy, *_ = surface(x, y)
        g2 = gx * gx + gy * gy
        if math.sqrt(g2) < END:
            return path, True
        t = 0.001
        while surface(x - t * gx, y - t * gy)[0] > e - 1e-4 * t * g2:
            t /= 2
        x, y = x - t * gx, y - t * gy
        path.append((x, y))
    return path, False


def learned(x, y):
    """The curvature is learned from the change of the slope (BFGS). h is the guess of the inverse of the curvature; no step is longer than 0.2."""
    path, guesses = [(x, y)], []
    a, b, d = 0.001, 0.0, 0.001
    e, gx, gy, *_ = surface(x, y)
    while len(path) <= 500:
        if math.hypot(gx, gy) < END:
            return path, True, guesses
        guesses.append((a, b, d))
        sx, sy = -(a * gx + b * gy), -(b * gx + d * gy)
        n = math.hypot(sx, sy)
        if n > 0.2:
            sx, sy = sx * 0.2 / n, sy * 0.2 / n
        t = 1.0
        while surface(x + t * sx, y + t * sy)[0] > e + 1e-4 * t * (gx * sx + gy * sy) and t > 1e-8:
            t /= 2
        sx, sy = t * sx, t * sy
        x, y = x + sx, y + sy
        e, hx, hy, *_ = surface(x, y)
        yx, yy = hx - gx, hy - gy
        gx, gy = hx, hy
        path.append((x, y))
        ys = yx * sx + yy * sy
        if ys > 1e-12:
            wx, wy = a * yx + b * yy, b * yx + d * yy
            k = (1 + (yx * wx + yy * wy) / ys) / ys
            a, b, d = a + k * sx * sx - 2 * wx * sx / ys, b + k * sx * sy - (wx * sy + wy * sx) / ys, d + k * sy * sy - 2 * wy * sy / ys
    return path, False, guesses


def valley(x, y):
    """The valley that is nearest to a place."""
    names = [n for n in NEAR if "valley" in n]
    return min(names, key=lambda n: math.dist(NEAR[n], (x, y)))


def tables():
    out = {"constants": [["A", "a", "b", "c", "x0", "y0"]] + [list(t) for t in TERMS]}
    out["places"] = [["place", "x", "y", "height", "smaller_curvature", "larger_curvature"]]
    for name, near in NEAR.items():
        x, y = newton(*near)
        out["places"].append([name, "%.4f" % x, "%.4f" % y, "%.3f" % surface(x, y)[0], *("%.1f" % b for b in bends(x, y))])
    out["walks"] = [["start_x", "start_y", "rule", "steps", "end_x", "end_y", "end"]]
    out["paths"] = [["start_x", "start_y", "rule", "step", "x", "y", "height"]]
    for s in STARTS:
        for rule, walk in (("fixed", lambda x, y: fixed(x, y, 0.0002)), ("search", search), ("learned", lambda x, y: learned(x, y)[:2])):
            path, done = walk(*s)
            out["walks"].append([*s, rule, len(path) - 1, *("%.4f" % v for v in path[-1]), valley(*path[-1]) if done else "not settled"])
            out["paths"] += [[*s, rule, i, "%.5f" % p[0], "%.5f" % p[1], "%.3f" % surface(*p)[0]] for i, p in enumerate(path)]
    out["factors"] = [["start_x", "start_y", "factor", "steps", "end"]]
    for f in FACTORS:
        path, done = fixed(-0.75, 0.8, f)
        out["factors"].append([-0.75, 0.8, f, len(path) - 1, valley(*path[-1]) if done else "not settled"])
    out["guesses"] = [["step", "xx", "xy", "yy"]]
    for i, (a, b, d) in enumerate(learned(-1.0, 0.8)[2]):
        det = a * d - b * b
        out["guesses"].append([i, "%.1f" % (d / det), "%.1f" % (-b / det), "%.1f" % (a / det)])
    # Every place of a grid is a start: letters D, M and R name the valley where the learned walk ends
    out["basins"] = [["y"] + ["%.2f" % (-1.5 + 0.05 * i) for i in range(55)]]
    for j in range(45):
        y = -0.2 + 0.05 * j
        row = []
        for i in range(55):
            path, done, _ = learned(-1.5 + 0.05 * i, y)
            row.append(valley(*path[-1])[0].upper() if done else "-")
        out["basins"].append(["%.2f" % y] + row)
    return out


def text(rows):
    f = io.StringIO()
    csv.writer(f, lineterminator="\n").writerows(rows)
    return f.getvalue()


def check(out):
    for name, rows in out.items():
        with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8", newline="") as f:
            old = list(csv.reader(f))
        new = list(csv.reader(io.StringIO(text(rows))))
        assert len(old) == len(new), name
        for a, b in zip(old, new):
            for p, q in zip(a, b):
                assert p == q or abs(float(p) - float(q)) <= 2 * 10.0 ** -len(p.partition(".")[2]), (name, a, b)
    # The slopes and the curvatures against differences of heights
    h = 1e-5
    for x, y in STARTS:
        e, gx, gy, xx, xy, yy = surface(x, y)
        assert abs((surface(x + h, y)[0] - surface(x - h, y)[0]) / 2 / h - gx) < 1e-3 and abs((surface(x, y + h)[0] - surface(x, y - h)[0]) / 2 / h - gy) < 1e-3
        assert abs((surface(x + h, y)[1] - surface(x - h, y)[1]) / 2 / h - xx) < 1e-2 and abs((surface(x + h, y)[2] - surface(x - h, y)[2]) / 2 / h - xy) < 1e-2
    count = {}
    for row in out["basins"][1:]:
        for c in row[1:]:
            count[c] = count.get(c, 0) + 1
    print("muller-brown: all tables right; ends of the grid", count)


if __name__ == "__main__":
    result = tables()
    if "--make" in sys.argv:
        for name, rows in result.items():
            with open(os.path.join(HERE, "extract", name + ".csv"), "w", encoding="utf-8", newline="") as f:
                f.write(text(rows))
    check(result)
