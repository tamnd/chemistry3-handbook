#!/usr/bin/env python3
"""Three records of the BMRB for the chapter on two hands: get them, and check the copies.

usage:
  python3 -I fetch.py DIR       download the records to DIR, compare their checksums, make extract/ again and compare it
  python3 -I fetch.py --check   check the copies in extract/ only, without the network

extract/carbon-lines.csv     the ten carbon lines of two bottles of carvone, from the peak lists
extract/assigned.csv         the shift of each atom of carvone (1202) and of linalool (1138)
extract/hsqc-spots.csv       the spots of the HSQC of carvone (1202), from the peak list
extract/trace-NNNNNN.csv     the measured proton spectrum of both bottles in steps of 0.001 ppm; the tallest step is 1
extract/map-001202.csv       a piece of the measured HSQC: carbon shift, proton shift, height; the tallest point is 1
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
RECORDS = (500, 1138, 1202)
BOTTLES = (1202, 500)
STEP = 0.001
PIECE = (2.10, 2.85, 28.5, 45.5)  # proton from, to, carbon from, to: the two CH2 groups and the CH beside them

# numbers that the book prints
LINES = {
    1202: (199.860, 146.690, 144.695, 135.400, 110.451, 43.125, 42.434, 31.212, 20.536, 15.733),
    500: (199.815, 146.708, 144.633, 135.424, 110.452, 43.142, 42.452, 31.227, 20.533, 15.719),
}
SPOTS = [(42.988, 2.354), (42.988, 2.582), (42.248, 2.680), (31.171, 2.292), (31.188, 2.437)]
LINALOOL = {"C8": 41.812, "C6": 22.801, "C10": 73.507, "C4": 27.862}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def name(n):
    return f"bmse{n:06d}"


def sources():
    out = [(f"{name(n)}.json", f"{API}{name(n)}") for n in RECORDS]
    for n, folder in ((1202, "1D_1H"), (500, "1H")):
        out += [(f"{name(n)}.{f}", f"{FILES}{name(n)}/nmr/set01/{folder}/pdata/1/{f}") for f in ("1r", "procs")]
    folder = f"{FILES}{name(1202)}/nmr/set01/2D_1H-13C_HSQC/pdata/1/"
    return out + [(f"{name(1202)}.hsqc.{f}", folder + f) for f in ("2rr", "procs", "proc2s")]


def entry(folder, n):
    with open(os.path.join(folder, name(n) + ".json"), encoding="utf-8") as f:
        return next(iter(json.load(f).values()))["saveframes"]


def loops(frame, category):
    return [dict(zip(q["tags"], r)) for q in frame["loops"] if q["category"] == category for r in q["data"]]


def assigned(folder, n):
    rows = [r for q in entry(folder, n) if q["category"] == "assigned_chemical_shifts" for r in loops(q, "_Atom_chem_shift")]
    return [[name(n), r["Atom_type"], r["Atom_ID"], r["Val"]] for r in rows]


def peaks(folder, n, experiment):
    """The places of the peaks of one experiment: {number of the peak: {dimension: shift}}."""
    out = {}
    for q in entry(folder, n):
        if q["category"] == "spectral_peak_list" and dict(map(tuple, q["tags"]))["Experiment_name"] == experiment:
            for r in loops(q, "_Peak_char") + loops(q, "_Spectral_transition_char"):
                peak = r.get("Peak_ID") or r.get("Spectral_transition_ID")
                out.setdefault(int(peak), {})[r["Spectral_dim_ID"]] = float(r["Chem_shift_val"])
    return [out[k] for k in sorted(out)]


def parameters(path):
    with open(path, encoding="latin-1") as f:
        text = f.read()
    return lambda key: float(re.search(r"##\$" + key + r"= *(\S+)", text).group(1))


def numbers(path, value):
    y = array.array("i")
    with open(path, "rb") as f:
        y.frombytes(f.read())
    if (value("BYTORDP") == 1) != (sys.byteorder == "big"):
        y.byteswap()
    return y


def trace(folder, n):
    base = os.path.join(folder, name(n) + ".")
    value = parameters(base + "procs")
    y = numbers(base + "1r", value)
    left, step = value("OFFSET"), value("SW_p") / value("SF") / len(y)
    bins = {}
    for i, h in enumerate(y):
        bins.setdefault(round((left - i * step) / STEP), []).append(h)
    means = [(k, sum(v) / len(v)) for k, v in sorted(bins.items(), reverse=True) if -0.1 <= k * STEP <= 7.5]
    most = max(h for _, h in means)
    return [[f"{k * STEP:.3f}", f"{h / most:.5f}"] for k, h in means]


def piece(folder):
    base = os.path.join(folder, name(1202) + ".hsqc.")
    a, b = parameters(base + "procs"), parameters(base + "proc2s")
    z = numbers(base + "2rr", a)
    wide, high, tile_x, tile_y = int(a("SI")), int(b("SI")), int(a("XDIM")), int(b("XDIM"))
    scale = lambda p, i, n: p("OFFSET") - i * p("SW_p") / p("SF") / n
    rows = []
    for i in range(high):
        for j in range(wide):
            carbon, proton = scale(b, i, high), scale(a, j, wide)
            if PIECE[0] <= proton <= PIECE[1] and PIECE[2] <= carbon <= PIECE[3]:
                tile = (i // tile_y) * (wide // tile_x) + j // tile_x
                rows.append((carbon, proton, z[tile * tile_x * tile_y + (i % tile_y) * tile_x + j % tile_x]))
    most = max(q[2] for q in rows)
    return [[f"{c:.3f}", f"{p:.4f}", f"{h / most:.4f}"] for c, p, h in rows]


def write(path, head, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(head)
        out.writerows(rows)


def make(folder, out):
    os.makedirs(out, exist_ok=True)
    lines = []
    for n in BOTTLES:
        places = [p["1"] for p in peaks(folder, n, "1D 13C")] if n == 1202 else [float(r[3]) for r in assigned(folder, n) if r[1] == "C"]
        lines += [[name(n), k, f"{v:.3f}"] for k, v in enumerate(sorted(places, reverse=True), 1)]
    write(os.path.join(out, "carbon-lines.csv"), ["record", "line", "shift_ppm"], lines)
    write(os.path.join(out, "assigned.csv"), ["record", "element", "atom", "shift_ppm"], assigned(folder, 1202) + assigned(folder, 1138))
    spots = [[name(1202), f"{p['1']:.3f}", f"{p['2']:.3f}"] for p in peaks(folder, 1202, "2D 1H-13C HSQC")]
    write(os.path.join(out, "hsqc-spots.csv"), ["record", "carbon_ppm", "proton_ppm"], spots)
    for n in BOTTLES:
        write(os.path.join(out, f"trace-{n:06d}.csv"), ["shift_ppm", "height"], trace(folder, n))
    write(os.path.join(out, "map-001202.csv"), ["carbon_ppm", "proton_ppm", "height"], piece(folder))


def table(file):
    with open(os.path.join(HERE, "extract", file), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("carbon-lines.csv")
    for n, want in LINES.items():
        have = tuple(float(r["shift_ppm"]) for r in rows if r["record"] == name(n))
        if have != want:
            fault(f"the carbon lines of {name(n)} are not those of the book")
    spots = {(float(r["carbon_ppm"]), float(r["proton_ppm"])) for r in table("hsqc-spots.csv")}
    for spot in SPOTS:
        if spot not in spots:
            fault(f"hsqc-spots.csv has no spot {spot}")
    shifts = {(r["record"], r["atom"]): float(r["shift_ppm"]) for r in table("assigned.csv")}
    for atom, want in LINALOOL.items():
        if round(shifts.get((name(1138), atom), 0), 3) != want:
            fault(f"assigned.csv does not have {want} for {atom} of linalool")
    for n in BOTTLES:
        points = [(float(r["shift_ppm"]), float(r["height"])) for r in table(f"trace-{n:06d}.csv")]
        if len(points) < 7000 or max(h for _, h in points) != 1:
            fault(f"trace {n} is not complete")
    grid = table("map-001202.csv")
    carbons, protons = ({r[k] for r in grid} for k in ("carbon_ppm", "proton_ppm"))
    if len(grid) != len(carbons) * len(protons):
        fault("map-001202.csv has holes")
    print(f"{len(rows)} carbon lines, {len(spots)} spots, {len(shifts)} shifts, a map of {len(carbons)} by {len(protons)} points")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {file: value for value, file in (row.split() for row in f)}
    for file, url in sources():
        path = os.path.join(out, file)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(1)
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(file):
                fault(f"{path} is not the file of 2026-12-23")
    make(out, os.path.join(out, "extract"))
    for file in sorted(os.listdir(os.path.join(out, "extract"))):
        with open(os.path.join(out, "extract", file), "rb") as a, open(os.path.join(HERE, "extract", file), "rb") as b:
            if a.read() != b.read():
                fault(f"extract/{file} comes out another way")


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
