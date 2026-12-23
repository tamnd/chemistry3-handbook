#!/usr/bin/env python3
"""The sheets of Chapter 14 of A2: get the records again, and check the copies.

usage:
  python3 -I fetch.py DIR       download the records to DIR, compare their checksums, make the tables again and compare them
  python3 -I fetch.py --check   check the copies in extract/ only, without the network

This program and CITATION.md tell which record belongs to which file. If you want to solve the files, read them later.

extract/bmrb-lines.csv   the measured lines of the 22 files from the BMRB, with their heights
extract/chemotion.csv    the descriptions of the 12 substances from the Chemotion Repository, word for word (a hyphen for each long dash)
extract/spots.csv        the heights of the places in the maps of four files, in units of the noise
extract/signals.csv      the sheets of the book, typed by us; this program compares them with the first two tables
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
BMRB = {1: 363, 2: 439, 3: 402, 4: 844, 6: 407, 7: 458, 8: 433, 10: 474, 11: 527, 14: 670, 15: 1194, 16: 356, 17: 677, 18: 1108,
        20: 1191, 22: 1274, 23: 624, 24: 1295, 25: 1104, 28: 638, 29: 1269, 30: 662}
CHEMOTION = {"first case": "wnnfoaqkfkijqp", "second case": "kdoycaadbinrep", "sealed case": "fkshoqtwuwcwtg", "rival": "bqskgnhsfvzdgz",
             "5": "kqevifkpzogbmz", "9": "avpyqkslyisfpo", "12": "ovwyeqovudkznu", "13": "btfqkiatrpgrbs", "19": "gouhyaryywkxhs",
             "21": "ajkvqekcuacumd", "26": "apsmuyylxzulms", "27": "hrvqmqwvgkydcf"}
CODES = {"mass": "chmo0000470", "infrared": "chmo0000630", "carbon": "chmo0000595", "proton": "chmo0000593"}
FOLDERS = {(23, "HMBC"): "1H_13C_HMBC", (23, "COSY"): "HH_COSY", (28, "HMBC"): "1H_13C_HMBC", (28, "COSY"): "HH_COSY",
           (25, "HMBC"): "2D_1H-13C_HMBC", (25, "COSY"): "2D_1H-1H_COSY", (29, "HMBC"): "8", (29, "COSY"): "9"}
PROTONS = {23: [7.69, 6.79, 6.76, 2.31], 25: [8.01, 7.59, 7.47, 4.30, 1.77, 1.42, 0.95],
           28: [6.84, 4.79, 4.74, 2.46, 2.25, 2.12, 1.92, 1.77, 1.46], 29: [7.27, 6.11, 2.30, 2.07, 1.76, 1.62, 1.49, 1.07]}
CARBONS = {23: [175.8, 159.7, 145.5, 130.5, 120.4, 115.9, 20.8], 25: [168.1, 134.2, 131.6, 130.4, 129.6, 66.2, 29.5, 23.4, 14.4],
           28: [194.2, 150.8, 148.4, 141.3, 109.6, 40.7, 31.8, 26.4, 21.2], 29: [198.9, 143.2, 136.05, 131.6, 39.7, 33.75, 28.8, 27.2, 21.8, 18.9]}
# The numbers that the book prints for the worked cases, the sealed case and its rival. Typed from the book.
PRINTED = {
    ("first case", "mass"): "166 (26)|124 (100)|166.0623", ("first case", "infrared"): "3357|1725",
    ("first case", "carbon"): "170.3 (C|156.5 (C|151.3 (C|140.8 (C|114.4 (CH)|114.1 (CH)|106.4 (CH)|21.5 (CH3)|21.3 (CH3)",
    ("first case", "proton"): "6.48-6.46 (m, 2H)|6.36 (t, J = 1.7 Hz, 1H)|5.65 (br|2.28 (s, 3H)|2.27 (s, 3H)",
    ("second case", "mass"): "208 (|166 (|124 (|208.0728", ("second case", "infrared"): "1762",
    ("second case", "carbon"): "169.2 (|151.0 (|140.5 (|119.8 (|112.6 (|21.5 (|21.2 (",
    ("second case", "proton"): "6.80-6.79 (m, 2H)|6.72 (t, J = 1.8 Hz, 1H)|2.35 (s, 3H)|2.27 (s, 6H)",
    ("sealed case", "mass"): "236 (6)|194 (35)|152 (93)|137 (100)|236.0681",
    ("sealed case", "infrared"): "1765 (vs)|1684 (vs)|1604 (s)|1579|1366|1248|1186|1149|1119|1013",
    ("sealed case", "carbon"): "196.4 (|169.1 (|168.4 (|154.1 (|150.2 (|131.5 (|128.2 (|119.2 (|117.5 (|29.5 (|21.2 (",
    ("sealed case", "proton"): "7.84 (d, J = 8.6 Hz, 1H)|7.09 (dd, J = 8.6 Hz, J = 2.1 Hz, 1H)|6.95 (d, J = 2.1 Hz, 1H)|2.53 (s, 3H)|2.33 (s, 3H)|2.29 (s, 3H)",
    ("rival", "mass"): "236 (8)|194 (35)|152 (100)|137 (74)", ("rival", "infrared"): "1765 (vs)|1698 (s)",
    ("rival", "carbon"): "198.5 (C|168.8 (2C|147.8 (2C|130.9 (CH)|127.9 (C|120.5 (2C, CH)|31.2 (CH3)|21.1 (2C, CH3)",
    ("rival", "proton"): "7.41 (t, J = 8.3 Hz, 1H)|7.04 (d, J = 8.2 Hz, 2H)|2.45 (s, 3H)|2.26 (s, 6H)",
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(path, head, data):
    with open(path, "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(head)
        out.writerows(data)


def wanted():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: value for value, name in (row.split(None, 1) for row in f.read().splitlines())}


def sources():
    out = [(f"bmse{n:06d}.json", f"{API}bmse{n:06d}") for n in BMRB.values()]
    for (n, name), folder in FOLDERS.items():
        out += [(f"{n}-{name}-{f}", f"{FILES}bmse{BMRB[n]:06d}/nmr/set01/{folder}/pdata/1/{f}") for f in ("2rr", "procs", "proc2s")]
    return out


def ask(url):
    request = urllib.request.Request(url, headers={"User-Agent": "book-data-check/1.0"})
    with urllib.request.urlopen(request, timeout=300) as r:
        body = r.read()
    time.sleep(1)
    return body


def descriptions(folder):
    """One line for each spectrum: case, witness, DOI, words of the description."""
    path = os.path.join(folder, "chemotion.csv")
    if not os.path.exists(path):
        table = []
        for case, key in CHEMOTION.items():
            for witness, code in CODES.items():
                if witness in ("mass", "infrared") and case.isdigit():
                    continue
                doi = f"10.14272/{key}-uhfffaoysa-n/{code}"
                a = json.loads(ask("https://api.datacite.org/dois/" + doi))["data"]["attributes"]
                if a["rightsList"][0]["rightsIdentifier"] != "cc-by-4.0":
                    fault(f"another licence: {doi}")
                table.append([case, witness, doi, " ".join(a["descriptions"][0]["description"].split()).replace("\u2013", "-")])
        write(path, ["case", "witness", "doi", "description"], table)


def bmrb_lines(folder):
    table = []
    for n, record in BMRB.items():
        with open(os.path.join(folder, f"bmse{record:06d}.json"), encoding="utf-8") as f:
            frames = next(iter(json.load(f).values()))["saveframes"]
        for q in frames:
            witness = {"1D 1H": "proton", "1D 13C": "carbon"}.get(dict(map(tuple, q["tags"])).get("Experiment_name"))
            if q["category"] != "spectral_peak_list" or not witness:
                continue
            loops = {p["category"]: p for p in q["loops"]}
            for kind, key in (("line", "Spectral_transition"), ("peak", "Peak")):       # single lines; whole signals
                p, g, high = loops.get(f"_{key}_char"), loops.get(f"_{key}_general_char"), {}
                for r in g["data"] if g else ():
                    d = dict(zip(g["tags"], r))
                    high.setdefault(d[key + "_ID"], d["Intensity_val"])
                for r in p["data"] if p else ():
                    d = dict(zip(p["tags"], r))
                    table.append([n, record, witness, kind, d["Chem_shift_val"], high.get(d[key + "_ID"], "")])
    return table


def parameters(path):
    with open(path, encoding="latin-1") as f:
        return dict(re.findall(r"##\$(\w+)= *(\S+)", f.read()))


class Map:
    """A grid of heights. The noise, 1.4826 times the median height without its sign, is 1."""

    def __init__(self, base):
        a, b = parameters(base + "procs"), parameters(base + "proc2s")
        self.wide, self.high = int(a["SI"]), int(b["SI"])
        w, h = int(a["XDIM"]), int(b["XDIM"])
        raw = array.array("i")
        with open(base + "2rr", "rb") as f:
            raw.frombytes(f.read())
        if (a["BYTORDP"] == "1") != (sys.byteorder == "big"):
            raw.byteswap()
        self.z, k = [[0] * self.wide for _ in range(self.high)], 0
        for top in range(0, self.high, h):          # the file has the grid in tiles
            for left in range(0, self.wide, w):
                for i in range(top, top + h):
                    self.z[i][left:left + w] = raw[k:k + w]
                    k += w
        self.noise = 1.4826 * sorted(abs(v) for v in raw)[len(raw) // 2]
        self.down = float(b["OFFSET"]), float(b["SW_p"]) / float(b["SF"]) / self.high
        self.across = float(a["OFFSET"]), float(a["SW_p"]) / float(a["SF"]) / self.wide

    def largest(self, down, across, dd, da):
        i0, i1 = (int((self.down[0] - down + s * dd) / self.down[1]) for s in (-1, 1))
        j0, j1 = (int((self.across[0] - across + s * da) / self.across[1]) for s in (-1, 1))
        return max(abs(v) for row in self.z[i0:i1 + 1] for v in row[j0:j1 + 1]) / self.noise


def spots(folder):
    table = []
    for n, name in FOLDERS:
        m = Map(os.path.join(folder, f"{n}-{name}-"))
        for x in PROTONS[n]:
            for y in (CARBONS if name == "HMBC" else PROTONS)[n]:
                if name == "HMBC" or y < x:
                    height = m.largest(y, x, max(0.5, 0.6 * m.down[1]) if name == "HMBC" else 0.03, 0.02)
                    table.append([n, name, f"{x:.2f}", y, round(height)])
    return table


def check():
    for name, value in wanted().items():
        if name.startswith("extract/"):
            with open(os.path.join(HERE, name), "rb") as f:
                if hashlib.sha256(f.read()).hexdigest() != value:
                    fault(f"{name} is not the file of 2026-12-24")
    lines, texts = {}, {(r["case"], r["witness"]): r["description"] for r in rows("chemotion.csv")}
    for r in rows("bmrb-lines.csv"):
        lines.setdefault((r["file"], r["witness"]), []).append(float(r["shift"]))
    sheets = {}
    for r in rows("signals.csv"):
        ends = [float(v) for v in r["shift"].split(" to ")]
        key = r["file"], r["witness"]
        sheets[key] = sheets.get(key, 0) + 1
        if key in lines:                             # a record of the BMRB: each signal has a line near it
            wide = 0.06 if r["witness"] == "carbon" else 0.02
            if not any(min(ends) - wide <= v <= max(ends) + wide for v in lines[key]):
                fault(f"file {key}: no line at {r['shift']}")
        elif r["shift"].replace(" to ", "-") not in texts[key].split("δ", 1)[1]:
            fault(f"file {key}: {r['shift']} is not in the description")
    if len(sheets) != 60:
        fault("signals.csv does not have two witnesses for thirty files")
    for key, words in PRINTED.items():
        for word in words.split("|"):
            if word not in texts[key]:
                fault(f"{key}: the book says {word}")
    print(f"{sum(sheets.values())} signals of thirty files, {len(texts)} descriptions, {len(rows('spots.csv'))} places in the maps")


def fetch(out):
    os.makedirs(os.path.join(out, "extract"), exist_ok=True)
    want = wanted() if os.path.exists(os.path.join(HERE, "SHA256SUMS")) else {}
    for name, url in sources():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            with open(path, "wb") as f:
                f.write(ask(url))
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(name):
                fault(f"{name} is not the file of 2026-12-24")
    made = os.path.join(out, "extract")
    descriptions(made)
    write(os.path.join(made, "bmrb-lines.csv"), ["file", "record", "witness", "list", "shift", "height"], bmrb_lines(out))
    write(os.path.join(made, "spots.csv"), ["file", "map", "proton", "partner", "height"], spots(out))
    for name in ("chemotion.csv", "bmrb-lines.csv", "spots.csv"):
        here = os.path.join(HERE, "extract", name)
        with open(os.path.join(made, name), "rb") as a:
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
