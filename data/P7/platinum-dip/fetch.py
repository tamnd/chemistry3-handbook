"""Fetch the source of the data set platinum-dip and make the tables again.

K. Ojha, K. Doblhoff-Dier and M. Koper, "Double-layer structure of the Pt(111)-aqueous electrolyte interface - capacitance
data", Zenodo, version v1 (2022), CC BY 4.0.

usage:
  python3 -I fetch.py DIR           download the archive to DIR and check it, make the tables from it and compare
  python3 -I fetch.py DIR --write   the same, and write the tables of extract/
  python3 -I fetch.py --check       check the numbers only, without the network

The archive has one text file for each curve, with the potential in volts and the current in milliamperes, two readings for
each millivolt or so. A curve goes up from 0.10 V to 0.85 V and down again. Each value of a table is the height of the straight
line through the readings within 10 mV, at its middle, for a place every 5 mV. Date of the first download: 2026-12-23.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request
import zipfile

SOURCE = "capacitance-data-files.zip"
URL = "https://zenodo.org/records/5834860/files/capacitance%20data%20files.zip?download=1"
HERE = os.path.dirname(os.path.abspath(__file__))
TOP, WIDTH = "data files/", 0.010
NA, LI, CS, FIVE = ("fig 2/NaClO4/CV10_100uM HClO4_Pt111_", "fig 2/LiClO4/CV10_100uM HClO4_", "fig 2/CsClO4/CV10_100 uM HClO4_",
                    "Fig 5/CV10_100uM HClO4_300u")
CURVES = {                                                     # table: column, file
    "sodium": (("0", NA + "1_03_CV_C04_2"), ("0.1", NA + "100uM NaClO4_3_03_CV_C04_2"), ("0.3", NA + "300uM NaClO4_5_03_CV_C04_2"),
               ("0.5", NA + "500uM NaClO4_5_03_CV_C04_2"), ("1", NA + "1000uM NaClO4_5_03_CV_C04_2"),
               ("5", NA + "5000uM NaClO4_6_03_CV_C04_2")),
    "lithium": (("0", LI + "Pt111_2_03_CV_C04_7"), ("0.1", LI + "100uL LiClO4_Pt111_2r_03_CV_C04_3"),
                ("0.3", LI + "300uL LiClO4_Pt111_2r_03_CV_C04_3"), ("0.6", LI + "600uM LiClO4_Pt111_3r_03_CV_C04_4"),
                ("1", LI + "1000uM LiClO4_Pt111_4r_03_CV_C04_4"), ("5", LI + "5000uM LiClO4_Pt111_4r_03_CV_C04_7")),
    "caesium": (("0", CS + "Pt111_2_03_CV_C01_4"), ("0.1", CS + "100uM CsClO4_Pt111_2_03_CV_C01_2"),
                ("0.3", CS + "300uM CsClO4_Pt111_3_03_CV_C01_2"), ("0.6", CS + "600uM CsClO4_Pt111_5_03_CV_C01_2"),
                ("1", CS + "1000uM CsClO4_Pt111_6_03_CV_C01_2"), ("5", CS + "5000uM CsClO4_Pt111_8_03_CV_C01_2")),
    "four-salts": (("Li", FIVE + "L LiClO4_Pt111_2r_03_CV_C04_3"), ("Na", FIVE + "M NaClO4_Pt111_3_03_CV_C04_2"),
                   ("K", FIVE + "M KClO4_Pt111_3_03_CV_C01_2"), ("Cs", FIVE + "M CsClO4_Pt111_2_03_CV_C01_2")),
}
PLACES = [round(0.115 + 0.005 * k, 3) for k in range(145)]     # 0.115 to 0.835 V: a full width of readings on both sides
# The book prints these, in nA: half of the difference of the two ways at 0.53 V, and the smallest one between 0.46 and 0.60 V
AT_53 = {"0": 43, "0.1": 48, "0.3": 63, "0.5": 77, "1": 90, "5": 111}
LOWEST = {("sodium", "0"): 0.540, ("sodium", "0.1"): 0.530, ("sodium", "0.3"): 0.530, ("sodium", "0.5"): 0.530, ("four-salts", "Li"): 0.505,
          ("four-salts", "Na"): 0.525, ("four-salts", "K"): 0.530, ("four-salts", "Cs"): 0.560}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    for name, curves in CURVES.items():
        rows = table(name)
        if [float(r["E_V"]) for r in rows] != PLACES:
            fault(f"{name}: the places are not every 5 mV from 0.115 to 0.835 V")
        for column, _ in curves:
            half = {float(r["E_V"]): (float(r["up_" + column]) - float(r["down_" + column])) / 2 for r in rows}
            window = [e for e in PLACES if 0.46 <= e <= 0.60]
            low = min(window, key=half.get)
            if min(half.values()) <= 0:
                fault(f"{name} {column}: the way up lies below the way down")
            if name == "sodium" and round(half[0.53]) != AT_53[column]:
                fault(f"{name} {column}: {half[0.53]:.1f} nA at 0.53 V and not {AT_53[column]}")
            if low != LOWEST.get((name, column), low):
                fault(f"{name} {column}: the lowest place is {low} V")
            print(f"{name:10s} {column:>3s}: half of the difference at 0.53 V {half[0.53]:6.1f} nA, lowest {half[low]:6.1f} nA at {low:.3f} V")


def readings(archive, path):
    """The curve as two lists of (V, nA): the way up and the way down."""
    lines = io.TextIOWrapper(archive.open(TOP + path + ".txt"), encoding="latin-1").read().splitlines()
    first = int(lines[1].split(":")[1])
    if lines[first - 1].split("\t")[:2] != ["Ewe/V", "<I>/mA"]:
        raise ValueError(f"{path}: other columns than the potential and the current")
    points = [tuple(float(v) for v in line.replace(",", ".").split("\t")[:2]) for line in lines[first:] if line.strip()]
    points = [(e, 1e6 * i) for e, i in points]
    top = max(range(len(points)), key=lambda k: points[k][0])
    return points[:top + 1], points[top:]


def height(points, place):
    """The straight line through the readings within WIDTH of the place, at the place."""
    near = [(e - place, i) for e, i in points if abs(e - place) < WIDTH]
    n, sx, sy = len(near), sum(x for x, _ in near), sum(y for _, y in near)
    sxx, sxy = sum(x * x for x, _ in near), sum(x * y for x, y in near)
    return (sy * sxx - sx * sxy) / (n * sxx - sx * sx)


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, SOURCE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if sha256(path) != want[SOURCE]:
        fault("the archive is not the file that was read for this data set")
        return
    with zipfile.ZipFile(path) as archive:
        for name, curves in CURVES.items():
            ways = [readings(archive, file) for _, file in curves]
            head = ["E_V", *(f"{way}_{column}" for column, _ in curves for way in ("up", "down"))]
            text = ",".join(head) + "\n"
            for place in PLACES:
                text += ",".join([f"{place:.3f}", *(f"{height(w, place):.1f}" for up_down in ways for w in up_down)]) + "\n"
            file = os.path.join(HERE, "extract", name + ".csv")
            if write:
                with open(file, "w", encoding="utf-8") as f:
                    f.write(text)
            with open(file, encoding="utf-8") as f:
                if f.read() != text:
                    fault(f"extract/{name}.csv is not what the archive gives")


def main(args):
    write = "--write" in args
    args = [a for a in args if a != "--write"]
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
