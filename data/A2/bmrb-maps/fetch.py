#!/usr/bin/env python3
"""The maps of linalool (record 1138) and vanillin (record 597) of the BMRB: get them, and check the copies.

usage:
  python3 -I fetch.py DIR       download the raw files to DIR, compare their checksums, make extract/ again and compare it
  python3 -I fetch.py --check   check the copies in extract/ only, without the network

A map is a grid of heights. We divide each height by the noise of its map (1.4826 times the median distance from the median) and
forget the sign, so 1 is the noise.
extract/axes.csv        the first shift and the step of the rows (down) and of the columns (across) of each map
extract/cells-*.csv     the points of a map above a limit, as row, column, height
extract/spots.csv       the height of each spot that the book names: the largest height in a small window around it
extract/lines.csv       the line lists of the two records that the book prints
extract/cuts-1138.csv   two cuts down through the HMBC map of linalool, at 1.284 and at 0.95 ppm
extract/trace-1138.csv  the proton spectrum of linalool in steps of 0.002 ppm, the tallest step is 1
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
MAPS = {  # name: record, folder of the experiment, limit of the cells, window of the cells (down, across)
    "1138-cosy": (1138, "2D_1H-1H_COSY", 600, (0.9, 6.4), (0.9, 6.4)),
    "1138-cosy-twins": (1138, "2D_1H-1H_COSY", 250, (0.9, 6.4), (0.9, 6.4)),
    "1138-hsqc": (1138, "2D_1H-13C_HSQC", 12, (8, 155), (0.9, 6.4)),
    "1138-hmbc": (1138, "2D_1H-13C_HMBC", 12, (8, 160), (0.9, 6.4)),
    "597-hmbc": (597, "1H_13C_HMBC", 12, (50, 196), (3.4, 10.2)),
    "597-hsqc": (597, "1H_13C_HSQC", 25, (50, 196), (3.4, 10.2)),
}
LINALOOL_H = {"a": 5.914, "b": 5.217, "c": 5.125, "d": 5.066, "e": 2.026, "f": 1.687, "g": 1.607, "h": 1.548, "i": 1.284}
LINALOOL_C = {"A": 145.2, "B": 132.25, "C": 124.45, "D": 111.9, "E": 73.8, "F": 42.1, "G": 28.0, "H": 25.9, "I": 22.9, "J": 17.9}
VANILLIN_H = {"a": 9.773, "b": 7.424, "c": 7.389, "d": 6.963, "e": 3.843}
VANILLIN_C = {"A": 191.1, "B": 153.3, "C": 148.6, "D": 128.8, "E": 126.2, "F": 115.5, "G": 110.8, "H": 55.7}
# the comb of a signal is wide; the half width of the window across, in ppm
WIDE = {"1138": {"a": 0.032, "b": 0.02, "c": 0.013, "d": 0.016, "e": 0.04, "f": 0.006, "g": 0.006, "h": 0.012, "i": 0.006},
        "597": {"a": 0.03, "b": 0.012, "c": 0.006, "d": 0.012, "e": 0.006}}
PAIRS = {  # the two halves of a spot of one bond in the HMBC: carbon, shift of the left half, of the right half
    "1138-hmbc": [("G", 1.407, 1.155), ("D", 5.388, 5.041)],
    "597-hmbc": [("A", 9.946, 9.597), ("E", 7.589, 7.266), ("F", 7.128, 6.808), ("G", 7.548, 7.231), ("H", 3.984, 3.697)],
}
FALSE = [("1138-cosy", "row at the middle, over g", 4.62, 1.606), ("1138-cosy", "row at the middle, over i", 4.62, 1.284),
         ("1138-cosy", "a across, e down", 2.04, 5.89), ("1138-cosy", "e across, a down", 5.914, 2.026)]
# name of the map, spot, height: numbers that the book prints
PRINTED = [("1138-hmbc", "i A", 5308), ("1138-hmbc", "i E", 5730), ("1138-hmbc", "i F", 5555), ("1138-hmbc", "c B", 2),
           ("597-hmbc", "e C", 2824)]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def wanted():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: value for value, name in (row.split() for row in f)}


def sources():
    out = [(f"bmse{n:06d}.json", f"{API}bmse{n:06d}") for n in (1138, 597)]
    for n, folder in sorted({q[:2] for q in MAPS.values()}):
        out += [(f"{n}-{folder}-{f}", f"{FILES}bmse{n:06d}/nmr/set01/{folder}/pdata/1/{f}") for f in ("2rr", "procs", "proc2s")]
    return out + [(f"1138-1D_1H-{f}", f"{FILES}bmse001138/nmr/set01/1D_1H/pdata/1/{f}") for f in ("1r", "procs")]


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

    def __init__(self, folder, n, name):
        base = os.path.join(folder, f"{n}-{name}-")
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

    def twins(self):
        """Only what stands on both sides of the diagonal: the smaller one of the two heights."""
        self.z = [[min(self.z[i][j], self.z[j][i]) for j in range(self.wide)] for i in range(self.high)]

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
    rows = []
    for n in (1138, 597):
        with open(os.path.join(folder, f"bmse{n:06d}.json"), encoding="utf-8") as f:
            frames = next(iter(json.load(f).values()))["saveframes"]
        for q in frames:
            tag = dict(map(tuple, q["tags"]))
            if q["category"] == "spectral_peak_list" and tag["Experiment_name"] in ("1D 1H", "1D 13C", "2D 1H-13C HSQC", "2D [1H,13C]-HSQC", "2D [1H,13C]-HMBC"):
                loops = {p["category"]: p for p in q["loops"]}
                p = loops.get("_Peak_char") or loops["_Spectral_transition_char"]
                key = "Peak_ID" if "Peak_ID" in p["tags"] else "Spectral_transition_ID"
                for r in p["data"]:
                    d = dict(zip(p["tags"], r))
                    rows.append([n, tag["Experiment_name"], d[key], d["Spectral_dim_ID"], d["Chem_shift_val"]])
    return rows


def trace(folder):
    base = os.path.join(folder, "1138-1D_1H-")
    p = parameters(base + "procs")
    y = integers(base + "1r", p["BYTORDP"])
    left, step, bins = float(p["OFFSET"]), float(p["SW_p"]) / float(p["SF"]) / len(y), {}
    for i, h in enumerate(y):
        bins.setdefault(round((left - i * step) / 0.002), []).append(h)
    means = [(k, sum(v) / len(v)) for k, v in sorted(bins.items(), reverse=True) if 0.9 <= k * 0.002 <= 6.4]
    most = max(h for _, h in means)
    return [[f"{k * 0.002:.3f}", f"{h / most:.5f}"] for k, h in means]


def cuts(m):
    """For each row the largest height in 0.012 ppm around the shift of the tall CH3 and around an empty place."""
    out = []
    for i, row in enumerate(m.z):
        y = m.shift(m.down, i)
        if 8 <= y <= 160:
            out.append([f"{y:.2f}"] + [round(max(v for j, v in enumerate(row) if abs(m.shift(m.across, j) - x) <= 0.006), 1) for x in (1.284, 0.95)])
    return out


def make(folder, out):
    os.makedirs(out, exist_ok=True)
    axes, spots = [], []
    for name, (n, experiment, limit, down, across) in MAPS.items():
        m = Map(folder, n, experiment)
        if name.endswith("twins"):
            m.twins()
        axes.append([name, f"{m.down[0]:.6f}", f"{m.down[1]:.8f}", f"{m.across[0]:.6f}", f"{m.across[1]:.8f}"])
        write(os.path.join(out, f"cells-{name}.csv"), ["row", "column", "height"],
              [[i, j, round(v)] for i, row in enumerate(m.z) if down[0] <= m.shift(m.down, i) <= down[1]
               for j, v in enumerate(row) if v >= limit and across[0] <= m.shift(m.across, j) <= across[1]])
        if name == "1138-hmbc":
            write(os.path.join(out, "cuts-1138.csv"), ["down_ppm", "height_at_1.284", "height_at_0.95"], cuts(m))
        hs, cs = (LINALOOL_H, LINALOOL_C) if n == 1138 else (VANILLIN_H, VANILLIN_C)
        for a, x in hs.items():
            for b, y in (hs if "cosy" in name else cs).items():
                wide = WIDE[str(n)][a]
                high = 0.05 if "cosy" in name else 0.5
                spots.append([name, f"{a} {b}", y, x, f"{m.largest(y, x, high, wide):.0f}"])
        for c, left, right in PAIRS.get(name, ()):
            for half, x in (("left", left), ("right", right)):
                spots.append([name, f"one bond at {c}, {half}", cs[c], x, f"{m.largest(cs[c], x, 0.5, 0.004):.0f}"])
        for q, words, y, x in FALSE:
            if q == name:
                spots.append([name, words, y, x, f"{m.largest(y, x, 0.05, 0.04):.0f}"])
    write(os.path.join(out, "axes.csv"), ["map", "first_row_ppm", "step_down_ppm", "first_column_ppm", "step_across_ppm"], axes)
    write(os.path.join(out, "spots.csv"), ["map", "spot", "down_ppm", "across_ppm", "height"], spots)
    write(os.path.join(out, "lines.csv"), ["record", "experiment", "line", "axis", "shift_ppm"], line_lists(folder))
    write(os.path.join(out, "trace-1138.csv"), ["shift_ppm", "height"], trace(folder))


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    for name, value in wanted().items():
        if name.startswith("extract/"):
            with open(os.path.join(HERE, name), "rb") as f:
                if hashlib.sha256(f.read()).hexdigest() != value:
                    fault(f"{name} is not the file of 2026-12-23")
    spots = {(r["map"], r["spot"]): int(r["height"]) for r in rows("spots.csv")}
    for name, spot, height in PRINTED:
        if spots.get((name, spot)) != height:
            fault(f"spots.csv: {name} {spot} has {spots.get((name, spot))}, the book {height}")
    if {r["map"] for r in rows("axes.csv")} != set(MAPS):
        fault("axes.csv does not have all maps")
    for name, (_, _, limit, _, _) in MAPS.items():
        cells = rows(f"cells-{name}.csv")
        if len(cells) < 500 or min(int(r["height"]) for r in cells) < limit:
            fault(f"cells-{name}.csv is not complete")
    if len(rows("cuts-1138.csv")) < 600:
        fault("cuts-1138.csv is not complete")
    if len(rows("trace-1138.csv")) < 2700:
        fault("trace-1138.csv is not complete")
    print(f"{len(spots)} spots in {len(MAPS)} maps")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    want = wanted() if os.path.exists(os.path.join(HERE, "SHA256SUMS")) else {}
    for name, url in sources():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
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
