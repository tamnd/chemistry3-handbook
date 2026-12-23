#!/usr/bin/env python3
"""Proton signals of 22 records of the BMRB, and five measured traces: get them, and check the copies.

usage:
  python3 -I fetch.py DIR       download the records to DIR, compare their checksums, make extract/ again and compare it
  python3 -I fetch.py --check   check the copies in extract/ only, without the network

extract/signals.csv has one row for each group of protons with one shift. extract/trace-NNN.csv has a proton spectrum in
steps of 0.002 ppm: each height is the mean of the measured points of the step, and the tallest step has the height 1.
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
RECORDS = (259, 343, 526, 530, 545, 550, 554, 566, 576, 582, 584, 597, 604, 834, 944, 10006, 10028, 10031, 10032, 10190, 10204, 10256)
TRACES = (343, 550, 566, 597, 834)
STEP = 0.002

# record, solvent, shift, hydrogens: numbers that the book prints
PRINTED = [
    (834, "CDCl3", 7.065, 4), (834, "CDCl3", 2.308, 6),
    (597, "DMSO", 9.771, 1), (597, "DMSO", 3.840, 3), (343, "D2O", 9.461, 1), (343, "D2O", 3.826, 3),
    (10006, "CDCl3", 9.81, 1), (10006, "CDCl3", 3.92, 3), (10006, "acetone", 8.30, 1),
    (582, "DMSO", 7.762, 2), (582, "DMSO", 6.930, 2), (545, "CDCl3", 1.428, 12), (944, "CDCl3", 3.457, 2),
]
# record, windows in ppm and the hydrogens in them: the areas of the book
AREAS = {
    550: [(4.0, 4.25, 2), (2.2, 2.38, 2), (1.5, 1.74, 2), (1.14, 1.44, 9), (0.8, 1.0, 3)],
    834: [(6.90, 7.20, 4), (2.15, 2.46, 6)],
}
BOOK = {550: [1.9, 2.1, 2.2, 9.2, 3.0], 834: [3.2, 6.0]}  # the last area is set to its number of hydrogens

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def wanted():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: value for value, name in (row.split() for row in f)}


def sources():
    out = [(f"bmse{n:06d}.json", f"{API}bmse{n:06d}") for n in RECORDS]
    for n in TRACES:
        out += [(f"bmse{n:06d}.{f}", f"{FILES}bmse{n:06d}/nmr/set01/1H/pdata/1/{f}") for f in ("1r", "procs")]
    return out


def signals(folder):
    rows = []
    for n in RECORDS:
        with open(os.path.join(folder, f"bmse{n:06d}.json"), encoding="utf-8") as f:
            entry = next(iter(json.load(f).values()))
        frames = entry["saveframes"]
        loops = lambda frame, name: [dict(zip(q["tags"], r)) for q in frame["loops"] if q["category"] == name for r in q["data"]]
        mhz = next(dict(map(tuple, q["tags"]))["Field_strength"] for q in frames if q["category"] == "NMR_spectrometer")
        solvent = {}
        for q in frames:
            if q["category"] == "sample":
                key = dict(map(tuple, q["tags"]))["ID"]
                solvent[key] = [r["Mol_common_name"] for r in loops(q, "_Sample_component") if r["Type"].lower() == "solvent"][0]
        for q in frames:
            if q["category"] != "assigned_chemical_shifts":
                continue
            sample = [r["Sample_ID"] for r in loops(q, "_Chem_shift_experiment")][0]
            found = {}
            for r in loops(q, "_Atom_chem_shift"):
                if r["Atom_type"] == "H":
                    found.setdefault(r["Val"], []).append(r["Atom_ID"])
            for shift, atoms in sorted(found.items(), key=lambda p: -float(p[0])):
                rows.append([f"bmse{n:06d}", solvent[sample], mhz, shift, len(atoms), " ".join(sorted(atoms, key=lambda a: int(a[1:])))])
    return rows


def trace(folder, n):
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
    bins = {}
    for i, h in enumerate(y):
        bins.setdefault(round((left - i * step) / STEP), []).append(h)
    means = [(k, sum(v) / len(v)) for k, v in sorted(bins.items(), reverse=True) if -0.2 <= k * STEP <= 11.5]
    most = max(h for _, h in means)
    return [[f"{k * STEP:.3f}", f"{h / most:.5f}"] for k, h in means]


def write(path, head, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(head)
        out.writerows(rows)


def make(folder, out):
    os.makedirs(out, exist_ok=True)
    write(os.path.join(out, "signals.csv"), ["record", "solvent", "proton_mhz", "shift_ppm", "hydrogens", "atoms"], signals(folder))
    for n in TRACES:
        write(os.path.join(out, f"trace-{n:06d}.csv"), ["shift_ppm", "height"], trace(folder, n))


def area(points, low, high, edge=10):
    """The area between two shifts above a straight line through the two ends of the window."""
    p = [q for q in points if low < q[0] < high]
    a, b = (([sum(q[i] for q in part) / edge for i in (0, 1)]) for part in (p[:edge], p[-edge:]))
    slope = (b[1] - a[1]) / (b[0] - a[0])
    return sum(h - a[1] - slope * (x - a[0]) for x, h in p) * STEP


def check():
    folder = os.path.join(HERE, "extract")
    with open(os.path.join(folder, "signals.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    have = {(int(r["record"][4:]), r["solvent"], float(r["shift_ppm"]), int(r["hydrogens"])) for r in rows}
    if {q[0] for q in have} != set(RECORDS):
        fault("signals.csv does not have all records")
    for row in PRINTED:
        if row not in have:
            fault(f"signals.csv has no row {row}")
    for n in TRACES:
        with open(os.path.join(folder, f"trace-{n:06d}.csv"), encoding="utf-8") as f:
            points = [(float(r["shift_ppm"]), float(r["height"])) for r in csv.DictReader(f)]
        if len(points) < 5000 or max(h for _, h in points) != 1:
            fault(f"trace {n} is not complete")
        if n in AREAS:
            found = [area(points, a, b) for a, b, _ in AREAS[n]]
            found = [round(q / found[-1] * AREAS[n][-1][2], 1) for q in found]
            print(n, "areas", found)
            if max(abs(a - b) for a, b in zip(found, BOOK[n])) > 0.05:
                fault(f"trace {n}: the areas are not those of the book, {BOOK[n]}")
    print(f"{len(rows)} signals of {len(RECORDS)} records, {len(TRACES)} traces")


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
