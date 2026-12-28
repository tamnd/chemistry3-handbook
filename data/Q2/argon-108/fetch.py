#!/usr/bin/env python3
"""108 balls with the pair curve of argon. Nothing here is measured; raw/run.py makes the tables again.

usage:
  python fetch.py --check          check the tables with a second count in plain Python, without the network
"""

import csv
import os
import sys
from math import cos, dist, log, pi

HERE = os.path.dirname(os.path.abspath(__file__))
SIZE, DEPTH, MASS, R = 0.3486, 118.0 * 8.314462618e-3, 39.948, 8.314462618e-3      # nm, kJ/mol, g/mol, kJ/(K mol)
N, CUT = 108, 0.8
SIDE = (N / 21.25) ** (1 / 3)
faults = []


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fault(text):
    faults.append(text)
    print("fault: " + text)


def pair(r):
    return 4 * DEPTH * ((SIZE / r) ** 12 - (SIZE / r) ** 6)


SLOPE = (pair(CUT + 1e-6) - pair(CUT - 1e-6)) / 2e-6


def far(p, q):
    return dist([a - b - SIDE * round((a - b) / SIDE) for a, b in zip(p, q)], (0, 0, 0))


def smooth(r):
    """Energy and slope go to zero at the cut."""
    return pair(r) - pair(CUT) - (r - CUT) * SLOPE if r < CUT else 0.0


def check():
    first = {float(r["time_ps"]): r for r in table("first-run")}
    quiet = {float(r["time_ps"]): r for r in table("quiet")}
    for t, r in first.items():
        pairs, motion, total = (float(r[k]) for k in ("pairs_kJ_mol", "motion_kJ_mol", "total_kJ_mol"))
        if abs(pairs + motion - total) > 0.0021 or abs(2 * motion / (3 * (N - 1) * R) - float(r["temperature_K"])) > 0.06:
            fault(f"first run at {t} ps: the sum or the temperature")
    places = {}
    for r in table("places"):
        places.setdefault((r["run"], float(r["time_ps"])), []).append(tuple(float(r[c]) for c in ("x_nm", "y_nm", "z_nm")))
    for (run, t), p in places.items():
        d = [far(p[i], p[j]) for i in range(N) for j in range(i)]
        ours, theirs = sum(map(smooth, d)), float(first[t]["pairs_kJ_mol"] if run == "first" else quiet[t]["pairs_seed_1_kJ_mol"])
        good = sum(cos(12 * pi * c / SIDE) for q in p for c in q) / (3 * N)
        print(f"{run} run, {t:4} ps: energy of the pairs {ours:8.2f} kJ/mol from the places, {theirs:8.2f} from the run; nearest pair {min(d):.3f} nm; order {good:.3f}")
        if len(p) != N or abs(ours - theirs) > 0.6 or run == "first" and abs(good - float(first[t]["order"])) > 0.002:
            fault(f"{run} run at {t} ps: the places do not belong to the energy")
    rows = table("shells")
    for k in ("1", "2"):
        n = [int(r["pairs_seed_" + k]) for r in rows]
        frames = int(rows[0]["frames"])
        u = sum(m * smooth(float(r["from_nm"]) + 0.005) for m, r in zip(n, rows) if m) / frames / N
        seen = float(next(r for r in table("quiet-runs") if r["seed"] == k)["pairs_for_each_ball_kJ_mol"])
        g = [m / frames / (N / 2 * 21.25 * 4 / 3 * pi * (float(r["to_nm"]) ** 3 - float(r["from_nm"]) ** 3)) for m, r in zip(n, rows)]
        top = max(range(len(g)), key=g.__getitem__)
        print(f"quiet run, seed {k}: {u:.3f} kJ/mol for each ball from the shells, {seen:.3f} from the run; first peak {g[top]:.2f} at {rows[top]['from_nm']} to {rows[top]['to_nm']} nm")
        if abs(u - seen) > 0.05:
            fault(f"seed {k}: the shells do not belong to the energy")
    better = {float(r["step_fs"]): float(r["spread_of_total_kJ_mol"]) for r in table("steps") if r["rule"] == "better"}
    simple = {float(r["step_fs"]): float(r["total_end_minus_start_kJ_mol"]) for r in table("steps") if r["rule"] == "simple"}
    a, b = log(better[10] / better[1.25]) / log(8), log(simple[2.5] / simple[0.3125]) / log(8)
    print(f"slope of the error against the step in the logarithm: {a:.2f} for the better rule, {b:.2f} for the simple one")
    if abs(a - 2) > 0.05 or abs(b - 1) > 0.12:
        fault("the slopes")
    if any(float(r["order_from_8_to_10_ps"]) < 0.6 for r in table("pushes") if int(r["push_K"]) <= 200) or \
       any(abs(float(r["order_from_8_to_10_ps"])) > 0.1 for r in table("pushes") if int(r["push_K"]) >= 300):
        fault("the pushes")


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    check()
    sys.exit(1 if faults else 0)
