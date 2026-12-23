#!/usr/bin/env python3
"""Carbon lines of eight records of the BMRB, and six measured traces: get them, and check the copies.

usage:
  python3 -I fetch.py DIR       download the records to DIR, compare their checksums, make extract/ again and compare it
  python3 -I fetch.py --check   check the copies in extract/ only, without the network

extract/lines.csv has one row for each line of the peak lists 1D 13C, DEPT90 and DEPT135. extract/trace-NAME.csv has a
measured spectrum in steps of 0.1 ppm: each step keeps the point that is farthest from zero, with its sign, and the
farthest step of the whole trace has the height 1 or -1. So no narrow line gets lost, and the noise looks larger than it is.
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
RECORDS = (515, 520, 526, 540, 554, 834, 855, 1138)
TRACES = {"000526": "bmse000526/nmr/set01/13C", "000554": "bmse000554/nmr/set01/13C", "000834": "bmse000834/nmr/set01/13C",
          "001138": "bmse001138/nmr/set01/1D_13C", "001138-dept90": "bmse001138/nmr/set01/1D_DEPT90",
          "001138-dept135": "bmse001138/nmr/set01/1D_DEPT135"}
STEP = 0.1

# record, experiment, shifts as the book prints them, typed by hand from the page of the record
PRINTED = {
    (834, "1D 13C"): "134.70 128.92 20.98",
    (526, "1D 13C"): "136.51 129.58 125.78 19.76 19.74",
    (554, "1D 13C"): "140.47 132.59 130.84 128.71 24.04 24.02",
    (1138, "1D 13C"): "145.00 132.01 124.28 111.70 73.51 42.00 27.89 25.72 22.79 17.71",
    (520, "1D 13C"): "137.94 137.40 129.25 127.12 65.29 21.16",
    (515, "1D 13C"): "138.66 136.13 130.35 127.82 127.56 126.07 63.57 18.68 18.66",
    (540, "1D 13C"): "141.02 138.47 128.69 128.60 127.98 124.25 65.59 21.61 21.58",
}
# trace, shift of a line, sign of the line: the traces of the book
SEEN = [("000834", 134.7, 1), ("000834", 128.9, 1), ("000834", 21.0, 1), ("000526", 125.8, 1), ("000554", 137.8, 1), ("000554", 129.9, 1),
        ("000554", 128.2, 1), ("000554", 126.0, 1), ("000554", 21.3, 1), ("000554", 77.0, 1), ("001138", 132.0, 1), ("001138", 73.5, 1),
        ("001138-dept90", 145.0, 1), ("001138-dept90", 124.3, 1), ("001138-dept135", 145.0, 1), ("001138-dept135", 111.7, -1),
        ("001138-dept135", 42.0, -1), ("001138-dept135", 27.9, 1), ("001138-dept135", 25.7, 1), ("001138-dept135", 22.8, -1),
        ("001138-dept135", 17.7, 1)]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def wanted():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: value for value, name in (row.split() for row in f)}


def sources():
    out = [(f"bmse{n:06d}.json", f"{API}bmse{n:06d}") for n in RECORDS]
    for name, place in TRACES.items():
        out += [(f"{name}.{f}", f"{FILES}{place}/pdata/1/{f}") for f in ("1r", "procs")]
    return out


def lines(folder):
    rows = []
    for n in RECORDS:
        with open(os.path.join(folder, f"bmse{n:06d}.json"), encoding="utf-8") as f:
            entry = next(iter(json.load(f).values()))
        for q in entry["saveframes"]:
            if q["category"] != "spectral_peak_list":
                continue
            what = dict(map(tuple, q["tags"]))["Experiment_name"]
            if "13C" not in what and "DEPT" not in what or "2D" in what:
                continue
            loops = {p["category"]: [dict(zip(p["tags"], r)) for r in p["data"]] for p in q["loops"]}
            height = {r["Spectral_transition_ID"]: r["Intensity_val"] for r in loops.get("_Spectral_transition_general_char", [])}
            for r in loops.get("_Spectral_transition_char", []):
                rows.append([f"bmse{n:06d}", what, r["Chem_shift_val"], height.get(r["Spectral_transition_ID"], "")])
    return rows


def trace(folder, name):
    with open(os.path.join(folder, name + ".procs"), encoding="latin-1") as f:
        text = f.read()
    value = lambda key: float(re.search(r"##\$" + key + r"= *(\S+)", text).group(1))
    y = array.array("i")
    with open(os.path.join(folder, name + ".1r"), "rb") as f:
        y.frombytes(f.read())
    if (value("BYTORDP") == 1) != (sys.byteorder == "big"):
        y.byteswap()
    left, step = value("OFFSET"), value("SW_p") / value("SF") / len(y)
    bins = {}
    for i, h in enumerate(y):
        k = round((left - i * step) / STEP)
        if -3 <= k * STEP <= 215 and abs(h) > abs(bins.get(k, 0)):
            bins[k] = h
    most = max(map(abs, bins.values()))
    return [[f"{k * STEP:.1f}", f"{h / most:.4f}"] for k, h in sorted(bins.items(), reverse=True)]


def write(path, head, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(head)
        out.writerows(rows)


def make(folder, out):
    os.makedirs(out, exist_ok=True)
    write(os.path.join(out, "lines.csv"), ["record", "experiment", "shift_ppm", "height"], lines(folder))
    for name in TRACES:
        write(os.path.join(out, f"trace-{name}.csv"), ["shift_ppm", "height"], trace(folder, name))


def check():
    folder = os.path.join(HERE, "extract")
    with open(os.path.join(folder, "lines.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for (n, what), text in PRINTED.items():
        have = [float(r["shift_ppm"]) for r in rows if r["record"] == f"bmse{n:06d}" and r["experiment"] == what]
        want = [float(x) for x in text.split()]
        if len(have) != len(want) or max(abs(a - b) for a, b in zip(have, want)) > 0.0051:
            fault(f"record {n}, {what}: {have} is not {want}")
    for name in TRACES:
        with open(os.path.join(folder, f"trace-{name}.csv"), encoding="utf-8") as f:
            points = [(float(r["shift_ppm"]), float(r["height"])) for r in csv.DictReader(f)]
        if len(points) < 2100 or max(abs(h) for _, h in points) != 1:
            fault(f"trace {name} is not complete")
        for which, at, sign in SEEN:
            if which == name and max(h * sign for x, h in points if abs(x - at) < 0.16) < 0.1:
                fault(f"trace {name}: no line at {at}")
    print(f"{len(rows)} lines of {len(RECORDS)} records, {len(TRACES)} traces")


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
