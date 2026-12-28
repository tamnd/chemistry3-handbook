"""Fetch the graph behind the data set water-in-paper and check the numbers.

S. Patari, P. Sinha Mahapatra, liquid wicking in a paper strip, ACS Omega 2020, doi 10.1021/acsomega.0c02407.

usage:
  python3 -I fetch.py DIR       download the picture of Figure 1 to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The points were read from the picture by hand, so no program can read them again.
Date of the first download: 2026-12-28.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

SOURCE = "ao0c02407_0002.jpg"
URL = "https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0834/7495729/70770495fc5f/" + SOURCE
HERE = os.path.dirname(os.path.abspath(__file__))
STRIPS = ("20mm", "10mm", "5mm")

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def slope(points):
    x, y = [math.log(t) for t, _ in points], [math.log(h) for _, h in points]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)


def check():
    with open(os.path.join(HERE, "extract", "heights.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 13:
        fault(f"{len(rows)} rows, not 13")
    for strip in STRIPS:
        points = [(float(r["t_s"]), float(r[f"h_cm_strip_{strip}"])) for r in rows if r[f"h_cm_strip_{strip}"]]
        if any(b[1] <= a[1] for a, b in zip(points, points[1:])):
            fault(f"strip of {strip}: the front does not climb all the way")
        power = slope(points)
        if not 0.41 < power < 0.49:
            fault(f"strip of {strip}: the power of the time is {power:.3f}")
        print(f"strip of {strip}: {len(points)} points, and the height grows with the power {power:.3f} of the time")
    for r in rows:
        if r["h_cm_strip_10mm"] and not float(r["h_cm_strip_5mm"]) < float(r["h_cm_strip_10mm"]) < float(r["h_cm_strip_20mm"]):
            fault(f"at {r['t_s']} s the wider strip is not ahead")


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
        fault("the picture is not the file of the first download")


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
