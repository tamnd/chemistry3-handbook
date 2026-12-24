#!/usr/bin/env python3
"""Two tubes with a keto form and an enol: areas from the raw file of an open record, and heights that we read from an open picture.

usage:
  python3 -I fetch.py DIR       download the two raw files and the picture to DIR, compare their checksums, make the extract again and compare it
  python3 -I fetch.py --check   check the copies in extract/ only, without the network

extract/tube-one-areas.csv: ethyl 3-oxobutanoate, record bmse000944 of the BMRB. The areas are summed from the file 1r between two shifts, above
the mean of the first and the last 40 points, and that of the keto CH2 is set to 2. extract/tube-one-trace.csv has the same spectrum in steps of
0.004 ppm; the tallest step is 1. extract/tube-two-heights.csv: pentane-2,4-dione, places and heights read by us from a picture (see CITATION.md).
"""

import array
import csv
import hashlib
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = "https://bmrb.io/ftp/pub/bmrb/metabolomics/entry_directories/bmse000944/nmr/set01/1H/pdata/1/"
SOURCES = [("1r", RAW + "1r"), ("procs", RAW + "procs"), ("1H-300-acac.png", "https://upload.wikimedia.org/wikipedia/commons/a/ad/1H-300-acac.png")]
# shift, window, which H, form, H atoms; the window of the keto CH2 sets the scale
LINES = [(12.12, 12.00, 12.30, "OH", "enol", 1), (4.98, 4.90, 5.05, "CH at C=C", "enol", 1), (4.21, 4.10, 4.30, "OCH2", "both", 2),
         (3.46, 3.40, 3.52, "CH2 between two C=O", "keto", 2), (2.28, 2.20, 2.35, "CH3 beside C=O", "keto", 3), (1.96, 1.90, 2.00, "CH3 at C=C", "enol", 3),
         (1.29, 1.20, 1.40, "CH3 of the ethyl group", "both", 3)]
BOOK = (0.066, 0.064, 2.08, 2.00, 2.79, 0.269)        # as printed in the lab
STEP = 0.004

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def raw(folder):
    """The heights of the points, the shift of the first point, and the step in ppm."""
    with open(os.path.join(folder, "procs"), encoding="latin-1") as f:
        text = f.read()
    value = lambda key: float(re.search(r"##\$" + key + r"= *(\S+)", text).group(1))
    y = array.array("i")
    with open(os.path.join(folder, "1r"), "rb") as f:
        y.frombytes(f.read())
    if (value("BYTORDP") == 1) != (sys.byteorder == "big"):
        y.byteswap()
    return y, value("OFFSET"), value("SW_p") / value("SF") / len(y)


def areas(folder):
    y, left, step = raw(folder)

    def area(low, high):
        w = y[int((left - high) / step):int((left - low) / step)]
        return sum(w) - (sum(w[:40]) + sum(w[-40:])) / 80 * len(w)

    unit = area(3.40, 3.52) / 2
    return [[f"{s:.2f}", f"{a:.2f}", f"{b:.2f}", which, form, n, f"{area(a, b) / unit:.4f}"] for s, a, b, which, form, n in LINES]


def trace(folder):
    y, left, step = raw(folder)
    bins = {}
    for i, h in enumerate(y):
        bins.setdefault(round((left - i * step) / STEP), []).append(h)
    means = [(k, sum(v) / len(v)) for k, v in sorted(bins.items(), reverse=True) if -0.2 <= k * STEP <= 12.6]
    most = max(h for _, h in means)
    return [[f"{k * STEP:.3f}", f"{h / most:.5f}"] for k, h in means]


def write(path, head, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(head)
        out.writerows(rows)


def make(folder, out):
    os.makedirs(out, exist_ok=True)
    write(os.path.join(out, "tube-one-areas.csv"), ["shift_ppm", "from_ppm", "to_ppm", "which_h", "form", "h_atoms", "area"], areas(folder))
    write(os.path.join(out, "tube-one-trace.csv"), ["shift_ppm", "height"], trace(folder))


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    one = rows("tube-one-areas.csv")
    for r, printed in zip(one, BOOK):
        if abs(float(r["area"]) - printed) > (0.0051 if printed > 1 else 0.00051):
            fault(f"the area at {r['shift_ppm']} ppm is {r['area']}, and the book prints {printed}")
    per = {r["shift_ppm"]: float(r["area"]) / int(r["h_atoms"]) for r in one}
    share = lambda e, k: 100 * e / (e + k)
    found = [share(per["4.98"], per["3.46"]), share(per["12.12"], per["3.46"]), share(per["1.96"], per["2.28"]), 100 * (1 - per["3.46"] / per["4.21"])]
    if max(abs(v - w) for v, w in zip(found, (6.0, 6.2, 8.8, 3.8))) > 0.1:        # the book computes with the rounded areas
        fault(f"the shares of the first tube are {found}")
    two = {r["shift_ppm"]: float(r["height"]) / int(r["h_atoms"]) for r in rows("tube-two-heights.csv") if r["h_atoms"] != ""}
    pair = [round(share(two["5.32"], two["3.40"])), round(share(two["1.82"], two["2.01"]))]
    if pair != [86, 72]:
        fault(f"the shares of the second tube are {pair}")
    if len(rows("tube-one-trace.csv")) < 3000:
        fault("the trace of the first tube is not complete")
    print("first tube:", [round(v, 2) for v in found], "second tube:", pair)


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: value for value, name in (row.split() for row in f)}
    for name, url in SOURCES:
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(1)
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(name):
                fault(f"{path} is not the file of 2026-12-24")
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
