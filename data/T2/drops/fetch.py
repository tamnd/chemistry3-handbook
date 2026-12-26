"""Fetch the two pictures of the data set drops and check the numbers.

Y. Niimura and K. Hasegawa, "Evaporation of droplet in mid-air: Pure and binary droplets in single-axis acoustic levitator",
PLoS ONE 14, e0212074 (2019), doi:10.1371/journal.pone.0212074. CC BY 4.0.

usage:
  python3 -I fetch.py DIR       download Figures 3 and 5 of the paper to DIR and compare them with SHA256SUMS
  python3 -I fetch.py --check   check the numbers only, without the network

The numbers of extract/drops.csv were read from these pictures. CITATION.md says how. Date of the first download: 2026-12-25.
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://journals.plos.org/plosone/article/figure/image?size=original&id=10.1371/journal.pone.0212074."
PICTURES = {"g003": "figure-3.tif", "g005": "figure-5.tif"}
WANT = {"water": (31, 0, 300, -0.000713), "hexane": (17, 0, 41, -0.0201), "ethanol": (31, 0, 300, None)}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def slope(points):
    """The slope of the best straight line, by least squares."""
    n = len(points)
    mx, my = sum(x for x, _ in points) / n, sum(y for _, y in points) / n
    return sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)


def check():
    rows = {}
    for r in table("drops.csv"):
        rows.setdefault(r["drop"], []).append((float(r["t_s"]), float(r["surface_left"])))
    if sorted(rows) != sorted(WANT) or sorted(r["drop"] for r in table("runs.csv")) != sorted(WANT):
        fault("the three drops")
        return
    for name, (n, first, last, want) in WANT.items():
        points = rows[name]
        times = [t for t, _ in points]
        if len(points) != n or times != sorted(set(times)) or (times[0], times[-1]) != (first, last):
            fault(f"{name}: the times")
        if points[0][1] != 1 or not all(0 < v < 1.05 for _, v in points):
            fault(f"{name}: a share out of its range")
        k = slope(points)
        print(f"{name}: {n} points, slope of the best line {k:.6f} for one second")
        if want is not None and abs(k / want - 1) > 0.005:
            fault(f"{name}: the slope")
    early, late = slope([p for p in rows["ethanol"] if p[0] <= 50]), slope([p for p in rows["ethanol"] if p[0] >= 200])
    print(f"ethanol: slope {early:.5f} in the first 50 s and {late:.5f} after 200 s")
    if not 8 < early / late < 11:
        fault("ethanol: the bend")


def download(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = f.read()
    for mark, name in PICTURES.items():
        request = urllib.request.Request(URL + mark, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as answer:
            data = answer.read()
        with open(os.path.join(out, name), "wb") as f:
            f.write(data)
        same = f"{hashlib.sha256(data).hexdigest()}  {name}" in want
        print(name, "is the picture of 2026-12-25" if same else "is not the picture of 2026-12-25")


def main(args):
    if not args:
        print(__doc__)
        return 2
    check()
    if args[0] != "--check":
        download(args[0])
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
