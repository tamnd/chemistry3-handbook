"""Fetch the source of the data set tempo-voltammogram and check the numbers.

D. Willimetz and others, data on Zenodo, 2026, https://zenodo.org/records/22938928, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       read one file from the network, make the tables in DIR and compare them with extract/
  python3 -I fetch.py --check   check the tables only, without the network

The file has 100 scans side by side, three columns for each: the potential that was set, the current in amperes, the potential that was
measured. We keep each third row of the second scan, and the two peaks of all scans. Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request

URL = "https://zenodo.org/records/22938928/files/MC-TEMPO_CV.csv?download=1"
SOURCE = "mc-tempo-cv.csv"                      # the name in SHA256SUMS
SCAN, STEP = 2, 3

HERE = os.path.dirname(os.path.abspath(__file__))
CURVES, PEAKS = "curves.csv", "peaks.csv"

faults = []


def fault(words):
    faults.append(words)
    print("fault:", words)


def text(rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def tables(raw):
    rows = [[float(x) for x in row] for row in csv.reader(io.StringIO(raw.decode("utf-8-sig")))]
    curves, peaks = [["branch", "E_V", "I_uA"]], [["scan", "E_there_V", "I_there_uA", "E_back_V", "I_back_uA"]]
    for n in range(100):
        run = [(row[3 * n + 2], 1e6 * row[3 * n + 1]) for row in rows]
        turn = max(range(len(run)), key=lambda k: rows[k][3 * n])
        a, b = max(run[: turn + 1], key=lambda p: p[1]), min(run[turn:], key=lambda p: p[1])
        peaks.append([str(n + 1), f"{a[0]:.4f}", f"{a[1]:.4g}", f"{b[0]:.4f}", f"{b[1]:.4g}"])
        if n + 1 == SCAN:
            for k in range(0, len(run), STEP):
                curves.append(["there" if k <= turn else "back", f"{run[k][0]:.4f}", f"{run[k][1]:.4g}"])
    return {CURVES: text(curves), PEAKS: text(peaks)}


def check():
    curves, peaks = table(CURVES), table(PEAKS)
    p = peaks[SCAN - 1]
    there, back = max(float(r["I_uA"]) for r in curves), min(float(r["I_uA"]) for r in curves)
    if abs(there / float(p["I_there_uA"]) - 1) > 0.01 or abs(back / float(p["I_back_uA"]) - 1) > 0.01:
        fault("the curve and the table of peaks do not fit")
    far = [1000 * (float(q["E_there_V"]) - float(q["E_back_V"])) for q in peaks]
    if len(peaks) != 100 or min(far) < 57 or max(far) > 90:
        fault("the distance of the two peaks is not between 57 and 90 mV in all 100 scans")
    print(f"{len(curves)} rows of scan {SCAN}, peaks of {len(peaks)} scans, distance {min(far):.0f} to {max(far):.0f} mV")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
    with urllib.request.urlopen(request, timeout=100) as answer:
        raw = answer.read()
    if hashlib.sha256(raw).hexdigest() != want[SOURCE]:
        fault("the source is not the file that was read for this data set")
    for name, made in tables(raw).items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(made)
        with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
            if f.read() != made:
                fault(f"the table {name} that comes out of the source is not the one in extract/")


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
