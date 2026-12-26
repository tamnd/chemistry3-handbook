"""Compute the two valleys of iodine, the clouds of the bond and the weights of the bands, and write extract/computed-*.csv of data/P5/iodine-steps.

    python3 _p5_iodine_compute.py            writes the files
    python3 _p5_iodine_compute.py --check    compares them with the files that are here

It needs numpy. The constants are those of K. P. Huber and G. Herzberg in the WebBook of NIST (huberherzberg2026): for the
lowest state of I2 and for the upper state B, with the higher terms of the notes. The turning points of the swing come from
the levels and the turning constants (the method of Rydberg, Klein and Rees). Between them runs a smooth curve, inside them a
wall that goes with 1/R^12, and outside them a pull that fades to the measured end: with 1/R^5 for the upper valley, and for
the lower one with the power that goes on with the same slope. A grid of distances then gives
the states of both valleys, and their products give the weights. Nothing here is a measurement of a band.
"""

import csv
import math
import sys
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parents[2] / "data" / "P5" / "iodine-steps" / "extract"
MASS = 126.90447 / 2                                   # u, half of the atomic mass of iodine
K0 = 6.62607015e-34 / (8 * math.pi**2 * 2.99792458e10 * 1.66053906660e-27) * 1e20      # cm-1 u A^2, turning constant times I
FLOOR = 15769.01                                       # cm-1, from floor to floor
END = 20043.86                                         # cm-1, end of the upper ladder above the lowest level of the lower valley


def steps_low(v):
    x = v + 0.5
    return 214.502 * x - 0.6147 * x * x


def turn_low(v):
    return 0.037372 - 0.0001138 * (v + 0.5)


def steps_up(v):
    x = v + 0.5
    return 125.697 * x - 0.7642 * x**2 - 0.00178 * x**3 - 0.0000738 * x**4 + 0.00000103 * x**5


def turn_up(v):
    x = v + 0.5
    return 0.029039 - 0.0001582 * x - 3.36e-7 * x**2 - 4.78e-8 * x**3 + 3.26e-10 * x**4


def ends_of_the_swing(steps, turn, v):
    """The shortest and the longest bond of the level v, in angstroms."""
    top = math.sqrt(v + 0.5)
    t, w = np.polynomial.legendre.leggauss(400)
    t, w = (t + 1) * top / 2, w * top / 2
    vp = v - t * t
    d, b = np.sqrt(np.maximum(steps(v) - steps(vp), 1e-30)), math.sqrt(K0 / MASS)
    f, g = b * np.sum(w * 2 * t / d), np.sum(w * 2 * t * turn(vp) / d) / b
    r = math.sqrt(f * f + f / g)
    return r - f, r + f


def smooth(x, y):
    n, h = len(x), np.diff(x)
    a, b = np.zeros((n, n)), np.zeros(n)
    a[0, 0] = a[-1, -1] = 1
    for i in range(1, n - 1):
        a[i, i - 1], a[i, i], a[i, i + 1] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]
        b[i] = 6 * ((y[i + 1] - y[i]) / h[i] - (y[i] - y[i - 1]) / h[i - 1])
    m = np.linalg.solve(a, b)

    def f(q):
        i = np.clip(np.searchsorted(x, q) - 1, 0, n - 2)
        d, s = q - x[i], h[i]
        return y[i] + d * ((y[i + 1] - y[i]) / s - s * (2 * m[i] + m[i + 1]) / 6) + d * d * m[i] / 2 + d**3 * (m[i + 1] - m[i]) / (6 * s)
    return f


def valley(steps, turn, rest, top, depth, power):
    p = [(float(steps(v)), *ends_of_the_swing(steps, turn, v)) for v in range(top + 1)]
    r = np.array([q[1] for q in p][::-1] + [rest] + [q[2] for q in p])
    e = np.array([q[0] for q in p][::-1] + [0.0] + [q[0] for q in p])
    mid = smooth(r, e)
    wall = (e[0] - e[6]) / (r[0]**-12 - r[6]**-12)
    if power is None:                                  # go on with the same slope
        power = float((mid(r[-1:]) - mid(r[-1:] - 1e-3))[0]) / 1e-3 * r[-1] / (depth - e[-1])
    pull = (depth - e[-1]) * r[-1]**power

    def f(q):
        q = np.asarray(q, float)
        return np.where(q < r[0], e[0] + wall * (q**-12.0 - r[0]**-12), np.where(q > r[-1], depth - pull / q**power, mid(np.clip(q, r[0], r[-1]))))
    return f


def states(curve, r):
    n, dx = len(r), r[1] - r[0]
    d = np.arange(n)[:, None] - np.arange(n)[None, :]
    with np.errstate(divide="ignore"):
        t = np.where(d == 0, math.pi**2 / 3, 2.0 * (-1.0) ** d / np.where(d == 0, 1, d).astype(float) ** 2)
    return np.linalg.eigh(t * K0 / MASS / dx**2 + np.diag(np.minimum(curve(r), 60000)))


def tables():
    ground = float(steps_low(0))
    low = valley(steps_low, turn_low, 2.6663, 40, END - 7603.15 + ground, None)
    up = valley(steps_up, turn_up, 3.0247, 50, END + ground - FLOOR, 5)
    r = np.arange(2.25, 7.5, 0.012)
    dx = r[1] - r[0]
    e0, p0 = states(low, r)
    e1, p1 = states(up, r)
    share = (p1.T @ p0[:, :8]) ** 2
    weights = [("v_lower", "above_the_upper_floor_per_cm", "weight")]
    weights += [(a, f"{e1[b]:.2f}", f"{share[b, a]:.6f}") for a in range(8) for b in range(len(e1)) if share[b, a] > 5e-6 and e1[b] < 13000]
    curves = [("distance_pm", "lower_per_cm", "upper_per_cm")]
    curves += [(f"{100 * x:.1f}", f"{low(x):.1f}", f"{up(x):.1f}") for x in np.arange(2.36, 6.0001, 0.02)]
    pick = [p0[:, 0]] + [p1[:, b] for b in (0, 5, 20, 30)]
    pick = [p * np.sign(p[np.argmax(np.abs(p) > 0.05 * np.abs(p).max())]) / math.sqrt(dx * 100) for p in pick]
    clouds = [("distance_pm", "lower_0", "upper_0", "upper_5", "upper_20", "upper_30")]
    clouds += [(f"{100 * x:.1f}", *(f"{p[i]:.4f}" for p in pick)) for i, x in enumerate(r) if x < 4.2]
    facts = {
        "levels of the grid against the formula, cm-1": max(abs(e1[v] - steps_up(v)) for v in range(51)),
        "middle and width of the lowest cloud, pm": (100 * np.sum(p0[:, 0] ** 2 * r), 100 * math.sqrt(np.sum(p0[:, 0] ** 2 * r**2) - np.sum(p0[:, 0] ** 2 * r) ** 2)),
        "height of the wall at 266.9 pm, cm-1": float(up(2.669)), "slope there, cm-1 for a pm": float(up(2.659) - up(2.679)) / 2,
        "largest weight from v = 0": (int(share[:, 0].argmax()), share[:, 0].max()),
        "weight of 18 to 50": share[18:51, 0].sum(), "weight of all levels": share[e1 < END + ground - FLOOR, 0].sum(),
        "depth of the upper valley, cm-1": END + ground - FLOOR,
        "wavelength of the arrow, nm": 1e7 / (FLOOR + float(up(2.669)) - ground),
    }
    return {"computed-weights.csv": weights, "computed-curves.csv": curves, "computed-clouds.csv": clouds}, facts


def main():
    files, facts = tables()
    for k, v in facts.items():
        print(k, v)
    bad = 0
    for name, rows in files.items():
        if "--check" in sys.argv:
            old = list(csv.reader(open(OUT / name)))
            new = [[str(x) for x in row] for row in rows]
            same = len(old) == len(new) and all(abs(float(p) - float(q)) < 0.02 for a, b in zip(old[1:], new[1:], strict=True) for p, q in zip(a, b, strict=True))
            print("same" if same else "DIFFERENT", name)
            bad += not same
        else:
            with open(OUT / name, "w", newline="") as f:
                csv.writer(f, lineterminator="\n").writerows(rows)
            print("wrote", name, len(rows) - 1)
    return bad


if __name__ == "__main__":
    sys.exit(main())
