#!/usr/bin/env python3
"""Heat capacity and entropy of 1,3-butadiene from 0 to 300 K, 1945: get the scan and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the scan of the paper to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://nvlpubs.nist.gov/nistpubs/jres/35/jresv35n1p39_A1b.pdf"
SCAN = "scott.pdf"
NAMES = ("heat-capacity", "boiling")

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sums():
    """The names with "/" are files of this folder; the others are the sources."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def near(what, got, printed, within):
    if abs(got - printed) > within:
        fault(f"{what}: {got:.6g} from the other numbers and {printed} on the page")


def cubic(points, x):
    """The value at x of the cubic curve through four points."""
    return sum(y * math.prod((x - q) / (p - q) for q, _ in points if q != p) for p, y in points)


def simpson(f, a, b, n=20):
    h = (b - a) / n
    return h / 3 * sum(f(a + k * h) * (1 if k in (0, n) else 4 if k % 2 else 2) for k in range(n + 1))


def integrate(state, rows, heat_error, entropy_error):
    """Between each pair of rows: the area under C is the step of the heat, the area under C/T the step of S."""
    for i in range(len(rows) - 1):
        (t0, _, h0, s0), (t1, _, h1, s1) = rows[i], rows[i + 1]
        k = max(0, min(i - 1, len(rows) - 4))
        four = [(r[0], r[1]) for r in rows[k:k + 4]]
        c = lambda t: cubic(four, t)
        heat = simpson(c, t0, t1)
        entropy = simpson(lambda t: c(t) / t if t else 0.0, t0, t1)
        near(f"{state} {t0} to {t1} K, heat", heat, h1 - h0, heat_error(heat, h1))
        near(f"{state} {t0} to {t1} K, entropy", entropy, s1 - s0, entropy_error(entropy, s1))


def check():
    for name in NAMES:
        first, again = table("extract", name), table("typed-again", name)
        if first != again:
            fault(f"{name}: the two typings differ")
        print(f"{name}: {len(first)} rows, typed two times")
    columns = ("T_K", "C_int_J_per_g_K", "integral_C_dT_int_J_per_g", "S_int_J_per_g_K")
    ends = {}
    for state in ("solid", "liquid"):
        rows = [tuple(float(r[c]) for c in columns) for r in table("extract", "heat-capacity") if r["state"] == state]
        ends[state] = (rows[0], rows[-1])
        integrate(state, rows, lambda step, h: 0.01 + 0.0002 * step, lambda step, s: 0.0002 if s > 0.06 else 0.0006)
    cold, hot = ends["solid"][1], ends["liquid"][0]
    near("entropy of melting", (hot[2] - cold[2]) / cold[0], hot[3] - cold[3], 0.0001)
    for r in table("extract", "boiling"):
        t = float(r["t_C"]) + 273.16
        liquid, step, vapor = (float(r[c + "_int_J_per_g_K"]) for c in ("S_liquid", "S_evaporation", "S_vapor"))
        near(f"vapour at {t} K", liquid + step, vapor, 0.0001)
        near(f"evaporation at {t} K", float(r["evaporation_int_J_per_g"]) / t, step, 0.0003)


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, SCAN)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != sums()[SCAN]:
            fault("the scan is not the file that was read for this data set; compare the values by eye")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
