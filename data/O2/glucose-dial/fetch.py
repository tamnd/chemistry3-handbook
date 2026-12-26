#!/usr/bin/env python3
"""The turning dial of glucose, from a paper of 1937: get the paper and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the paper to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = "https://nvlpubs.nist.gov/nistpubs/jres/18/jresv18n2p141_A1b.pdf"
NAMES = ("readings", "lines", "rotations")

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the other one is the paper."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def near(what, got, printed, within):
    if abs(got - printed) > within:
        fault(f"{what}: {got:.5g} from the readings and {printed} in the table")


def runs():
    """The four runs: (form, celsius) to a list of (minutes, reading), and the last reading."""
    out, ends = {}, {}
    for r in table("extract", "readings"):
        key = r["form"], r["celsius"]
        if r["minutes"] == "end":
            ends[key] = float(r["reading_degree_s"])
        else:
            out.setdefault(key, []).append((float(r["minutes"]), float(r["reading_degree_s"])))
    return out, ends


def check():
    for name in NAMES:
        first, again = table("extract", name), table("typed-again", name)
        if first != again:
            fault(f"{name}: the two typings differ")
        print(f"{name}: {len(first)} rows, typed two times")
    run, end = runs()
    rates = table("extract", "rates")
    for r in rates:
        key, minutes = (r["form"], r["celsius"]), float(r["minutes"])
        start, first = run[key][0]
        reading, last = dict(run[key])[minutes], end[key]
        rate = 1000 * math.log10((first - last) / (reading - last)) / (minutes - start)
        rounding = 5 * (1 / abs(reading - last) + 1 / abs(first - last)) / math.log(10) / (minutes - start)
        near(f"rate of {key[0]} at {key[1]} C after {minutes} min", rate, float(r["decimal_rate_per_1000_minutes"]), rounding + 0.006)
    print(f"rates: {len(rates)} worked out from the readings")
    lines = {(r["form"], r["celsius"]): [float(r[k]) for k in ("end_reading", "start_minus_end", "decimal_rate_per_minute", "degrees_per_reading")] for r in table("extract", "lines")}
    for key, (last, gap, rate, factor) in lines.items():
        near(f"end of {key}", last, end[key], 0.001)
        for minutes, reading in run[key]:
            near(f"line of {key} at {minutes} min", last + gap * 10 ** (-rate * minutes), reading, 0.25)
    for r in table("extract", "shares-and-half-lives"):
        last, gap, rate, factor = lines[r["form"], r["celsius"]]
        near("start", (last + gap) * factor, float(r["start_rotation"]), 0.006)
        near("end", last * factor, float(r["end_rotation"]), 0.006)
        near("half-life", math.log10(2) / rate, float(r["half_life_minutes"]), 0.06)
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "isbell-pigman-1937.pdf")
    if not os.path.exists(path):
        request = urllib.request.Request(PAPER, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as got, open(path, "wb") as f:
            f.write(got.read())
    if sha256(path) != sums()["isbell-pigman-1937.pdf"]:
        fault("the paper is not the file of 2026-12-24. Compare the numbers by eye")
    print(f"the paper is in {out}")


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
