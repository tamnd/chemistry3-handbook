"""Fetch the source of the data set four-solids and check the numbers.

G. S. Saini and the Droplet Lab Research Team, contact angles on four solids, Zenodo 2026, doi 10.5281/zenodo.24028668.

usage:
  python3 -I fetch.py DIR       download the table to DIR and compare it with the extract, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-28.
"""

import csv
import hashlib
import math
import os
import statistics
import sys
import urllib.request

SOURCE = "dropletlab_contact_angle_per_drop.csv"
URL = "https://zenodo.org/records/24289314/files/" + SOURCE + "?download=1"
HERE = os.path.dirname(os.path.abspath(__file__))
FRONT = {"Glass": 43.7, "PMMA": 77.6, "Nylon": 91.0, "Teflon": 107.2}
COLUMNS = ["drop_id", "substrate", "liquid", "mode", "angle_left_deg", "angle_right_deg", "reported_angle_deg"]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("angles")
    if len(rows) != 59:
        fault(f"{len(rows)} rows, not 59")
    for solid, want in FRONT.items():
        angles = [float(r["angle_deg"]) for r in rows if (r["solid"], r["liquid"], r["kind"]) == (solid, "Water", "advancing")]
        mean = statistics.mean(angles)
        if abs(mean - want) > 0.06:
            fault(f"water on {solid}: {mean:.1f} degrees, not {want}")
        print(f"water on {solid}: {mean:.1f} degrees in front, from {len(angles)} pictures")
    drawn = {r["id"]: float(r["angle_deg"]) for r in rows}
    for r in table("ruler"):
        cap = 2 * math.degrees(math.atan(2 * float(r["height_px"]) / float(r["width_px"])))
        if not 0 < drawn[r["id"]] - cap < 17:
            fault(f"{r['id']}: a cap gives {cap:.1f} degrees, the table {drawn[r['id']]}")
        print(f"{r['id']}: a cap gives {cap:.1f} degrees, the table {drawn[r['id']]}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, SOURCE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (compatible; reader)"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        found = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if found != want[SOURCE]:
        fault("the table is not the file of the first download")
        return
    with open(path, encoding="utf-8") as f:
        again = [[r[c].replace("DI water", "Water") for c in COLUMNS] for r in csv.DictReader(f)]
    if again != [list(r.values()) for r in table("angles")]:
        fault("the extract is not that of the table")
    print("the 59 rows were compared with the source")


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
