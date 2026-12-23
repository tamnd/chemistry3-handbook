#!/usr/bin/env python3
"""Lines and measured curves of nine records of the BMRB: get them, and check the copies.

usage:
  python3 -I fetch.py DIR       download the records to DIR, compare their checksums, make extract/ again and compare it
  python3 -I fetch.py --check   check the copies in extract/ only, without the network

extract/lines.csv has one row for each line of the one-dimensional proton spectrum in the record's own list.
extract/curve-NNNNNN.csv has some ranges of the measured curve, point by point. The tallest point of all the ranges of a
record has the height 1. The zero of the axis is the one of the record.
"""

import array
import csv
import hashlib
import json
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.bmrb.io/v2/entry/"
FILES = "https://bmrb.io/ftp/pub/bmrb/metabolomics/entry_directories/"
WINDOWS = {
    15: [(5.19, 5.25), (4.60, 4.68)],
    385: [(6.80, 7.00)],
    415: [(7.12, 7.22), (6.38, 6.53)],
    587: [(7.24, 7.32), (7.05, 7.12), (6.75, 6.83)],
    591: [(7.44, 7.56), (6.74, 6.84), (6.24, 6.34)],
    681: [(6.84, 6.93), (6.47, 6.56), (2.35, 2.45), (1.03, 1.105)],
    1138: [(5.86, 5.97), (5.16, 5.27), (5.02, 5.11)],
    1154: [(6.99, 7.08), (6.61, 6.76), (2.75, 2.89), (1.18, 1.24)],
    1181: [(9.74, 9.78), (2.13, 2.34), (0.96, 1.02)],
}
# record, place of a measured top in ppm: numbers that the book prints or draws
TOPS = [
    (15, 5.222 + 0.00375), (15, 5.222 - 0.00375), (15, 4.636 + 0.0079), (15, 4.636 - 0.0079),
    (1154, 2.8579), (1154, 2.8442), (1154, 2.8305), (1154, 2.8168), (1154, 2.8026), (1154, 2.7889), (1154, 2.7752),
    (1181, 2.2599), (1181, 2.1527),
]
# record, lines in ppm: the lists of the data lab, typed from the book and not made by this program
PRINTED = {
    1181: "9.7630 9.7585 9.7539 2.3134 2.3089 2.2997 2.2951 2.2466 2.2333 2.2202 2.2068 2.1931 2.1794 2.1660 0.9943 0.9810",
    1138: "5.9419 5.9204 5.9072 5.8857 5.2357 5.2333 5.2010 5.1986 5.0777 5.0753 5.0561 5.0538",
    591: "7.523 7.506 7.513 7.481 6.798 6.781 6.306 6.274",
    1154: "7.0425 7.0272 6.7316 6.7163 6.6494 2.8301 2.8163 2.8025 1.2165 1.2027",
    681: "6.890 6.874 6.526 6.510 2.421 2.406 2.391 2.376 1.083 1.067 1.052",
    415: "7.186 7.169 7.153 6.494 6.490 6.478 6.473 6.429 6.425 6.420",
    385: "6.946 6.938 6.934 6.927 6.919 6.876 6.869 6.861 6.857 6.850",
    587: "7.282 7.279 7.092 7.089 7.075 7.072 6.796 6.780",
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def wanted():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: value for value, name in (row.split() for row in f)}


def sources():
    out = []
    for n in WINDOWS:
        out.append((f"bmse{n:06d}.json", f"{API}bmse{n:06d}"))
        out += [(f"bmse{n:06d}.{f}", f"{FILES}bmse{n:06d}/nmr/set01/1H/pdata/1/{f}") for f in ("1r", "procs")]
    return out


def lines(folder):
    rows = []
    for n in WINDOWS:
        with open(os.path.join(folder, f"bmse{n:06d}.json"), encoding="utf-8") as f:
            entry = next(iter(json.load(f).values()))
        for frame in entry["saveframes"]:
            tags = dict(map(tuple, frame["tags"]))
            if frame["category"] != "spectral_peak_list" or tags["Experiment_name"] != "1D 1H":
                continue
            for loop in frame["loops"]:
                if loop["category"] == "_Spectral_transition_char":
                    k = loop["tags"].index("Chem_shift_val")
                    rows += [[f"bmse{n:06d}", v] for v in sorted((r[k] for r in loop["data"]), key=float, reverse=True)]
    return rows


def curve(folder, n):
    name = os.path.join(folder, f"bmse{n:06d}.")
    with open(name + "procs", encoding="latin-1") as f:
        text = f.read()
    value = lambda key: float(re.search(r"##\$" + key + r"= *(\S+)", text).group(1))
    y = array.array("i")
    with open(name + "1r", "rb") as f:
        y.frombytes(f.read())
    if (value("BYTORDP") == 1) != (sys.byteorder == "big"):
        y.byteswap()
    left, step = value("OFFSET"), value("SW_p") / value("SF") / len(y)
    found = [(left - i * step, h) for i, h in enumerate(y) if any(a <= left - i * step <= b for a, b in WINDOWS[n])]
    most = max(h for _, h in found)
    return [[f"{x:.5f}", f"{h / most:.5f}"] for x, h in found]


def write(path, head, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(head)
        out.writerows(rows)


def make(folder, out):
    os.makedirs(out, exist_ok=True)
    write(os.path.join(out, "lines.csv"), ["record", "shift_ppm"], lines(folder))
    for n in WINDOWS:
        write(os.path.join(out, f"curve-{n:06d}.csv"), ["shift_ppm", "height"], curve(folder, n))


def check():
    folder = os.path.join(HERE, "extract")
    with open(os.path.join(folder, "lines.csv"), encoding="utf-8") as f:
        rows = [(int(r["record"][4:]), float(r["shift_ppm"])) for r in csv.DictReader(f)]
    for n, text in PRINTED.items():
        for place in map(float, text.split()):
            if (n, place) not in rows:
                fault(f"lines.csv has no line {place} of record {n}")
    count = 0
    for n, windows in WINDOWS.items():
        with open(os.path.join(folder, f"curve-{n:06d}.csv"), encoding="utf-8") as f:
            points = [(float(r["shift_ppm"]), float(r["height"])) for r in csv.DictReader(f)]
        count += len(points)
        if max(h for _, h in points) != 1 or any(not any(abs(x - e) < 0.0006 for x, _ in points) for w in windows for e in w):
            fault(f"the curve of record {n} is not complete")
        tops = [q[0] for p, q, r in zip(points, points[1:], points[2:]) if p[1] <= q[1] >= r[1] and p[0] - r[0] < 0.001]
        for m, place in TOPS:
            if m == n and min(abs(place - t) for t in tops) > 0.0006:
                fault(f"the curve of record {n} has no top at {place:.4f}")
    print(f"{len(rows)} lines of {len(WINDOWS)} records, {count} points of their curves")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    want = wanted()
    for name, url in sources():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(1)
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(name):
                fault(f"{path} is not the file of 2026-12-23")
    make(out, os.path.join(out, "extract"))
    for name in sorted(os.listdir(os.path.join(out, "extract"))):
        with open(os.path.join(out, "extract", name), "rb") as a, open(os.path.join(HERE, "extract", name), "rb") as b:
            if a.read() != b.read():
                fault(f"extract/{name} comes out another way")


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
