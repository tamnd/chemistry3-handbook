#!/usr/bin/env python3
"""108 balls with the pair curve of argon, step by step. Writes the tables of extract/ into the folder that you name.

usage: python run.py FOLDER          needs numpy; about one minute on one processor

Units: nm, ps and kJ/mol. With the mass in g/mol they fit together: 1 g/mol (nm/ps)^2 is 1 kJ/mol.
The Go program examples/Q2/balls is a second, separate way to do the first run.
"""

import csv
import os
import sys

import numpy as np

SIZE, DEPTH_K, MASS, R = 0.3486, 118.0, 39.948, 8.314462618e-3      # nm, K, g/mol, kJ/(K mol); the pair curve of P6, Chapter 10
DEPTH = DEPTH_K * R
N, DENSITY, CUT = 108, 21.25, 0.8                                   # balls, balls in 1 nm^3 (measured at 85 K), nm
SIDE = (N / DENSITY) ** (1 / 3)
PUSH_K, COLD_K, STEP = 400.0, 85.0, 0.01                            # K, K, ps
I, J = np.triu_indices(N, 1)


class Dice:
    """The generator PCG of the Go library math/rand/v2: the same seed gives the same numbers as in Go."""

    TIMES = (2549297995355413924 << 64) | 4865540595714422341
    PLUS = (6364136223846793005 << 64) | 1442695040888963407

    def __init__(self, seed):
        self.state = seed << 64

    def next(self):
        word = (1 << 64) - 1
        self.state = (self.state * self.TIMES + self.PLUS) & ((1 << 128) - 1)
        hi, lo = self.state >> 64, self.state & word
        hi ^= hi >> 32
        hi = hi * 0xDA942042E4DD58B5 & word
        hi ^= hi >> 48
        hi = hi * (lo | 1) & word
        return (hi & ((1 << 53) - 1)) / (1 << 53)


def pair(r):
    """The energy of a pair and its slope."""
    s = (SIZE / r) ** 6
    return 4 * DEPTH * (s * s - s), 4 * DEPTH * (6 * s - 12 * s * s) / r


U_CUT, SLOPE_CUT = pair(CUT)


def gaps(x):
    d = x[I] - x[J]
    return d - SIDE * np.round(d / SIDE)                            # the nearest copy


def forces(x):
    """The energy of all pairs and the force on each ball. Energy and slope are zero at the cut and beyond it."""
    d = gaps(x)
    r = np.sqrt((d * d).sum(1))
    near = r < CUT
    d, r, i, j = d[near], r[near], I[near], J[near]
    u, slope = pair(r)
    f, out = (-(slope - SLOPE_CUT) / r)[:, None] * d, np.zeros((N, 3))
    np.add.at(out, i, f)
    np.add.at(out, j, -f)
    return (u - U_CUT - (r - CUT) * SLOPE_CUT).sum(), out


def crystal():
    a = SIDE / 3
    return np.array([[(i + p) * a, (j + q) * a, (k + s) * a] for i in range(3) for j in range(3) for k in range(3)
                     for p, q, s in ((0, 0, 0), (0.5, 0.5, 0), (0.5, 0, 0.5), (0, 0.5, 0.5))])


def temperature(v):
    return MASS * (v * v).sum() / (3 * (N - 1) * R)


def push(seed, t):
    dice = Dice(seed)
    v = np.array([[2 * dice.next() - 1 for _ in range(3)] for _ in range(N)])
    v -= v.mean(0)
    return v * np.sqrt(t / temperature(v))


def order(x):
    """1 when each ball is on a place of the crystal, near 0 when the places are anywhere."""
    return float(np.cos(4 * np.pi * 3 * x / SIDE).mean())


def run(x, v, step, count, simple=False, every=1):
    """Gives the places, the speeds, and a table: time, energy of the pairs, energy of the motion; and the places at each `every`."""
    x, v = x.copy(), v.copy()
    u, f = forces(x)
    table, frames = [(0.0, u, MASS * (v * v).sum() / 2)], [x.copy()]
    for n in range(1, count + 1):
        if simple:
            x, v = x + step * v, v + step * f / MASS                # all with the old values
            u, f = forces(x)
        else:
            x = x + step * v + step * step * f / (2 * MASS)
            u, new = forces(x)
            v = v + step * (f + new) / (2 * MASS)
            f = new
        table.append((n * step, u, MASS * (v * v).sum() / 2))
        if n % every == 0:
            frames.append(x.copy())
        if not np.isfinite(u) or table[-1][2] > 1e7:
            break
    return x, v, np.array(table), frames


def kelvin(motion):
    return 2 * motion / (3 * (N - 1) * R)


def write(folder, name, head, rows):
    with open(os.path.join(folder, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)
    print(name, len(rows), flush=True)


def shells(frames, width=0.01):
    """How many pairs lie in each shell up to half of the side, for all frames together."""
    out = np.zeros(int(SIDE / 2 / width), dtype=int)
    for x in frames:
        d = gaps(x)
        out += np.histogram(np.sqrt((d * d).sum(1)), len(out), (0, len(out) * width))[0]
    return out


def main(folder):
    os.makedirs(folder, exist_ok=True)
    places, start = [], crystal()
    # 1. the first run: from good order, with a push of 400 K, 10 ps
    quiet, summary = {}, []
    for seed in (1, 2):
        x, v, t, frames = run(start, push(seed, PUSH_K), STEP, 1000, every=10)
        if seed == 1:
            first = t
            kept = {0: 0, 5: 0.5, 10: 1, 20: 2, 30: 3, 50: 5, 100: 10}
            for k, when in kept.items():
                places += [("first", when, i, *(f"{c:.4f}" for c in p)) for i, p in enumerate(frames[k])]
            write(folder, "first-run.csv", ("time_ps", "pairs_kJ_mol", "motion_kJ_mol", "total_kJ_mol", "temperature_K", "order"),
                  [(f"{t[10 * k, 0]:.1f}", f"{t[10 * k, 1]:.3f}", f"{t[10 * k, 2]:.3f}", f"{t[10 * k, 1] + t[10 * k, 2]:.3f}",
                    f"{kelvin(t[10 * k, 2]):.1f}", f"{order(frames[k]):.3f}") for k in range(101)])
        # 2. cooling: each 0.5 ps the speeds are set back to 85 K, for 10 ps
        for _ in range(20):
            x, v, t, _f = run(x, v, STEP, 50)
            v *= np.sqrt(COLD_K / temperature(v))
        # 3. the quiet run: 20 ps, and nobody touches it
        quiet[seed] = (x, v)
        x, v, t, frames = run(x, v, STEP, 2000, every=10)
        quiet[seed] += (t, frames)
        cold = kelvin(t[:, 2])
        summary.append((seed, f"{cold.mean():.2f}", f"{cold.std():.2f}", f"{t[:, 1].mean() / N:.4f}", f"{t[:, 1].std() / N:.4f}",
                        f"{(t[:, 1] + t[:, 2]).std() / N:.2e}"))
        if seed == 1:
            for k in (0, 50, 100, 150, 200):
                places += [("quiet", k / 10, i, *(f"{c:.4f}" for c in p)) for i, p in enumerate(frames[k])]
            x1, v1 = x, v
    write(folder, "places.csv", ("run", "time_ps", "ball", "x_nm", "y_nm", "z_nm"), places)
    write(folder, "quiet-runs.csv", ("seed", "mean_temperature_K", "spread_K", "pairs_for_each_ball_kJ_mol", "spread_kJ_mol", "error_of_total_for_each_ball_kJ_mol"), summary)
    a, b = quiet[1][2], quiet[2][2]
    write(folder, "quiet.csv", ("time_ps", "temperature_seed_1_K", "pairs_seed_1_kJ_mol", "temperature_seed_2_K", "pairs_seed_2_kJ_mol"),
          [(f"{a[k, 0]:.2f}", f"{kelvin(a[k, 2]):.2f}", f"{a[k, 1]:.3f}", f"{kelvin(b[k, 2]):.2f}", f"{b[k, 1]:.3f}") for k in range(0, 2001, 5)])
    # the path of ball 0, in the plane x and y, from its place at the start of the quiet run
    write(folder, "paths.csv", ("time_ps", "seed_1_x_nm", "seed_1_y_nm", "seed_2_x_nm", "seed_2_y_nm"),
          [(f"{k / 10:.1f}", *(f"{q[3][k][0, c] - q[3][0][0, c]:.4f}" for q in (quiet[1], quiet[2]) for c in (0, 1))) for k in range(201)])
    one, two = shells(quiet[1][3]), shells(quiet[2][3])
    write(folder, "shells.csv", ("from_nm", "to_nm", "pairs_seed_1", "pairs_seed_2", "frames"),
          [(f"{0.01 * k:.2f}", f"{0.01 * (k + 1):.2f}", one[k], two[k], len(quiet[1][3])) for k in range(len(one))])
    # the speeds: at the start of the first run, and in the quiet run
    v0 = np.sqrt((push(1, PUSH_K) ** 2).sum(1)) * 1000
    x, v, seen = quiet[1][0], quiet[1][1], []
    for _ in range(40):
        x, v, t, _f = run(x, v, STEP, 50)
        seen.append(np.sqrt((v * v).sum(1)) * 1000)
    a, b = np.histogram(v0, 24, (0, 1200))[0], np.histogram(np.concatenate(seen), 24, (0, 1200))[0]
    write(folder, "speeds.csv", ("from_m_s", "to_m_s", "balls_at_the_push", "balls_in_40_moments_of_the_quiet_run"), [(50 * k, 50 * k + 50, a[k], b[k]) for k in range(24)])
    # 4. the same 10 ps with other steps, with the better rule and with the simple one
    x, v = quiet[1][:2]
    rows, traces = [], {}
    for fs in (1.25, 2.5, 5, 10, 20, 40, 60, 80, 100):
        t = run(x, v, fs / 1000, round(10000 / fs))[2]
        e = (t[:, 1] + t[:, 2]) / N
        traces[f"{fs:g}"] = (t[:, 0], e)
        rows.append(("better", f"{fs:g}", len(t) - 1, f"{(e - e[0]).std():.3e}", f"{e[-1] - e[0]:.3e}", f"{t[-1, 0]:.3f}"))
    for fs in (0.3125, 0.625, 1.25, 2.5, 5, 10):
        t = run(x, v, fs / 1000, round(1000 / fs), simple=True)[2]
        e = (t[:, 1] + t[:, 2]) / N
        rows.append(("simple", f"{fs:g}", len(t) - 1, "", f"{e[-1] - e[0]:.3e}", f"{t[-1, 0]:.3f}"))
        if fs in (2.5, 10):
            traces[f"simple-{fs:g}"] = (t[:, 0], e)
    write(folder, "steps.csv", ("rule", "step_fs", "steps_done", "spread_of_total_kJ_mol", "total_end_minus_start_kJ_mol", "time_ps"), rows)
    write(folder, "traces.csv", ("run", "time_ps", "total_minus_start_kJ_mol"),
          [(name, f"{t[k]:.3f}", f"{e[k] - e[0]:.6f}") for name, (t, e) in traces.items()
           for k in range(0, len(t), max(1, (len(t) - 1) // 100)) if np.isfinite(e[k])])
    # 5. there and back: after some time all speeds turn round
    rows = []
    for ps in (0.5, 1, 2, 3, 4, 5, 6, 8, 10):
        n = round(ps / STEP)
        x, v, _t, _f = run(quiet[1][0], quiet[1][1], STEP, n)
        x, v, _t, _f = run(x, -v, STEP, n)
        d = x - quiet[1][0]
        rows.append((ps, f"{np.sqrt((d * d).sum(1).mean()):.3e}"))
    write(folder, "there-and-back.csv", ("time_ps", "miss_nm"), rows)
    # 6. which push melts the crystal in 10 ps: the order and the temperature, as means over the last 2 ps
    rows = []
    for t0 in (150, 200, 250, 300, 350, 400, 450):
        for seed in (1, 2, 3):
            _x, _v, t, frames = run(start, push(seed, t0), STEP, 1000, every=10)
            rows.append((t0, seed, f"{np.mean([order(q) for q in frames[80:]]):.3f}", f"{kelvin(t[800:, 2]).mean():.1f}"))
    write(folder, "pushes.csv", ("push_K", "seed", "order_from_8_to_10_ps", "temperature_from_8_to_10_ps_K"), rows)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
