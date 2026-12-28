"""Fetch the source of the data set nbs-gas-bands-1960 and check the numbers.

E. K. Plyler, A. Danti, L. R. Blaine and E. D. Tidwell, "Vibration-Rotation Structure in Absorption Bands for the Calibration
of Spectrometers from 2 to 16 Microns", National Bureau of Standards Monograph 16 (1960), doi:10.6028/NBS.MONO.16.

usage:
  python3 -I fetch.py DIR       download the scan to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The tables are typed from the page images and the records are traced from them, so the program cannot read them from the scan.
The scan is there for a person who wants to compare. Date of the first download: 2026-12-24.

The checks:
  * the files have the checksums of SHA256SUMS, and the two typings are the same;
  * the measured lines of carbon monoxide are within 0.03 of the values that the table calls calculated;
  * the lines of carbon monoxide lie on one smooth curve, and no line is more than 0.03 away from it;
  * each table goes up from row to row (the branch P of carbon monoxide starts with its lowest line);
  * the lines of dinitrogen oxide and those of carbon dioxide lie on smooth curves, no line more than 0.04 away;
  * the two lines of each pair of hydrogen bromide fit the average that the table prints;
  * a gap of the traced record is at each line of a table that lies in it.
"""

import csv
import hashlib
import os
import sys
import urllib.request

SCAN = "https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph16.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
TABLES = {"co": 48, "c2h2": 36, "nh3": 50, "ch4": 19, "co2": 37, "hbr": 24, "n2o": 23, "h2o": 24}
NEAR = {"co": 0.25, "c2h2": 0.35, "nh3": 0.4, "ch4": 0.35, "hbr": 0.4, "n2o": 0.3, "h2o": 0.6}     # cm-1, how near the gap must be to the line
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def curve(points, degree=3):
    """The polynomial of least squares through the points, as a function."""
    n = degree + 1
    a = [[sum(x ** (i + j) for x, _ in points) for j in range(n)] + [sum(y * x**i for x, y in points)] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(a[r][i]))
        a[i], a[p] = a[p], a[i]
        for r in range(n):
            if r != i:
                k = a[r][i] / a[i][i]
                a[r] = [u - k * v for u, v in zip(a[r], a[i])]
    return lambda x: sum(a[i][n] / a[i][i] * x**i for i in range(n))


def gaps(name):
    """The places where the traced curve is lower than all of its neighbours, as (strip, wavenumber)."""
    out, spans = [], []
    rows = table("extract", name + "-record")
    for strip in sorted({r["strip"] for r in rows}):
        part = [(float(r["wavenumber_cm-1"]), float(r["bottom"])) for r in rows if r["strip"] == strip]
        spans.append((min(w for w, _ in part), max(w for w, _ in part)))
        for i in range(2, len(part) - 2):
            if part[i][1] >= max(b for _, b in part[i - 2 : i + 3]):
                out.append(part[i][0])
    return out, spans


def check():
    for name, count in TABLES.items():
        rows = table("extract", name + "-lines")
        if rows != table("typed-again", name + "-lines"):
            fault(f"{name}: the two typings differ")
        if len(rows) != count:
            fault(f"{name}: {len(rows)} lines, and {count} are expected")
        places = [float(r["calculated_cm-1" if name == "co2" else "observed_cm-1"]) for r in rows]
        if places != sorted(places):
            fault(f"{name}: the lines do not go up from row to row")
        if name == "co2":                                                     # its table is of another band than its record
            continue
        if name == "hbr":                                                     # the last line is too weak for the record
            places = places[:-1]
        found, spans = gaps(name)
        lost = [p for p in places if any(a < p < b for a, b in spans) and min(abs(p - g) for g in found) > NEAR[name]]
        if lost:
            fault(f"{name}: no gap of the record is near {lost}")
    points = []
    for r in table("extract", "co-lines"):
        place, number = float(r["observed_cm-1"]), int(r["line"][1:])
        points.append((-number if r["line"][0] == "P" else number + 1, place))
        if r["calculated_cm-1"] and abs(place - float(r["calculated_cm-1"])) > 0.03:
            fault(f"co: {r['line']} is more than 0.03 away from the calculated value")
    smooth = curve(points)
    for m, place in points:
        if abs(place - smooth(m)) > 0.03:
            fault(f"co: the line number {m} is {place - smooth(m):.3f} away from the smooth curve")
    for r in table("extract", "hbr-lines"):
        light, heavy = float(r["h79br_cm-1"]), float(r["h81br_cm-1"])
        if not 0.3 < light - heavy < 0.5 or abs((light + heavy) / 2 - float(r["observed_cm-1"])) > 0.02:
            fault(f"hbr: the pair {r['number']} does not fit its average")
    for name, column in (("n2o", "observed_cm-1"), ("co2", "calculated_cm-1")):
        points = [(-int(r["line"][1:]) if r["line"][0] == "P" else int(r["line"][1:]) + 1, float(r[column])) for r in table("extract", name + "-lines")]
        smooth = curve(points)
        for m, place in points:
            if abs(place - smooth(m)) > 0.04:
                fault(f"{name}: the line number {m} is {place - smooth(m):.3f} away from the smooth curve")
    print(f"{sum(TABLES.values())} lines of eight gases and nine records looked at")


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
        fault(f"{name} is not the file that was read for this data set; compare the tables by eye")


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
