#!/usr/bin/env python3
"""Hydrogens on oxygen in records of the BMRB: signals, measured traces and the places of the OH. Get them, and check the copies.

usage:
  python3 -I fetch.py DIR       download the records to DIR, compare their checksums, make extract/ again and compare it
  python3 -I fetch.py --check   check the copies in extract/ only, without the network

extract/signals.csv has one row for each group of protons with one shift. extract/trace-NNN.csv has a proton spectrum in
steps of 0.002 ppm: each height is the mean of the measured points of the step, and the tallest step has the height 1.
extract/hydroxyl.csv has the lines of OH that the records do not list. We read them in the traces with this program.
extract/program.csv has the name of the program of the instrument and the place where it sent its radio waves.
extract/areas.csv has areas of the traces in the windows of WINDOWS, each above a straight line through the ends of its window.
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
RECORDS = (92, 259, 343, 520, 540, 582, 583, 585, 586, 592, 597, 602, 612, 659, 709)
TRACES = (92, 259, 343, 540, 582, 583, 585, 597, 659, 709)
RAW = tuple(sorted({*TRACES, 520, 586, 592, 602, 612}))
PROGRAMS = (259, 343, 520, 540, 585, 592, 602, 612, 659)
STEP = 0.002

# record, solvent, shift, hydrogens: numbers that the book prints
PRINTED = [
    (659, "D2O", 3.831, 2), (659, "D2O", 2.854, 2), (709, "benzene", 2.376, 3), (709, "benzene", 1.879, 3), (540, "CDCl3", 4.655, 2), (540, "CDCl3", 2.361, 3),
    (597, "DMSO", 9.771, 1), (597, "DMSO", 3.840, 3), (343, "D2O", 9.461, 1), (343, "D2O", 3.826, 3),
    (582, "DMSO", 9.79, 1), (582, "DMSO", 7.762, 2), (582, "DMSO", 6.930, 2), (259, "D2O", 9.601, 1), (259, "D2O", 7.79, 2),
    (583, "DMSO", 7.791, 2), (583, "DMSO", 6.823, 2), (92, "D2O", 7.804, 2), (92, "D2O", 6.912, 2),
]
# record: windows in ppm, and the window and the hydrogens that set the scale
WINDOWS = {
    659: ([(7.15, 7.55), (3.7, 3.95), (2.72, 2.98)], 1, 2),
    259: ([(9.5, 9.7), (7.65, 7.9), (6.7, 7.05)], 1, 2),
    582: ([(10.3, 10.9), (9.7, 9.88), (7.65, 7.87), (6.83, 7.03)], 2, 2),
    343: ([(9.35, 9.55), (7.35, 7.5), (7.2, 7.35), (6.7, 6.9), (3.7, 3.95)], 4, 3),
    597: ([(10.1, 10.4), (9.6, 9.9), (7.3, 7.5), (6.85, 7.05), (3.7, 3.95)], 4, 3),
    92: ([(7.6, 7.95), (6.7, 7.05)], 0, 2),
    583: ([(9.6, 10.9), (7.6, 7.95), (6.7, 6.95)], 1, 2),
    540: ([(4.5, 4.8), (2.2, 2.5), (1.65, 2.05)], 1, 3),
    709: ([(7.5, 7.8), (2.2, 2.55), (1.75, 2.0)], 1, 3),
    592: ([(4.70, 4.80), (3.95, 4.15)], 1, 2),
    602: ([(4.71, 4.81), (4.0, 4.2)], 1, 2),
    612: ([(4.72, 4.82), (4.0, 4.2)], 1, 2),
}
# areas that the book prints
BOOK = {659: [3.2, 2.0, 2.0], 259: [1.0, 2.0, 2.0], 582: [0.5, 0.9, 2.0, 1.9], 343: [0.7, 0.8, 0.8, 0.7, 3.0], 597: [0.8, 0.8, 1.7, 0.8, 3.0],
        92: [2.0, 2.0], 583: [0.9, 2.0, 2.3], 540: [0.0, 3.0, 1.6], 709: [0.9, 3.0, 3.3],
        592: [0.1, 2.0], 602: [0.2, 2.0], 612: [0.9, 2.0]}
# record, carrier of the hydrogen, solvent, window of its line in ppm
OH = [
    (520, "alcohol", "CDCl3", 1.66, 1.75), (540, "alcohol", "CDCl3", 1.65, 2.05),
    (585, "alcohol", "DMSO", 4.38, 4.46), (586, "alcohol", "DMSO", 4.39, 4.47), (592, "alcohol", "DMSO", 4.70, 4.80),
    (602, "alcohol", "DMSO", 4.71, 4.81), (612, "alcohol", "DMSO", 4.72, 4.82),
    (586, "phenol", "DMSO", 7.95, 8.07), (612, "phenol", "DMSO", 8.32, 8.42), (585, "phenol", "DMSO", 8.5, 8.75), (602, "phenol", "DMSO", 8.9, 9.07),
    (592, "phenol", "DMSO", 9.38, 9.48), (597, "phenol", "DMSO", 10.2, 10.32), (582, "phenol", "DMSO", 10.2, 11.0), (583, "phenol", "DMSO", 9.4, 11.0),
]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def wanted():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: value for value, name in (row.split() for row in f)}


def sources():
    out = [(f"bmse{n:06d}.json", f"{API}bmse{n:06d}") for n in RECORDS]
    for n in RAW:
        out += [(f"bmse{n:06d}.{f}", f"{FILES}bmse{n:06d}/nmr/set01/1H/pdata/1/{f}") for f in ("1r", "procs")]
    out += [(f"bmse{n:06d}.acqus", f"{FILES}bmse{n:06d}/nmr/set01/1H/acqus") for n in PROGRAMS]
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


def points(folder, n):
    """Shift and height of each measured point, from left to right, and the megahertz of the proton."""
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
    return [(left - i * step, h) for i, h in enumerate(y)], value("SF")


def trace(folder, n):
    bins = {}
    for x, h in points(folder, n)[0]:
        bins.setdefault(round(x / STEP), []).append(h)
    means = [(k, sum(v) / len(v)) for k, v in sorted(bins.items(), reverse=True) if -0.2 <= k * STEP <= 11.6]
    most = max(h for _, h in means)
    return [[f"{k * STEP:.3f}", f"{h / most:.5f}"] for k, h in means]


def hydroxyl(folder):
    """Place, lines and width at half height of the line of each OH in OH."""
    rows = []
    for n, kind, solvent, low, high in OH:
        p, mhz = points(folder, n)
        p = [q for q in p if low < q[0] < high]
        broad = high - low > 0.35
        m = 40 if broad else 1  # a broad hill has noise on it: the mean of 81 points
        flat = sorted(h for _, h in p)[len(p) // 50]
        y = [(p[i][0], sum(h for _, h in p[i - m:i + m + 1]) / (2 * m + 1) - flat) for i in range(m, len(p) - m)]
        top = max(h for _, h in y)
        tips = [y[i][0] for i in range(4, len(y) - 4) if y[i][1] > 0.35 * top and y[i][1] == max(h for _, h in y[i - 4:i + 5])]
        tips = [t for i, t in enumerate(tips) if i == 0 or tips[i - 1] - t > 0.004]
        if broad:
            tips = [max(y, key=lambda q: q[1])[0]]
        at = max(y, key=lambda q: q[1])[0]
        a = b = [i for i, q in enumerate(y) if q[0] == at][0]
        while y[a][1] > top / 2:
            a -= 1
        while y[b][1] > top / 2:
            b += 1
        width = f"{(y[a][0] - y[b][0]) * mhz:.0f}" if len(tips) == 1 else f"{(y[a][0] - y[b][0]) * mhz:.1f}"
        split = f"{(tips[0] - tips[-1]) * mhz / (len(tips) - 1):.1f}" if len(tips) > 1 else ""
        rows.append([f"bmse{n:06d}", kind, solvent, f"{sum(tips) / len(tips):.2f}", len(tips), split, width])
    return rows


def write(path, head, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(head)
        out.writerows(rows)


def make(folder, out):
    os.makedirs(out, exist_ok=True)
    write(os.path.join(out, "signals.csv"), ["record", "solvent", "proton_mhz", "shift_ppm", "hydrogens", "atoms"], signals(folder))
    write(os.path.join(out, "hydroxyl.csv"), ["record", "carrier", "solvent", "shift_ppm", "lines", "splitting_hz", "width_hz"], hydroxyl(folder))
    rows = []
    for n in PROGRAMS:
        with open(os.path.join(folder, f"bmse{n:06d}.acqus"), encoding="latin-1") as f:
            text = f.read()
        value = lambda key: re.search(r"##\$" + key + r"= *<?([^>\s]+)", text).group(1)
        with open(os.path.join(folder, f"bmse{n:06d}.procs"), encoding="latin-1") as f:
            zero = float(re.search(r"##\$SF= *(\S+)", f.read()).group(1))  # the frequency of 0 ppm on this sheet
        place = ((float(value("BF1")) - zero) * 1e6 + float(value("O1"))) / zero
        rows.append([f"bmse{n:06d}", value("PULPROG"), value("BF1"), value("O1"), f"{place:.3f}"])
    write(os.path.join(out, "program.csv"), ["record", "program", "proton_mhz", "offset_hz", "place_ppm"], rows)
    rows = []
    for n, (windows, at, hydrogens) in WINDOWS.items():
        p = points(folder, n)[0]
        found = [area(p, a, b) for a, b in windows]
        rows += [[f"bmse{n:06d}", a, b, f"{q / found[at] * hydrogens:.2f}"] for (a, b), q in zip(windows, found)]
    write(os.path.join(out, "areas.csv"), ["record", "from_ppm", "to_ppm", "area"], rows)
    for n in TRACES:
        write(os.path.join(out, f"trace-{n:06d}.csv"), ["shift_ppm", "height"], trace(folder, n))


def area(points, low, high, edge=30):
    """The area between two shifts above a straight line through the two ends of the window."""
    p = [q for q in points if low < q[0] < high]
    a, b = ([sum(q[i] for q in part) / edge for i in (0, 1)] for part in (p[:edge], p[-edge:]))
    slope = (b[1] - a[1]) / (b[0] - a[0])
    return sum(h - a[1] - slope * (x - a[0]) for x, h in p)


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
    with open(os.path.join(folder, "areas.csv"), encoding="utf-8") as f:
        found = {}
        for r in csv.DictReader(f):
            found.setdefault(int(r["record"][4:]), []).append(float(r["area"]))
    for n, book in BOOK.items():
        if len(found[n]) != len(book) or max(abs(a - b) for a, b in zip(found[n], book)) > 0.051:
            fault(f"record {n}: the areas {found[n]} are not those of the book, {book}")
    with open(os.path.join(folder, "hydroxyl.csv"), encoding="utf-8") as f:
        if len(list(csv.DictReader(f))) != len(OH):
            fault("hydroxyl.csv is not complete")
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
