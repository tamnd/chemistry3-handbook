"""Fetch the source of the data set hcl-band-1960 and check the numbers.

E. K. Plyler, A. Danti, L. R. Blaine and E. D. Tidwell, "Vibration-Rotation Structure in Absorption Bands for the Calibration
of Spectrometers from 2 to 16 Microns", National Bureau of Standards Monograph 16 (1960), doi:10.6028/NBS.MONO.16, page 12.

usage:
  python3 -I fetch.py DIR       download the scan to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The table is typed from the page image and the record is traced from it, so the program cannot read them from the scan.
The scan is there for a person who wants to compare. Date of the first download: 2026-12-24.

The checks:
  * the files have the checksums of SHA256SUMS, and the two typings are the same;
  * each observed line is within 0.015 of the place that the authors calculated;
  * the heavy twin of each line stands 1.7 to 2.4 below the light one;
  * the differences of two lines with one upper state, and of two lines with one lower state, grow in equal steps;
  * a gap of the traced record is at each line of the table that lies in it.
"""

import csv
import hashlib
import os
import sys
import urllib.request

SCAN = "https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph16.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
NEAR = 0.45                                                                # cm-1, how near the gap must be to the line
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("extract", "lines")
    if rows != table("typed-again", "lines"):
        fault("the two typings differ")
    if [int(r["number"]) for r in rows] != list(range(19)):
        fault("the table does not have the numbers 0 to 18")
    twins = {}
    for name in ("h35cl", "h37cl"):
        seen = [float(r[name + "_observed_cm-1"]) for r in rows]
        twins[name] = seen
        if seen != sorted(seen):
            fault(f"{name}: the lines do not go up from row to row")
        for r in rows:
            if abs(float(r[name + "_observed_cm-1"]) - float(r[name + "_calculated_cm-1"])) > 0.015:
                fault(f"{name}: line {r['number']} is far from its calculated place")
        p = {10 - n: seen[n] for n in range(10)}                           # P(10) to P(1)
        r = {n - 10: seen[n] for n in range(10, 19)}                       # R(0) to R(8)
        lower = [(r[j - 1] - p[j + 1]) / (4 * (j + 0.5)) for j in range(1, 10)]
        upper = [(r[j] - p[j]) / (4 * (j + 0.5)) for j in range(1, 9)]
        for what, b, end in (("lower", lower, 10.44), ("upper", upper, 10.14)):
            if not all(end - 0.13 < v < end + 0.01 for v in b) or any(u < v - 0.004 for u, v in zip(b, b[1:])):
                fault(f"{name}: the differences of the {what} ladder are not smooth: {b}")
    gaps = [a - b for a, b in zip(twins["h35cl"], twins["h37cl"])]
    if not all(1.7 < g < 2.4 for g in gaps):
        fault(f"a pair of twins is too near or too far: {gaps}")
    rec = [(float(r["wavenumber_cm-1"]), float(r["bottom"])) for r in table("extract", "record")]
    if [w for w, _ in rec] != sorted(w for w, _ in rec):
        fault("the record does not go up from row to row")
    found = [rec[i][0] for i in range(1, len(rec) - 1) if rec[i][1] >= max(rec[i - 1][1], rec[i + 1][1])]
    lost = [w for w in twins["h35cl"] + twins["h37cl"] if rec[0][0] < w < rec[-1][0] and min(abs(w - g) for g in found) > NEAR]
    if lost:
        fault(f"no gap of the record is near {lost}")
    print(f"38 lines and a record of {len(rec)} pieces looked at")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: h for h, name in (row.split() for row in f)}


def fetch(out):
    os.makedirs(out, exist_ok=True)
    name = SCAN.rsplit("/", 1)[1]
    path = os.path.join(out, name)
    if not os.path.exists(path):
        request = urllib.request.Request(SCAN, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    if sha256(path) != sums()[name]:
        fault(f"{name} is not the file that was read for this data set; compare the table by eye")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name} does not have its checksum")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
