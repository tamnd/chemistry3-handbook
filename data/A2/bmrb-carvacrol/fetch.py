#!/usr/bin/env python3
"""The spectra of carvacrol (record 1154) of the BMRB: get them, and check the copies.

usage:
  python3 -I fetch.py DIR       download the raw files to DIR, compare their checksums, make extract/ again and compare it
  python3 -I fetch.py --check   check the copies in extract/ only, without the network

A map is a grid of heights. We divide each height by the noise of the map (1.4826 times the median distance from the median) and
forget the sign, so 1 is the noise.
extract/axes.csv        the first shift and the step of the rows (down) and of the columns (across) of the HMBC map
extract/cells-hmbc.csv  the points of the map above a limit, as row, column, height
extract/spots.csv       for each proton signal and each carbon line the largest height in a small window around the place of a spot
extract/lines.csv       the line lists of the record that the book prints
extract/trace.csv       the proton spectrum in steps of 0.002 ppm, the tallest step is 1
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
LIMIT, DOWN, ACROSS = 150, (8, 160), (0.9, 7.4)       # the cells: the limit, the window down and the window across
PROTONS = {"a": 7.035, "b": 6.724, "c": 6.649, "d": 4.756, "e": 2.816, "f": 2.210, "g": 1.216}
CARBONS = {"A": 153.56, "B": 148.44, "C": 130.81, "D": 120.82, "E": 118.77, "F": 112.97, "G": 33.66, "H": 24.00, "I": 15.33}
# the comb of a signal is wide; the half width of the window across, in ppm
WIDE = {"a": 0.012, "b": 0.012, "c": 0.006, "d": 0.006, "e": 0.03, "f": 0.006, "g": 0.01}
LISTS = ("1D 1H", "1D 13C", "1D DEPT90", "2D [1H,13C]-HSQC", "2D 1H-13C HSQC")
PRINTED = {"f A": 7339, "f B": 498, "f C": 8120, "f D": 8130, "f F": 344, "e A": 9, "a A": 1246, "a B": 1294, "d D": 1344, "d F": 1222}  # spot: height, numbers that the book prints

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def wanted():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: value for value, name in (row.split() for row in f)}


def sources():
    base = f"{FILES}bmse001154/nmr/set01/"
    return [("bmse001154.json", f"{API}bmse001154")] \
        + [(f"HMBC-{f}", f"{base}2D_1H-13C_HMBC/pdata/1/{f}") for f in ("2rr", "procs", "proc2s")] \
        + [(f"1H-{f}", f"{base}1D_1H/pdata/1/{f}") for f in ("1r", "procs")]


def parameters(path):
    with open(path, encoding="latin-1") as f:
        return dict(re.findall(r"##\$(\w+)= *(\S+)", f.read()))


def integers(path, order):
    y = array.array("i")
    with open(path, "rb") as f:
        y.frombytes(f.read())
    if (order == "1") != (sys.byteorder == "big"):
        y.byteswap()
    return y


def middle(values):
    v = sorted(values)
    n = len(v)
    return (v[n // 2] + v[(n - 1) // 2]) / 2


class Map:
    """A grid of heights in units of the noise, with row(shift) and column(shift)."""

    def __init__(self, base):
        a, b = parameters(base + "procs"), parameters(base + "proc2s")
        self.wide, self.high = int(a["SI"]), int(b["SI"])
        w, h = int(a["XDIM"]), int(b["XDIM"])
        raw = integers(base + "2rr", a["BYTORDP"])
        z, k = [[0] * self.wide for _ in range(self.high)], 0
        for top in range(0, self.high, h):          # the file has the grid in tiles
            for left in range(0, self.wide, w):
                for i in range(top, top + h):
                    z[i][left:left + w] = raw[k:k + w]
                    k += w
        mid = middle(raw)
        noise = 1.4826 * middle([abs(v - mid) for v in raw])
        self.z = [[abs(v) / noise for v in row] for row in z]
        self.down = float(b["OFFSET"]), float(b["SW_p"]) / float(b["SF"]) / self.high
        self.across = float(a["OFFSET"]), float(a["SW_p"]) / float(a["SF"]) / self.wide

    def shift(self, axis, k):
        return axis[0] - k * axis[1]

    def largest(self, down, across, dd, da):
        rows = [i for i in range(self.high) if abs(self.shift(self.down, i) - down) <= dd]
        columns = [j for j in range(self.wide) if abs(self.shift(self.across, j) - across) <= da]
        return max(self.z[i][j] for i in rows for j in columns)


def write(path, head, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(head)
        out.writerows(rows)


def line_lists(folder):
    out = []
    with open(os.path.join(folder, "bmse001154.json"), encoding="utf-8") as f:
        frames = next(iter(json.load(f).values()))["saveframes"]
    for q in frames:
        tag = dict(map(tuple, q["tags"]))
        if q["category"] == "spectral_peak_list" and tag["Experiment_name"] in LISTS:
            loops = {p["category"]: p for p in q["loops"]}
            p = loops.get("_Peak_char") or loops["_Spectral_transition_char"]
            key = "Peak_ID" if "Peak_ID" in p["tags"] else "Spectral_transition_ID"
            for r in p["data"]:
                d = dict(zip(p["tags"], r))
                out.append([tag["Experiment_name"], d[key], d["Spectral_dim_ID"], d["Chem_shift_val"]])
    return out


def trace(folder):
    base = os.path.join(folder, "1H-")
    p = parameters(base + "procs")
    y = integers(base + "1r", p["BYTORDP"])
    left, step, bins = float(p["OFFSET"]), float(p["SW_p"]) / float(p["SF"]) / len(y), {}
    for i, h in enumerate(y):
        bins.setdefault(round((left - i * step) / 0.002), []).append(h)
    means = [(k, sum(v) / len(v)) for k, v in sorted(bins.items(), reverse=True) if ACROSS[0] <= k * 0.002 <= ACROSS[1]]
    most = max(h for _, h in means)
    return [[f"{k * 0.002:.3f}", f"{h / most:.5f}"] for k, h in means]


def make(folder, out):
    os.makedirs(out, exist_ok=True)
    m = Map(os.path.join(folder, "HMBC-"))
    write(os.path.join(out, "axes.csv"), ["map", "first_row_ppm", "step_down_ppm", "first_column_ppm", "step_across_ppm"],
          [["hmbc", f"{m.down[0]:.6f}", f"{m.down[1]:.8f}", f"{m.across[0]:.6f}", f"{m.across[1]:.8f}"]])
    write(os.path.join(out, "cells-hmbc.csv"), ["row", "column", "height"],
          [[i, j, round(v)] for i, row in enumerate(m.z) if DOWN[0] <= m.shift(m.down, i) <= DOWN[1]
           for j, v in enumerate(row) if v >= LIMIT and ACROSS[0] <= m.shift(m.across, j) <= ACROSS[1]])
    write(os.path.join(out, "spots.csv"), ["spot", "down_ppm", "across_ppm", "height"],
          [[f"{a} {b}", y, x, f"{m.largest(y, x, 0.5, WIDE[a]):.0f}"] for a, x in PROTONS.items() for b, y in CARBONS.items()])
    write(os.path.join(out, "lines.csv"), ["experiment", "line", "axis", "shift_ppm"], line_lists(folder))
    write(os.path.join(out, "trace.csv"), ["shift_ppm", "height"], trace(folder))


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    for name, value in wanted().items():
        if name.startswith("extract/"):
            with open(os.path.join(HERE, name), "rb") as f:
                if hashlib.sha256(f.read()).hexdigest() != value:
                    fault(f"{name} is not the file of 2026-12-23")
    spots = {r["spot"]: int(r["height"]) for r in rows("spots.csv")}
    for spot, height in PRINTED.items():
        if spots.get(spot) != height:
            fault(f"spots.csv: {spot} has {spots.get(spot)}, the book {height}")
    cells = rows("cells-hmbc.csv")
    if len(cells) < 500 or min(int(r["height"]) for r in cells) < LIMIT:
        fault("cells-hmbc.csv is not complete")
    if len(rows("trace.csv")) < 3200:
        fault("trace.csv is not complete")
    print(f"{len(spots)} places of spots, {len(cells)} cells")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    want = wanted() if os.path.exists(os.path.join(HERE, "SHA256SUMS")) else {}
    for name, url in sources():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "generic-reader/1.0"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(1)
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(name):
                fault(f"{path} is not the file of 2026-12-23")
    make(out, os.path.join(out, "extract"))
    for name in sorted(os.listdir(os.path.join(out, "extract"))):
        with open(os.path.join(out, "extract", name), "rb") as a:
            here = os.path.join(HERE, "extract", name)
            if not os.path.exists(here) or a.read() != open(here, "rb").read():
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
