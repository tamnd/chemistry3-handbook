#!/usr/bin/env python3
"""Invented pools with a stream of atoms through them, and the way of a mark through the pools.

usage:
  python3 -I fetch.py DIR       nothing to download: the numbers are ours; checks them
  python3 -I fetch.py --check   the same

Each pool is well stirred and keeps its size. The marked share m of a pool follows dm/dt = (stream / pool) (s - m), with the marked share s of what comes in.
The figures of P10 Chapter 9 import this file.
"""

import csv
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIRST, SECOND = 12.0, 30.0             # times of the first and the second pool in the three substances of 9.3, in s
STREAM, CPM = 10.0, 100.0              # the chain of the lab: units of carbon in a second, counts per minute for a unit that is all marked
POOLS = {"P": 20.0, "Q": 40.0, "R": 60.0, "S": 300.0, "T": 50.0}
SIDE = 3.0                             # to and fro between Q and S, units in a second
TIMES = (2, 5, 10, 20, 40, 80)
BOXES, TAKE, MARKED, TURNS = (4, 12, 4), 2, 4, 10      # the paper lab


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fill(t, time):
    """The marked share of a pool that gets a source with the share 1 from t = 0 on."""
    return -math.expm1(-t / time)


def three(t, a=FIRST, b=SECOND):
    """The shares of the whole mark in three substances of a chain. The last one keeps all that comes."""
    if t == 0:
        return 1.0, 0.0, 0.0
    p = a * fill(t, a) / t
    q = (b - (b * b * math.exp(-t / b) - a * b * math.exp(-t / a)) / (b - a)) / t
    return p, q, 1 - p - q


def chain(times=TIMES, h=0.0005):
    """The marked shares of the five pools of the lab, by small steps (midpoint)."""
    p, out = POOLS, {}

    def slope(m):
        return {"P": STREAM * (1 - m["P"]) / p["P"], "Q": (STREAM * (m["P"] - m["Q"]) + SIDE * (m["S"] - m["Q"])) / p["Q"], "R": STREAM * (m["Q"] - m["R"]) / p["R"],
                "S": SIDE * (m["Q"] - m["S"]) / p["S"], "T": STREAM * (m["R"] - m["T"]) / p["T"]}

    m = dict.fromkeys(p, 0.0)
    for k in range(1, round(max(times) / h) + 1):
        a = slope(m)
        b = slope({j: m[j] + h / 2 * a[j] for j in m})
        m = {j: m[j] + h * b[j] for j in m}
        if k % 1000 == 0 and round(k * h, 6) in times:
            out[round(k * h)] = dict(m)
    return out


def counts():
    return {t: {j: CPM * POOLS[j] * m[j] for j in m} for t, m in chain().items()}


def boxes(turns=TURNS):
    """Mean number of marked squares in the three boxes after each turn of the paper lab, and the number that has left."""
    m, out, rows = [0.0] * 3, 0.0, []
    for k in range(1, turns + 1):
        go = [TAKE * m[j] / BOXES[j] for j in range(3)]
        come = [float(TAKE) if k * TAKE <= MARKED else 0.0, go[0], go[1]]
        m = [m[j] + come[j] - go[j] for j in range(3)]
        out += go[2]
        rows.append((*m, out))
    return rows


def play(seed, turns=TURNS):
    """One game of the paper lab with real squares."""
    rng = random.Random(seed)
    b = [[0] * n for n in BOXES]
    supply, out, rows = [1] * MARKED + [0] * (TAKE * turns - MARKED), 0, []
    for k in range(turns):
        new = supply[TAKE * k: TAKE * (k + 1)]
        for j in range(3):
            rng.shuffle(b[j])
            old, b[j] = b[j][:TAKE], b[j][TAKE:] + new
            new = old
        out += sum(new)
        rows.append((*(sum(x) for x in b), out))
    return rows


def check():
    bad = 0
    for r in table("three.csv"):
        want = [100 * x for x in three(float(r["seconds"]))]
        bad |= max(abs(float(r[k]) - w) for k, w in zip(("first", "second", "third"), want, strict=True)) > 0.6
        print(r["seconds"], "s:", " ".join(f"{w:.1f}" for w in want))
    have = counts()
    for r in table("lab.csv"):
        row = have[int(r["seconds"])]
        bad |= any(abs(float(r[j]) - row[j]) > 5.01 for j in POOLS)
        whole = sum(row.values())
        share = {j: row[j] / CPM / POOLS[j] for j in POOLS}
        print(r["seconds"], "s:", " ".join(f"{j} {row[j]:.0f}" for j in POOLS), "| percent of the mark", " ".join(f"{100 * row[j] / whole:.1f}" for j in POOLS), "| marked share", " ".join(f"{100 * share[j]:.1f}" for j in POOLS))
    mean, n = boxes(), 20000
    games = [play(s) for s in range(n)]
    for k, row in enumerate(mean):
        got = [sum(g[k][j] for g in games) / n for j in range(4)]
        bad |= max(abs(a - b) for a, b in zip(got, row, strict=True)) > 0.04
        print("turn", k + 1, " ".join(f"{x:.2f}" for x in row))
    print("fault" if bad else "all good")
    return int(bad)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(check())
