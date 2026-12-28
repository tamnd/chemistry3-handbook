#!/usr/bin/env python3
"""Salt that is washed out of two columns of crushed rock: the numbers of lab:bds-a-column-of-rock.

usage:
  python3 -I fetch.py            print the numbers of the lab from extract/
  python3 -I fetch.py --check    the same, for the check of the data folders; no network
  python3 -I fetch.py FOLDER     get the three files of the source, put them there, and write extract/ again
"""

import bisect
import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://ndownloader.figshare.com/files/"
FILES = {"RTD-meta.csv": "14203508", "RTD-P21-P22-3.csv": "14203511", "RTD-P21-P22-10.csv": "14203514"}
RUNS = (("P21-slow", "RTD-P21-P22-3.csv", 1, 3), ("P21-fast", "RTD-P21-P22-10.csv", 1, 10), ("P22-slow", "RTD-P21-P22-3.csv", 2, 3), ("P22-fast", "RTD-P21-P22-10.csv", 2, 10))
SLOW = (0, 1, 2, 3, 5, 7, 10, 14, 19, 25, 32, 40, 48)
FAST = (0, 0.5, 1, 1.5, 2, 3, 4, 5.5, 7, 8.5, 10)


def sums():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {n: s for s, n in (line.split() for line in f)}


def write(folder):
    known = sums() if os.path.exists(os.path.join(HERE, "SHA256SUMS")) else {}
    for name, number in FILES.items():
        path = os.path.join(folder, name)
        if not os.path.exists(path):
            request = urllib.request.Request(BASE + number, headers={"User-Agent": "textbook-check/1.0"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            s = hashlib.sha256(f.read()).hexdigest()
        print(name, s, "the same file" if known.get(name) == s else "not in SHA256SUMS")
    with open(os.path.join(folder, "RTD-meta.csv"), encoding="utf-8-sig") as f:
        meta = {r[""]: r for r in csv.DictReader(f)}
    a = ["# One line for each run. flow in L/(m2 h), area in m2, water in kg from three weighings, volts = k * c ** beta with c in mol/L.", "run,flow,area,water,k,beta,switch_hours"]
    b = ["# hours after the switch to water without the added salt, and the reading of the cell in volts. All readings of the source from the switch on.", "run,hours,volts"]
    for run, name, j, q in RUNS:
        with open(os.path.join(folder, name), encoding="utf-8-sig") as f:
            rows = list(csv.reader(f))
        m = meta[f"{rows[0][j]}-{q}"]
        water = float(m["TotWeight"]) - float(m["DryOre"]) - float(m["ColWeight"])
        a.append(f'{run},{m["FlowRate"]},{m["ColArea"]},{water:.2f},{m["CalibDenom"]},{m["CalibExpt"]},{m["TimeStepDown"]}')
        switch = float(m["TimeStepDown"])
        b += [f"{run},{float(r[0]) - switch:.4f},{r[j]}" for r in rows[1:] if r[j] and float(r[0]) >= switch]
    for name, lines in (("runs.csv", a), ("washing-out.csv", b)):
        with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(x for x in f if x[0] != "#"))


def curves():
    """For each run the hours and the share of the salt that is still to come; the last reading is the zero."""
    out = {}
    for r in table("runs.csv"):
        rows = [x for x in table("washing-out.csv") if x["run"] == r["run"]]
        c = [(float(x["volts"]) / float(r["k"])) ** (1 / float(r["beta"])) for x in rows]
        r["tau"] = float(r["water"]) / (float(r["flow"]) * float(r["area"]))
        out[r["run"]] = (r, [float(x["hours"]) for x in rows], [(v - c[-1]) / (c[0] - c[-1]) for v in c])
    return out


def area(x, y):
    return sum((x[i + 1] - x[i]) * (y[i] + y[i + 1]) / 2 for i in range(len(x) - 1))


def two(t, left):
    """The mean and the spread, sigma2 over the square of the mean."""
    m = area(t, left)
    return m, 2 * area(t, [u * v for u, v in zip(t, left)]) / m ** 2 - 1


def spread(pe):
    return 2 / pe - 2 * (1 - math.exp(-pe)) / pe ** 2


def peclet(s):
    if s >= 1:
        return None
    a, b = 1e-3, 1e4
    for _ in range(200):
        m = math.sqrt(a * b)
        a, b = (m, b) if spread(m) > s else (a, m)
    return a


def at(t, y, x):
    i = min(max(bisect.bisect(t, x), 1), len(t) - 1)
    return y[0] if x <= t[0] else y[i - 1] + (y[i] - y[i - 1]) * (x - t[i - 1]) / (t[i] - t[i - 1])


def short(run):
    """The table of the lab: a few times, and the share left with two decimals."""
    r, t, y = curves()[run]
    times = SLOW if run.endswith("slow") else FAST
    return [(x, round(at(t, y, x), 2)) for x in times]


def checks():
    """The numbers that the lab prints."""
    c = curves()
    for run, tau, mean, sp in (("P22-slow", 9.4, 8.6, 0.68), ("P22-fast", 3.4, 2.5, 0.72)):
        r, t, y = c[run]
        m, s = two(t, y)
        assert round(r["tau"], 1) == tau and round(m, 1) == mean and round(s, 2) == sp, run
    for run, mean, sp, pe in (("P22-slow", 8.8, 0.63, 1.6), ("P22-fast", 2.5, 0.70, 1.2)):
        n = short(run)
        m, s = two([x for x, _ in n], [v for _, v in n])
        assert round(m, 1) == mean and round(s, 2) == sp and round(peclet(s), 1) == pe, run


def main():
    checks()
    for run, (r, t, y) in curves().items():
        m, s = two(t, y)
        p = peclet(s)
        print(f"{run}: water {r['water']} L, flow {float(r['flow']) * float(r['area']):.4f} L/h, space time {r['tau']:.2f} h, mean {m:.2f} h, spread {s:.2f}, Pe {'none' if p is None else format(p, '.2f')}")
        n = short(run)
        print("  table:", n)
        m, s = two([x for x, _ in n], [v for _, v in n])
        p = peclet(s)
        print(f"  from the table: mean {m:.2f} h, spread {s:.2f}, Pe {'none' if p is None else format(p, '.2f')}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "--check":
        write(sys.argv[1])
    main()
