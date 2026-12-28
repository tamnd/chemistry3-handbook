#!/usr/bin/env python3
"""How many CO bands a shape can show, counted by a model of springs and compared with the table of F7, Chapter 9.

usage:
  python3 -I fetch.py            work everything out and compare with extract/ (--check does the same)
  python3 -I fetch.py --write    the same, and write the files of extract/

The model: each CO is one spring with one arrow, its dipole, that points away from the metal. Two CO at 90 degrees pull at each other with a
weak spring h, two CO across from each other with 2 h. The program finds the motions in which all CO swing with one frequency. It adds the arrows of
each motion: the square of the sum is the strength in the infrared. It adds the arrows laid on themselves: a sum that is not zero lets a
motion appear in the Raman spectrum. For the count, a CO beside a neighbour L leans by 3 degrees as far as the symmetry allows it, because at
exactly 90 degrees a band that is allowed can have the strength zero. The two counts must be those that the symmetry gives in F7, Chapter 9, typed here by hand.
The springs of the bare model are free numbers. For the spectra of three CO they are fitted to the two bands of molybdenum with three CO and
three triphenylphosphine, 1934 and 1835. The program needs no network and no other package.
"""

import csv
import io
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
x, y, z = (-1, 0, 0), (0, -1, 0), (0, 0, -1)
S = 1 / math.sqrt(3)
# shape | the ways of its CO | rows of the motions | infrared | Raman; the last three from F7, Chapter 9
SHAPES = [("M(CO)6", (X, x, Y, y, Z, z), "A1g + Eg + T1u", 1, 2), ("M(CO)5L", (X, x, Y, y, Z), "2 A1 + B1 + E", 3, 4),
          ("trans-M(CO)4L2", (X, x, Y, y), "A1g + B1g + Eu", 1, 2), ("cis-M(CO)4L2", (X, Y, Z, z), "2 A1 + B1 + B2", 4, 4),
          ("fac-M(CO)3L3", (X, Y, Z), "A1 + E", 2, 2), ("mer-M(CO)3L3", (X, Z, z), "2 A1 + B2", 3, 3),
          ("M(CO)4", ((S, S, S), (-S, -S, S), (S, -S, -S), (-S, S, -S)), "A1 + T2", 1, 2)]


def leaning(ways, by=3.0):
    """Each CO that has another one across from it leans along the sum of all CO, if there is one. The symmetry stays."""
    whole = [sum(w[k] for w in ways) for k in range(3)]
    far = math.sqrt(sum(p * p for p in whole))
    if far < 1e-9:
        return ways
    push = [math.tan(math.radians(by)) * p / far for p in whole]
    out = []
    for w in ways:
        d = [p + q for p, q in zip(w, push)] if any(dot(w, b) < -0.99 for b in ways) or len(ways) == 3 else list(w)
        n = math.sqrt(dot(d, d))
        out.append(tuple(p / n for p in d))
    return tuple(out)


def dot(a, b):
    return sum(p * q for p, q in zip(a, b))


def matrix(ways, near, across, h):
    """near: the spring of a CO with a neighbour L or nothing across from it; across: with another CO across."""
    n = len(ways)
    opposite = [any(dot(a, b) < -0.99 for b in ways) for a in ways]
    return [[(across if opposite[i] else near) if i == j else (2 * h if dot(ways[i], ways[j]) < -0.99 else h) for j in range(n)] for i in range(n)]


def motions(m):
    """Values and vectors of a symmetric matrix, by the turns of Jacobi, from the highest value down."""
    n = len(m)
    a, v = [r[:] for r in m], [[float(i == j) for j in range(n)] for i in range(n)]
    for _ in range(100):
        big = max((abs(a[i][j]), i, j) for i in range(n) for j in range(i + 1, n))
        if big[0] < 1e-13:
            break
        for p in range(n):
            for q in range(p + 1, n):
                if abs(a[p][q]) < 1e-15:
                    continue
                t = 0.5 * math.atan2(2 * a[p][q], a[q][q] - a[p][p])
                c, s = math.cos(t), math.sin(t)
                for k in range(n):
                    a[k][p], a[k][q] = c * a[k][p] - s * a[k][q], s * a[k][p] + c * a[k][q]
                for k in range(n):
                    a[p][k], a[q][k] = c * a[p][k] - s * a[q][k], s * a[p][k] + c * a[q][k]
                for k in range(n):
                    v[k][p], v[k][q] = c * v[k][p] - s * v[k][q], s * v[k][p] + c * v[k][q]
    return sorted(((a[k][k], [v[i][k] for i in range(n)]) for k in range(n)), reverse=True)


def spectrum(ways, near, across, h):
    """One line for each frequency: value, how many motions share it, strength in the infrared, seen in the Raman spectrum."""
    out = []
    for value, vec in motions(matrix(ways, near, across, h)):
        arrow = [sum(c * w[k] for c, w in zip(vec, ways)) for k in range(3)]
        infrared = dot(arrow, arrow)
        raman = sum(sum(c * w[i] * w[j] for c, w in zip(vec, ways)) ** 2 for i in range(3) for j in range(3))
        if out and abs(out[-1][0] - value) < 1e-9:
            out[-1] = [value, out[-1][1] + 1, out[-1][2] + infrared, out[-1][3] + raman]
        else:
            out.append([value, 1, infrared, raman])
    return out


def tables():
    counts = [["shape", "co", "rows", "infrared", "raman", "infrared_by_the_model", "raman_by_the_model"]]
    for name, ways, words, infrared, raman in SHAPES:
        # the springs of CO across from L and across from CO differ; any two different numbers do
        got = spectrum(leaning(ways), 1.0, 1.05, 0.013)
        a, b = sum(g[2] > 1e-9 for g in got), sum(g[3] > 1e-9 for g in got)
        if (a, b) != (infrared, raman):
            raise SystemExit(f"{name}: the model gives {a} and {b}")
        counts.append([name, len(ways), words, infrared, raman, a, b])
    # springs in units of a band squared: near + 2 h = 1934^2, near - h = 1835^2
    h = (1934 ** 2 - 1835 ** 2) / 3
    near = 1835 ** 2 + h
    lines = [["shape", "stiffer_across_from_co", "band_per_cm", "motions", "strength_infrared"]]
    for name, share in (("fac-M(CO)3L3", 0), ("mer-M(CO)3L3", 2), ("mer-M(CO)3L3", 4), ("mer-M(CO)3L3", 6), ("cis-M(CO)4L2", 2),
                        ("trans-M(CO)4L2", 2)):
        ways = next(s[1] for s in SHAPES if s[0] == name)
        for value, n, strength, _ in spectrum(ways, near, near * (1 + share / 100), h):
            if strength < 1e-9:
                continue                                                # infrared light does not see this motion
            lines.append([name, f"{share} %", f"{math.sqrt(value):.0f}", n, f"{strength:.2f}"])
    # two CO: in step over against; three CO with three equal angles, which end at 120: in step over the pair of the others
    angles = [["angle_between_two_co", "strength_in_step_over_against", "for_three_co_in_step_over_the_pair"]]
    for t in (80, 85, 90, 95, 100, 105, 109.47, 120, 150, 180):
        c = math.cos(math.radians(t))
        angles.append([t, f"{(1 + c) / (1 - c):.2f}", f"{abs(1 + 2 * c) / (2 - 2 * c):.2f}" if t <= 120 else ""])
    return {"counts.csv": counts, "lines.csv": lines, "angles.csv": angles}


def main():
    bad = 0
    for name, table in tables().items():
        text = io.StringIO()
        csv.writer(text, lineterminator="\n").writerows(table)
        path = os.path.join(HERE, "extract", name)
        if "--write" in sys.argv:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text.getvalue())
        with open(path, encoding="utf-8") as f:
            if f.read() != text.getvalue():
                print(f"{name}: not the same as the calculation")
                bad = 1
    print("seven shapes: the springs give the counts of F7, Chapter 9")
    return bad


if __name__ == "__main__":
    sys.exit(main())
